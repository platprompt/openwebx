import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMOS = ROOT / "docs" / "demos"


def copy_demo(slug, destination):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Expected a demo slug")
    src = DEMOS / slug
    if not (src / "index.html").is_file() or src.resolve().parent != DEMOS.resolve():
        raise ValueError(f"Unknown demo: {slug}")
    dest = Path(destination).resolve()
    if dest.is_relative_to(DEMOS.resolve()):
        raise ValueError("Choose an output folder outside the demo collection")
    entries = list(src.rglob("*"))
    if any(
        p.is_symlink() or not p.resolve().is_relative_to(src.resolve()) for p in entries
    ):
        raise ValueError("External content in demo tree")
    files = {p.relative_to(src): p for p in entries if p.is_file()}
    files.setdefault(Path("LICENSE"), ROOT / "LICENSE")
    dest.mkdir(parents=True, exist_ok=False)
    for relative, original in files.items():
        target = dest / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(original, target)
        if target.read_bytes() != original.read_bytes():
            raise OSError(f"Copy verification failed for {relative}")
    return len(files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Copy a complete demo into a new folder and verify every file."
    )
    parser.add_argument("slug")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        count = copy_demo(args.slug, args.destination)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(
        f"Verified {count} files. Preview {args.destination / 'index.html'} via a local HTTP server."
    )
