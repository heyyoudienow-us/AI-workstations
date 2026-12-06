"""Small local SQLite store for the first desktop milestone."""
from __future__ import annotations

import os
import sqlite3
from pathlib import Path
from typing import Any


def data_directory() -> Path:
    """Return a per-user data directory; never writes into the source tree."""
    base = os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_DATA_HOME")
    if base:
        root = Path(base)
    else:
        root = Path.home() / ".local" / "share"
    folder = root / "AIWorkstation"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


class Store:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or (data_directory() / "workstation.db")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Queued',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )""")
            db.execute("INSERT OR IGNORE INTO settings(key, value) VALUES('session_state', 'Stopped')")
            db.execute("""CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")

    def add_task(self, title: str) -> int:
        with self._connect() as db:
            cursor = db.execute("INSERT INTO tasks(title) VALUES(?)", (title.strip(),))
            return int(cursor.lastrowid)

    def list_tasks(self) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute("SELECT id, title, status, created_at FROM tasks ORDER BY id DESC").fetchall()
            return [dict(row) for row in rows]

    def get_state(self) -> str:
        with self._connect() as db:
            row = db.execute("SELECT value FROM settings WHERE key='session_state'").fetchone()
            return str(row[0]) if row else "Stopped"

    def set_state(self, state: str) -> None:
        with self._connect() as db:
            db.execute("INSERT INTO settings(key, value) VALUES('session_state', ?) "
                       "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (state,))


    def add_chat_message(self, role: str, content: str) -> int:
        if role not in ("user", "assistant"):
            raise ValueError("Chat role must be user or assistant")
        with self._connect() as db:
            cursor = db.execute(
                "INSERT INTO chat_messages(role, content) VALUES(?, ?)",
                (role, content),
            )
            return int(cursor.lastrowid)

    def list_chat_messages(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute(
                "SELECT role, content, created_at FROM chat_messages "
                "ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
            return [dict(row) for row in reversed(rows)]
