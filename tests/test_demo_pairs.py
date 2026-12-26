from pathlib import Path
from runpy import run_path
import json
import unittest

PAIR = run_path(str(Path(__file__).resolve().parents[1] / "scripts/check_demo_pairs.py"))


class DemoPairs(unittest.TestCase):
    def test_latest_review(self):
        before = json.loads(PAIR["RECORD"].read_text(encoding="utf8"))
        self.assertEqual(PAIR["differences"](before, PAIR["pairs"]()), [],
                         "Review changed demos and their prompt before updating the paired snapshot")

    def test_changes_on_either_side(self):
        before = {"store": {"demo": "a", "prompt": "b"}}
        for key in ("demo", "prompt"):
            after = {"store": {**before["store"], key: "c"}}
            self.assertEqual(PAIR["differences"](before, after), ["store"])
        self.assertEqual(PAIR["differences"](before, {}), ["store"])
        self.assertEqual(PAIR["differences"]({}, before), ["store"])
