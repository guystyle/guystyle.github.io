"""Panthalassa pixel-art sprites — hull shading helpers (v2)."""
import math
from pxl import Pix, hx, mix, lt, dk

PAL = {
    'e_hull': '#6d879b', 'e_hull_l': '#a7c3d4', 'e_hull_d': '#3d5165', 'e_deck': '#8aa3b6',
    'e_trim': '#ff9f45', 'e_glass': '#9ff4ff', 'e_engine': '#5fe6ff', 'e_gun': '#c9dce8',
    'a_flesh': '#8a5cbb', 'a_flesh_l': '#c795f0', 'a_flesh_d': '#46256e', 'a_shell': '#a678d4',
    'a_bio': '#b8ff9f', 'a_core': '#ffd479', 'a_fin': '#d877e0', 'a_dark': '#301a4d',
    'p_rust': '#9a5e2f', 'p_rust_l': '#e0a05f', 'p_rust_d': '#472612', 'p_plate': '#b87a45',
    'p_orange': '#ff8a3c', 'p_glass': '#ffcf7a', 'p_dark': '#2b1a10',
    'g_stone': '#42666a', 'g_stone_l': '#7ba7a2', 'g_stone_d': '#253c40', 'g_rune': '#7ef0c4',
    'rock': '#2b3a47', 'rock_l': '#486070', 'rock_d': '#121c25', 'moss': '#2f6b5a',
    'kelp': '#2f7d5b', 'kelp_l': '#57b07c', 'coral': '#c2557f', 'coral_l': '#f08aa8',
    'ruin': '#3b5563', 'ruin_l': '#6e8f9c', 'ruin_d': '#1b2a33',
    'OUT': '#0a0f16',
}

EARTH = dict(hull=PAL['e_hull'], hull_l=PAL['e_hull_l'], hull_d=PAL['e_hull_d'], deck=PAL['e_deck'],
             trim=PAL['e_trim'], glass=PAL['e_glass'], engine=PAL['e_engine'], gun=PAL['e_gun'],
             dark=PAL['OUT'], fin=PAL['e_hull_d'])
ATL = dict(hull=PAL['a_flesh'], hull_l=PAL['a_flesh_l'], hull_d=PAL['a_flesh_d'], deck=PAL['a_shell'],
           trim=PAL['a_fin'], glass=PAL['a_bio'], engine=PAL['a_core'], gun=PAL['a_flesh_l'],
           dark=PAL['a_dark'], fin=PAL['a_fin'])
PIR = dict(hull=PAL['p_rust'], hull_l=PAL['p_rust_l'], hull_d=PAL['p_rust_d'], deck=PAL['p_plate'],
           trim=PAL['p_orange'], glass=PAL['p_glass'], engine=PAL['p_orange'], gun=PAL['p_rust_l'],
           dark=PAL['p_dark'], fin=PAL['p_rust_d'])
ANC = dict(hull=PAL['g_stone'], hull_l=PAL['g_stone_l'], hull_d=PAL['g_stone_d'], deck=PAL['g_stone'],
           trim=PAL['g_rune'], glass=PAL['g_rune'], engine=PAL['g_rune'], gun=PAL['g_stone_l'],
           dark=PAL['OUT'], fin=PAL['g_stone_d'])


def band(p, prof, cy, lo, hi, c):
    """fill the band of the hull between fractional heights lo..hi (of half-height)"""
    pts = [(x, cy - h * hi) for x, h in prof] + [(x, cy - h * lo) for x, h in reversed(prof)]
    p.poly(pts, c)


def belly(p, prof, cy, k0, k1, c):
    pts = [(x, cy + h * k0) for x, h in prof] + [(x, cy + h * k1) for x, h in reversed(prof)]
    p.poly(pts, c)


def hull3(p, prof, cy, base, light=None, dark=None, rim=None, belly_k=.55):
    """prof: [(x, half_height)] left->right along the ship's length.
    Splits the silhouette into light band (top), base, dark belly."""
    if light:
        pts = [(x, cy - h) for x, h in prof] + [(x, cy - h * max(.35, 1 - .45)) for x, h in reversed(prof)]
        p.poly(pts, base)
    else:
        pts = [(x, cy - h) for x, h in prof] + [(x, cy + h) for x, h in reversed(prof)]
        p.poly(pts, base)
    if belly and dark:
        belly(p, prof, cy, belly_k, 1.0, dark)
    if light:
        # upper highlight band follows the contour
        band(p, prof, cy, -1.0, -.72, light)
    if rim:
        # 1px rim light along the very top edge
        for x, h in prof:
            p.set(x, round(cy - h), rim)


