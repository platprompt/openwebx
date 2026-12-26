"""Package a reviewed, self-contained page fragment for standalone and CMS delivery."""
import argparse
import os
from urllib.parse import quote, urlsplit
import html
from urllib.parse import quote
from html.parser import HTMLParser
import json
from pathlib import Path
import re

from zipfile import ZipFile, ZIP_DEFLATED


CMS_TARGETS = {
    "wordpress-theme": "WordPress classic theme | Split templates and theme assets. Preview wordpress/openwebx-page.zip only on an isolated test site.",
    "wordpress-page": "WordPress page | Start from wordpress/page-openwebx.php in a classic child theme. Preserve the parent theme.",
    "gutenberg": "Gutenberg | Rebuild with native blocks or patterns. wordpress/custom-html.txt is a single block.",
    "elementor": "Elementor | Build containers and editable widgets. elementor/page.json and elementor/html-widget.html each produce one HTML widget.",
    "avada": "Avada Fusion | Recreate containers, columns and elements. avada/fusion-code-block.html is for a Code Block.",
    "divi": "Divi | Map rows and modules. Use embed/fragment.html only for a Code module.",
    "woocommerce": "WooCommerce | Map products, variants, stock and cart to native store records and blocks. Test checkout in sandbox mode only.",
    "shopify": "Shopify | Extend shopify/sections/openwebx.liquid with editable settings, blocks and store bindings in a duplicate theme.",
    "webflow": "Webflow | Map CMS collections and components. For embedding check webflow/code-embed.html or webflow/SPLIT-REQUIRED.txt.",
    "wix": "Wix Studio | Map collections and dynamic pages. Use the HTML embed or hosted URL only for a single view.",
    "squarespace": "Squarespace | Map sections and blocks. Confirm plan permissions before using a Code block.",
    "framer": "Framer | Map components and CMS collections. Check responsive breakpoints for Embed.",
    "ghost": "Ghost | Map theme templates and post fields. Use HTML cards only for web embeds.",
    "drupal": "Drupal | Map content types, fields and templates. Preserve text format restrictions.",
    "joomla": "Joomla | Map articles, categories and menus. Iframe Wrapper requires an approved hosted URL.",
    "adobe-commerce": "Adobe Commerce | Map catalog records and Page Builder content. Verify checkout only with test data.",
}


def integration_prompt(cms, native, whole_site):
    text = (Path(__file__).resolve().parents[1] / "references/cms-integration.md").read_text(encoding="utf-8")
    if not cms and not native:
        return text
    if cms is not None and cms not in CMS_TARGETS:
        raise ValueError("unknown CMS target")
    target = CMS_TARGETS.get(cms, "Ask the owner to select the CMS before implementation.")
    level = ("Native fields required. Deliver editable templates." if native else
             "Confirm the editing level only if the owner has not specified it.")
    source = "site/ and cms/pages.json" if whole_site else "index.html and embed/fragment.html"
    start, end = text.index("## Destination"), text.index("## Inspect")
    return text[:start] + f"## Destination\n\n{target}\n\n{level}\n\nSource files: {source}\n\n" + text[end:]


class Fragment(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag in ("html", "head", "body", "base", "link", "script", "style", "iframe", "object", "embed"):
            raise ValueError("use a page fragment with separate CSS and JS: " + tag)
        for name, value in attrs:
            value = (value or "").strip()
            if name.startswith("on") or name in ("srcset", "action", "formaction"):
                raise ValueError("unsupported inline behavior or dependency: " + name)
            if name in ("src", "poster", "href", "xlink:href"):
                if value.startswith("#") or value.startswith("data:image/"):
                    continue
                if tag == "a" and value.startswith(("https://", "mailto:", "tel:")):
                    continue
                raise ValueError("inline the asset or provide an explicit destination: " + name)


WP_START = """<?php defined('ABSPATH') || exit; ?>
<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
"""
WP_END = """
<?php wp_footer(); ?>
</body></html>
"""


def export(src, dest, title, lang, *, cms=None, native=False):
    if dest.exists():
        raise ValueError("choose a new output directory")
    if not title.strip() or not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", lang):
        raise ValueError("provide a title and a valid language")
    body = (src / "body.html").read_text(encoding="utf-8-sig").strip()
    css = (src / "style.css").read_text(encoding="utf-8-sig").strip()
    jsfile = src / "script.js"
    js = jsfile.read_text(encoding="utf-8-sig").strip() if jsfile.exists() else ""
    if not body or ".owx-page" not in css:
        raise ValueError("provide content and scope styles under .owx-page")
    if re.search(r"<\?|<\s*/\s*(?:style|script)\b|\{[%{]|<!--\s*/?wp:", body + css + js, re.I):
        raise ValueError("remove server directives, template delimiters or closing tags")
    if re.search(r"""@import|url\((?!\s*['"]?(?:data:image/|#))""", css, re.I):
        raise ValueError("inline CSS dependencies")
    parser = Fragment()
    parser.feed(body)
    parser.close()
    section = f'<div class="owx-page" lang="{lang}">\n{body}\n</div>'
    script = f"\n<script>\n{js}\n</script>" if js else ""
    fragment = f"<style>\n{css}\n</style>\n{section}{script}"
    initial = next((char for char in title if char.isalnum()), "O")
    mark = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
            '<rect width="32" height="32" rx="6" fill="#182124"/>'
            f'<text x="16" y="23" text-anchor="middle" font-size="22" font-family="sans-serif" fill="white">{initial}</text></svg>')
    icon = quote(mark, safe="")
    page = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{icon}">'
            f'<title>{html.escape(title)}</title><style>body{{margin:0}}</style></head>'
            f'<body>{fragment}</body></html>\n')
    package(dest, title, fragment, page, cms=cms, native=native)


