import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "plugins/openwebx/skills/web-studio/scripts/export.py"
DEMO = ROOT / "examples/daymark"


class Delivery(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.out = self.root / "delivery"

    def build(self, source=DEMO):
        return subprocess.run([sys.executable, "-B", EXPORT, source, self.out,
                               "--title", "Daymark แผนที่แสง"], capture_output=True)

    def test_single_source(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.out / "index.html").read_bytes(), (DEMO / "index.html").read_bytes()
                         .replace(b"\r\n", b"\n"))
        with ZipFile(self.out / "delivery.zip") as bundle:
            self.assertIsNone(bundle.testzip())
            fragment = bundle.read("embed/fragment.html")
            self.assertNotIn(b"<body", fragment)
            for name in ("index.html", "avada/fusion-code-block.html", "elementor/html-widget.html",
                         "wordpress/custom-html.txt", "wordpress/page-openwebx.php",
                         "webflow/code-embed.html", "shopify/sections/openwebx.liquid"):
                self.assertIn(fragment, bundle.read(name))
            page = json.loads(bundle.read("elementor/page.json"))
            widget = page["content"][0]["elements"][0]
            self.assertEqual(widget["widgetType"], "html")
            self.assertEqual(widget["settings"]["html"].encode(), fragment)
            section = bundle.read("shopify/sections/openwebx.liquid").decode()
            schema = section.split("{% schema %}")[1].split("{% endschema %}")[0]
            self.assertEqual(json.loads(schema)["presets"][0]["name"], "OpenWebX")
        with ZipFile(self.out / "wordpress/openwebx-page.zip") as theme:
            self.assertIn(fragment, theme.read("openwebx-page/front-page.php"))
            self.assertIn(b"Theme Name:", theme.read("openwebx-page/style.css"))
            self.assertIn(b"the_content()", theme.read("openwebx-page/index.php"))
        self.assertNotEqual(self.build().returncode, 0)

    def test_unsafe_boundaries(self):
        for fragment, style in (("<script>alert(1)</script>", ""), ("<?php phpinfo(); ?>", ""),
                                ("<img src='outside.svg'>", ""), ("{{ product }}", ""),
                                ("<p>ok</p>", "background:url('https://example.org/image')")):
            (self.root / "body.html").write_text(fragment)
            (self.root / "style.css").write_text(".owx-page{" + style + "}")
            self.assertNotEqual(self.build(self.root).returncode, 0)
            self.assertFalse(self.out.exists())

    def test_webflow_limit(self):
        (self.root / "body.html").write_text("<p>" + "A" * 51000 + "</p>")
        (self.root / "style.css").write_text(".owx-page{}")
        self.assertEqual(self.build(self.root).returncode, 0)
        self.assertTrue((self.out / "webflow/SPLIT-REQUIRED.txt").is_file())
        self.assertFalse((self.out / "webflow/code-embed.html").exists())
        self.assertTrue((self.out / "index.html").is_file())
