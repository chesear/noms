from __future__ import annotations

import sqlite3
import os
import sys
from pathlib import Path


def _get_db_path() -> str:
    if sys.platform == "win32":
        data_home = os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
    else:
        data_home = os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share"
    db_dir = Path(data_home) / "noms"
    db_dir.mkdir(parents=True, exist_ok=True)
    return str(db_dir / "pantry.db")


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(_get_db_path())
    conn.execute(
        "CREATE TABLE IF NOT EXISTS ingredients ("
        "  name TEXT PRIMARY KEY,"
        "  added_at TEXT DEFAULT (datetime('now'))"
        ")"
    )
    conn.commit()
    return conn


def add(names: list[str]) -> int:
    conn = _connect()
    added = 0
    for name in names:
        name = name.strip().lower()
        if not name:
            continue
        try:
            conn.execute("INSERT INTO ingredients (name) VALUES (?)", (name,))
            added += 1
        except sqlite3.IntegrityError:
            pass
    conn.commit()
    conn.close()
    return added


def remove(names: list[str]) -> int:
    conn = _connect()
    removed = 0
    for name in names:
        name = name.strip().lower()
        if not name:
            continue
        cur = conn.execute("DELETE FROM ingredients WHERE name = ?", (name,))
        removed += cur.rowcount
    conn.commit()
    conn.close()
    return removed


def get_all() -> set[str]:
    conn = _connect()
    rows = conn.execute("SELECT name FROM ingredients ORDER BY added_at").fetchall()
    conn.close()
    return {row[0] for row in rows}


def count() -> int:
    conn = _connect()
    (n,) = conn.execute("SELECT COUNT(*) FROM ingredients").fetchone()
    conn.close()
    return n


def clear() -> int:
    conn = _connect()
    cur = conn.execute("DELETE FROM ingredients")
    conn.commit()
    conn.close()
    return cur.rowcount
