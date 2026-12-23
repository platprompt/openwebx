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
        documents = list((DOCS / "demos").rglob("index.html"))
        self.assertEqual(locations, {BASE} | {BASE + p.parent.relative_to(DOCS).as_posix() + "/" for p in documents})
        self.assertEqual(len(locations), len(documents) + 1)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        home = (DOCS / "index.html").read_text(encoding="utf-8")
        categories = re.findall(r"<h2>([^<]+)</h2>", home)
        self.assertTrue(categories)
        self.assertEqual(categories, re.findall(r"^### (.+)$", readme, re.MULTILINE))
        self.assertEqual(len(pages), home.count("<article>"))
        self.assertIn(f"Explore {len(pages)} live demos", readme)
        self.assertIn(f"{len(pages)} live demos across {len(categories)} categories", home)
        for slug in pages:
            with self.subTest(project=slug):
                url = BASE + "demos/" + slug + "/"
                self.assertIn(url, readme)
                self.assertIn(f'demos/{slug}/"', home)
                self.assertIn(f'docs/prompts/{slug}.txt', readme)
                self.assertGreater((DOCS / "prompts" / (slug + ".txt")).stat().st_size, 100)
        titles = set()
        for document in documents:
            with self.subTest(document=document):
                source = document.read_text(encoding="utf-8")
                url = BASE + document.parent.relative_to(DOCS).as_posix() + "/"
                self.assertNotRegex(source, r"\u2014|&mdash;|&#8212;")
                self.assertIn(f'rel="canonical" href="{url}"', source)
                self.assertIn('name="description"', source)
                self.assertIn('property="og:image"', source)
                self.assertRegex(source, "<h1[ >]")
                title = re.findall("<title>(.*?)</title>", source)
                self.assertEqual(len(title), 1)
                self.assertNotIn(title[0], titles)
                titles.add(title[0])
