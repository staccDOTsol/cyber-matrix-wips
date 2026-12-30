"""Staged canonical relational mutation capture/projector for actual SQLite schema.
No authority is armed. No live DB or schema changes performed by this module
unless explicitly integrated into the recovered canonical server.
"""
from __future__ import annotations
import hashlib,json,math,re,sqlite3,uuid,gzip,time
from dataclasses import dataclass
from cairn.server.artifact_bindings import verify_artifacts, restore_artifacts

PROJECTION='canonical_authority_projection'
JOURNAL_STATE='canonical_prearm_state'
JOURNAL_EVENTS='canonical_prearm_events'
CONTROL_TABLES={PROJECTION,JOURNAL_STATE,JOURNAL_EVENTS}
JOURNAL_DDL=("CREATE TABLE canonical_prearm_state (singleton INTEGER PRIMARY KEY CHECK(singleton=1),sequence INTEGER NOT NULL,tip_sha256 TEXT NOT NULL,schema_sha256 TEXT NOT NULL)","CREATE TABLE canonical_prearm_events (sequence INTEGER PRIMARY KEY,operation_id TEXT NOT NULL UNIQUE,parent_sha256 TEXT NOT NULL,event_sha256 TEXT NOT NULL,payload_gzip BLOB NOT NULL,observed_ns INTEGER NOT NULL)")
DELTA='__cairn_tx_delta'
PREFIX='__cairn_delta_'
PROJECTION_DDL='''CREATE TABLE canonical_authority_projection (singleton INTEGER PRIMARY KEY CHECK(singleton=1),epoch INTEGER NOT NULL,applied_seq INTEGER NOT NULL,tip_sha256 TEXT NOT NULL,checkpoint_sha256 TEXT NOT NULL,last_operation_id TEXT)'''

class MutationFenceError(RuntimeError): pass

def require(ok,reason):
    if not ok: raise MutationFenceError(reason)

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(v):return hashlib.sha256(canonical(v)).hexdigest()
def qi(v):return '"'+v.replace('"','""')+'"'
def qs(v):return "'"+v.replace("'","''")+"'"

def schema_descriptor(conn):
    """Inspect all real tables on exact current source. No write or migration."""
    entries=conn.execute("SELECT type,name,tbl_name,sql FROM main.sqlite_master WHERE sql IS NOT NULL ORDER BY type,name").fetchall()
    entries=[r for r in entries if r[2] not in CONTROL_TABLES]
    require(not any(r[0]=='trigger' or (r[0]=='table' and ('CREATE VIRTUAL TABLE' in r[3].upper() or 'AUTOINCREMENT' in r[3].upper())) for r in entries),'main triggers/virtual/autoincrement tables require explicit projector review')
    tables={}
    for row in conn.execute('PRAGMA main.table_list'):
        if row[0]!='main' or row[1].startswith('sqlite_') or row[1] in CONTROL_TABLES:continue
        name=row[1];require(row[2]=='table' and row[4]==0 and not name.startswith(PREFIX),'unsupported canonical table: '+name)
        info=conn.execute('PRAGMA main.table_xinfo('+qi(name)+')').fetchall()
        require(info and all(x[6]==0 and x[1].lower() not in ('rowid','_rowid_','oid') for x in info),'hidden/generated or shadowed rowid: '+name)
        # PK rowid alias detection via explicit INTEGER single-column PK and
        # absence of its separate PK index; DESC special case then stays distinct.
        pk=[x for x in info if x[5]];indices=conn.execute('PRAGMA main.index_list('+qi(name)+')').fetchall()
        alias=pk[0][1] if len(pk)==1 and pk[0][2].upper()=='INTEGER' and not any(i[3]=='pk' for i in indices) else None
        tables[name]={'columns':[x[1] for x in info],'rowid_alias':alias}
    require(bool(tables),'empty canonical schema')
    return {'schema_sha256':digest([tuple(r) for r in entries]),'tables':tables}

