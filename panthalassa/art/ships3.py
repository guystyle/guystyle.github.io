"""Panthalassa pixel-art sprites — v3 (parts-based, elongated silhouettes)."""
import math, random
from pxl import Pix, hx, mix, lt, dk
from ships2 import PAL, EARTH, ATL, PIR, ANC


def core_hull(p, prof, cy, base, rim_l=.28, rim_d=.40):
    """slim tapered core hull from [(x, half_height)]; 1px rim shading"""
    pts = [(x, cy - h) for x, h in prof] + [(x, cy + h) for x, h in reversed(prof)]
    p.poly(pts, base)
    for x, h in prof:
        top = round(cy - h)
        bot = round(cy + h)
        for y in range(top + 1, bot):
            c = p.get(x, y)
            if c is not None:
                p.set(x, top, lt(base, rim_l))
                p.set(x, bot, dk(base, rim_d))
                break
    return p


def block(p, x0, y0, x1, y1, base, light=None, dark=None):
    p.rect(x0, y0, x1, y1, base)
    if light:
        p.line(x0, y0, x1, y0, light)
    if dark:
        p.line(x0, y1, x1, y1, dark)


def pod(p, x0, y0, x1, y1, base, light, dark, slit=None):
    block(p, x0, y0, x1, y1, base, light, dark)
    if slit:
        p.set((x0 + x1) // 2, (y0 + y1) // 2, slit)


# ---------------------------------------------------------------- player
def ship_tonatiuh(w=63, h=41):
    p = Pix(w, h); cy = h // 2; E = EARTH
    # stern block
    block(p, 2, cy - 5, 8, cy + 5, E['hull_d'], lt(E['hull_d'], .3), dk(E['hull_d'], .45))
    for yy in (-4, 0, 4):
        p.rect(2, cy + yy - 1, 3, cy + yy + 1, E['engine'])
        p.set(2, cy + yy, lt(E['engine'], .55))
    # core hull (long + low)
    prof = [(7, 5), (10, 7), (16, 8), (26, 8), (34, 8), (42, 7), (48, 6), (53, 4.5), (57, 3), (60, 1)]
    core_hull(p, prof, cy, E['hull'], .26, .38)
    # armoured belt
    block(p, 12, cy - 5, 50, cy + 5, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    for x in range(15, 50, 6):
        p.line(x, cy - 5, x, cy + 5, dk(E['deck'], .25))
    # bow wedges + railgun
    p.poly([(46, cy - 5), (57, cy - 2), (59, cy), (57, cy + 2), (46, cy + 5)], E['hull'])
    p.line(46, cy - 5, 57, cy - 2, lt(E['hull'], .3))
    p.line(46, cy + 5, 57, cy + 2, dk(E['hull'], .4))
    p.rect(52, cy - 1, 62, cy + 1, E['hull_d'])
    p.rect(53, cy, 62, cy, E['gun'])
    p.set(62, cy, '#ffffff')
    p.line(47, cy - 4, 51, cy - 4, E['trim'])
    p.line(47, cy + 4, 51, cy + 4, E['trim'])
    # side armour pods (top + bottom)
    for (x0, x1) in ((13, 21), (24, 32)):
        pod(p, x0, cy - 11, x1, cy - 6, E['hull_d'], lt(E['hull_d'], .28), dk(E['hull_d'], .4), E['glass'])
        pod(p, x0, cy + 6, x1, cy + 11, E['hull_d'], lt(E['hull_d'], .28), dk(E['hull_d'], .4), E['glass'])
        p.line(x0 + 1, cy - 9, x1 - 1, cy - 9, E['deck'])
        p.line(x0 + 1, cy + 9, x1 - 1, cy + 9, E['deck'])
    # bridge
    block(p, 27, cy - 14, 38, cy - 8, E['deck'], lt(E['deck'], .35), dk(E['deck'], .3))
    block(p, 30, cy - 17, 35, cy - 14, E['deck'], lt(E['deck'], .4), dk(E['deck'], .25))
    for x in range(31, 35):
        p.set(x, cy - 16, E['glass'])
    for x in range(28, 38, 2):
        p.set(x, cy - 12, E['glass'])
    p.rect(34, cy - 20, 35, cy - 17, E['hull_d'])
    p.set(34, cy - 21, E['trim'])
    block(p, 15, cy - 15, 23, cy - 11, E['deck'], lt(E['deck'], .3), dk(E['deck'], .25))
    for x in range(16, 23, 2):
        p.set(x, cy - 13, E['glass'])
    # AA turrets
    for x in (11, 42):
        p.rect(x, cy - 15, x, cy - 13, E['gun'])
        p.ellipse(x, cy - 12, 3, 2, E['hull_d'])
        p.ellipse(x, cy - 13, 2, 1, E['gun'])
    # portholes + keel
    for x in range(12, 50, 6):
        p.set(x, cy + 7, E['glass'])
    p.line(10, cy + 8, 44, cy + 8, dk(E['hull'], .3))
    p.outline(PAL['OUT'])
    return p


def ship_prophet(w=61, h=44):
    p = Pix(w, h); cy = h // 2; A = ATL
    # tentacles
    for i, yy in enumerate((-10, -5, 0, 5, 10)):
        for x in range(2, 24):
            off = math.sin(x * .42 + i * 1.3) * 2.4 * (x / 24)
            p.set(x, round(cy + yy + off), A['hull_d'])
            p.set(x, round(cy + yy + off) - 1, A['hull'])
    # dorsal / ventral fin membranes
    p.poly([(18, cy - 9), (27, cy - 17), (37, cy - 15), (41, cy - 8)], A['fin'])
    p.poly([(19, cy - 9), (27, cy - 15), (36, cy - 14), (39, cy - 8)], dk(A['fin'], .3))
    p.poly([(18, cy + 9), (27, cy + 17), (37, cy + 15), (41, cy + 8)], A['fin'])
    p.poly([(19, cy + 9), (27, cy + 15), (36, cy + 14), (39, cy + 8)], dk(A['fin'], .3))
    for x in range(22, 38, 3):
        p.line(x, cy - 10, x + 1, cy - 14, lt(A['fin'], .28))
        p.line(x, cy + 10, x + 1, cy + 14, lt(A['fin'], .28))
    # organic core hull
    prof = [(5, 6), (10, 8.5), (18, 9.5), (28, 9.5), (38, 8.5), (45, 6.5), (51, 4), (56, 2)]
    core_hull(p, prof, cy, A['hull'], .30, .34)
    # carapace lobes
    for (x0, x1, hh) in ((12, 22, 4), (24, 34, 4), (36, 44, 3)):
        p.poly([(x0, cy - hh - 3), (x1, cy - hh - 4), (x1 + 2, cy - 1), (x0 + 2, cy - 1)], A['deck'])
        p.line(x0, cy - hh - 3, x1, cy - hh - 4, lt(A['deck'], .3))
        p.poly([(x0, cy + hh + 3), (x1, cy + hh + 4), (x1 + 2, cy + 1), (x0 + 2, cy + 1)], A['hull_d'])
    # core eye
    p.ellipse(30, cy, 7, 7, A['hull_d'])
    p.ellipse(30, cy, 5, 5, A['engine'])
    p.ellipse(30, cy, 3, 3, '#fff6d0')
    p.set(32, cy - 2, '#ffffff')
    p.ring(30, cy, 8, 8, A['trim'])
    # maw
    p.poly([(46, cy - 6), (56, cy - 2), (58, cy), (56, cy + 2), (46, cy + 6)], A['hull_d'])
    p.poly([(48, cy - 3), (56, cy), (48, cy + 3)], A['glass'])
    for yy in (-6, 6):
        p.ellipse(44, cy + yy, 3, 3, A['hull_d'])
        p.ellipse(44, cy + yy, 2, 2, A['glass'])
    for (bx, by) in ((14, -8), (20, -10), (36, -9), (40, -6), (22, 9), (34, 8)):
        p.set(bx, cy + by, A['glass']); p.set(bx + 1, cy + by, A['glass'])
    p.outline(PAL['a_dark'])
    return p


# ---------------------------------------------------------------- allies
def ally_scout(w=23, h=16):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 2), (4, 3), (9, 3.4), (14, 3), (18, 1.8), (21, .6)]
    core_hull(p, prof, cy, E['hull'], .3, .35)
    p.rect(2, cy - 1, 3, cy + 1, E['engine']); p.set(2, cy, '#ffffff')
    block(p, 8, cy - 3, 12, cy + 1, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    p.set(13, cy - 1, E['glass'])
    p.line(14, cy, 20, cy, E['gun'])
    p.rect(16, cy - 4, 18, cy - 2, E['trim'])
    p.rect(16, cy + 2, 18, cy + 4, E['trim'])
    p.outline(PAL['OUT'])
    return p


def ally_destroyer(w=39, h=26):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 3), (5, 4.5), (12, 5.5), (22, 5.5), (30, 4.5), (35, 3), (37, 1)]
    core_hull(p, prof, cy, E['hull'], .3, .35)
    block(p, 5, cy - 4, 34, cy + 4, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    for x in (12, 20, 28):
        p.line(x, cy - 4, x, cy + 4, dk(E['deck'], .2))
    p.rect(1, cy - 2, 2, cy + 2, E['engine']); p.set(1, cy, '#ffffff')
    # bow turret
    p.ellipse(23, cy - 6, 3, 3, E['hull_d']); p.ellipse(23, cy - 7, 2, 2, E['gun'])
    p.rect(25, cy - 7, 33, cy - 6, E['gun']); p.set(33, cy - 7, '#ffffff')
    # AA + windows
    block(p, 14, cy - 9, 18, cy - 7, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    p.set(16, cy - 10, E['glass'])
    for x in range(6, 12, 2):
        p.set(x, cy + 1, E['glass'])
    p.outline(PAL['OUT'])
    return p


def ally_lancer(w=34, h=15):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 1.6), (5, 2.6), (11, 3.4), (19, 3), (25, 1.8), (28, .8)]
    core_hull(p, prof, cy, E['hull'], .3, .35)
    p.rect(2, cy - 2, 3, cy + 2, E['engine']); p.set(2, cy, '#ffffff')
    block(p, 8, cy - 3, 20, cy + 3, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    p.rect(19, cy - 1, 32, cy + 1, E['gun'])
    p.rect(19, cy, 32, cy, '#ffffff')
    block(p, 29, cy - 2, 32, cy + 2, E['trim'], lt(E['trim'], .35), dk(E['trim'], .3))
    p.rect(10, cy - 5, 15, cy - 3, E['hull_d'])
    p.rect(10, cy + 3, 15, cy + 5, E['hull_d'])
    p.outline(PAL['OUT'])
    return p


def ally_tender(w=29, h=22):
    p = Pix(w, h); cy = h // 2; E = EARTH
    prof = [(1, 3), (5, 5), (10, 6.5), (18, 6.5), (23, 5), (26, 3)]
    core_hull(p, prof, cy, E['hull'], .3, .35)
    p.rect(1, cy - 2, 3, cy + 2, E['hull_d'])
    p.rect(2, cy - 1, 2, cy + 1, E['engine'])
    p.ring(14, cy, 7, 7, E['deck'])
    p.rect(12, cy - 5, 14, cy + 5, '#dffcff')
    p.rect(9, cy - 1, 17, cy + 1, '#dffcff')
    p.rect(13, cy - 4, 13, cy + 4, E['engine'])
    p.rect(10, cy, 16, cy, E['engine'])
    block(p, 20, cy - 6, 25, cy - 3, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    block(p, 20, cy + 3, 25, cy + 6, E['deck'], lt(E['deck'], .3), dk(E['deck'], .3))
    p.set(24, cy - 5, E['glass']); p.set(24, cy + 5, E['glass'])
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
    p.poly([(5, cy - 3), (16, cy - 9), (20, cy - 8), (13, cy - 2)], P['hull_d'])
    p.poly([(5, cy + 3), (16, cy + 9), (20, cy + 8), (13, cy + 2)], P['hull_d'])
    p.line(7, cy - 3, 17, cy - 8, P['trim'])
    p.line(7, cy + 3, 17, cy + 8, P['trim'])
    prof = [(1, 2), (5, 3), (11, 3.6), (18, 3.2), (23, 2), (27, .8)]
    core_hull(p, prof, cy, P['hull'], .28, .35)
    p.rect(1, cy - 2, 2, cy + 2, P['trim']); p.set(1, cy, '#ffe9c0')
    p.poly([(18, cy - 2), (24, cy), (18, cy + 2)], P['glass'])
    p.set(21, cy, '#fff6d8')
    p.outline(PAL['p_dark'])
    return p


def e_gunship(w=46, h=33):
    p = Pix(w, h); cy = h // 2; P = PIR
    # side armour bulges
    p.poly([(10, cy - 6), (26, cy - 12), (36, cy - 10), (36, cy - 5), (14, cy - 5)], P['hull_d'])
    p.poly([(10, cy + 6), (26, cy + 12), (36, cy + 10), (36, cy + 5), (14, cy + 5)], P['hull_d'])
    p.line(12, cy - 7, 26, cy - 11, P['hull'])
    p.line(12, cy + 7, 26, cy + 11, P['hull'])
    prof = [(2, 5), (6, 7), (12, 8), (24, 8), (32, 7), (38, 5), (43, 2.5)]
    core_hull(p, prof, cy, P['hull'], .26, .36)
    # forward cannons
    for yy in (-7, 7):
        p.rect(22, cy + yy - 1, 43, cy + yy + 1, P['hull_d'])
        p.rect(38, cy + yy - 1, 43, cy + yy + 1, P['hull_l'])
        p.set(43, cy + yy, '#ffe0a8')
    # cockpit
    p.ellipse(13, cy, 5, 4, P['hull_d'])
    p.ellipse(13, cy, 3, 2, P['glass'])
    p.set(14, cy - 1, '#fff6d0')
    # deck ridge
    block(p, 16, cy - 4, 34, cy + 4, P['deck'], lt(P['deck'], .28), dk(P['deck'], .3))
    for x in range(19, 34, 4):
        p.line(x, cy - 4, x, cy + 4, dk(P['deck'], .22))
    # engines
    p.rect(1, cy - 4, 4, cy - 1, P['hull_d'])
    p.rect(1, cy + 1, 4, cy + 4, P['hull_d'])
    p.rect(1, cy - 3, 2, cy - 2, P['trim']); p.rect(1, cy + 2, 2, cy + 3, P['trim'])
    p.outline(PAL['p_dark'])
    return p


def e_raider(w=61, h=40):
    p = Pix(w, h); cy = h // 2; P = PIR
    # jagged armour blades (top/bottom)
    p.poly([(14, cy - 6), (24, cy - 15), (36, cy - 14), (44, cy - 9), (40, cy - 5)], P['hull_d'])
    p.poly([(14, cy + 6), (24, cy + 15), (36, cy + 14), (44, cy + 9), (40, cy + 5)], P['hull_d'])
    p.line(16, cy - 7, 24, cy - 13, P['hull'])
    p.line(16, cy + 7, 24, cy + 13, P['hull'])
    for x, y in ((26, -13), (33, -13), (38, -10)):
        p.set(x, cy + y, P['trim'])
        p.set(x, cy - y, P['trim'])
    prof = [(2, 5), (8, 7), (16, 8), (30, 8), (40, 7.5), (48, 6), (54, 4), (58, 1.5)]
    core_hull(p, prof, cy, P['hull'], .26, .36)
    # ram prow
    p.poly([(50, cy - 6), (60, cy - 2), (61, cy), (60, cy + 2), (50, cy + 6)], P['deck'])
    p.line(50, cy - 6, 60, cy - 2, lt(P['deck'], .3))
    p.line(50, cy + 6, 60, cy + 2, dk(P['deck'], .3))
    p.set(54, cy - 2, P['glass']); p.set(54, cy + 2, P['glass'])
    p.rect(58, cy, 60, cy, P['trim'])
    # command spine
    block(p, 22, cy - 6, 44, cy + 6, P['hull_d'], lt(P['hull_d'], .25), dk(P['hull_d'], .4))
    block(p, 25, cy - 4, 41, cy + 4, P['deck'], lt(P['deck'], .28), dk(P['deck'], .28))
    for x in range(27, 41, 3):
        p.set(x, cy - 2, P['glass']); p.set(x, cy + 2, P['glass'])
    # broadside guns
    for x in (20, 30, 40):
        p.rect(x, cy - 8, x + 4, cy - 7, P['hull_l'])
        p.rect(x, cy + 7, x + 4, cy + 8, P['hull_l'])
        p.set(x + 4, cy - 8, P['trim']); p.set(x + 4, cy + 8, P['trim'])
    # engine bank
    p.rect(2, cy - 5, 6, cy + 5, P['hull_d'])
    for yy in (-3, 0, 3):
        p.rect(2, cy + yy - 1, 3, cy + yy, P['trim'])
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
    p.poly([(9, cy - 6), (15, cy - 12), (19, cy - 5)], A['fin'])
    p.poly([(9, cy + 6), (15, cy + 12), (19, cy + 5)], A['fin'])
    p.poly([(22, cy - 3), (30, cy - 1), (22, cy + 3)], A['hull_d'])
    p.poly([(24, cy - 1), (29, cy), (24, cy + 1)], A['glass'])
    prof = [(1, 3), (5, 5), (11, 6.5), (18, 6), (23, 4), (27, 2)]
    core_hull(p, prof, cy, A['hull'], .3, .32)
    p.ellipse(11, cy, 3, 3, A['hull_d'])
    p.ellipse(11, cy, 2, 2, A['engine'])
    p.set(11, cy, '#fff6d0')
    p.rect(1, cy - 2, 2, cy + 2, A['hull_d'])
    for x in (6, 16, 20):
        p.set(x, cy - 4, A['glass']); p.set(x, cy + 4, A['glass'])
    p.outline(PAL['a_dark'])
    return p


def e_bio_carrier(w=52, h=40):
    p = Pix(w, h); cy = h // 2; A = ATL
    # sacs behind the hull edge
    for (sx, sy, r) in ((12, -10, 4), (12, 10, 4), (24, -13, 3), (24, 13, 3), (34, -11, 3), (34, 11, 3)):
        p.ellipse(sx, cy + sy, r + 1, r + 1, A['hull_d'])
        p.ellipse(sx, cy + sy, r, r, A['fin'])
        p.ellipse(sx, cy + sy, max(1, r - 2), max(1, r - 2), A['glass'])
    prof = [(4, 7), (10, 9), (20, 10), (30, 10), (38, 8.5), (44, 6), (48, 3.5)]
    core_hull(p, prof, cy, A['hull'], .30, .32)
    # segment seams
    for x in (18, 26, 34, 41):
        p.line(x, cy - 8, x + 4, cy, dk(A['hull'], .3))
        p.line(x, cy + 8, x + 4, cy, dk(A['hull'], .3))
    # core + jaw
    p.ellipse(24, cy, 5, 5, A['hull_d'])
    p.ellipse(24, cy, 3, 3, A['engine'])
    p.set(24, cy, '#fffbe0')
    p.poly([(42, cy - 6), (50, cy - 2), (51, cy), (50, cy + 2), (42, cy + 6)], A['hull_d'])
    p.poly([(45, cy - 3), (50, cy), (45, cy + 3)], A['glass'])
    for yy in (-5, 0, 5):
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
    for x in range(1, 14):
        r = 2 + (x - 1) * .45
        p.rect(x, cy - int(r), x, cy + int(r), A['hull_d'])
    p.poly([(1, cy - 8), (9, cy - 3), (9, cy + 3), (1, cy + 8)], A['fin'])
    for x in range(14, 40, 6):
        p.poly([(x, cy - 12), (x + 3, cy - 19), (x + 6, cy - 12)], A['fin'])
        p.poly([(x, cy + 12), (x + 3, cy + 19), (x + 6, cy + 12)], A['fin'])
    prof = [(8, 8), (14, 10), (22, 11.5), (32, 12), (40, 10.5), (46, 8), (51, 4.5)]
    core_hull(p, prof, cy, A['hull'], .30, .34)
    for x in (16, 22, 28, 34, 40):
        p.line(x, cy - 10, x + 3, cy, dk(A['hull'], .28))
        p.line(x, cy + 10, x + 3, cy, dk(A['hull'], .28))
    # maw
    p.poly([(45, cy - 7), (55, cy - 4), (55, cy + 4), (45, cy + 7)], A['hull_d'])
    for yy in (-4, -1, 2, 5):
        p.poly([(46, cy + yy - 1), (54, cy + yy), (46, cy + yy + 1)], '#f4ffe8')
    p.ellipse(55, cy, 1, 3, '#ff8fb0')
    # eyes
    p.ellipse(36, cy - 5, 4, 4, A['hull_d'])
    p.ellipse(36, cy - 5, 2, 2, A['engine'])
    p.set(37, cy - 6, '#fff')
    p.ellipse(36, cy + 6, 3, 3, A['hull_d'])
    p.ellipse(36, cy + 6, 1, 1, A['glass'])
    for (bx, by) in ((20, -8), (28, 8), (32, -8), (18, 5)):
        p.set(bx, cy + by, A['glass']); p.set(bx + 1, cy + by, A['glass'])
    p.outline(PAL['a_dark'])
    return p


def boss_golem(w=52, h=42):
    p = Pix(w, h); cy = h // 2; G = ANC
    # lumpy rock silhouette, faceted (not banded)
    random.seed(11)
    prof = [(4, 7), (8, 12), (14, 15), (22, 17), (30, 17), (37, 15), (43, 11), (48, 5)]
    pts = [(x, cy - hh) for x, hh in prof] + [(x, cy + hh) for x, hh in reversed(prof)]
    p.poly(pts, G['hull'])
    # rock facets
    for (x0, y0, x1, y1, c) in ((10, -10, 24, -4, G['hull_l']), (28, -12, 40, -6, G['hull_l']),
                                (12, 4, 26, 11, G['hull_d']), (30, 6, 42, 12, G['hull_d']),
                                (18, -15, 30, -11, G['hull_l']), (8, 0, 16, 5, G['hull_d'])):
        p.poly([(x0, cy + y0), (x1, cy + y0), (x1 - 3, cy + y1), (x0 + 2, cy + y1)], c)
    # magma cracks
    for (x, y, dx, dy, n) in ((14, -6, 1, 1, 6), (26, 8, 1, -1, 7), (33, -9, 1, 1, 5), (20, 10, 1, 0, 5)):
        for i in range(n):
            p.set(x + dx * i, cy + y + dy * (i % 3), '#ff7a34')
            if i % 2 == 0:
                p.set(x + dx * i, cy + y + dy * (i % 3) + 1, '#ffd479')
    # furnace core
    p.ellipse(22, cy, 7, 6, '#2a140c')
    p.ellipse(22, cy, 5, 4, '#c9431a')
    p.ellipse(22, cy, 3, 2, '#ffb14a')
    p.ellipse(22, cy, 1, 1, '#fff3c4')
    # shoulder plates
    for (px, pw) in ((8, 7), (36, 7)):
        p.rect(px, cy - 13, px + pw, cy - 9, G['hull_l'])
        p.line(px, cy - 13, px + pw, cy - 13, lt(G['hull_l'], .3))
        p.rect(px, cy + 9, px + pw, cy + 13, G['hull_d'])
    p.outline(PAL['OUT'])
    return p


def boss_ancient(w=54, h=48):
    p = Pix(w, h); cy = h // 2; A = ATL
    p.ring(28, cy, 20, 22, dk(A['fin'], .2))
    p.ring(28, cy, 18, 20, A['fin'])
    for sgn in (-1, 1):
        p.poly([(23, cy + sgn * 12), (33, cy + sgn * 21), (44, cy + sgn * 19), (40, cy + sgn * 12)], A['hull_d'])
        p.line(26, cy + sgn * 13, 40, cy + sgn * 18, A['glass'])
    for i, yy in enumerate((-8, -3, 3, 8)):
        for x in range(4, 18):
            off = math.sin(x * .42 + i) * 2
            p.set(x, round(cy + yy + off), A['hull_d'])
            p.set(x, round(cy + yy + off) + 1, A['hull'])
    prof = [(8, 5), (14, 9), (22, 11.5), (31, 12), (39, 10.5), (46, 7), (51, 3)]
    core_hull(p, prof, cy, A['hull'], .30, .32)
    p.poly([(38, cy - 9), (53, cy), (38, cy + 9)], A['hull_d'])
    p.poly([(41, cy - 5), (50, cy), (41, cy + 5)], A['hull'])
    p.ellipse(28, cy, 8, 7, A['hull_d'])
    p.ellipse(28, cy, 6, 5, A['engine'])
    p.ellipse(28, cy, 3, 2, '#7ef0c4')
    p.ellipse(28, cy, 1, 1, '#ffffff')
    for (bx, by) in ((17, -10), (21, 10), (35, -9), (35, 9)):
        p.set(bx, cy + by, '#bafff0')
    p.outline(PAL['a_dark'])
    return p