def turret(p, x, y, r, base, top, barrel_len, barrel_c, facing=1):
    p.rect(x, y + r, x + barrel_len * facing if facing > 0 else x - barrel_len, y + r, barrel_c)
    p.ellipse(x, y, r, r, base)
    p.ellipse(x, y, max(1, r - 2), max(1, r - 2), top)


def engine_block(p, x, y, w, h, hull_c, glow):
    p.rect(x, y, x + w, y + h, hull_c)
    p.rect(x + 1, y + 1, x + w - 1, y + h - 1, dk(hull_c, .4))
    for yy in range(y + 1, y + h, 2):
        p.set(x + 1, yy, glow)
        p.set(x + 2, yy, lt(glow, .5))


def win_row(p, x0, x1, y, c, step=2):
    for x in range(x0, x1 + 1, step):
        p.set(x, y, c)


# ---------------------------------------------------------------- players
def ship_tonatiuh(w=63, h=41):
    p = Pix(w, h); cy = h // 2; E = EARTH
    # profile: blunt stern, long armoured mid, sharp prow
    prof = [(2, 5), (4, 7), (7, 10), (12, 12), (20, 12.5), (28, 12.5), (34, 12), (40, 10.5),
            (46, 9), (51, 7), (55, 5), (58, 3), (60, 1.6), (61, .6)]
    hull3(p, prof, cy, E['hull'], E['hull_l'], E['hull_d'], rim=lt(E['hull_l'], .25))
    # darker deck stripe down the centre
    p.rect(10, cy - 3, 52, cy + 3, E['deck'])
    p.line(10, cy - 3, 52, cy - 3, lt(E['deck'], .3))
    p.line(10, cy + 3, 52, cy + 3, dk(E['deck'], .3))
    for x in range(12, 52, 5):
        p.line(x, cy - 3, x, cy + 3, dk(E['deck'], .25))
    # stern engines
    p.rect(1, cy - 5, 4, cy + 5, E['hull_d'])
    for yy in (-4, 0, 4):
        p.rect(1, cy + yy - 1, 2, cy + yy + 1, E['engine'])
        p.set(1, cy + yy, lt(E['engine'], .5))
    # side pods
    for sx in (17, 30):
        p.rect(sx, cy - 17, sx + 6, cy - 10, E['hull_d'])
        p.rect(sx, cy - 16, sx + 5, cy - 11, E['deck'])
        p.line(sx, cy - 16, sx + 5, cy - 16, lt(E['deck'], .35))
        p.set(sx + 2, cy - 14, E['glass'])
        p.rect(sx, cy + 10, sx + 6, cy + 17, E['hull_d'])
        p.rect(sx, cy + 11, sx + 5, cy + 16, E['deck'])
        p.set(sx + 2, cy + 14, E['glass'])
    # bridge
    p.rect(27, cy - 17, 38, cy - 12, E['deck'])
    p.rect(27, cy - 17, 38, cy - 17, lt(E['deck'], .4))
    p.rect(30, cy - 20, 35, cy - 17, E['deck'])
    p.line(30, cy - 20, 35, cy - 20, lt(E['deck'], .45))
    win_row(p, 31, 34, cy - 19, E['glass'], 1)
    win_row(p, 28, 37, cy - 15, E['glass'], 2)
    p.rect(36, cy - 23, 37, cy - 20, E['hull_d'])
    p.set(36, cy - 24, E['trim'])
    p.rect(15, cy - 17, 23, cy - 13, E['deck'])
    p.line(15, cy - 17, 23, cy - 17, lt(E['deck'], .35))
    win_row(p, 16, 22, cy - 15, E['glass'], 2)
    # AA turrets
    for x in (12, 42):
        p.ellipse(x, cy - 14, 3, 3, E['hull_d'])
        p.ellipse(x, cy - 15, 2, 2, E['gun'])
    # bow railgun
    p.rect(52, cy - 2, 62, cy + 2, E['hull_d'])
    p.rect(53, cy - 1, 62, cy + 1, E['gun'])
    p.rect(53, cy, 62, cy, lt(E['gun'], .55))
    p.set(62, cy, '#ffffff')
    p.line(52, cy - 3, 58, cy - 3, E['trim'])
    p.line(52, cy + 3, 58, cy + 3, E['trim'])
    # portholes
    for x in range(11, 51, 6):
        p.set(x, cy + 7, E['glass'])
    p.outline(PAL['OUT'])
    return p


