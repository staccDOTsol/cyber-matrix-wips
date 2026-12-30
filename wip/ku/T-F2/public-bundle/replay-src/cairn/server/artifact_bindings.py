"""Evidence bytes are part of the independently acknowledged canonical command."""
from __future__ import annotations
import base64,hashlib,os,re,stat,tempfile
from pathlib import Path

LIMIT=8*1024*1024
CLAIM_COLUMN_COUNT=8
def require(ok,message):
    if not ok:raise ValueError(message)

def make_artifact(project,intent,generation,artifact,sha,content):
    require(isinstance(content,bytes) and 0<len(content)<=LIMIT and hashlib.sha256(content).hexdigest()==sha,"wrong verified artifact bytes")
    item={"project_id":project,"intent_id":intent,"generation":str(generation),"artifact":artifact,"sha256":sha,"size":len(content),"bytes_b64":base64.b64encode(content).decode("ascii")}
    check_item(item)
    return item

def check_item(item):
    require(isinstance(item,dict) and set(item)=={"project_id","intent_id","generation","artifact","sha256","size","bytes_b64"},"invalid artifact receipt")
    p,i,g,a,h=(item[k] for k in ("project_id","intent_id","generation","artifact","sha256"))
    require(isinstance(p,str) and re.fullmatch(r"proj_[0-9]+",p) and isinstance(i,str) and re.fullmatch(r"i[0-9]+",i) and isinstance(g,str) and re.fullmatch(r"[1-9][0-9]{0,18}",g),"invalid evidence identity")
    require(isinstance(a,str) and re.fullmatch(re.escape(i)+r"_evidence/[A-Za-z0-9][A-Za-z0-9_.-]{0,199}",a) and isinstance(h,str) and re.fullmatch(r"[0-9a-f]{64}",h),"invalid evidence path or digest")
    size=item["size"]; encoded=item["bytes_b64"]
    require(type(size) is int and 0<size<=LIMIT and isinstance(encoded,str) and len(encoded)==4*((size+2)//3),"invalid evidence size")
    data=base64.b64decode(encoded,validate=True)
    require(len(data)==size and base64.b64encode(data).decode("ascii")==encoded and hashlib.sha256(data).hexdigest()==h,"independent artifact digest check failed")
    return (p,i,g,a,h), data

def binding(row):
    if row is None:return None
    require(len(row)==CLAIM_COLUMN_COUNT,"unsupported intent_claims exact column layout")
    # Existing schema order verified: project_id,intent_id,worker,capabilities,
    # started_ns,artifact,sha256,fact_id. A completed claim receipt needs bytes.
    if row[5][0]=="null" and row[6][0]=="null":return None
    require(row[0][0]=="text" and row[1][0]=="text" and row[4][0]=="integer" and row[5][0]=="text" and row[6][0]=="text" and row[7][0]=="text","incomplete canonical artifact binding")
    return tuple(row[x][1] for x in (0,1,4,5,6))

def verify_artifacts(command):
    require(command.get("kind")=="sqlite-row-changeset" and isinstance(command.get("artifact_receipts"),list),"canonical artifact receipt list missing")
    expected=set()
    for delta in command["changes"]:
        if delta["table"]!="intent_claims":continue
        old,new=binding(delta["old"]),binding(delta["new"])
        if new is not None and new!=old:expected.add(new)
    actual={}
    for item in command["artifact_receipts"]:
        k,data=check_item(item)
        require(k not in actual,"duplicate artifact binding")
        actual[k]=data
    require(set(actual)==expected,"artifact bytes do not match new canonical claim receipts")
    return actual

def restore_artifacts(command,root):
    """Offline recovery only. Restore exact named bytes before replay commit.
    Existing different material is an explicit recovery blocker, never overwritten.
    """
    actual=verify_artifacts(command);root=Path(root)
    rootfd=os.open(root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        for (p,i,g,a,h),data in actual.items():
            d,name=a.split("/")
            parent=rootfd;opened=[]
            try:
                for part in (p,d):
                    try:os.mkdir(part,0o700,dir_fd=parent);os.fsync(parent)
                    except FileExistsError:pass
                    fd=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent);opened.append(fd);parent=fd
                try:
                    target=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=parent)
                except FileNotFoundError:
                    temp=".cairn-restore-"+os.urandom(12).hex()
                    fd=os.open(temp,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=parent)
                    try:
                        with os.fdopen(fd,"wb") as f:f.write(data);f.flush();os.fsync(f.fileno())
                        os.link(temp,name,src_dir_fd=parent,dst_dir_fd=parent,follow_symlinks=False);os.fsync(parent)
                    finally:os.unlink(temp,dir_fd=parent)
                    target=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=parent)
                with os.fdopen(target,"rb") as f:
                    before=os.fstat(f.fileno());old=f.read(LIMIT+1);after=os.fstat(f.fileno())
                    require(stat.S_ISREG(before.st_mode) and before.st_nlink==1 and before.st_ctime_ns==after.st_ctime_ns and old==data,"existing evidence conflict; refuse overwrite")
            finally:
                for fd in reversed(opened):os.close(fd)
    finally:os.close(rootfd)
