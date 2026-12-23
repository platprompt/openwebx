"""Optional browser and photo checks. Requires pyvips[binary], Playwright and Chromium."""
from itertools import combinations
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import os
from pyvips import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "docs" / "demos"


def fingerprint(path):
    image = Image.new_from_file(str(path), access="sequential").colourspace("b-w")[0]
    tile = image.resize(17 / image.width, vscale=16 / image.height, kernel="cubic")
    pixels = bytes(tile.cast("uchar").write_to_memory())
    return sum((pixels[y * 17 + x] > pixels[y * 17 + x + 1]) << (y * 16 + x)
               for x in range(16) for y in range(16))


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    photos = {p.relative_to(ROOT).as_posix(): fingerprint(p)
              for p in ROOT.rglob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".avif"}}
    failures = []
    for a, b in combinations(photos, 2):
        if a.split("/")[0] != b.split("/")[0] and (photos[a] ^ photos[b]).bit_count() < 38:
            failures.append(("similar photos", a, b))
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel=os.environ.get("BROWSER_CHANNEL") or None)
            for width in (320, 390, 1440):
                page = browser.new_page(viewport={"width": width, "height": 920}, reduced_motion="reduce")
                page.on("pageerror", lambda e: failures.append((page.url, str(e))))
                for file in sorted(ROOT.rglob("index.html")):
                    path = file.parent.relative_to(ROOT).as_posix()
                    page.goto(f"http://127.0.0.1:{server.server_port}/{path}/")
                    page.evaluate("document.fonts.ready")
                    page.wait_for_timeout(95)
                    visible = page.evaluate(r"""() => {
                        const found = []
                        for (const el of document.querySelectorAll('*')) {
                            if (!el.offsetWidth || !el.offsetHeight || getComputedStyle(el).visibility === 'hidden') continue
                            const src = el.currentSrc || getComputedStyle(el).backgroundImage.match(/url\("([^"]+)"/)?.[1]
                            if (src && !src.startsWith('data:')) found.push(decodeURIComponent(new URL(src).pathname.slice(1)))
                        }
                        return found
                    }""")
                    if not page.evaluate("document.documentElement.scrollWidth <= innerWidth && !!document.querySelector('h1')"):
                        failures.append((path, width, "viewport or heading"))
                    for a, b in combinations(visible, 2):
                        if a == b or (a in photos and b in photos and (photos[a] ^ photos[b]).bit_count() < 38):
                            failures.append((path, width, a, b))
                page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(len(photos), "images,", len(list(ROOT.rglob("index.html"))), "documents, 3 widths")
    if failures:
        raise SystemExit(str(failures))


if __name__ == "__main__":
    main()