def ship_prophet(w=61, h=44):
    p = Pix(w, h); cy = h // 2; A = ATL
    # tentacle tail
    for i, yy in enumerate((-10, -5, 0, 5, 10)):
        for x in range(3, 26):
            off = math.sin(x * .42 + i * 1.3) * 2.4 * (x / 26)
            p.set(x, round(cy + yy + off), A['hull_d'])
            p.set(x, round(cy + yy + off) - 1, A['hull'])
    prof = [(6, 8), (10, 13), (16, 16), (24, 18), (31, 18), (38, 16.5), (44, 13), (50, 9), (55, 5), (58, 2)]
    hull3(p, prof, cy, A['hull'], A['hull_l'], A['hull_d'], rim=lt(A['hull_l'], .2), belly_k=.5)
    # carapace ridges (sparse, angled)
    for x, r in ((18, 15), (27, 17), (36, 15)):
        p.line(x, cy - r, x + 3, cy, dk(A['hull'], .3))
        p.line(x, cy + r, x + 3, cy, dk(A['hull'], .3))
    # dorsal / ventral fins
    p.poly([(20, cy - 14), (28, cy - 23), (36, cy - 21), (40, cy - 14)], A['fin'])
    p.poly([(21, cy - 14), (28, cy - 21), (35, cy - 19), (38, cy - 14)], dk(A['fin'], .28))
    p.poly([(20, cy + 14), (28, cy + 23), (36, cy + 21), (40, cy + 14)], A['fin'])
    p.poly([(21, cy + 14), (28, cy + 21), (35, cy + 19), (38, cy + 14)], dk(A['fin'], .28))
    for x in range(22, 38, 3):
        p.line(x, cy - 15, x + 1, cy - 20, lt(A['fin'], .30))
        p.line(x, cy + 15, x + 1, cy + 20, lt(A['fin'], .30))
    # core eye
    p.ellipse(30, cy, 7, 7, A['hull_d'])
    p.ellipse(30, cy, 5, 5, A['engine'])
    p.ellipse(30, cy, 3, 3, '#fff6d0')
    p.set(32, cy - 2, '#ffffff')
    p.ring(30, cy, 8, 8, A['trim'])
    # maw sacs
    for yy in (-8, 8):
        p.ellipse(48, cy + yy, 3, 3, A['hull_d'])
        p.ellipse(48, cy + yy, 2, 2, A['glass'])
    p.poly([(50, cy - 5), (58, cy), (50, cy + 5)], A['hull_d'])
    p.poly([(52, cy - 2), (57, cy), (52, cy + 2)], A['glass'])
    # bio lights
    for (bx, by) in ((16, -9), (22, -12), (34, -11), (40, -7), (24, 9), (36, 9)):
        p.set(bx, cy + by, A['glass']); p.set(bx + 1, cy + by, A['glass'])
    p.outline(PAL['a_dark'])
    return p


# ---------------------------------------------------------------- allies
def ally_scout(w=23, h=16):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 2), (4, 3), (9, 4), (14, 3.4), (18, 2), (21, .8)]
    hull3(p, prof, cy, E['hull'], E['hull_l'], E['hull_d'], rim=lt(E['hull_l'], .3))
    p.rect(2, cy - 1, 3, cy + 1, E['engine'])
    p.set(2, cy, '#ffffff')
    p.rect(8, cy - 2, 12, cy + 2, E['deck'])
    p.line(8, cy - 2, 12, cy - 2, lt(E['deck'], .35))
    p.rect(13, cy - 1, 15, cy + 1, E['hull_d'])
    p.set(14, cy, E['glass'])
    p.line(16, cy, 20, cy, E['gun'])
    p.rect(14, cy - 4, 16, cy - 2, E['trim'])
    p.rect(14, cy + 2, 16, cy + 4, E['trim'])
    p.outline(PAL['OUT'])
    return p


