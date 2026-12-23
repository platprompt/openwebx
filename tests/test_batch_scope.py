import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "plugins/openwebx/skills/web-studio/scripts/scope.py"


class BatchScope(unittest.TestCase):
    def batch(self, rows):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "requests.json"
            p.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8-sig")
            return subprocess.run([sys.executable, str(SCRIPT), "--batch", str(p)], capture_output=True)

    def test_draft_order_and_scope(self):
        req = [{"idea": "ร้านดอกไม้", "kind": "shop"}, {"idea": "Teams", "kind": "saas"},
               {"idea": "Vendor portal", "kind": "marketplace", "pages": "Orders,Returns"}]
        result = self.batch(req)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = json.loads(result.stdout)
        self.assertEqual(len(rows), len(req))
        for row, request in zip(rows, req):
            one = subprocess.check_output([sys.executable, str(SCRIPT), request["idea"],
                                           "--kind", request["kind"], "--pages", request.get("pages", "full")])
            self.assertEqual(row, json.loads(one))
            self.assertIn(request["idea"], row["prompt"])
            self.assertEqual(row["status"], "draft")
        self.assertEqual(len(rows[0]["pages"]), 11)
        self.assertIn("Billing", rows[1]["pages"])
        self.assertEqual(rows[2]["pages"], ["Orders", "Returns"])

    def test_no_partial_results(self):
        for bad in ([], {}, [{"idea": "A", "extra": "x"}], [{"idea": "A", "pages": 1}],
                    [{"idea": "A"}, {"idea": "B", "kind": "invalid"}], [{"idea": " "}]):
            result = self.batch(bad)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, b"")