def encode_expr(expr):
    # Preserve SQLite storage class, full 64-bit ints as decimal strings,
    # exact binary64 via round-trip decimal representation, blobs as hex.
    return "json_array(typeof("+expr+"),CASE typeof("+expr+") WHEN 'null' THEN NULL WHEN 'blob' THEN hex("+expr+") WHEN 'integer' THEN CAST("+expr+" AS TEXT) WHEN 'real' THEN printf('%!.26g',"+expr+") ELSE "+expr+" END)"

def image(ref,cols):return 'json_array('+','.join(encode_expr(ref+'.'+qi(c)) for c in cols)+')'

def trigger_statements(descriptor):
    """TEMP triggers on this connection, transactionally captured TEMP rows.
    Rollback/savepoint rolls back the capture too; no Python callback side effects.
    Only actual write operations are recorded, in SQLite's actual execution order.
    """
    out=[]
    for i,(table,info) in enumerate(sorted(descriptor['tables'].items())):
        cols=info['columns']
        for op in ('INSERT','UPDATE','DELETE'):
            trig=PREFIX+str(i)+'_'+op.lower();oldid='NULL' if op=='INSERT' else 'CAST(OLD.rowid AS TEXT)';newid='NULL' if op=='DELETE' else 'CAST(NEW.rowid AS TEXT)';old='NULL' if op=='INSERT' else image('OLD',cols);new='NULL' if op=='DELETE' else image('NEW',cols)
            out.append('CREATE TEMP TRIGGER '+qi(trig)+' AFTER '+op+' ON main.'+qi(table)+' BEGIN INSERT INTO '+qi(DELTA)+'(table_name,op,old_rowid,new_rowid,old_values,new_values) VALUES('+','.join([qs(table),qs(op.lower()),oldid,newid,old,new])+'); END')
    return out

def decode_cell(pair):
    require(isinstance(pair,list) and len(pair)==2,'invalid typed cell');t,v=pair
    if t=='null':require(v is None,'bad null');return None
    if t=='integer':require(isinstance(v,str) and str(int(v))==v and -(1<<63)<=int(v)<(1<<63),'bad integer');return int(v)
    if t=='real':
        require(isinstance(v,str),'bad real');f=float(v);require(math.isfinite(f),'nonfinite real requires separate policy');return f
    if t=='text':require(isinstance(v,str),'bad text');return v
    if t=='blob':require(isinstance(v,str),'bad blob');return bytes.fromhex(v)
    raise MutationFenceError('unknown SQLite storage class')

def row_equal(a,b):return len(a)==len(b) and all(type(x) is type(y) and x==y for x,y in zip(a,b))

def read_changes(conn,descriptor):
    require(conn.in_transaction,'capture requires open transaction')
    records=[]
    for r in conn.execute('SELECT seq,table_name,op,old_rowid,new_rowid,old_values,new_values FROM temp.'+qi(DELTA)+' ORDER BY seq'):
        require(r[1] in descriptor['tables'],'unexpected table delta')
        old=json.loads(r[5]) if r[5] is not None else None;new=json.loads(r[6]) if r[6] is not None else None
        n=len(descriptor['tables'][r[1]]['columns'])
        require((old is None or len(old)==n) and (new is None or len(new)==n),'delta column mismatch')
        for values in (old,new):
            if values is not None:
                for cell in values:decode_cell(cell)  # fail closed before any witness ACK
        if r[2]=='update' and r[3]==r[4] and old==new:continue  # no relational change
        records.append({'ordinal':r[0],'table':r[1],'op':r[2],'old_rowid':r[3],'new_rowid':r[4],'old':old,'new':new})
    return records

