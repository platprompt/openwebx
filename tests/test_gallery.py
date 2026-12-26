"""Static release checks for the GitHub Pages gallery."""
import hashlib
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://platprompt.github.io/openwebx/"


class Gallery(unittest.TestCase):
    def test_portable_build_specs(self):
        titles = ["Product", "Visual composition", "Screen map", "Product requirements",
                  "Interaction and recovery", "Delivery", "Acceptance checks"]
        cases = set()
        for path in (DOCS / "prompts").glob("*.txt"):
            with self.subTest(demo=path.stem):
                text = path.read_text(encoding="utf-8")
                sections = re.split(r"(?m)^([0-9]{2} / .+)\n", text)
                self.assertEqual(sections[0], "")
                self.assertEqual(sections[1::2], [f"{n:02} / {t}" for n, t in enumerate(titles, 1)])
                self.assertTrue(all(v.strip() for v in sections[2::2]))
                self.assertNotRegex(text, r"(?i)GPT-\d|suggested settings|the same prompt|แม้ใช้พรอมป์|\$web-studio|/openwebx:web-studio")
                checks = re.findall(r"(?m)^- (.+)$", sections[-1])
                self.assertGreaterEqual(len(checks), 3)
                self.assertNotIn(checks[1], cases)
                cases.add(checks[1])

    def test_demo_entry_icons_and_support(self):
        for page in (DOCS / "demos").rglob("*.html"):
            source = page.read_text(encoding="utf-8")
            icons = re.findall(r'<link rel="icon" type="image/svg\+xml" href="([^"]+)"', source)
            self.assertEqual(len(icons), 1, page)
            icon = (page.parent / icons[0]).resolve()
            self.assertTrue(icon.is_relative_to((DOCS / "demos").resolve()), page)
            self.assertEqual(ElementTree.parse(icon).getroot().get("viewBox"), "0 0 32 32")
            for target in ("about", "faq", "contact", "privacy", "terms"):
                if page.name == "guide.html":
                    self.assertIn(f'id="{target}"', source, page)
                else:
                    self.assertIn("guide.html#" + target, source, page)
        for spec in (DOCS / "prompts").glob("*.txt"):
            content = spec.read_text(encoding="utf-8")
            for token in ("Core pages:", "Business pages and states:", "Owner input:", "favicon"):
                self.assertIn(token, content, spec)

    def test_photo_ownership(self):
        owners = {}
        root = DOCS / "demos"
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            demo = path.relative_to(root).parts[0]
            if path.suffix.lower() in {".webp", ".jpg", ".jpeg", ".png", ".avif"}:
                keys = [hashlib.sha256(path.read_bytes()).hexdigest()]
            elif path.name.lower() == "credits.md":
                keys = re.findall(r"(?:photo-[0-9a-f-]{10,}|images.pexels.com/photos/\d+|unsplash.com/photos/[\w-]+)", path.read_text("utf-8"))
            else:
                continue
            for key in keys:
                self.assertEqual(owners.setdefault(key, demo), demo, f"Shared image {key} in {path}")

    def test_gallery(self):
        pages = {p.parent.name for p in (DOCS / "demos").glob("*/index.html")}
        self.assertEqual(pages, {p.stem for p in (DOCS / "prompts").glob("*.txt")})
        self.assertEqual(pages, {p.stem for p in (DOCS / "covers").glob("*.webp")})
        audit = (ROOT / "DEMO-AUDIT.md").read_text(encoding="utf-8")
        audited = re.findall(r"^\| \[.+?\]\(https://platprompt.github.io/openwebx/demos/([a-z0-9-]+)/\)", audit, re.M)
        self.assertCountEqual(pages, audited)
        for row in audit.splitlines():
            if row.startswith("| ["):
                cells = row.strip("|").split("|")
                self.assertEqual(5, len(cells))
                self.assertTrue(all(c.strip() for c in cells))
        locations = {n.text for n in ElementTree.parse(DOCS / "sitemap.xml").iterfind(".//{*}loc")}
        documents = list((DOCS / "demos").rglob("index.html"))
        public = set()
        for p in documents:
            source = p.read_text(encoding="utf-8")
            private = p.parent.name in {"basket", "saved", "digest", "orders", "checkout", "search", "pulse", "fieldwork", "haven"}
            self.assertEqual(private, 'name="robots" content="noindex' in source, p)
            if not private:
                public.add(BASE + p.parent.relative_to(DOCS).as_posix() + "/")
        self.assertEqual(locations, {BASE} | public)
        self.assertEqual(len(locations), len(ElementTree.parse(DOCS / "sitemap.xml").findall(".//{*}loc")))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        home = (DOCS / "index.html").read_text(encoding="utf-8")
        categories = re.findall(r"<h2>([^<]+)</h2>", home)
        self.assertTrue(categories)
        self.assertEqual(len(categories), len(set(categories)))
        self.assertNotRegex(readme + home, r"\u2014|&mdash;|&#8212;")
        self.assertEqual(categories, re.findall(r"^### (.+)$", readme, re.MULTILINE))
        blocks = re.findall(r'<h2>[^<]+</h2><div class="cards">(.+?)</div></section>', home, re.S)
        tables = re.findall(r"<table>(.+?)</table>", readme, re.S)
        self.assertEqual(len(categories), len(blocks))
        self.assertEqual(len(categories), len(tables))
        for category, block, table in zip(categories, blocks, tables):
            slugs = re.findall(r'src="previews/([a-z0-9-]+)-[a-f0-9]{12}\.jpg"', block)
            self.assertGreaterEqual(len(slugs), 2, category)
            self.assertEqual(len(slugs) % 2, 0, category)
            self.assertEqual(slugs, re.findall(r'src="docs/previews/([a-z0-9-]+)-[a-f0-9]{12}\.jpg"', table))
            rows = re.findall(r"<tr>(.*?)</tr>", table, re.S)
            self.assertEqual(len(rows), 3 * len(slugs) // 2)
            for i, row in enumerate(rows):
                self.assertEqual(row.count('<td width="50%"'), 2)
                if i % 3 == 0:
                    self.assertEqual(row.count('width="600"'), 2)
                elif i % 3 == 1:
                    self.assertEqual(row.count("<strong>"), 2)
                else:
                    self.assertEqual(row.count("Live demo"), 2)
        self.assertEqual(len(pages), home.count("<article>"))
        self.assertIn(f"Explore {len(pages)} live demos", readme)
        self.assertIn(f"{len(pages)} live demos across {len(categories)} categories", home)
        for slug in pages:
            with self.subTest(project=slug):
                digest = hashlib.sha256((DOCS / "covers" / f"{slug}.webp").read_bytes()).hexdigest()[:12]
                preview = f"previews/{slug}-{digest}.jpg"
                self.assertEqual(readme.count(f'docs/{preview}"'), 1)
                photo = (DOCS / preview).read_bytes()
                self.assertTrue(photo.startswith(b"\xff\xd8") and photo.endswith(b"\xff\xd9"))
                self.assertLess(len(photo), 140000)
                url = BASE + "demos/" + slug + "/"
                self.assertIn(url, readme)
                self.assertEqual(home.count(f'src="{preview}"'), 1)
                for surface in (home, readme):
                    target = f'https://platprompt.github.io/work/{slug}/#prompt'
                    self.assertEqual(surface.count(f'href="{target}">Read prompt</a>'), 1)
                self.assertIn(f'href="prompts/{slug}.txt"', home)
                self.assertNotRegex((DOCS / "prompts" / (slug + ".txt")).read_text(encoding="utf-8"), r"\u2014|&mdash;")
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
