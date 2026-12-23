import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "copy_demo", ROOT / "scripts/copy_demo.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CopyDemoTest(unittest.TestCase):
    def test_copy_every_demo(self):
        with tempfile.TemporaryDirectory() as folder:
            for src in (ROOT / "docs/demos").iterdir():
                if not src.is_dir():
                    continue
                with self.subTest(slug=src.name):
                    dest = Path(folder) / src.name
                    module.copy_demo(src.name, dest)
                    self.assertEqual(
                        (dest / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes()
                    )
                    for item in src.rglob("*"):
                        if item.is_file():
                            self.assertEqual(
                                (dest / item.relative_to(src)).read_bytes(),
                                item.read_bytes(),
                            )

    def test_invalid_inputs_and_existing_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(FileExistsError):
                module.copy_demo("vanta", folder)
            for slug in ["../docs", "vanta/sub", "unknown-demo", ""]:
                with self.assertRaises(ValueError):
                    module.copy_demo(slug, folder)
            with self.assertRaises(ValueError):
                module.copy_demo("atlas", ROOT / "docs/demos/atlas/output")
            self.assertEqual(list(Path(folder).iterdir()), [])
