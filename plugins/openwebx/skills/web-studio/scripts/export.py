"""Package a reviewed, self-contained page fragment for standalone and CMS delivery."""
import argparse
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re

from zipfile import ZipFile, ZIP_DEFLATED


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


def export(src, dest, title, lang):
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
    page = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>body{{margin:0}}</style></head>'
            f'<body>{fragment}</body></html>\n')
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
        "index.html": page,
        "wordpress/page-openwebx.php": template,
        "wordpress/custom-html.txt": "<!-- wp:html -->\n" + fragment + "\n<!-- /wp:html -->",
        "elementor/page.json": json.dumps(elementor, ensure_ascii=False, indent=2),
        "elementor/html-widget.html": fragment,
        "avada/fusion-code-block.html": fragment,
        "shopify/sections/openwebx.liquid": liquid,
        "embed/fragment.html": fragment,
        "README.md": (Path(__file__).resolve().parents[1] / "references/export.md").read_text(encoding="utf-8"),
    }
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
    with ZipFile(dest / "delivery.zip", "x", ZIP_DEFLATED) as archive:
        for name in [*files, "wordpress/openwebx-page.zip"]:
            archive.write(dest / name, name)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("destination", type=Path)
    cli.add_argument("--title", required=True)
    cli.add_argument("--lang", default="th")
    args = cli.parse_args()
    try:
        export(args.source, args.destination, args.title, args.lang)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    print(args.destination / "delivery.zip")