class PageMap(HTMLParser):
    """Collect static source fields. Client-side routes need a separate review."""

    def __init__(self, source, url):
        super().__init__()
        self.page = dict(source=source, url=url, title="", h1="", description="", canonical="",
                         robots="", images=[], forms=0, links=[], destinationTemplate=None)
        self.field = None

    def handle_starttag(self, tag, attrs):
        attrs = {key: value or "" for key, value in attrs}
        if tag in ("title", "h1") and not self.page[tag]:
            self.field = tag
        if tag == "meta" and attrs.get("name", "").lower() in ("description", "robots"):
            self.page[attrs["name"].lower()] = attrs.get("content", "")
        if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.page["canonical"] = attrs.get("href", "")
        if tag == "img":
            self.page["images"].append({"src": attrs.get("src", ""), "alt": attrs.get("alt")})
        if tag == "a" and attrs.get("href"):
            self.page["links"].append(attrs["href"])
        if tag == "form":
            self.page["forms"] += 1

    def handle_data(self, data):
        if self.field:
            self.page[self.field] += data

    def handle_endtag(self, tag):
        if tag == self.field:
            self.field = None


def migration_map(assets, base):
    pages = []
    for name, source in sorted(assets.items()):
        if source.suffix.lower() != ".html":
            continue
        route = name[:-10] if source.name == "index.html" else name
        reader = PageMap(name, base + quote(route))
        reader.feed(source.read_text(encoding="utf-8-sig"))
        reader.close()
        pages.append(reader.page)
    return json.dumps(pages, indent=2, ensure_ascii=False) + "\n"


def export_site(src, dest, title, lang, site_url, *, cms=None, native=False):
    """Package a reviewed public static tree and a separately hosted CMS view."""
    if dest.exists() or dest.resolve() == src.resolve() or src.resolve() in dest.resolve().parents:
        raise ValueError("choose a new destination outside the public folder")
    if not title.strip() or not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", lang):
        raise ValueError("provide a title and a valid language")
    if not re.fullmatch(r"https://[A-Za-z0-9.-]+(?:/[A-Za-z0-9_~.-]+)*/", site_url):
        raise ValueError("use a public HTTPS site directory ending in / without credentials, query or fragment")
    parsed = urlsplit(site_url)
    if ".." in parsed.path.split("/") or "." in parsed.path.split("/") or not parsed.hostname:
        raise ValueError("provide a normalized URL")
    if any(marker in title for marker in ("{{", "{%", "<?", "-->")):
        raise ValueError("remove template delimiters")
    if src.is_symlink() or getattr(src, "is_junction", lambda: False)() or not (src / "index.html").is_file():
        raise ValueError("provide a static site folder containing index.html")
    assets = {}
    for folder, dirs, files in os.walk(src, followlinks=False, onerror=raise_error):
        for name in sorted(dirs + files):
            path = Path(folder) / name
            if (name.startswith(".") or path.is_symlink() or getattr(path, "is_junction", lambda: False)()
                    or path.resolve() != src.resolve() and src.resolve() not in path.resolve().parents):
                raise ValueError("remove private or linked paths: " + name)
            if any(ch in name for ch in ("\\", ":")):
                raise ValueError("use portable filenames")
            if name in dirs:
                continue
            if name != "CREDITS.md" and path.suffix.lower() not in {
                ".html", ".css", ".js", ".mjs", ".svg", ".webp", ".jpg", ".jpeg", ".png", ".avif",
                ".gif", ".woff", ".woff2", ".ico", ".mp4", ".webm", ".mp3", ".glb", ".hdr"
            }:
                raise ValueError("review unsupported file before export: " + name)
            assets[path.relative_to(src).as_posix()] = path
    frame = (f'<iframe title="{html.escape(title)}" src="{site_url}" '
             'style="display:block;width:100%;height:90vh;border:0" loading="lazy" '
             'referrerpolicy="strict-origin-when-cross-origin"></iframe>'
             f'<p><a href="{site_url}" target="_blank" rel="noopener noreferrer">Open full site</a></p>')
    package(dest, title, frame, None, assets, site_url, cms=cms, native=native)


