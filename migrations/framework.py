from __future__ import annotations

import sqlite3
from pathlib import Path


def run(db_path: str = "ibms.db", sql_dir: str = "migrations/sql") -> None:
    db = sqlite3.connect(db_path)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    sql_files = sorted(Path(sql_dir).glob("*.sql"))
    for sql_file in sql_files:
        version = sql_file.name
        already_applied = db.execute(
            "SELECT 1 FROM schema_migrations WHERE version = ?", (version,)
        ).fetchone()
        if already_applied:
            continue

        db.executescript(sql_file.read_text(encoding="utf-8"))
        db.execute("INSERT INTO schema_migrations(version) VALUES (?)", (version,))
        db.commit()

    db.close()


if __name__ == "__main__":
    run()
