"""Effects, projectiles, pickups, turrets, props and UI chrome — all pixel art."""
import math, random
from pxl import Pix, hx, mix, lt, dk
from ships2 import PAL

OUT = PAL['OUT']


# ---------------------------------------------------------------- gems & loot
def gem(size, c1, c2, c3=None):
    p = Pix(size, size)
    m = size // 2
    # diamond
    p.poly([(m, 0), (size - 1, m - 1), (m, size - 1), (0, m - 1)], c1)
    p.poly([(m, 1), (size - 2, m - 1), (m, m), (1, m - 1)], c2)
    p.poly([(m, 1), (1, m - 1), (m, m)], lt(c2, .35))
    p.set(m, m - 1, '#ffffff')
    p.outline(dk(c1, .7))
    return p


def gem_s(): return gem(7, '#2fa9a0', '#7ef0c4')
def gem_m(): return gem(9, '#2f9fc9', '#9fe8ff')
def gem_l(): return gem(12, '#2fbfae', '#c8fff0')
def gem_rare(): return gem(10, '#8a5ad9', '#d6b0ff')


# ---------------------------------------------------------------- bullets
def bolt(w, h, core, glow):
    p = Pix(w, h)
    cy = h // 2
    p.rect(0, cy - 1, w - 3, cy + 1, glow)
    p.rect(1, cy, w - 1, cy, core)
    p.rect(w - 3, cy - 1, w - 1, cy + 1, lt(core, .5))
    p.set(w - 1, cy, '#ffffff')
    # tail sparks
    p.set(0, cy - 2, glow); p.set(0, cy + 2, glow)
    return p


def p_bolt(): return bolt(8, 5, '#bff6ff', '#1f7fa8')
def p_bolt_v(): return bolt(8, 5, '#f0d8ff', '#7a3fb0')
def p_slug():
    p = Pix(14, 5); cy = 2
    p.rect(0, cy - 1, 9, cy + 1, '#1d6a86')
    p.rect(1, cy, 11, cy, '#d8fbff')
    p.rect(12, cy - 1, 13, cy + 1, '#ffffff')
    p.set(0, cy, '#6fe9ff')
    return p


def p_orb():
    p = Pix(7, 7)
    p.ellipse(3, 3, 3, 3, '#2f6fb0')
    p.ellipse(3, 3, 2, 2, '#9fe8ff')
    p.set(3, 3, '#ffffff')
    return p


def p_torp():
    p = Pix(13, 6); cy = 3
    p.rect(0, cy - 1, 8, cy + 1, '#8a5a30')
    p.rect(1, cy, 9, cy, '#e0c090')
    p.poly([(9, cy - 2), (12, cy), (9, cy + 2)], '#ffd479')
    p.set(0, cy - 2, '#ffb45e'); p.set(0, cy + 2, '#ffb45e')
    p.set(12, cy, '#ffffff')
    p.outline('#2b1a10')
    return p


def p_ally_bolt(): return bolt(7, 4, '#e8fff8', '#2f8a70')
def p_ally_slug():
    p = Pix(12, 4); cy = 1
    p.rect(0, cy, 9, cy + 1, '#1f7a5a')
    p.rect(1, cy, 10, cy, '#dffcff')
    p.rect(10, cy, 11, cy + 1, '#ffffff')
    return p


def p_ally_torp():
    p = Pix(12, 5); cy = 2
    p.rect(0, cy - 1, 7, cy + 1, '#2f7a6a')
    p.rect(1, cy, 8, cy, '#bff6e0')
    p.poly([(8, cy - 1), (11, cy), (8, cy + 1)], '#9ff0d4')
    p.outline('#0d2a24')
    return p


def p_ally_orb():
    p = Pix(6, 6)
    p.ellipse(2, 2, 2, 2, '#1f6a52')
    p.ellipse(2, 2, 1, 1, '#bff6e0')
    return p


