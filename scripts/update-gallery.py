"""Refreshes the scene gallery in README.md and its preview images.

Run from the repository root after `node scripts/render.js`:
    python3 scripts/update-gallery.py

For each scene, shrinks renders/<scene>-wide.png to docs/scenes/<scene>.png
(800 pixels wide), keeping any preview already there when no render exists,
then rewrites the table between the gallery markers in README.md.
"""
import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = '<!-- gallery:start -->', '<!-- gallery:end -->'

previews = ROOT / 'docs' / 'scenes'
previews.mkdir(parents=True, exist_ok=True)
rows = []
for folder in sorted(p for p in (ROOT / 'scenes').iterdir() if (p / 'scene.svg').exists()):
    name = folder.name
    meta = json.loads((folder / 'meta.json').read_text())
    render = ROOT / 'renders' / f'{name}-wide.png'
    preview = previews / f'{name}.png'
    if render.exists():
        image = Image.open(render).convert('RGB')
        image.thumbnail((800, 450))
        image.save(preview, optimize=True)
    picture = f'<img src="docs/scenes/{name}.png" width="320" alt="{meta["alt"]}">' if preview.exists() else ''
    rows.append(f'| {picture} | **{meta["label"]}** | `/backdrop {name}` | {meta["description"]} |')

table = '\n'.join([
    START,
    '| Preview | Scene | Command | What it shows |',
    '| --- | --- | --- | --- |',
    *rows,
    END,
])
readme = (ROOT / 'README.md').read_text()
if START in readme and END in readme:
    before, rest = readme.split(START, 1)
    after = rest.split(END, 1)[1]
    readme = before + table + after
else:
    raise SystemExit(f'README.md has no {START} ... {END} markers')
(ROOT / 'README.md').write_text(readme)
print(f'Gallery lists {len(rows)} scenes.')