def ally_destroyer(w=39, h=26):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 4), (5, 6), (12, 8), (20, 8.5), (27, 7.5), (32, 5.5), (36, 3), (38, 1)]
    hull3(p, prof, cy, E['hull'], E['hull_l'], E['hull_d'], rim=lt(E['hull_l'], .3))
    p.rect(4, cy - 4, 34, cy + 4, E['deck'])
    p.line(4, cy - 4, 34, cy - 4, lt(E['deck'], .3))
    p.line(4, cy + 4, 34, cy + 4, dk(E['deck'], .25))
    for x in (12, 20, 28):
        p.line(x, cy - 4, x, cy + 4, dk(E['deck'], .2))
    # engine
    p.rect(1, cy - 3, 3, cy + 3, E['hull_d'])
    p.rect(1, cy - 2, 2, cy + 2, E['engine'])
    p.set(1, cy, '#ffffff')
    # bow turret
    p.ellipse(24, cy - 5, 3, 3, E['hull_d'])
    p.ellipse(24, cy - 6, 2, 2, E['gun'])
    p.rect(26, cy - 6, 33, cy - 5, E['gun'])
    p.set(33, cy - 6, '#ffffff')
    # AA
    p.rect(14, cy - 8, 18, cy - 6, E['deck'])
    p.rect(15, cy - 9, 16, cy - 8, E['hull_d'])
    p.set(8, cy - 6, E['glass'])
    win_row(p, 6, 12, cy + 1, E['glass'], 3)
    p.outline(PAL['OUT'])
    return p


def ally_lancer(w=34, h=15):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 2), (5, 3), (11, 4), (19, 3.4), (25, 2), (29, 1)]
    hull3(p, prof, cy, E['hull'], E['hull_l'], E['hull_d'], rim=lt(E['hull_l'], .3))
    p.rect(2, cy - 2, 4, cy + 2, E['engine'])
    p.set(2, cy, '#ffffff')
    p.rect(8, cy - 3, 20, cy + 3, E['deck'])
    p.line(8, cy - 3, 20, cy - 3, lt(E['deck'], .3))
    p.rect(19, cy - 1, 33, cy + 1, E['gun'])
    p.rect(19, cy, 33, cy, '#ffffff')
    p.rect(30, cy - 1, 33, cy + 1, E['trim'])
    p.set(33, cy, '#ffffff')
    p.rect(10, cy - 5, 16, cy - 3, E['hull_d'])
    p.rect(10, cy + 3, 16, cy + 5, E['hull_d'])
    p.outline(PAL['OUT'])
    return p


def ally_tender(w=29, h=22):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 3), (5, 6), (10, 8), (18, 8), (23, 6), (26, 3.5), (28, 1.5)]
    hull3(p, prof, cy, E['hull'], E['hull_l'], E['hull_d'], rim=lt(E['hull_l'], .3))
    p.rect(1, cy - 3, 4, cy + 3, E['hull_d'])
    p.rect(2, cy - 2, 3, cy + 2, E['engine'])
    p.ring(14, cy, 8, 8, E['deck'])
    p.rect(12, cy - 5, 15, cy + 5, '#dffcff')
    p.rect(9, cy - 1, 18, cy + 1, '#dffcff')
    p.rect(13, cy - 4, 14, cy + 4, E['engine'])
    p.rect(10, cy, 17, cy, E['engine'])
    p.rect(20, cy - 4, 24, cy - 2, E['deck'])
    p.rect(20, cy + 2, 24, cy + 4, E['deck'])
    p.set(24, cy - 3, E['glass']); p.set(24, cy + 3, E['glass'])
    p.outline(PAL['OUT'])
    return p


# ---------------------------------------------------------------- pirates
def e_drone(w=16, h=16):
    p = Pix(w, h); cy = h // 2; P = PIR
    for a in (0.5, 2.6, 4.0, 5.4):
        p.line(8 + math.cos(a) * 4, cy + math.sin(a) * 4, 8 + math.cos(a) * 7, cy + math.sin(a) * 7, P['trim'])
    p.ellipse(8, cy, 5, 5, P['hull_d'])
    p.ellipse(8, cy, 4, 4, P['hull'])
    p.poly([(6, cy - 4), (11, cy - 2), (11, cy + 1), (6, cy + 4)], P['hull_l'])
    p.ellipse(9, cy, 2, 2, P['hull_d'])
    p.set(10, cy - 1, P['glass'])
    p.outline(PAL['p_dark'])
    return p


