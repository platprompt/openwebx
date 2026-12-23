import json
import tempfile
import unittest
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "plugins/openwebx/skills/web-studio/scripts/export.py"
export_site = run_path(str(EXPORT))["export_site"]
ORIGIN = "https://platprompt.github.io/openwebx/demos/"


class SiteExport(unittest.TestCase):
    def test_every_demo(self):
        for home in (ROOT / "docs/demos").glob("*/index.html"):
            with self.subTest(site=home.parent.name), tempfile.TemporaryDirectory() as tmp:
                site = home.parent
                url = ORIGIN + site.name + "/"
                dest = Path(tmp) / "pack"
                export_site(site, dest, site.name, "en", url)
                with ZipFile(dest / "delivery.zip") as z:
                    self.assertIsNone(z.testzip())
                    paths = sorted(p.relative_to(site).as_posix() for p in site.rglob("*") if p.is_file())
                    self.assertEqual(paths, json.loads(z.read("site-files.json"))["files"])
                    pages = json.loads(z.read("cms/pages.json"))
                    self.assertEqual([p["source"] for p in pages], [n for n in paths if n.endswith(".html")])
                    for row in pages:
                        self.assertEqual(row["canonical"], row["url"])
                        self.assertTrue(row["title"] and row["description"])
                    for guide in ("CMS.md", "README.md"):
                        self.assertIn(b"cms/pages.json", z.read(guide))
                    for name in paths:
                        self.assertEqual(z.read("site/" + name), (site / name).read_bytes())
                    self.assertEqual(z.read("embed/site-url.txt").decode().strip(), url)
                    widget = json.loads(z.read("elementor/page.json"))["content"][0]["elements"][0]
                    frame = z.read("embed/fragment.html")
                    self.assertIn(('src="' + url + '"').encode(), frame)
                    self.assertEqual(widget["settings"]["html"].encode(), frame)
                    for target in ("wordpress/page-openwebx.php", "wordpress/custom-html.txt",
                                   "elementor/html-widget.html", "avada/fusion-code-block.html",
                                   "shopify/sections/openwebx.liquid", "webflow/code-embed.html"):
                        self.assertIn(frame, z.read(target))
                with ZipFile(dest / "wordpress/openwebx-page.zip") as theme:
                    self.assertIn(frame, theme.read("openwebx-page/front-page.php"))

    def test_reject_unreviewed_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            source = path / "public"
            source.mkdir()
            (source / "index.html").write_text("example")
            for url in ("http://example.com/", "https://name:pass@example.com/",
                        "https://example.com/../", "https://example.com/?key=token", "https://example.com"):
                with self.assertRaises(ValueError):
                    export_site(source, path / "out", "Example", "en", url)
            for dest in (source, source / "out", path):
                with self.assertRaises(ValueError):
                    export_site(source, dest, "Example", "en", ORIGIN)
            for i, filename in enumerate((".env", "server.php", "config.json", "app.pem", ".draft.html")):
                bad = path / str(i)
                bad.mkdir()
                (bad / "index.html").write_text("example")
                (bad / filename).write_text("private")
                with self.assertRaises(ValueError):
                    export_site(bad, path / "out", "Example", "en", ORIGIN)
                self.assertFalse((path / "out").exists())
