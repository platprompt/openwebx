"""List browser-visible routes, documents and buttons without counting dialogs as pages."""
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

DEMOS = Path(__file__).resolve().parents[1] / "docs/demos"
SCAN = """async () => {
  await document.fonts.ready;
  const visible = e => e.getClientRects().length && getComputedStyle(e).visibility === "visible";
  const labels = s => [...document.querySelectorAll(s)].filter(visible)
    .map(e => e.textContent.trim().replace(/\\s+/g, " ").slice(0, 85)).filter(Boolean);
  const links = [...document.links].filter(visible);
  return {
    heading: labels("h1,h2")[0] || document.title,
    links: links.filter(a => a.getAttribute("href")?.startsWith("#") && a.hash &&
      (!document.getElementById(a.hash.slice(1)) || document.getElementById(a.hash.slice(1)).hidden)).map(a => a.hash),
    actions: labels("button"),
    guides: [...new Set(links.filter(a => a.pathname.endsWith("/guide.html")).map(a => a.hash))],
    local: links.filter(a => a.protocol === "file:").map(a => a.href.split("#")[0].split("?")[0])
  };
}"""


def inventory(names=()):
    catalogue = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get("BROWSER_CHANNEL"))
        page = browser.new_page(reduced_motion="reduce")
        page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("file:", "data:", "blob:")) else r.abort())
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        for landing in sorted(DEMOS.glob("*/index.html")):
            folder = landing.parent
            if names and folder.name not in names:
                continue
            errors.clear()
            result = {"routes": {}, "actions": [], "files": [], "missing": []}
            catalogue[folder.name] = result
            documents = {p.as_uri(): p for p in folder.rglob("*.html") if p.name != "guide.html"}
            pending = [(landing.as_uri(), "")]
            seen = set()
            while pending:
                url, route = pending.pop(0)
                if (url, route) in seen:
                    continue
                seen.add((url, route))
                if len(seen) > 150:
                    raise ValueError(f"Unbounded routes in {folder.name}")
                key = documents[url].relative_to(folder).as_posix()
                if key not in result["files"]:
                    result["files"].append(key)
                if not route or page.url.split("#")[0] != url:
                    page.goto(url + route)
                else:
                    page.evaluate("r => location.hash = r", route)
                    page.wait_for_timeout(80)
                data = page.evaluate(SCAN)
                if url == landing.as_uri() and not route:
                    result["guide"] = len(data["guides"])
                item = ("" if key == "index.html" else key) + route or "/"
                result["routes"][item] = data["heading"]
                result["actions"].extend(data["actions"])
                pending.extend((url, link) for link in data["links"])
                for link in set(data["local"]):
                    if link.endswith("/"):
                        link += "index.html"
                    if link in documents:
                        pending.append((link, ""))
                    elif link.startswith(folder.as_uri() + "/") and link.endswith(".html") and not link.endswith("/guide.html"):
                        result["missing"].append(link)
            result["actions"] = list(dict.fromkeys(result["actions"]))
            result["errors"] = list(errors)
            result["unlinked"] = sorted(set(p.relative_to(folder).as_posix() for p in documents.values()) - set(result["files"]))
            print(folder.name, len(result["routes"]), result["guide"], result["unlinked"], errors[:1], file=sys.stderr)
        browser.close()
    return catalogue


if __name__ == "__main__":
    items = inventory(sys.argv[1:])
    print(json.dumps(items, ensure_ascii=False, indent=1))
    raise SystemExit(int(not items or any(x["errors"] or x["missing"] for x in items.values())))