def e_swarm(w=16, h=16):
    p = Pix(w, h); cy = h // 2; P = PIR
    p.poly([(1, cy), (6, cy - 3), (12, cy - 2), (15, cy), (12, cy + 2), (6, cy + 3)], P['hull'])
    p.poly([(2, cy - 1), (7, cy - 2), (13, cy - 1), (13, cy + 1), (7, cy + 2), (2, cy + 1)], P['hull_l'])
    p.poly([(3, cy - 2), (6, cy - 6), (8, cy - 3)], P['trim'])
    p.poly([(3, cy + 2), (6, cy + 6), (8, cy + 3)], P['trim'])
    p.set(6, cy, P['glass']); p.set(7, cy, P['glass'])
    p.outline(PAL['p_dark'])
    return p


def e_drone_rust(w=16, h=16):
    p = Pix(w, h); cy = h // 2; P = PIR
    p.ellipse(8, cy, 5, 5, P['hull_d'])
    p.ellipse(8, cy, 4, 4, P['hull'])
    p.rect(5, cy - 4, 9, cy - 2, P['hull_l'])
    p.rect(6, cy + 1, 11, cy + 3, P['deck'])
    p.line(6, cy + 1, 11, cy + 1, lt(P['deck'], .3))
    p.set(10, cy - 1, P['glass']); p.set(11, cy, P['glass'])
    p.rect(2, cy - 1, 3, cy + 1, P['hull_d'])
    p.set(1, cy, P['trim'])
    p.outline(PAL['p_dark'])
    return p


def e_interceptor(w=29, h=21):
    p = Pix(w, h); cy = h // 2; P = PIR
    # swept wings
    p.poly([(6, cy - 4), (18, cy - 10), (22, cy - 9), (15, cy - 3)], P['hull_d'])
    p.poly([(6, cy + 4), (18, cy + 10), (22, cy + 9), (15, cy + 3)], P['hull_d'])
    p.line(8, cy - 4, 18, cy - 9, P['trim'])
    p.line(8, cy + 4, 18, cy + 9, P['trim'])
    prof = [(1, 2), (5, 3.4), (11, 4.4), (18, 4), (23, 2.6), (27, 1)]
    hull3(p, prof, cy, P['hull'], P['hull_l'], P['hull_d'], rim=lt(P['hull_l'], .25))
    p.rect(1, cy - 2, 3, cy + 2, P['trim'])
    p.set(1, cy, '#ffe9c0')
    p.poly([(18, cy - 2), (24, cy), (18, cy + 2)], P['glass'])
    p.set(21, cy, '#fff6d8')
    p.line(6, cy, 16, cy, dk(P['hull'], .25))
    p.outline(PAL['p_dark'])
    return p


def e_gunship(w=46, h=33):
    p = Pix(w, h); cy = h // 2; P = PIR
    prof = [(2, 8), (6, 11), (12, 12.5), (24, 13), (32, 12), (38, 10), (42, 7), (45, 4)]
    hull3(p, prof, cy, P['hull'], P['hull_l'], P['hull_d'], rim=lt(P['hull_l'], .22), belly_k=.5)
    # armoured deck
    p.rect(8, cy - 6, 36, cy + 6, P['deck'])
    p.line(8, cy - 6, 36, cy - 6, lt(P['deck'], .28))
    p.line(8, cy + 6, 36, cy + 6, dk(P['deck'], .3))
    for x in range(12, 36, 5):
        p.line(x, cy - 6, x, cy + 6, dk(P['deck'], .22))
    # forward twin cannons
    for yy in (-9, 9):
        p.rect(22, cy + yy - 1, 42, cy + yy + 1, P['hull_d'])
        p.rect(38, cy + yy - 1, 42, cy + yy + 1, P['hull_l'])
        p.set(42, cy + yy, '#ffe0a8')
        p.rect(28, cy + yy - 2, 30, cy + yy + 2, P['hull_d'])
    # cockpit
    p.ellipse(14, cy, 5, 4, P['hull_d'])
    p.ellipse(14, cy, 3, 2, P['glass'])
    p.set(15, cy - 1, '#fff6d0')
    # engines
    p.rect(1, cy - 5, 4, cy - 1, P['hull_d'])
    p.rect(1, cy + 1, 4, cy + 5, P['hull_d'])
    p.rect(1, cy - 4, 2, cy - 2, P['trim'])
    p.rect(1, cy + 2, 2, cy + 4, P['trim'])
    p.outline(PAL['p_dark'])
    return p