class TrackedMutation:
    """One exclusive canonical SQLite writer transaction; not a legacy migration.
    Caller uses sqlite3.connect(...,cached_statements=0,isolation_level=None),
    existing interprocess write gate, no direct write bypass. Never let workers
    invoke this directly. Authority is concrete SSHWitnessAuthority when armed.
    """
    def __init__(self,conn,authority,expected_epoch,writer,request_id):
        require(authority is not None and not conn.in_transaction,'authority or idle connection missing')
        require(isinstance(request_id,str) and 0 < len(request_id) <= 256,'stable authenticated operation/request identity required')
        self.conn=conn;self.authority=authority;self.expected_epoch=expected_epoch;self.writer=writer;self.request_id=request_id;self.internal=False;self.closed=False;self.artifact_receipts=[];self.last_ack=None
        self.descriptor=schema_descriptor(conn)
        conn.execute('PRAGMA recursive_triggers=ON')
        conn.execute('CREATE TEMP TABLE '+qi(DELTA)+'(seq INTEGER PRIMARY KEY,table_name TEXT NOT NULL,op TEXT NOT NULL,old_rowid TEXT,new_rowid TEXT,old_values TEXT,new_values TEXT)')
        for sql in trigger_statements(self.descriptor):conn.execute(sql)
        self._trigger_names={PREFIX+str(i)+'_'+op for i,_ in enumerate(sorted(self.descriptor['tables'])) for op in ('insert','update','delete')}
        conn.execute('BEGIN IMMEDIATE')
        try:
            self.fence=authority.acquire_for_mutation(expected_epoch)
            projected=conn.execute('SELECT epoch,applied_seq,tip_sha256,checkpoint_sha256 FROM '+PROJECTION+' WHERE singleton=1').fetchone()
            require(projected is not None and tuple(projected)==(self.fence.epoch,self.fence.sequence,self.fence.parent_sha256,self.fence.checkpoint_sha256) and self.fence.writer==writer,'local canonical projection not at witness tip')
        except BaseException:
            conn.rollback();authority.fence_local_projection('canonical preflight/authority mismatch');raise
        conn.set_authorizer(self._authorize)
    def _authorize(self,action,a,b,database,source):
        O,D=sqlite3.SQLITE_OK,sqlite3.SQLITE_DENY
        if self.internal:return O
        if self.closed:return D
        if action in (sqlite3.SQLITE_INSERT,sqlite3.SQLITE_UPDATE,sqlite3.SQLITE_DELETE):
            if database=='main' and a in self.descriptor['tables']:return O
            if database=='temp' and a==DELTA and source in self._trigger_names:return O
            return D
        # Deny DDL, attach, PRAGMA, transaction control, and savepoints from
        # ordinary request code. Schema migrations are checkpoint operations.
        forbidden={getattr(sqlite3,n) for n in ('SQLITE_CREATE_INDEX','SQLITE_CREATE_TABLE','SQLITE_CREATE_TEMP_INDEX','SQLITE_CREATE_TEMP_TABLE','SQLITE_CREATE_TEMP_TRIGGER','SQLITE_CREATE_TEMP_VIEW','SQLITE_CREATE_TRIGGER','SQLITE_CREATE_VIEW','SQLITE_DROP_INDEX','SQLITE_DROP_TABLE','SQLITE_DROP_TEMP_INDEX','SQLITE_DROP_TEMP_TABLE','SQLITE_DROP_TEMP_TRIGGER','SQLITE_DROP_TEMP_VIEW','SQLITE_DROP_TRIGGER','SQLITE_DROP_VIEW','SQLITE_ALTER_TABLE','SQLITE_ATTACH','SQLITE_DETACH','SQLITE_PRAGMA','SQLITE_TRANSACTION','SQLITE_SAVEPOINT','SQLITE_CREATE_VTABLE','SQLITE_DROP_VTABLE','SQLITE_REINDEX') if hasattr(sqlite3,n)}
        return D if action in forbidden else O
    def commit(self):
        require(not self.closed and self.conn.in_transaction,'transaction already ended')
        attempted=False
        try:
            rows=read_changes(self.conn,self.descriptor)
            if not rows:
                require(not self.artifact_receipts,"artifact without canonical row change")
                self.internal=True;self.conn.commit();self.closed=True;return None
            f=self.fence
            command={'schema':'cairn-canonical-command/v1','kind':'sqlite-row-changeset','epoch':f.epoch,'sequence':f.sequence+1,'parent_sha256':f.parent_sha256,'checkpoint_sha256':f.checkpoint_sha256,'writer':self.writer,'request_id':self.request_id,'schema_sha256':self.descriptor['schema_sha256'],'changes':rows,'artifact_receipts':self.artifact_receipts}
            verify_artifacts(command)
            # Request ID is stable across retry of same authenticated operation.
            # Different content or sequence with same ID conflicts at witnesses.
            command['operation_id']=digest({'kind':command['kind'],'request_id':self.request_id});event_sha256=digest(command)
            self.internal=True
            require(self.conn.execute('UPDATE '+PROJECTION+' SET applied_seq=?,tip_sha256=?,last_operation_id=? WHERE singleton=1 AND epoch=? AND applied_seq=? AND tip_sha256=? AND checkpoint_sha256=?',(f.sequence+1,event_sha256,command['operation_id'],f.epoch,f.sequence,f.parent_sha256,f.checkpoint_sha256)).rowcount==1,'projection CAS lost')
            self.internal=False;attempted=True
            ack=self.authority.commit_command(f,canonical(command))
            require(ack.operation_id==command['operation_id'] and ack.event_sha256==event_sha256 and ack.epoch==f.epoch and ack.sequence==f.sequence+1 and ack.parent_sha256==f.parent_sha256 and ack.verified_witnesses==frozenset({'amd','nash-core'}),'missing exact durable witness ack')
            self.internal=True;self.conn.commit();self.closed=True;self.last_ack=ack
            return ack
        except BaseException:
            self.internal=True
            try:self.conn.rollback()
            finally:
                self.closed=True
                if attempted:self.authority.fence_local_projection('uncertain canonical delta decision; require exact replay')
            raise
        finally:self.internal=False
    def rollback(self):
        if not self.closed:
            self.internal=True
            try:self.conn.rollback();self.closed=True
            finally:self.internal=False


