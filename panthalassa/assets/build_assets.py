#!/usr/bin/env python3
"""Build Panthalassa sprite assets from the CC0 Foozle 'Void' packs.

Sources (all CC0, downloaded from itch.io):
  Void - Main Ship        https://foozlecc.itch.io/void-main-ship
  Void - Fleet Pack 1     https://foozlecc.itch.io/void-fleet-pack-1   (Kla'ed)
  Void - Fleet Pack 2     https://foozlecc.itch.io/void-fleet-pack-2   (Nairan)
  Void - Fleet Pack 3     https://foozlecc.itch.io/void-fleet-pack-3   (Nautolan)
  Void - Environment Pack https://foozlecc.itch.io/void-environment-pack
  Void - Pickups Pack     https://foozlecc.itch.io/void-pickups-pack

Output: panthalassa/assets/*.png + panthalassa/assets/sprites.json
All sprites are rotated so that "forward" is +x (right) and trimmed to their
content box, with the pivot at the centre of that box.
"""
import io, json, os, zipfile, glob, sys, argparse
from PIL import Image

ap = argparse.ArgumentParser(description="Void(CC0) 원본 팩을 판타랏사 스프라이트로 변환")
ap.add_argument('--src', default='~/Downloads', help='Void/픽업 원본 zip 들이 있는 폴더')
ap.add_argument('--out', default=os.path.dirname(os.path.abspath(__file__)), help='출력 폴더')
ARGS = ap.parse_args()
SRC = os.path.expanduser(ARGS.src)
OUT = ARGS.out
os.makedirs(OUT, exist_ok=True)

Z = {}
for f in glob.glob(os.path.join(SRC, 'Foozle*.zip')):
    z = zipfile.ZipFile(f)
    for n in z.namelist():
        if n.endswith('.png') and 'PNGs' in n and '_Previews' not in n:
            Z[os.path.basename(n)] = z.read(n)


def load(name):
    return Image.open(io.BytesIO(Z[name])).convert('RGBA')


def trim(im):
    bb = im.getbbox()
    return im.crop(bb) if bb else im


def rot_right(im):
    """Art faces up; rotate so the nose points right (+x)."""
    return im.rotate(-90, expand=True)


def tint(im, mul, mix=1.0):
    r, g, b, a = im.split()
    def f(ch, k):
        return ch.point(lambda v: min(255, int(v * (1 - mix) + v * k * mix)))
    return Image.merge('RGBA', (f(r, mul[0]), f(g, mul[1]), f(b, mul[2]), a))


def add(name, im, meta):
    im = trim(im)
    return add_raw(name, im, meta)


def add_raw(name, im, meta):
    fn = name + '.png'
    im.save(os.path.join(OUT, fn))
    meta[name] = {'src': fn, 'w': im.width, 'h': im.height, 'aw': im.width, 'ah': im.height, 'face': 'right'}
    return im