def e_raider(w=61, h=40):
    p = Pix(w, h); cy = h // 2; P = PIR
    prof = [(2, 7), (8, 10), (14, 13), (24, 15), (34, 15.5), (42, 14), (48, 11), (53, 7), (57, 3.5)]
    hull3(p, prof, cy, P['hull'], P['hull_l'], P['hull_d'], rim=lt(P['hull_l'], .2), belly_k=.5)
    # jagged bow ram
    p.poly([(46, cy - 10), (60, cy - 2), (60, cy + 2), (46, cy + 10)], P['deck'])
    p.poly([(49, cy - 6), (58, cy - 1), (58, cy + 1), (49, cy + 6)], P['hull_d'])
    p.set(56, cy - 2, P['glass']); p.set(56, cy + 2, P['glass'])
    p.rect(58, cy, 60, cy, P['trim'])
    # spine structure
    p.poly([(18, cy - 9), (34, cy - 15), (44, cy - 10), (44, cy + 10), (34, cy + 15), (18, cy + 9)], P['hull_d'])
    p.poly([(21, cy - 6), (34, cy - 11), (41, cy - 7), (41, cy + 7), (34, cy + 11), (21, cy + 6)], P['deck'])
    win_row(p, 26, 38, cy - 4, P['glass'], 3)
    win_row(p, 26, 38, cy + 4, P['glass'], 3)
    # broadside guns
    for yy in (-13, 13):
        for x in (20, 30, 40):
            p.rect(x, cy + yy - 1, x + 5, cy + yy, P['hull_l'])
            p.set(x + 5, cy + yy, P['trim'])
    # engine bank
    p.rect(2, cy - 5, 6, cy + 5, P['hull_d'])
    for yy in (-4, 0, 4):
        p.rect(2, cy + yy - 1, 3, cy + yy, P['trim'])
        p.set(2, cy + yy, '#ffe0a8')
    # hull plating seams
    for x in range(12, 44, 7):
        p.line(x, cy - prof[min(range(len(prof)), key=lambda i: abs(prof[i][0] - x))][1] + 2, x, cy + 6, dk(P['hull'], .22))
    p.outline(PAL['p_dark'])
    return p


# ---------------------------------------------------------------- atlantis enemies
def e_bio_drone(w=20, h=20):
    p = Pix(w, h); cy = h // 2; A = ATL
    for a in (0.6, 2.3, 4.0, 5.5):
        p.line(10 + math.cos(a) * 6, cy + math.sin(a) * 6, 10 + math.cos(a) * 9, cy + math.sin(a) * 9, A['fin'])
    p.ellipse(10, cy, 6, 6, A['hull_d'])
    p.ellipse(10, cy, 5, 5, A['hull'])
    p.poly([(7, cy - 4), (13, cy - 2), (13, cy + 1), (7, cy + 4)], A['hull_l'])
    p.ring(10, cy, 6, 6, A['fin'])
    p.ellipse(11, cy, 2, 2, A['engine'])
    p.set(11, cy, '#fff2c8')
    p.set(7, cy - 3, A['glass']); p.set(8, cy + 3, A['glass'])
    p.outline(PAL['a_dark'])
    return p


def e_bio_stinger(w=31, h=25):
    p = Pix(w, h); cy = h // 2; A = ATL
    p.poly([(9, cy - 8), (15, cy - 13), (19, cy - 7)], A['fin'])
    p.poly([(9, cy + 8), (15, cy + 13), (19, cy + 7)], A['fin'])
    p.poly([(20, cy - 3), (30, cy - 1), (20, cy + 3)], A['hull_d'])
    p.poly([(22, cy - 1), (29, cy), (22, cy + 1)], A['glass'])
    prof = [(1, 3), (5, 6), (11, 8.5), (18, 7.5), (23, 5), (27, 2.5)]
    hull3(p, prof, cy, A['hull'], A['hull_l'], A['hull_d'], rim=lt(A['hull_l'], .2))
    p.ellipse(11, cy, 3, 3, A['hull_d'])
    p.ellipse(11, cy, 2, 2, A['engine'])
    p.set(11, cy, '#fff6d0')
    p.rect(1, cy - 2, 3, cy + 2, A['hull_d'])
    for x in (6, 16, 20):
        p.set(x, cy - 4, A['glass']); p.set(x, cy + 4, A['glass'])
    p.outline(PAL['a_dark'])
    return p