def raise_error(error):
    raise error


def package(dest, title, fragment, page, assets=None, site_url=None, *, cms=None, native=False):
    widget = {"id": "bf206a1c", "elType": "widget", "widgetType": "html",
              "isInner": False, "settings": {"html": fragment}, "elements": []}
    elementor = {"title": title, "type": "page", "version": "0.4", "page_settings": [],
                 "content": [{"id": "abb4013d", "elType": "container", "isInner": False,
                              "settings": {"content_width": "full"}, "elements": [widget]}]}
    schema = {"name": "OpenWebX", "presets": [{"name": "OpenWebX"}]}
    liquid = fragment + "\n{% schema %}\n" + json.dumps(schema) + "\n{% endschema %}\n"
    template = "<?php /* Template Name: OpenWebX */ ?>\n" + WP_START + fragment + WP_END
    theme = {
        "style.css": "/*\nTheme Name: OpenWebX Page\nVersion: 1.0\n*/\nbody{margin:0}\n",
        "functions.php": """<?php
defined('ABSPATH') || exit;
add_action('after_setup_theme', function () { add_theme_support('title-tag'); });
add_action('wp_enqueue_scripts', function () {
    wp_enqueue_style('openwebx-page', get_stylesheet_uri(), array(), '1.0');
});
""",
        "front-page.php": WP_START + fragment + WP_END,
        "index.php": WP_START + """<main>
<?php while (have_posts()) : the_post(); ?>
<article><h1><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h1>
<?php the_content(); ?></article>
<?php endwhile; the_posts_navigation(); ?>
</main>""" + WP_END,
    }
    files = {
        "CMS-INTEGRATION.md": integration_prompt(cms, native, page is None),
        "wordpress/page-openwebx.php": template,
        "wordpress/custom-html.txt": "<!-- wp:html -->\n" + fragment + "\n<!-- /wp:html -->",
        "elementor/page.json": json.dumps(elementor, ensure_ascii=False, indent=2),
        "elementor/html-widget.html": fragment,
        "avada/fusion-code-block.html": fragment,
        "shopify/sections/openwebx.liquid": liquid,
        "embed/fragment.html": fragment,
        "README.md": (Path(__file__).resolve().parents[1] / "references/export.md").read_text(encoding="utf-8"),
    }
    if page is not None:
        files["index.html"] = page
    else:
        files["cms/pages.json"] = migration_map(assets, site_url)
        files["embed/site-url.txt"] = site_url + "\n"
        files["site-files.json"] = json.dumps({"url": site_url, "files": sorted(assets)}, indent=2)
    files["CMS.md"] = (Path(__file__).resolve().parents[1] / "references/cms.md").read_text(encoding="utf-8")
    if len(fragment.encode("utf-8")) <= 50000:
        files["webflow/code-embed.html"] = fragment
    else:
        files["webflow/SPLIT-REQUIRED.txt"] = "Split the fragment into smaller embeds before using Webflow."
    for filename, content in files.items():
        path = dest / filename
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(content.encode("utf-8"))
    with ZipFile(dest / "wordpress/openwebx-page.zip", "x", ZIP_DEFLATED) as archive:
        for name, content in theme.items():
            archive.writestr("openwebx-page/" + name, content)
    if assets:
        for name, source in assets.items():
            target = dest / "site" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read_bytes())
    with ZipFile(dest / "delivery.zip", "x", ZIP_DEFLATED) as archive:
        for name in [*files, "wordpress/openwebx-page.zip"]:
            archive.write(dest / name, name)
        for name in assets or {}:
            archive.write(dest / "site" / name, "site/" + name)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("destination", type=Path)
    cli.add_argument("--title", required=True)
    cli.add_argument("--lang", default="th")
    cli.add_argument("--site-url", help="Package a complete static folder for hosting at this HTTPS URL")
    cli.add_argument("--cms", choices=CMS_TARGETS, help="Select the CMS for the receiving agent")
    cli.add_argument("--native", action="store_true", help="Require field-level editing in the handoff prompt")
    args = cli.parse_args()
    options = {"cms": args.cms, "native": args.native}
    try:
        if args.site_url is None:
            export(args.source, args.destination, args.title, args.lang, **options)
        else:
            export_site(args.source, args.destination, args.title, args.lang, args.site_url, **options)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    print(args.destination / "delivery.zip")
