import sqlite3
from uuid import uuid4
from datetime import datetime, timezone

def connect(root):
    root.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(root / "sources.sqlite3")
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS sources (
        id TEXT PRIMARY KEY, kind TEXT, title TEXT, url TEXT,
        path TEXT, created TEXT)""")
    db.commit()
    return db

def add(root, kind, title, url, path):
    identifier = str(uuid4())
    with connect(root) as db:
        db.execute("INSERT INTO sources VALUES (?,?,?,?,?,?)",
                   (identifier, kind, title, url, str(path),
                    datetime.now(timezone.utc).isoformat()))
    return identifier

def get(root, identifier):
    with connect(root) as db:
        row = db.execute("SELECT * FROM sources WHERE id=?", (identifier,)).fetchone()
    return dict(row) if row else None

def list_all(root):
    with connect(root) as db:
        rows = db.execute("SELECT id,kind,title,url,created FROM sources "
                          "ORDER BY created DESC").fetchall()
    return [dict(row) for row in rows]