class CaptureMutation(TrackedMutation):
    """Actual pre-arm durable local journal. No independent ACK, no authority grant."""
    def __init__(self,conn,request_id,expected_schema):
        require(not conn.in_transaction,"capture requires idle connection")
        self.conn=conn;self.request_id=request_id;self.internal=False;self.closed=False;self.artifact_receipts=[];self.last_ack=None
        self.descriptor=schema_descriptor(conn)
        require(self.descriptor["schema_sha256"]==expected_schema,"pre-arm canonical schema changed")
        conn.execute("PRAGMA recursive_triggers=ON")
        conn.execute("CREATE TEMP TABLE "+qi(DELTA)+"(seq INTEGER PRIMARY KEY,table_name TEXT NOT NULL,op TEXT NOT NULL,old_rowid TEXT,new_rowid TEXT,old_values TEXT,new_values TEXT)")
        for sql in trigger_statements(self.descriptor):conn.execute(sql)
        self._trigger_names={PREFIX+str(i)+"_"+op for i,_ in enumerate(sorted(self.descriptor["tables"])) for op in ("insert","update","delete")}
        conn.execute("BEGIN IMMEDIATE")
        self.tip=conn.execute("SELECT sequence,tip_sha256,schema_sha256 FROM "+JOURNAL_STATE+" WHERE singleton=1").fetchone()
        if self.tip is None or self.tip[2]!=expected_schema:
            conn.rollback();raise MutationFenceError("pre-arm journal not initialized")
        conn.set_authorizer(self._authorize)
    def commit(self):
        require(not self.closed and self.conn.in_transaction,"capture transaction already ended")
        try:
            rows=read_changes(self.conn,self.descriptor)
            if not rows:
                require(not self.artifact_receipts,"artifact without canonical row change")
                self.internal=True;self.conn.commit();self.closed=True;return None
            seq=self.tip[0]+1
            command={"schema":"cairn-prearm-row-delta/v1","kind":"sqlite-row-changeset","sequence":seq,
                     "parent_sha256":self.tip[1],"schema_sha256":self.descriptor["schema_sha256"],"request_id":self.request_id,
                     "operation_id":digest({"kind":"sqlite-row-changeset","request_id":self.request_id}),
                     "changes":rows,"artifact_receipts":self.artifact_receipts}
            verify_artifacts(command)
            h=digest(command);payload=gzip.compress(canonical(command),compresslevel=1,mtime=0)
            self.internal=True
            self.conn.execute("INSERT INTO "+JOURNAL_EVENTS+"(sequence,operation_id,parent_sha256,event_sha256,payload_gzip,observed_ns) VALUES(?,?,?,?,?,?)",
                (seq,command["operation_id"],self.tip[1],h,payload,time.time_ns()))
            require(self.conn.execute("UPDATE "+JOURNAL_STATE+" SET sequence=?,tip_sha256=? WHERE singleton=1 AND sequence=? AND tip_sha256=? AND schema_sha256=?",(seq,h,self.tip[0],self.tip[1],self.tip[2])).rowcount==1,"pre-arm journal CAS lost")
            self.conn.commit();self.closed=True
            return {"sequence":seq,"event_sha256":h,"operation_id":command["operation_id"],"authority_acknowledged":False}
        except BaseException:
            self.internal=True;self.conn.rollback();self.closed=True;raise
        finally:self.internal=False