def p_mine():
    p = Pix(9, 9); c = 4
    for a in range(0, 360, 45):
        rad = math.radians(a)
        p.line(c + math.cos(rad) * 3, c + math.sin(rad) * 3, c + math.cos(rad) * 4.2, c + math.sin(rad) * 4.2, '#6b4a2a')
    p.ellipse(c, c, 3, 3, '#4e2c17')
    p.ellipse(c, c, 2, 2, '#8d5630')
    p.set(c, c, '#ff8a3c')
    p.outline('#120b06')
    return p


# ---------------------------------------------------------------- fx
def fx_spark():
    p = Pix(7, 7)
    p.line(3, 0, 3, 6, '#bff6ff')
    p.line(0, 3, 6, 3, '#bff6ff')
    p.set(3, 3, '#ffffff')
    p.set(1, 1, '#6fe9ff'); p.set(5, 5, '#6fe9ff')
    p.set(5, 1, '#6fe9ff'); p.set(1, 5, '#6fe9ff')
    return p


def fx_muzzle():
    p = Pix(11, 11); c = 5
    p.poly([(0, c), (c, c - 2), (10, c), (c, c + 2)], '#9fe8ff')
    p.poly([(c - 2, 0), (c, c), (c + 2, 0)], '#6fe9ff')
    p.poly([(c - 2, 10), (c, c), (c + 2, 10)], '#6fe9ff')
    p.ellipse(c, c, 2, 2, '#ffffff')
    return p


def fx_bubble():
    p = Pix(5, 5)
    p.ring(2, 2, 2, 2, '#9fe8ff')
    p.set(1, 1, '#ffffff')
    return p


def boom(i):
    """5-frame pixel explosion, 16x16"""
    p = Pix(16, 16); c = 8
    r = 2 + i * 1.9
    inner = [('#ffffff', '#c8f6ff'), ('#fff6d0', '#ffb45e'), ('#ffd479', '#ff8a3c'),
             ('#ff8a3c', '#c9431a'), ('#5a3a30', '#2b1a10')][i]
    if i < 4:
        p.ellipse(c, c, r, r * .9, inner[1])
        p.ellipse(c, c, r * .6, r * .55, inner[0])
    if i >= 2:
        for a in range(0, 360, 45):
            rad = math.radians(a + i * 7)
            p.line(c + math.cos(rad) * r * .8, c + math.sin(rad) * r * .8,
                   c + math.cos(rad) * r * 1.25, c + math.sin(rad) * r * 1.25, inner[1])
    if i == 4:
        p.ring(c, c, r, r * .9, '#8a8a8a')
    return p


def fx_shield():
    p = Pix(32, 32); c = 16
    p.ring(c - .5, c - .5, 14, 14, '#3f6fb0')
    p.ring(c - .5, c - .5, 13, 13, '#9fd6ff')
    for a in range(0, 360, 30):
        rad = math.radians(a)
        p.set(c + math.cos(rad) * 14, c + math.sin(rad) * 14, '#ffffff')
    return p


# ---------------------------------------------------------------- pickups
def pk_repair():
    p = Pix(13, 13)
    p.poly([(6, 1), (11, 6), (6, 11), (1, 6)], '#1f6a52')
    p.poly([(6, 2), (10, 6), (6, 10), (2, 6)], '#2f9a72')
    p.rect(5, 3, 7, 9, '#dffcff')
    p.rect(3, 5, 9, 7, '#dffcff')
    p.outline('#0d2a24')
    return p


def pk_shield():
    p = Pix(13, 13)
    p.poly([(6, 0), (12, 3), (12, 7), (6, 12), (0, 7), (0, 3)], '#2f4f8a')
    p.poly([(6, 1), (11, 4), (11, 7), (6, 11), (1, 7), (1, 4)], '#5f8fd8')
    p.rect(5, 3, 7, 8, '#bff0ff')
    p.rect(3, 5, 9, 6, '#bff0ff')
    p.outline('#101c30')
    return p


def pk_bomb():
    p = Pix(13, 13)
    p.ellipse(6, 7, 5, 5, '#3a1a10')
    p.ellipse(6, 7, 4, 4, '#8d3a2a')
    p.ellipse(5, 5, 2, 2, '#c9553a')
    p.line(9, 3, 11, 1, '#ffb45e')
    p.set(11, 0, '#fff6d0')
    p.outline('#120b06')
    return p


