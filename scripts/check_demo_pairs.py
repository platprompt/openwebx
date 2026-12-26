"""Detect changed demo or prompt files since their last paired review."""
import argparse
import hashlib
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DEMOS = ROOT / "docs/demos"
PROMPTS = ROOT / "docs/prompts"
RECORD = ROOT / "tests/fixtures/demo-pairs.json"


def digest(files, base):
    result = hashlib.sha256()
    for path in sorted(files):
        data = path.read_bytes()
        if path.suffix.lower() in {".txt", ".html", ".svg", ".css", ".js", ".json", ".md", ".mjs"}:
            data = data.replace(b"\r\n", b"\n")
        result.update(path.relative_to(base).as_posix().encode() + b"\0")
        result.update(hashlib.sha256(data).digest())
    return result.hexdigest()


def pairs():
    result = {}
    for landing in sorted(DEMOS.glob("*/index.html")):
        folder = landing.parent
        prompt = PROMPTS / (folder.name + ".txt")
        files = (p for p in folder.rglob("*") if p.is_file() and not p.name.startswith("."))
        result[folder.name] = {"demo": digest(files, folder), "prompt": digest([prompt], PROMPTS)}
    return result


def differences(previous, current):
    return sorted(k for k in previous.keys() | current.keys() if previous.get(k) != current.get(k))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", nargs="+", metavar="SLUG",
                        help="Record only named demos after checking their matching prompts and covers")
    args = parser.parse_args()
    actual = pairs()
    previous = json.loads(RECORD.read_text(encoding="utf8")) if RECORD.exists() else {}
    if args.record:
        unknown = set(args.record) - actual.keys()
        if unknown:
            parser.error("Unknown demos: " + ", ".join(sorted(unknown)))
        for slug in args.record:
            previous[slug] = actual[slug]
        RECORD.write_text(json.dumps(previous, indent=2, sort_keys=True) + "\n", encoding="utf8")
    pending = differences(previous, actual)
    if pending:
        print("Check the screen map, business flow, visuals and prompt for", ", ".join(pending))
        return 1
    print(len(actual), "paired snapshots match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