def e_bio_carrier(w=52, h=40):
    p = Pix(w, h); cy = h // 2; A = ATL
    prof = [(3, 8), (9, 14), (17, 17), (27, 18), (36, 16), (43, 12), (48, 7), (51, 3)]
    hull3(p, prof, cy, A['hull'], A['hull_l'], A['hull_d'], rim=lt(A['hull_l'], .2), belly_k=.52)
    # shell segment seams, angled (not rings)
    for x in (16, 24, 33, 41):
        p.line(x, cy - 13, x + 4, cy, dk(A['hull'], .3))
        p.line(x, cy + 13, x + 4, cy, dk(A['hull'], .3))
    # sacs
    for (sx, sy, r) in ((12, -9, 4), (12, 9, 4), (24, -12, 3), (24, 12, 3), (34, -10, 3), (34, 10, 3)):
        p.ellipse(sx, cy + sy, r + 1, r + 1, A['hull_d'])
        p.ellipse(sx, cy + sy, r, r, A['fin'])
        p.ellipse(sx, cy + sy, max(1, r - 2), max(1, r - 2), A['glass'])
    # core
    p.ellipse(22, cy, 5, 5, A['hull_d'])
    p.ellipse(22, cy, 3, 3, A['engine'])
    p.set(22, cy, '#fffbe0')
    # jaw
    p.poly([(42, cy - 8), (51, cy - 2), (51, cy + 2), (42, cy + 8)], A['hull_d'])
    p.poly([(45, cy - 4), (50, cy), (45, cy + 4)], A['glass'])
    # trailing tendrils
    for yy in (-6, 0, 6):
        for x in range(1, 6):
            p.set(x, round(cy + yy + math.sin(x + yy) * 1.2), A['fin'])
    p.outline(PAL['a_dark'])
    return p


def e_guardian(w=32, h=28):
    p = Pix(w, h); cy = h // 2; G = ANC
    p.poly([(3, cy), (7, cy - 9), (16, cy - 11), (25, cy - 8), (29, cy), (25, cy + 8), (16, cy + 11), (7, cy + 9)], G['hull'])
    p.poly([(6, cy), (9, cy - 7), (16, cy - 8), (23, cy - 6), (26, cy), (23, cy + 6), (16, cy + 8), (9, cy + 7)], G['hull_d'])
    p.poly([(6, cy), (9, cy - 7), (16, cy - 8), (23, cy - 6), (26, cy)], G['hull'])
    p.ring(16, cy, 6, 7, G['hull_l'])
    p.ring(16, cy, 4, 5, G['trim'])
    p.ellipse(16, cy, 2, 2, '#eafff6')
    for yy in (-9, 9):
        p.rect(11, cy + yy - 2, 20, cy + yy + 2, G['hull_l'])
        p.set(13, cy + yy, G['trim']); p.set(17, cy + yy, G['trim'])
    p.rect(2, cy - 2, 4, cy + 2, G['hull_l'])
    p.outline(PAL['OUT'])
    return p


# ---------------------------------------------------------------- bosses
def boss_leviathan(w=56, h=42):
    p = Pix(w, h); cy = h // 2; A = ATL
    # tail fin
    for x in range(1, 14):
        r = 2 + (x - 1) * .45
        p.rect(x, cy - int(r), x, cy + int(r), A['hull_d'])
    p.poly([(1, cy - 8), (8, cy - 3), (8, cy + 3), (1, cy + 8)], A['fin'])
    # dorsal spines
    for x in range(16, 42, 6):
        p.poly([(x, cy - 15), (x + 3, cy - 22), (x + 6, cy - 15)], A['fin'])
        p.poly([(x, cy + 15), (x + 3, cy + 22), (x + 6, cy + 15)], A['fin'])
    prof = [(8, 9), (14, 13), (22, 17), (32, 18), (40, 16), (46, 12), (51, 7)]
    hull3(p, prof, cy, A['hull'], A['hull_l'], A['hull_d'], rim=lt(A['hull_l'], .2), belly_k=.5)
    # ribs
    for x in (16, 22, 28, 34, 40):
        p.line(x, cy - 14, x + 3, cy, dk(A['hull'], .28))
        p.line(x, cy + 14, x + 3, cy, dk(A['hull'], .28))
    # maw
    p.poly([(44, cy - 9), (55, cy - 5), (55, cy + 5), (44, cy + 9)], A['hull_d'])
    for i, yy in enumerate((-6, -3, 0, 3, 6)):
        p.poly([(45, cy + yy - 1), (54, cy + yy), (45, cy + yy + 1)], '#f4ffe8')
    p.ellipse(55, cy, 1, 3, '#ff8fb0')
    # eyes
    p.ellipse(36, cy - 5, 4, 4, A['hull_d'])
    p.ellipse(36, cy - 5, 2, 2, A['engine'])
    p.set(37, cy - 6, '#fff')
    p.ellipse(36, cy + 6, 3, 3, A['hull_d'])
    p.ellipse(36, cy + 6, 1, 1, A['glass'])
    for (bx, by) in ((20, -11), (28, 13), (32, -13), (18, 7)):
        p.set(bx, cy + by, A['glass']); p.set(bx + 1, cy + by, A['glass'])
    p.outline(PAL['a_dark'])
    return p


