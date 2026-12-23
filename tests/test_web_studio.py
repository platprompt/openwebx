import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/openwebx/skills/web-studio"
CLI = SKILL / "scripts/brief.py"




def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run(*args, stdin=""):
    return subprocess.run([sys.executable, "-B", *args], capture_output=True,
                          input=stdin, encoding="utf-8", cwd=ROOT)


class WebStudio(unittest.TestCase):
    def test_examples(self):
        for mode in ("website", "webapp", "hybrid"):
            with self.subTest(mode=mode):
                path = SKILL / "references" / (mode + ".json")
                result = run(CLI, path, "--json")
                self.assertEqual(result.returncode, 0, result.stderr)
                obj = json.loads(result.stdout)
                self.assertEqual(obj["schema"], "web-studio.proposal/1")
                self.assertEqual(obj["status"], "draft")
                self.assertEqual(obj["brief"], load(path))
                self.assertIn(obj["brief"]["goal"], obj["prompt"])
                self.assertEqual("sign-in cancellation" in obj["prompt"], mode == "hybrid")
                self.assertEqual("stale write" in obj["prompt"], mode != "website")
                self.assertEqual("missing media" in obj["prompt"], mode != "webapp")
                self.assertEqual(run(CLI, "-", stdin="\ufeff" + path.read_text(encoding="utf-8")).stdout,
                                 obj["prompt"] + "\n")

    def test_fail_closed(self):
        data = load(SKILL / "references/hybrid.json")
        for key in data:
            broken = data.copy()
            del broken[key]
            with self.subTest(key=key):
                result = run(CLI, "-", stdin=json.dumps(broken))
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
        for change in (dict(access=False), dict(mode="auto"), dict(success=" "), dict(deploy=True)):
            self.assertEqual(run(CLI, "-", stdin=json.dumps(dict(data, **change))).returncode, 2)

    def test_duplicate_keys(self):
        self.assertIn("duplicate field", run(CLI, "-", stdin='{"mode":1,"mode":2}').stderr)


class SiteScope(unittest.TestCase):
    def test_scope(self):
        for pages, count in [("full", 11), ("1", 1), ("5", 5), ("Home,Flowers,Delivery", 3)]:
            result = run(SKILL / "scripts/scope.py", "เว็บขายดอกไม้", "--kind", "shop", "--pages", pages)
            self.assertEqual(result.returncode, 0, result.stderr)
            draft = json.loads(result.stdout)
            self.assertEqual(len(draft["pages"]), count)
            self.assertIn("เว็บขายดอกไม้", draft["prompt"])
            if pages == "5":
                self.assertEqual(draft["pages"][-1], "Checkout")

    def test_scope_rejects_conflicts(self):
        for pages in ["", "0", "-5", "Home,home", "Home,,Shop", "999"]:
            self.assertNotEqual(run(SKILL / "scripts/scope.py", "Shop", "--pages", pages).returncode, 0)

    def test_single_entry_per_skill(self):
        skills = SKILL.parent
        self.assertEqual({p.parent.name for p in skills.glob("*/SKILL.md")}, {"create", "web-studio"})
        for path in skills.glob("*/SKILL.md"):
            for document in path.parent.rglob("*.md"):
                self.assertNotIn("/openwebx:grill-me", document.read_text(encoding="utf-8"))
            for resource in ("concept.md", "seo.md"):
                self.assertIn(resource, path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
