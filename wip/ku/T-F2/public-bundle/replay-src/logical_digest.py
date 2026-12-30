"""Streaming type-exact logical digest of actual canonical SQLite tables."""
from __future__ import annotations
import hashlib,struct,sqlite3
from cairn.server.row_changeset import schema_descriptor,qi
def _field(h,value):
 if value is None:marker=b"N";data=b""
 elif type(value) is int:marker=b"I";data=str(value).encode("ascii")
 elif type(value) is float:marker=b"F";data=struct.pack(">d",value)
 elif type(value) is str:marker=b"T";data=value.encode("utf-8")
 elif type(value) is bytes:marker=b"B";data=value
 else:raise ValueError("unsupported actual SQLite value type")
 h.update(marker);h.update(struct.pack(">Q",len(data)));h.update(data)
def manifest(conn):
 d=schema_descriptor(conn);out={}
 for table,info in sorted(d["tables"].items()):
  h=hashlib.sha256();_field(h,table);cols=info["columns"]
  for col in ["rowid",*cols]:_field(h,col)
  count=0
  for row in conn.execute("SELECT rowid,"+",".join(qi(c) for c in cols)+" FROM "+qi(table)+" ORDER BY rowid"):
   h.update(b"R")
   for value in row:_field(h,value)
   count+=1
  out[table]={"count":count,"sha256":h.hexdigest()}
 return {"schema_sha256":d["schema_sha256"],"tables":out}
