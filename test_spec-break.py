import json, subprocess, sys, tempfile, unittest
from pathlib import Path

OLD = {"paths":{"/users":{"get":{"parameters":[{"name":"limit","required":False}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"id":{},"name":{}}}}}}}}}}}
NEW = {"paths":{"/users":{"get":{"parameters":[{"name":"limit","required":True}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"id":{}}}}}}}}}}}

class T(unittest.TestCase):
    def test_break(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/"old.json").write_text(json.dumps(OLD), encoding="utf-8")
            (root/"new.json").write_text(json.dumps(NEW), encoding="utf-8")
            r = subprocess.run([sys.executable, "spec-break.py", str(root/"old.json"), str(root/"new.json")], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("removed field: GET /users name", r.stdout)
        self.assertIn("parameter required: GET /users limit", r.stdout)

if __name__ == "__main__":
    unittest.main()