def boss_golem(w=52, h=42):
    p = Pix(w, h); cy = h // 2; G = ANC
    prof = [(4, 8), (9, 14), (17, 18), (27, 19), (35, 17), (42, 12), (47, 6)]
    hull3(p, prof, cy, G['hull'], G['hull_l'], G['hull_d'], rim=lt(G['hull_l'], .25), belly_k=.55)
    # magma cracks
    for (x, y, dx, dy, n) in ((13, -8, 1, 1, 7), (23, 7, 1, -1, 8), (31, -11, 1, 1, 6), (17, 11, 1, 0, 6)):
        for i in range(n):
            p.set(x + dx * i, cy + y + dy * (i % 3), '#ff7a34')
            if i % 2 == 0:
                p.set(x + dx * i, cy + y + dy * (i % 3) + 1, '#ffd479')
    p.ellipse(21, cy, 7, 7, '#3a1a10')
    p.ellipse(21, cy, 5, 5, '#c9431a')
    p.ellipse(21, cy, 3, 3, '#ffb14a')
    p.ellipse(21, cy, 1, 1, '#fff3c4')
    for (px, py, pw, ph) in ((9, -15, 8, 5), (33, -15, 8, 5), (9, 10, 8, 5), (33, 10, 8, 5)):
        p.rect(px, cy + py, px + pw, cy + py + ph, G['hull_l'])
        p.line(px, cy + py, px + pw, cy + py, lt(G['hull_l'], .3))
    for x in (40, 44):
        p.rect(x, cy - 3, x + 2, cy + 3, '#1a0f0a')
        p.set(x + 1, cy, '#ff8a3c')
    p.outline(PAL['OUT'])
    return p


def boss_ancient(w=54, h=48):
    p = Pix(w, h); cy = h // 2; A = ATL
    # halo rings behind
    p.ring(28, cy, 20, 22, dk(A['fin'], .2))
    p.ring(28, cy, 18, 20, A['fin'])
    # crown arms
    for sgn in (-1, 1):
        p.poly([(23, cy + sgn * 15), (33, cy + sgn * 24), (44, cy + sgn * 22), (40, cy + sgn * 15)], A['hull_d'])
        p.line(26, cy + sgn * 16, 40, cy + sgn * 21, A['glass'])
    # tentacles aft
    for i, yy in enumerate((-9, -4, 4, 9)):
        for x in range(4, 20):
            off = math.sin(x * .42 + i) * 2
            p.set(x, round(cy + yy + off), A['hull_d'])
            p.set(x, round(cy + yy + off) + 1, A['hull'])
    prof = [(8, 6), (14, 12), (22, 16), (31, 18), (39, 15), (46, 10), (51, 4)]
    hull3(p, prof, cy, A['hull'], A['hull_l'], A['hull_d'], rim=lt(A['hull_l'], .2), belly_k=.5)
    # temple prow
    p.poly([(38, cy - 11), (53, cy), (38, cy + 11)], A['hull_d'])
    p.poly([(41, cy - 7), (50, cy), (41, cy + 7)], A['hull'])
    # eye
    p.ellipse(28, cy, 8, 8, A['hull_d'])
    p.ellipse(28, cy, 6, 6, A['engine'])
    p.ellipse(28, cy, 3, 3, '#7ef0c4')
    p.ellipse(28, cy, 1, 1, '#ffffff')
    for (bx, by) in ((17, -13), (21, 13), (35, -12), (35, 12)):
        p.set(bx, cy + by, '#bafff0')
    p.outline(PAL['a_dark'])
    return p