def add_strip(prefix, sheet, size, count, meta):
    """cut an animation into frames sharing ONE crop box so nothing jitters"""
    boxes = []
    for i in range(count):
        fr = frame(sheet, i, size)
        bb = fr.getbbox()
        if bb:
            boxes.append(bb)
    if not boxes:
        return
    u = (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
    for i in range(count):
        fr = frame(sheet, i, size).crop(u)
        add_raw('%s%d' % (prefix, i), fr, meta)


def frame(sheet, idx, size, count=None):
    """cut one square/rectangular frame out of a horizontal strip"""
    if count is None:
        count = sheet.width // size[0]
    return sheet.crop((idx * size[0], 0, idx * size[0] + size[0], size[1]))


def best_frame(sheet, size):
    """frame with the most opaque pixels (usually the brightest projectile frame)"""
    n = sheet.width // size[0]
    best, bi = -1, 0
    for i in range(n):
        fr = frame(sheet, i, size)
        c = sum(1 for p in fr.get_flattened_data() if p[3] > 40)
        if c > best:
            best, bi = c, i
    return frame(sheet, bi, size)


def proj(sheet, size):
    """a projectile frame, rotated so it flies to the right (+x)"""
    return best_frame(sheet, size).rotate(-90, expand=True)


meta = {}

# ---------------- player flagships ----------------
# flagship: the Nairan capital hulls are the player's own fleet family
main = rot_right(load('Nairan - Battlecruiser - Base.png'))
add('ship_tonatiuh', main, meta)
# Prophet: the Nairan dreadnought hull shifted to the violet faction palette
prophet = tint(rot_right(load('Nairan - Dreadnought - Base.png')), (0.86, 0.66, 1.22), 1.0)
add('ship_prophet', prophet, meta)
# salvaged drone: the small 'Main Ship' scout tinted friendly teal
drone = tint(rot_right(load('Main Ship - Base - Full health.png')), (0.55, 1.15, 1.12), 1.0)
add('drone_ally', drone, meta)

# ---------------- allied squadron (Nairan hulls, friendly green) ----------------
ally = {
    'ally_scout': 'Nairan - Scout - Base.png',
    'ally_destroyer': 'Nairan - Frigate - Base.png',
    'ally_lancer': 'Nairan - Torpedo Ship - Base.png',
    'ally_tender': 'Nairan - Support Ship - Base.png',
}
for k, n in ally.items():
    add(k, rot_right(load(n)), meta)

# ---------------- enemy fleets ----------------
enemy = {
    'e_drone': "Kla'ed - Scout - Base.png",
    'e_swarm': "Kla'ed - Fighter - Base.png",
    'e_drone_rust': "Kla'ed - Bomber - Base.png",
    'e_interceptor': "Kla'ed - Torpedo Ship - Base.png",
    'e_gunship': "Kla'ed - Frigate - Base.png",
    'e_raider': 'Nautolan Ship - Bomber - Base.png',
    'e_bio_drone': 'Nautolan Ship - Scout - Base.png',
    'e_bio_stinger': 'Nautolan Ship - Fighter - Base.png',
    'e_bio_carrier': 'Nautolan Ship - Support - Base.png',
    'e_guardian': 'Nautolan Ship - Frigate - Base.png',
}
for k, n in enemy.items():
    add(k, rot_right(load(n)), meta)

# ---------------- bosses ----------------
add('boss_leviathan', rot_right(load("Kla'ed - Battlecruiser - Base.png")), meta)
add('boss_golem', rot_right(load("Kla'ed - Dreadnought - Base.png")), meta)
add('boss_ancient', rot_right(load('Nautolan Ship - Dreadnought - Base.png')), meta)

# ---------------- player ordnance ----------------
p_auto = load('Main ship weapon - Projectile - Auto cannon bullet.png')   # 4 x 32
p_big = load('Main ship weapon - Projectile - Big Space Gun.png')          # 10 x 32
p_rocket = load('Main ship weapon - Projectile - Rocket.png')             # 3 x 32
p_zap = load('Main ship weapon - Projectile - Zapper.png')                # 8 x 32
add('p_bolt', proj(p_auto, (32, 32)), meta)           # plasma bolt
add('p_slug', proj(p_big, (32, 32)), meta)            # rail slug
add('p_torp', proj(p_rocket, (32, 32)), meta)         # torpedo
add('p_orb', proj(p_auto, (32, 32)), meta)            # drone / tesla orb

# ---------------- ally ordnance ----------------
nairan_bolt = load('Nairan - Bolt.png')        # 45 x 9
nairan_rocket = load('Nairan - Rocket.png')    # 36 x 16
nairan_torp = load('Nairan - Torpedo.png')     # 27 x 24
add('p_ally_bolt', proj(nairan_bolt, (9, 9)), meta)
add('p_ally_slug', proj(nairan_rocket, (18, 16)), meta)
add('p_ally_torp', proj(nairan_torp, (27, 24)), meta)
add('p_ally_orb', proj(nairan_bolt, (9, 9)), meta)

# ---------------- enemy ordnance ----------------
k_bullet = load("Kla'ed - Bullet.png")          # 16x16
k_big = load("Kla'ed - Big Bullet.png")         # 32x16
k_torp = load("Kla'ed - Torpedo.png")           # 33x32
n_bullet = load('Nautolan - Bullet.png')        # 72x12 -> 6 x 12
n_bomb = load('Nautolan - Bomb.png')            # 256x16 -> 4 x 64x16
add('p_enemy', proj(k_bullet, (16, 16)), meta)
add('p_enemy_big', proj(k_big, (32, 16)), meta)
add('p_enemy_torp', proj(k_torp, (33, 32)), meta)
add('p_enemy_sting', proj(n_bullet, (12, 12)), meta)

# ---------------- fx ----------------
# generic explosion: Kla'ed fighter destruction.
# The sheet opens with two frames of the intact fighter, which made every kill flash
# an enemy sprite; the strip starts at frame 2 so only debris frames ship.
# (fix_boom.py regenerates just these frames; big blasts reuse them scaled up.)
boom = load("Kla'ed - Fighter - Destruction.png")
add_strip('boom', boom.crop((128, 0, boom.width, boom.height)), (64, 64), 7, meta)
# shield bubble: round shield, 12 frames of 64
sh = load('Main Ship - Shields - Round Shield.png')
add_strip('shield', sh, (64, 64), min(12, sh.width // 64), meta)
# engine flame (player thrust)
eng = load('Main Ship - Engines - Base Engine.png')
add('engine_glow', trim(eng), meta)

# ---------------- pickups / gems ----------------
def pickup(name, frames=15):
    im = load(name)
    return best_frame(im, (32, 32))


add('gem_s', pickup('Pickup Icon - Engines - Base Engine.png'), meta)
add('gem_m', pickup('Pickup Icon - Engines - Burst Engine.png'), meta)
add('gem_l', pickup('Pickup Icon - Weapons - Auto Cannons.png'), meta)
add('gem_rare', pickup('Pickup Icon - Weapons - Big Space Gun 2000.png'), meta)
add('pk_shield', pickup('Pickup Icon - Shield Generator - All around shield.png'), meta)
add('pk_repair', pickup('Pickup Icon - Engines - Big Pulse Engine.png'), meta)
add('pk_bomb', pickup('Pickup Icon - Weapons - Rocket.png'), meta)
add('p_mine', pickup('Pickup Icon - Weapons - Rocket.png'), meta)   # mine pod

# ---------------- world props ----------------
rock = load('Asteroid 01 - Base.png')
for i, (deg, sc, mul) in enumerate([
        (0, 1.0, (1, 1, 1)), (37, 0.8, (0.92, 0.98, 1.02)), (110, 1.15, (1.02, 0.95, 0.92)),
        (200, 0.7, (0.9, 0.95, 1.05)), (290, 1.3, (1.0, 0.92, 1.05)), (330, 0.55, (1.05, 1.0, 0.95))]):
    r = rock.rotate(deg, expand=True, resample=Image.NEAREST)
    r = r.resize((max(8, int(r.width * sc)), max(8, int(r.height * sc))), Image.NEAREST)
    if mul != (1, 1, 1):
        r = tint(r, mul)
    add('bg_rock%d' % i, r, meta)

# large glowing reef / ruin (the rock, tinted teal and upscaled)
for i, (mul, sc) in enumerate([((0.8, 1.15, 1.1), 2.0), ((1.15, 0.85, 1.2), 2.4)]):
    r = rock.resize((int(96 * sc), int(96 * sc)), Image.NEAREST)
    r = tint(r, mul)
    add('bg_ruin%d' % i, r, meta)

# hydrothermal vent flame (3 frames of 96x96)
flame = load('Asteroid - Flame.png')
add_strip('bg_flame', flame, (96, 96), min(3, flame.width // 96), meta)
add('bg_vent', rock, meta)

# drifting debris (small rock)
small = rock.resize((48, 48), Image.NEAREST)
add('bg_debris', small, meta)

# background dust layer (from the star layers, tiled at low alpha by the renderer)
for i, n in enumerate(['Starry background  - Layer 03 - Stars.png', 'Starry background  - Layer 02 - Shadows.png']):
    im = Image.open(io.BytesIO(Z[n])).convert('RGBA')
    im = im.crop((0, 0, 1440, 360)).resize((1440, 360), Image.NEAREST)
    fn = 'bg_dust%d.png' % i
    im.save(os.path.join(OUT, fn))
    meta['bg_dust%d' % i] = {'src': fn, 'w': im.width, 'h': im.height, 'aw': im.width, 'ah': im.height, 'face': 'right'}

# ---------------- write manifest ----------------
json.dump(meta, open(os.path.join(OUT, 'sprites.json'), 'w'), indent=0, sort_keys=True)
out_js = {k: {'src': 'assets/' + v['src'], 'w': v['w'], 'h': v['h'], 'aw': v['aw'], 'ah': v['ah'], 'face': 'right'} for k, v in meta.items()}
open(os.path.join(OUT, 'sprite_meta.js'), 'w', encoding='utf-8').write('const SPRITE_META = ' + json.dumps(out_js, separators=(',', ':'), ensure_ascii=False) + ';\n')
print('sprites:', len(meta))
for k in sorted(meta):
    print('%-16s %3dx%3d' % (k, meta[k]['w'], meta[k]['h']))
