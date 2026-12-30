"""Independent exact recovery checkpoint verification; no writer authority."""
from __future__ import annotations
import pathlib,sqlite3,os,hashlib,json,datetime,gzip,shutil,tarfile,re,sys,stat,subprocess
from logical_digest import manifest
d=pathlib.Path(sys.argv[1]);host=sys.argv[2];m=json.loads((d/'CHECKPOINT.json').read_bytes())
assert m['schema']=='cairn-actual-checkpoint/v2' and m['authority_grant'] is False
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(d/'cairn.db.gz')==m['gzip_sha256'] and sha(d/'artifacts.json')==m['artifact_manifest_sha256'] and sha(d/'evidence.tar.gz')==m['evidence_archive_sha256']
raw=d/'cairn.db';fd=os.open(raw,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
with os.fdopen(fd,'wb') as f,gzip.open(d/'cairn.db.gz','rb') as z:
 shutil.copyfileobj(z,f,1024*1024);f.flush();os.fsync(f.fileno())
assert raw.stat().st_size==m['checkpoint_bytes'] and sha(raw)==m['checkpoint_sha256']
c=sqlite3.connect(raw.resolve().as_uri()+'?mode=ro',uri=True);c.execute('PRAGMA query_only=ON');c.execute('BEGIN')
assert c.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
assert c.execute('SELECT sequence,tip_sha256,schema_sha256 FROM canonical_prearm_state').fetchone()==(m['canonical_sequence'],m['canonical_tip_sha256'],m['schema_sha256'])
assert c.execute('SELECT MAX(concluded_at) FROM intents').fetchone()[0]==m['latest_concluded']
logical=manifest(c);assert logical==m['logical']
assert sorted([list(x) for x in c.execute('PRAGMA foreign_key_check')],key=repr)==sorted(m['legacy_fk'],key=repr);c.close()
a=json.loads((d/'artifacts.json').read_bytes());expected={item['path']:item for item in a['verified']};assert len(expected)==m['artifacts_verified'] and len(a['quarantined'])==m['artifacts_quarantined']
evidence=d/'evidence';evidence.mkdir(mode=0o700);seen=set()
with tarfile.open(d/'evidence.tar.gz','r|gz') as tar:
 for member in tar:
  assert member.isfile() and member.name in expected and member.name not in seen and re.fullmatch(r'proj_[0-9]+/i[0-9]+_evidence/[A-Za-z0-9][A-Za-z0-9_.-]{0,199}',member.name)
  item=expected[member.name];assert member.size==item['size']
  data=tar.extractfile(member).read();assert hashlib.sha256(data).hexdigest()==item['sha256']
  path=evidence/member.name;path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
  fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
  with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  seen.add(member.name)
assert seen==set(expected)
# Preserve immutable raw snapshot and separate replay projection; do not start a writer.
replay=d/'replay.db'
if sys.platform=='darwin':
 subprocess.run(['cp','-c',str(raw),str(replay)],check=True)
else:shutil.copy2(raw,replay)
os.chmod(replay,0o600);assert sha(replay)==m['checkpoint_sha256']
receipt={'host':host,'checkpoint_sha256':m['checkpoint_sha256'],'canonical_sequence':m['canonical_sequence'],'canonical_tip_sha256':m['canonical_tip_sha256'],'schema_sha256':m['schema_sha256'],'logical_tables_verified':len(logical['tables']),'logical_equal':True,'integrity_check':'ok','artifacts_verified':len(seen),'artifacts_quarantined':len(a['quarantined']),'latest_concluded':m['latest_concluded'],'verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authority_grant':False}
fd=os.open(d/'INDEPENDENT-CHECKPOINT.json',os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
with os.fdopen(fd,'w') as f:json.dump(receipt,f);f.flush();os.fsync(f.fileno())
print(json.dumps(receipt),flush=True)
