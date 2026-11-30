#!/usr/bin/env python3
"""Build faction identity sprites (machine vs organic) from CC0 packs.

Sources (all CC0 1.0):
  * Kenney "Space Shooter Redux"  https://kenney.nl/assets/space-shooter-redux
    -> Tonatiuh (earth): steel hulls, canopies, engine blocks (machine)
  * pzUH "Alien Spaceship Sprite Pack" https://opengameart.org/content/alien-spaceship-sprite-pack
    -> Prophet (atlantis): biomechanical organic hulls with tentacle fronds (organism)

Both packs are re-rendered into the game's palette + pixel density so the two
fleets read as one art direction while never being mistaken for each other:
  earth   : cold steel blues, hard edges, cyan instrument glow
  atlantis: violet chitin, mint bioluminescence, soft organic outline

Run:  python3 build_factions.py --src /workspace/downloads --out .
The script updates sprites.json in place; copy the printed SPRITE_META entries
into index.html (or run build_assets.py's meta printer).
"""
import argparse, io, json, os, zipfile
import numpy as np
from PIL import Image, ImageFilter

EARTH_STOPS = [(0, (7, 14, 20)), (.30, (24, 44, 54)), (.60, (58, 86, 98)),
               (.84, (124, 156, 170)), (1, (198, 224, 232))]
ATL_STOPS = [(0, (16, 7, 26)), (.30, (46, 22, 64)), (.60, (96, 52, 132)),
             (.84, (176, 118, 208)), (1, (236, 204, 250))]
EARTH_ACCENT = (120, 236, 255)
ATL_ACCENT = (126, 240, 196)


def norm(im):
    """stretch luminance so dark source art keeps its greebles"""
    a = np.array(im.convert('RGBA')).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])
    m = al > 10
    if m.sum():
        lo, hi = np.percentile(lum[m], 6), np.percentile(lum[m], 97)
        if hi > lo:
            rgb = rgb * np.float32(215.0 / (hi - lo)) + (52 - lo * 215.0 / (hi - lo))
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8), 'RGBA')


def duo(im, stops, accent, accent_chroma=.16, accent_w=.9, colors=26):
    """map luminance onto a two-tone faction ramp, then let chroma light up accents"""
    a = np.array(im.convert('RGBA')).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]) / 255.0
    chroma = (rgb.max(-1) - rgb.min(-1)) / 255.0
    xs = np.array([s[0] for s in stops])
    ys = np.array([s[1] for s in stops], dtype=np.float32)
    out = np.zeros_like(rgb)
    for c in range(3):
        out[..., c] = np.interp(lum, xs, ys[:, c])
    m = np.clip((chroma - accent_chroma) / max(1e-4, (1 - accent_chroma)), 0, 1)[..., None] * accent_w
    m = m * np.clip((lum - .12) / .3, 0, 1)[..., None]
    acc = np.array(accent, dtype=np.float32)
    out = np.clip(out * (1 - m) + acc * m, 0, 255)
    img = Image.fromarray(np.dstack([out, al]).astype(np.uint8), 'RGBA')
    alpha = img.getchannel('A')
    q = img.convert('RGB').quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB').convert('RGBA')
    q.putalpha(alpha)
    return q


def outline(im, col=(8, 6, 16, 255)):
    a = im.getchannel('A').point(lambda v: 255 if v > 40 else 0)
    grown = a.filter(ImageFilter.MaxFilter(3))
    ol = Image.new('RGBA', im.size, col)
    ol.putalpha(grown)
    ol.alpha_composite(im)
    return ol


def load_zip_png(zips, name):
    for z in zips:
        for n in z.namelist():
            if n.endswith('/' + name) or n == name:
                return Image.open(io.BytesIO(z.read(n))).convert('RGBA')
    raise FileNotFoundError(name)


def prep(im, fwd_len, angle):
    im = im.crop(im.getbbox()).rotate(angle, expand=True)
    k = fwd_len / im.width
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)


