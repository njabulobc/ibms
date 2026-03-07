from __future__ import annotations

import sqlite3

from ibms.module_registry import load_registry


def register_modules(db_path: str = "ibms.db") -> None:
    modules = load_registry()
    db = sqlite3.connect(db_path)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS module_registry (
            module_name TEXT PRIMARY KEY,
            module_category TEXT NOT NULL,
            api_boundary TEXT NOT NULL,
            dto_prefix TEXT NOT NULL
        )
        """
    )

    db.executemany(
        """
        INSERT OR REPLACE INTO module_registry(module_name, module_category, api_boundary, dto_prefix)
        VALUES (?, ?, ?, ?)
        """,
        [(m.name, m.category, m.api_boundary, m.dto_prefix) for m in modules],
    )
    db.commit()
    db.close()


if __name__ == "__main__":
    register_modules()