def read_capture_event(conn,sequence):
    row=conn.execute("SELECT operation_id,parent_sha256,event_sha256,payload_gzip FROM "+JOURNAL_EVENTS+" WHERE sequence=?",(sequence,)).fetchone()
    require(row is not None,"missing captured sequence")
    payload=gzip.decompress(row[3]);event=json.loads(payload)
    require(canonical(event)==payload and digest(event)==row[2] and event["sequence"]==sequence and event["operation_id"]==row[0] and event["parent_sha256"]==row[1],"captured journal record mismatch")
    verify_artifacts(event)
    return event,row[2]


def apply_exact_rows(conn,command,descriptor):
    d=descriptor
    last=0
    for op in command['changes']:
        require(type(op['ordinal']) is int and op['ordinal']>last,'nonmonotonic delta order');last=op['ordinal'];table=op['table'];require(table in d['tables'],'unknown replay table');info=d['tables'][table];cols=info['columns'];cl=','.join(qi(c) for c in cols);t=qi(table)
        vals=lambda v:[decode_cell(x) for x in v] if v is not None else None
        old,new=vals(op['old']),vals(op['new']);rid=lambda x:int(x) if x is not None else None;oldid,newid=rid(op['old_rowid']),rid(op['new_rowid'])
        read=lambda i:conn.execute('SELECT '+cl+' FROM '+t+' WHERE rowid=?',(i,)).fetchone()
        if old is not None:
            row=read(oldid);require(row is not None and row_equal(tuple(row),tuple(old)),'before-image mismatch: '+table)
        if op['op']=='delete':
            require(old is not None and new is None and conn.execute('DELETE FROM '+t+' WHERE rowid=?',(oldid,)).rowcount==1,'delete CAS mismatch')
        elif op['op'] in ('insert','update'):
            require(new is not None and len(new)==len(cols),'missing after-image');names=list(cols);values=list(new)
            if info['rowid_alias'] is None:names.insert(0,'rowid');values.insert(0,newid)
            else:require(new[cols.index(info['rowid_alias'])]==newid,'rowid alias mismatch')
            if op['op']=='insert':
                require(old is None and read(newid) is None,'insert conflict');conn.execute('INSERT INTO '+t+'('+','.join(qi(x) for x in names)+') VALUES('+','.join('?' for _ in names)+')',values)
            else:
                require(old is not None and conn.execute('UPDATE '+t+' SET '+','.join(qi(x)+'=?' for x in names)+' WHERE rowid=?',(*values,oldid)).rowcount==1,'update CAS mismatch')
            result=read(newid);require(result is not None and row_equal(tuple(result),tuple(new)),'after-image mismatch: '+table)
        else:raise MutationFenceError('unsupported row action')


