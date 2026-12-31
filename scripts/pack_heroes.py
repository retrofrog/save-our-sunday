"""Packs the renders from blender/heroes.py, props.py, enemies.py and weapons.py into the sprite sheets the game loads.

uv run --no-project --with pillow python scripts/pack_heroes.py HERO_FRAMES_DIR PROPS_DIR ENEMY_OR_WEAPON_FRAMES_DIR [outfit ... | none]
"""
import sys
from pathlib import Path
from PIL import Image

src, out = Path(sys.argv[1]), Path(__file__).parent.parent / 'assets'
out.mkdir(exist_ok=True)
COLS, LOOKS = 16, ['bubu-polos', 'bubu-kantor', 'bubu-berry', 'bubu-rain', 'bubu-pyj', 'bubu-bee', 'bubu-star', 'dudu-polos', 'dudu-kantor', 'dudu-barista', 'dudu-ranger', 'dudu-pyj', 'dudu-bee', 'dudu-star']
for look in LOOKS:
    if len(sys.argv) > 4 and look not in sys.argv[4:]: continue   # repack only some outfits
    fs = sorted((src / look).glob('*.png'))
    assert len(fs) == 176, f'{look}: {len(fs)} frames'
    w, h = Image.open(fs[0]).size
    s = Image.new('RGBA', (w * COLS, h * -(-len(fs) // COLS)))
    for i, f in enumerate(fs): s.paste(Image.open(f), (i % COLS * w, i // COLS * h))
    s.save(out / f'{look}.webp', quality=86, alpha_quality=90, method=5)
ps = [Image.open(src / f'p-{l}.png') for l in LOOKS]
w, h = ps[0].size
s = Image.new('RGBA', (w * 7, h * 2))
for i, p in enumerate(ps): s.paste(p, (i % 7 * w, i // 7 * h))
s.save(out / 'portraits.webp', quality=90, method=6)
for f in Path(sys.argv[2]).glob('x-*.png') if len(sys.argv) > 2 else []:                 # props and enemies from blender/props.py
    Image.open(f).save(out / f'{f.stem[2:]}.webp', quality=90, method=6)
for d in sorted(Path(sys.argv[3]).iterdir()) if len(sys.argv) > 3 else []:                       # enemies and weapons: 6 pictures a row
    fs = sorted(d.glob('*.png'))
    if not fs: continue
    w, h = Image.open(fs[0]).size
    s = Image.new('RGBA', (w * 6, h * -(-len(fs) // 6)))
    for i, f in enumerate(fs): s.paste(Image.open(f), (i % 6 * w, i // 6 * h))
    s.save(out / f'{"w" if len(fs) == 12 else "e"}-{d.name}.webp', quality=86, alpha_quality=90, method=5)
    if len(fs) == 20: Image.open(fs[0]).save(out / f'{d.name}.webp', quality=88, method=6)   # bosses also get a still for menus
print({f.name: f.stat().st_size // 1024 for f in sorted(out.glob('*.webp'))})
