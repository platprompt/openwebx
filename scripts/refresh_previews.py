"""Encode compact README previews from the approved gallery screenshots."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def encode(source):
    digest = sha256(source.read_bytes()).hexdigest()[:12]
    dest = DOCS / 'previews' / f"{source.stem}-{digest}.jpg"
    if not dest.exists():
        result = subprocess.run([
            'ffmpeg', '-loglevel', 'error', '-i', str(source), '-vf', 'scale=840:560',
            '-frames:v', '1', '-q:v', '4', '-pix_fmt', 'yuvj420p', '-f', 'image2pipe',
            '-c:v', 'mjpeg', '-'
        ], check=True, stdout=subprocess.PIPE)
        dest.write_bytes(result.stdout)
    return source.stem, dest.name


def main():
    (DOCS / 'previews').mkdir(exist_ok=True)
    with ThreadPoolExecutor(3) as pool:
        lookup = dict(pool.map(encode, sorted((DOCS / 'covers').glob('*.webp'))))
    for path in (ROOT / 'README.md', DOCS / 'index.html'):
        source = path.read_text(encoding='utf-8')
        def replace(match):
            slug = match[2]
            return f'src="{match[1] or ""}previews/{lookup[slug]}"'
        updated, count = re.subn(r'src="(docs/)?(?:covers|previews)/([a-z0-9-]+?)(?:-[a-f0-9]{12})?\.(?:webp|jpg)"', replace, source)
        if count != len(lookup):
            raise ValueError(f"{path.name} has {count} thumbnails for {len(lookup)} screenshots")
        path.write_text(updated, encoding='utf-8')


if __name__ == '__main__':
    main()