def replay_capture_event(conn,event,event_hash,*,evidence_root,observed_ns):
    """Actual pre-arm replica replay only; never constructs or claims witness ACK."""
    require(not conn.in_transaction and event.get("schema")=="cairn-prearm-row-delta/v1" and event.get("kind")=="sqlite-row-changeset","invalid prearm event")
    require(type(observed_ns) is int and observed_ns>0,"missing signed source journal observation time")
    require(digest(event)==event_hash,"prearm event digest mismatch")
    d=schema_descriptor(conn);require(d["schema_sha256"]==event["schema_sha256"],"prearm replay schema mismatch")
    verify_artifacts(event)
    conn.execute("PRAGMA foreign_keys=OFF");conn.execute("BEGIN IMMEDIATE")
    try:
        tip=conn.execute("SELECT sequence,tip_sha256,schema_sha256 FROM "+JOURNAL_STATE+" WHERE singleton=1").fetchone()
        require(tip is not None,"prearm replica missing checkpoint watermark")
        if tuple(tip)==(event["sequence"],event_hash,event["schema_sha256"]):
            restore_artifacts(event,evidence_root);conn.rollback();return "already_applied"
        require(tuple(tip)==(event["sequence"]-1,event["parent_sha256"],event["schema_sha256"]),"prearm replica ancestry mismatch")
        restore_artifacts(event,evidence_root)
        apply_exact_rows(conn,event,d)
        blob=gzip.compress(canonical(event),compresslevel=1,mtime=0)
        conn.execute("INSERT INTO "+JOURNAL_EVENTS+"(sequence,operation_id,parent_sha256,event_sha256,payload_gzip,observed_ns) VALUES(?,?,?,?,?,?)",(event["sequence"],event["operation_id"],event["parent_sha256"],event_hash,blob,observed_ns))
        require(conn.execute("UPDATE "+JOURNAL_STATE+" SET sequence=?,tip_sha256=? WHERE singleton=1 AND sequence=? AND tip_sha256=? AND schema_sha256=?",(event["sequence"],event_hash,event["sequence"]-1,event["parent_sha256"],event["schema_sha256"])).rowcount==1,"prearm replica CAS lost")
        conn.commit();return "applied"
    except BaseException:conn.rollback();raise
    finally:conn.execute("PRAGMA foreign_keys=ON")


def replay_committed(conn,command,verified_ack,*,evidence_root):
    """Offline recovery projector ONLY, caller authenticates durable witness ACKs.
    Exact committed row deltas and before-images, no legacy SQL reexecution.
    Foreign-key checks deferred until all verified deltas applied, no main triggers.
    """
    require(not conn.in_transaction and command.get('kind')=='sqlite-row-changeset','invalid recovery transaction')
    h=digest(command);require(verified_ack.event_sha256==h and verified_ack.operation_id==command['operation_id'] and verified_ack.epoch==command['epoch'] and verified_ack.sequence==command['sequence'] and verified_ack.parent_sha256==command['parent_sha256'] and verified_ack.verified_witnesses==frozenset({'amd','nash-core'}),'unverified committed recovery command')
    d=schema_descriptor(conn);require(d['schema_sha256']==command['schema_sha256'],'schema changed between checkpoint and replay')
    conn.execute('PRAGMA foreign_keys=OFF');conn.execute('BEGIN IMMEDIATE')
    try:
        projected=conn.execute('SELECT epoch,applied_seq,tip_sha256,checkpoint_sha256,last_operation_id FROM '+PROJECTION+' WHERE singleton=1').fetchone()
        if projected is not None and tuple(projected)==(command['epoch'],command['sequence'],h,command['checkpoint_sha256'],command['operation_id']):
            restore_artifacts(command,evidence_root);conn.rollback();return 'already_applied'
        require(projected is not None and tuple(projected[:4])==(command['epoch'],command['sequence']-1,command['parent_sha256'],command['checkpoint_sha256']),'recovery projection ancestry mismatch')
        restore_artifacts(command,evidence_root)
        apply_exact_rows(conn,command,d)
        require(conn.execute('UPDATE '+PROJECTION+' SET applied_seq=?,tip_sha256=?,last_operation_id=? WHERE singleton=1 AND epoch=? AND applied_seq=? AND tip_sha256=? AND checkpoint_sha256=?',(command['sequence'],h,command['operation_id'],command['epoch'],command['sequence']-1,command['parent_sha256'],command['checkpoint_sha256'])).rowcount==1,'replay watermark CAS lost')
        conn.commit();return 'applied'
    except BaseException:conn.rollback();raise
    finally:conn.execute('PRAGMA foreign_keys=ON')
