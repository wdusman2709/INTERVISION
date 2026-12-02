import sqlite3
from datetime import datetime, timezone

def initialize_audit(db_path):
    with sqlite3.connect(db_path) as c:
        c.execute("CREATE TABLE IF NOT EXISTS audit_logs(id INTEGER PRIMARY KEY, actor_id TEXT, action TEXT NOT NULL, detail TEXT, created_at TEXT NOT NULL)")

def record_event(db_path, actor_id, action, detail=""):
    initialize_audit(db_path)
    with sqlite3.connect(db_path) as c:
        c.execute("INSERT INTO audit_logs(actor_id,action,detail,created_at) VALUES(?,?,?,?)",(str(actor_id),action,str(detail)[:2000],datetime.now(timezone.utc).isoformat()))

def list_events(db_path, limit=100):
    initialize_audit(db_path)
    with sqlite3.connect(db_path) as c:
        c.row_factory=sqlite3.Row
        return [dict(x) for x in c.execute("SELECT * FROM audit_logs ORDER BY id DESC LIMIT ?",(max(1,min(int(limit),500)),))]