# ---------------------------------------------------------------- turret & drone
def drone_ally():
    p = Pix(11, 9); c = 5; cy = 4
    p.ellipse(c, cy, 3, 3, '#3d5165')
    p.ellipse(c, cy, 2, 2, '#a7c3d4')
    p.set(c, cy, '#6fe9ff')
    p.rect(0, cy - 3, 1, cy - 2, '#6fe9ff')
    p.rect(9, cy - 3, 10, cy - 2, '#6fe9ff')
    p.set(c, 0, '#9ff4ff')
    p.outline(OUT)
    return p


def turret_base():
    p = Pix(11, 10)
    p.ellipse(5, 5, 5, 4, '#3d5165')
    p.ellipse(5, 4, 4, 3, '#6d879b')
    p.ellipse(5, 4, 2, 2, '#a7c3d4')
    p.set(5, 3, '#6fe9ff')
    p.outline(OUT)
    return p


def turret_barrel(violet=False):
    p = Pix(6, 15)
    c1, c2 = ('#8a5fb0', '#d8b0ff') if violet else ('#4b6a7d', '#c9dce8')
    p.rect(2, 0, 3, 12, c1)
    p.rect(2, 0, 2, 12, c2)
    p.rect(1, 12, 4, 14, c1)
    p.set(2, 0, '#ffffff')
    p.outline(OUT)
    return p


