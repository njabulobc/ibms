import json
import tempfile
import unittest
from pathlib import Path

from ibms.http_server import build_health_payload
from ibms.module_registry import load_registry


class RegistryTests(unittest.TestCase):
    def test_load_registry_reads_all_modules(self) -> None:
        modules = load_registry()
        self.assertEqual(len(modules), 15)
        self.assertTrue(any(m.name == "client-management" for m in modules))
        self.assertTrue(any(m.name == "document-attachment-storage-metadata" for m in modules))

    def test_health_payload_contains_module_summary(self) -> None:
        payload = build_health_payload()
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["module_count"], 15)

    def test_load_registry_from_custom_path(self) -> None:
        payload = {
            "modules": [
                {
                    "name": "example",
                    "category": "domain",
                    "api_boundary": "REST",
                    "dto_prefix": "Example",
                }
            ]
        }
        with tempfile.TemporaryDirectory() as tmp:
            custom = Path(tmp) / "modules.json"
            custom.write_text(json.dumps(payload), encoding="utf-8")
            modules = load_registry(custom)
            self.assertEqual(len(modules), 1)
            self.assertEqual(modules[0].name, "example")


if __name__ == "__main__":
    unittest.main()
