"""Static release checks for the GitHub Pages gallery."""
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://platprompt.github.io/openwebx/"


class Gallery(unittest.TestCase):
    def test_gallery(self):
        pages = {p.parent.name for p in (DOCS / "demos").glob("*/index.html")}
        self.assertEqual(pages, {p.stem for p in (DOCS / "prompts").glob("*.txt")})
        self.assertEqual(pages, {p.stem for p in (DOCS / "covers").glob("*.webp")})
        locations = {n.text for n in ElementTree.parse(DOCS / "sitemap.xml").iterfind(".//{*}loc")}
        self.assertEqual(locations, {BASE} | {BASE + "demos/" + slug + "/" for slug in pages})
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        home = (DOCS / "index.html").read_text(encoding="utf-8")
        titles = set()
        for slug in pages:
            with self.subTest(project=slug):
                url = BASE + "demos/" + slug + "/"
                source = (DOCS / "demos" / slug / "index.html").read_text(encoding="utf-8")
                self.assertIn(url, readme)
                self.assertIn(f'demos/{slug}/"', home)
                self.assertIn(f'docs/prompts/{slug}.txt', readme)
                self.assertNotRegex(source, r"\u2014|&mdash;|&#8212;")
                self.assertIn(f'rel="canonical" href="{url}"', source)
                self.assertIn('name="description"', source)
                self.assertIn('property="og:image"', source)
                self.assertRegex(source, "<h1[ >]")
                title = re.findall("<title>(.*?)</title>", source)
                self.assertEqual(len(title), 1)
                self.assertNotIn(title[0], titles)
                titles.add(title[0])
                self.assertGreater((DOCS / "prompts" / (slug + ".txt")).stat().st_size, 100)
