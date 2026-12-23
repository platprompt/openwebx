import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "plugins/openwebx/skills/web-studio/scripts/export.py"
MODULE = run_path(str(EXPORT))


class Handoff(unittest.TestCase):
    def test_targets_and_generic_export(self):
        targets = MODULE["CMS_TARGETS"]
        self.assertEqual(len(targets), 16)
        with tempfile.TemporaryDirectory() as temp:
            for target in [None, *targets]:
                dest = Path(temp) / str(target)
                MODULE["export"](ROOT / "examples/daymark", dest, "Test", "en", cms=target)
                with ZipFile(dest / "delivery.zip") as z:
                    prompt = z.read("CMS-INTEGRATION.md").decode()
                    self.assertEqual(prompt, (dest / "CMS-INTEGRATION.md").read_text(encoding="utf-8"))
                    self.assertIn(targets[target] if target else "ask which CMS", prompt)
                    self.assertIn("rollback", prompt)
                    self.assertIn("No production writes", prompt)
                    self.assertNotIn("Native fields required", prompt)
                    self.assertIn("CMS-INTEGRATION.md", z.read("README.md").decode())
                    self.assertIn("CMS-INTEGRATION.md", z.read("CMS.md").decode())

    def test_native_site_cli_and_invalid_target(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / "out"
            args = [sys.executable, EXPORT, ROOT / "docs/demos/lowlight", dest,
                    "--site-url", "https://example.com/", "--title", "Example", "--native", "--cms"]
            self.assertNotEqual(subprocess.run(args + ["invalid"], capture_output=True).returncode, 0)
            self.assertFalse(dest.exists())
            subprocess.run(args + ["elementor"], check=True, capture_output=True)
            with ZipFile(dest / "delivery.zip") as z:
                text = z.read("CMS-INTEGRATION.md").decode()
                self.assertIn("Elementor |", text)
                self.assertIn("Native fields required", text)
                self.assertIn("Source files: site/ and cms/pages.json", text)
                self.assertNotIn("ask which CMS", text)