# ---------------------------------------------------------------- props
def rock(w, h, seed, base, light, dark, mossy=None):
    """chunky boulder: jagged shift, lit top plane, dark belly, cracks, moss"""
    random.seed(seed)
    p = Pix(w, h)
    cx, cy = w / 2, h / 2
    n = random.randint(7, 9)
    pts = []
    for i in range(n):
        a = i / n * math.tau + random.uniform(-.16, .16)
        k = .70 + random.random() * .32
        x = cx + math.cos(a) * (w / 2 - 1.2) * k
        y = cy + math.sin(a) * (h / 2 - 1.2) * k
        pts.append((round(x), round(y)))
    p.poly(pts, base)
    tops = [None] * w
    bots = [None] * w
    for x in range(w):
        col = [y for y in range(h) if p.px[y][x] is not None]
        if col:
            tops[x], bots[x] = col[0], col[-1]
    # lit top plane with a jagged edge
    jag = 0
    for x in range(w):
        if tops[x] is None:
            continue
        if random.random() < .3:
            jag += random.choice((-1, 1))
        jag = max(-2, min(2, jag))
        depth = max(2, int(h * .22) + jag)
        for y in range(tops[x], min(bots[x], tops[x] + depth) + 1):
            p.set(x, y, light if y < tops[x] + depth else mix(light, base, .5))
    # dark belly
    for x in range(w):
        if bots[x] is None:
            continue
        depth = max(2, int(h * .18))
        for y in range(max(tops[x], bots[x] - depth), bots[x] + 1):
            p.set(x, y, dark if y > bots[x] - depth + 1 else mix(dark, base, .4))
    # cracks
    for _ in range(max(2, w // 18)):
        x = random.randint(2, w - 3)
        if tops[x] is None:
            continue
        y = tops[x] + int(h * .2)
        ln = random.randint(3, max(4, h // 4))
        for k in range(ln):
            p.set(x + random.choice((0, 0, 1)), y + k, dark)
    if mossy:
        for _ in range(int(w * h / 55)):
            x = int(random.uniform(1, w - 2)); y = int(random.uniform(1, h - 2))
            c = p.get(x, y)
            if c in (light, mix(light, base, .5)):
                p.set(x, y, mossy)
                if random.random() < .4:
                    p.set(x, y + 1, mossy)
    p.outline(mix(dark, '#000000', .5))
    return p


def bg_rock0(): return rock(75, 59, 1, '#2b3a47', '#3f5567', '#1a2530', '#2f6b5a')
def bg_rock1(): return rock(59, 46, 2, '#2b3a47', '#3f5567', '#1a2530', '#2f6b5a')
def bg_rock2(): return rock(48, 38, 3, '#2b3a47', '#3f5567', '#1a2530', '#2f6b5a')
def bg_rock3(): return rock(39, 32, 4, '#28323d', '#3b4d5c', '#151d26', '#2f6b5a')
def bg_rock4(): return rock(29, 23, 5, '#28323d', '#3b4d5c', '#151d26', None)
def bg_rock5(): return rock(17, 14, 6, '#28323d', '#3b4d5c', '#151d26', None)
def bg_rock_g0(): return rock(60, 48, 7, '#25423c', '#366056', '#122420', '#57b07c')
def bg_rock_g1(): return rock(42, 34, 8, '#25423c', '#366056', '#122420', '#57b07c')
def bg_rock_g2(): return rock(28, 22, 9, '#25423c', '#366056', '#122420', None)
def bg_rock_g3(): return rock(14, 12, 10, '#25423c', '#366056', '#122420', None)


def kelp(w, h, seed):
    random.seed(seed)
    p = Pix(w, h)
    strands = 3
    for s in range(strands):
        x0 = 2 + s * (w - 5) / max(1, strands - 1)
        for y in range(h - 1, -1, -1):
            off = math.sin((h - y) * .22 + s * 1.7) * 2
            x = int(round(x0 + off))
            p.set(x, y, '#2f7d5b')
            p.set(x + 1, y, '#57b07c')
            if (h - y) % 6 == 0:
                p.set(x - 1, y, '#2f7d5b')
    p.outline(dk('#2f7d5b', .55))
    return p


def bg_kelp0(): return kelp(17, 46, 21)
def bg_kelp1(): return kelp(17, 60, 22)
def bg_kelp2(): return kelp(17, 37, 23)


def bg_coral0():
    p = Pix(22, 20); random.seed(31)
    # trunk + branches
    p.rect(10, 8, 12, 19, '#8a2f4f')
    p.rect(11, 8, 11, 19, '#c2557f')
    for (x0, y0, x1, y1) in ((10, 10, 4, 4), (10, 12, 17, 5), (10, 7, 6, 1), (10, 9, 15, 0)):
        p.line(x0, y0, x1, y1, '#8a2f4f')
        p.line(x0, y0 - 1, x1, y1, '#f08aa8')
        p.set(x1, y1, '#ffd0e0')
    p.line(6, 19, 17, 19, '#5a1f35')
    p.outline(dk('#8a2f4f', .6))
    return p


def bg_vent():
    p = Pix(26, 48); random.seed(41)
    # chimney
    p.rect(6, 14, 19, 47, '#2b3a47')
    p.rect(7, 14, 18, 46, '#3b5060')
    p.rect(8, 14, 17, 46, '#28323d')
    p.line(8, 15, 17, 15, '#4b6a7d')
    # mouth
    p.rect(8, 12, 17, 14, '#c9431a')
    p.rect(9, 12, 16, 12, '#ff8a3c')
    p.rect(10, 11, 15, 11, '#ffd479')
    # crust
    for x in range(4, 22, 3):
        p.set(x, 16, '#2f6b5a')
        p.set(x + 1, 17, '#57b07c')
    p.outline(dk('#151d26', .3))
    return p


def big_text(p, x, y, s, c):
    for i, ch in enumerate(s):
        pass


def bg_ruin0():
    p = Pix(45, 60); random.seed(51)
    # broken colonnade
    for i, (x0, h0) in enumerate(((2, 34), (14, 22), (26, 40), (36, 16))):
        p.rect(x0, 60 - h0, x0 + 6, 59, '#3b5563')
        p.rect(x0 + 1, 60 - h0, x0 + 5, 59, '#4d6c7c')
        p.line(x0 + 1, 60 - h0, x0 + 5, 60 - h0, '#6e8f9c')
        for y in range(60 - h0 + 4, 59, 6):
            p.line(x0, y, x0 + 6, y, '#2a3d47')
        # broken top (staggered)
        p.rect(x0, 60 - h0 - 2, x0 + 3, 60 - h0 - 1, '#3b5563')
    # rubble
    for _ in range(10):
        x = random.randint(0, 42); y = random.randint(52, 59)
        p.set(x, y, '#4d6c7c'); p.set(x + 1, y, '#3b5563')
    # base slab
    p.rect(0, 56, 44, 59, '#2a3d47')
    p.line(0, 56, 44, 56, '#4d6c7c')
    p.outline(dk('#1b2a33', .4))
    return p


def bg_dome():
    p = Pix(55, 30); random.seed(61)
    # half dome
    pts = [(2 + i, 29 - 18 * math.sin(i / 51 * math.pi)) for i in range(0, 52)]
    p.poly(pts + [(53, 29), (1, 29)], '#334a58')
    # ribs
    for i in range(1, 5):
        a = math.pi * i / 5
        p.line(27, 29, 27 + math.cos(a) * 25, 29 - math.sin(a) * 17, '#4d6c7c')
    p.ring(27, 29, 25, 17, '#4d6c7c')
    # broken window
    p.rect(22, 16, 32, 22, '#16242c')
    p.rect(23, 17, 31, 21, '#2f7d7b')
    p.set(25, 18, '#7ef0c4'); p.set(29, 20, '#7ef0c4')
    # crumbled edge
    for x in range(2, 54, 5):
        p.set(x, 28, '#1b2a33')
    p.outline(dk('#1b2a33', .3))
    return p


def bg_jelly():
    p = Pix(14, 17)
    p.ellipse(6, 5, 6, 4, '#3a2a4d')
    p.ellipse(6, 5, 5, 3, '#6a4a8a')
    p.ellipse(6, 4, 3, 2, '#c88ae0')
    p.set(5, 3, '#f0d0ff')
    for x, ln in ((2, 9), (5, 11), (8, 10), (11, 8)):
        for y in range(ln):
            p.set(x + int(math.sin(y * .8 + x) * .8), 8 + y, '#8a6aa8')
    p.outline(dk('#2a1a3d', .4))
    return p


def fish(kind):
    p = Pix(8, 4)
    cols = ['#4a6a7a', '#3a5a6a', '#6a8a9a'][kind]
    p.rect(1, 1, 5, 2, cols)
    p.set(6, 1, cols); p.set(6, 2, cols)
    p.poly([(6, 1), (7, 0), (7, 3), (6, 2)], dk(cols, .3))
    p.set(2, 1, '#cfefff')
    return p


def bg_fish0(): return fish(0)
def bg_fish1(): return fish(1)
def bg_fish2(): return fish(2)


# ---------------------------------------------------------------- UI chrome
def ui_plate():
    p = Pix(120, 40)
    # dark tech band with cyan circuit lines
    p.rect(0, 0, 119, 39, '#08151f')
    for y in (6, 20, 33):
        p.line(0, y, 119, y, '#0f2836')
    for x in range(0, 120, 8):
        p.line(x, 0, x, 39, '#0b1f2b')
    random.seed(71)
    for _ in range(26):
        x = random.randint(0, 114); y = random.choice((6, 20, 33))
        ln = random.randint(3, 9)
        p.line(x, y, min(119, x + ln), y, '#1b4b60')
        p.set(min(119, x + ln), y, '#2f7f9b')
    p.line(0, 39, 119, 39, '#12303f')
    return p


def ui_btn():
    p = Pix(100, 32)
    p.rect(0, 0, 99, 31, '#0b2230')
    p.rect(1, 1, 98, 30, '#0f3244')
    p.line(1, 1, 98, 1, '#2f7f9b')
    p.line(1, 30, 98, 30, '#08151f')
    for x in range(4, 96, 6):
        p.set(x, 28, '#12303f')
    return p


def ui_reticle():
    p = Pix(20, 20); c = 9
    for a in (0, 90, 180, 270):
        rad = math.radians(a)
        p.line(c + math.cos(rad) * 3, c + math.sin(rad) * 3, c + math.cos(rad) * 8, c + math.sin(rad) * 8, '#ffffff')
    p.ring(c + .5, c + .5, 3, 3, '#6fe9ff')
    p.set(c, c, '#ffffff')
    return p
