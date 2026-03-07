from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class RegisteredModule:
    name: str
    category: str
    api_boundary: str
    dto_prefix: str


def load_registry(config_path: str | Path = "config/modules.json") -> list[RegisteredModule]:
    path = Path(config_path)
    payload: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    modules = payload.get("modules", [])
    return [
        RegisteredModule(
            name=item["name"],
            category=item["category"],
            api_boundary=item["api_boundary"],
            dto_prefix=item["dto_prefix"],
        )
        for item in modules
    ]