def tint_flat(im, base, glow):
    """tint an existing sprite keeping its luminance (for projectiles/drones)"""
    a = np.array(im.convert('RGBA')).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]) / 255.0
    lum = np.clip((lum - lum.min()) / max(1e-3, lum.max() - lum.min()), 0, 1)
    out = np.array(base, dtype=np.float32) * lum[..., None] + np.array(glow, dtype=np.float32) * (lum[..., None] ** 3)
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), al]).astype(np.uint8), 'RGBA')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/workspace/downloads')
    ap.add_argument('--out', default='.')
    args = ap.parse_args()
    out = args.out
    os.makedirs(out, exist_ok=True)

    kz = zipfile.ZipFile(os.path.join(args.src, 'SpaceShooterRedux.zip'))
    az = zipfile.ZipFile(os.path.join(args.src, 'alien_ship.zip'))
    zips = [kz]

    def k(name):  # kenney png by basename
        for n in kz.namelist():
            if n.endswith('/' + name):
                return Image.open(io.BytesIO(kz.read(n))).convert('RGBA')
        raise FileNotFoundError(name)

    def a(idx):
        for n in az.namelist():
            if n.endswith('/ship (%d).png' % idx):
                return Image.open(io.BytesIO(az.read(n))).convert('RGBA')
        raise FileNotFoundError(idx)

    meta = json.load(open(os.path.join(out, 'sprites.json')))

    def put(name, im):
        im.save(os.path.join(out, name + '.png'))
        meta[name] = {'src': 'assets/' + name + '.png', 'w': im.width, 'h': im.height,
                      'aw': im.width, 'ah': im.height, 'face': 'right'}
        print('%-18s %3dx%3d' % (name, im.width, im.height))

    # ---------------- earth: steel machine fleet ----------------
    earth = [
        ('m_ship_tonatiuh', 'Enemies/enemyBlack5.png', 94),
        ('m_ally_destroyer', 'Enemies/enemyBlack2.png', 62),
        ('m_ally_scout', 'playerShip1_blue.png', 33),
        ('m_ally_lancer', 'playerShip3_blue.png', 42),
        ('m_ally_tender', 'ufoBlue.png', 40),
    ]
    # Kenney hulls spread their wings wider than their length; a submarine profile
    # needs the opposite, so the span is squeezed to read as a long steel hull.
    for name, src, ln in earth:
        im = norm(prep(k(src), ln, -90))
        if name != 'm_ally_tender':   # the round repair ring stays round
            im = im.resize((im.width, max(1, round(im.height * .72))), Image.LANCZOS)
        put(name, duo(im, EARTH_STOPS, EARTH_ACCENT))

    # ---------------- atlantis: organic biomech fleet ----------------
    atl = [
        ('b_ship_prophet', 12, 92),
        ('b_ally_destroyer', 9, 60),
        ('b_ally_scout', 1, 33),
        ('b_ally_lancer', 8, 46),
        ('b_ally_tender', 4, 42),
    ]
    for name, idx, ln in atl:
        put(name, outline(duo(norm(prep(a(idx), ln, 90)), ATL_STOPS, ATL_ACCENT)))

    # ---------------- ordnance / drones in faction light ----------------
    for base, bname in [('p_ally_bolt', 'bolt'), ('p_ally_slug', 'slug'),
                        ('p_ally_torp', 'torp'), ('p_ally_orb', 'orb'),
                        ('drone_ally', 'drone')]:
        src = Image.open(os.path.join(out, base + '.png')).convert('RGBA')
        put('m_' + bname, tint_flat(src, (70, 150, 175), (200, 255, 255)))
        put('b_' + bname, tint_flat(src, (130, 70, 180), (230, 255, 220)))

    json.dump(meta, open(os.path.join(out, 'sprites.json'), 'w'), indent=0, sort_keys=True)
    print('\nSPRITE_META = ' + json.dumps(meta, separators=(',', ':')))


if __name__ == '__main__':
    main()
