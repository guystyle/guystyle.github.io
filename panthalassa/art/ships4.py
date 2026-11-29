"""Panthalassa pixel-art sprites — v4: value structure fix for pirate/ally ships."""
import math
from pxl import Pix, hx, mix, lt, dk
from ships2 import PAL, EARTH, ATL, PIR, ANC
import ships3 as v3


def body(p, prof, cy, dark, mid, light=None, mid_from=-.30):
    """dark silhouette + mid band on the upper half + 1px light rim on top"""
    pts = [(x, cy - h) for x, h in prof] + [(x, cy + h) for x, h in reversed(prof)]
    p.poly(pts, dark)
    # upper mid band
    jpts = [(x, cy - h) for x, h in prof] + [(x, cy - h * mid_from) for x, h in reversed(prof)]
    p.poly(jpts, mid)
    if light:
        for x, h in prof:
            p.set(x, round(cy - h), light)


def bay(p, x0, x1, y0, y1, c):
    p.rect(x0, y0, x1, y1, c)


# ------------------------------------------------------------ pirates
def e_raider(w=61, h=40):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .32), P['hull'], P['hull_l']
    # jagged blades
    p.poly([(12, cy - 5), (22, cy - 15), (34, cy - 14), (44, cy - 8), (38, cy - 4)], dark)
    p.poly([(12, cy + 5), (22, cy + 15), (34, cy + 14), (44, cy + 8), (38, cy + 4)], dark)
    p.poly([(14, cy - 6), (22, cy - 13), (33, cy - 12), (40, cy - 7)], mid)
    p.poly([(14, cy + 6), (22, cy + 13), (33, cy + 12), (40, cy + 7)], dark)
    for x in (20, 27, 34):
        p.set(x, cy - 12, P['trim']); p.set(x + 1, cy - 12, P['trim'])
    # hull
    prof = [(2, 4), (7, 6), (14, 7), (30, 7), (40, 6.5), (48, 5), (55, 3), (59, 1)]
    body(p, prof, cy, dark, mid, lit)
    # broadside gun barrels sticking out
    for x in (18, 27, 36):
        p.rect(x, cy - 9, x + 5, cy - 8, dk(P['hull_d'], .2))
        p.rect(x, cy + 8, x + 5, cy + 9, dk(P['hull_d'], .2))
        p.set(x + 5, cy - 9, P['trim']); p.set(x + 5, cy + 9, P['trim'])
    # command spine
    bay(p, 22, 42, cy - 4, cy + 4, mid)
    p.line(22, cy - 4, 42, cy - 4, lit)
    p.line(22, cy + 4, 42, cy + 4, dk(mid, .4))
    bay(p, 26, 38, cy - 6, cy - 3, dk(mid, .15))
    for x in range(27, 39, 3):
        p.set(x, cy - 5, P['glass'])
    # ram prow
    p.poly([(50, cy - 5), (60, cy - 2), (61, cy), (60, cy + 2), (50, cy + 5)], dk(mid, .45))
    p.line(50, cy - 5, 60, cy - 2, lit)
    p.set(55, cy - 1, P['glass']); p.set(55, cy + 1, P['glass'])
    p.rect(58, cy, 60, cy, P['trim'])
    # engine
    p.rect(1, cy - 5, 5, cy + 5, dark)
    for yy in (-3, 0, 3):
        p.rect(1, cy + yy - 1, 2, cy + yy, P['trim'])
        p.set(1, cy + yy, '#ffe0a8')
    p.outline(PAL['p_dark'])
    return p


def e_gunship(w=46, h=33):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .34), P['hull'], P['hull_l']
    # armour shoulders
    p.poly([(8, cy - 5), (24, cy - 12), (35, cy - 11), (36, cy - 5)], dark)
    p.poly([(8, cy + 5), (24, cy + 12), (35, cy + 11), (36, cy + 5)], dark)
    p.poly([(10, cy - 6), (24, cy - 10), (34, cy - 9), (34, cy - 5)], mid)
    p.poly([(10, cy + 6), (24, cy + 10), (34, cy + 9), (34, cy + 5)], dk(mid, .55))
    prof = [(2, 4), (6, 6), (12, 7), (24, 7), (32, 6), (38, 4.5), (42, 2)]
    body(p, prof, cy, dark, mid, lit)
    # cannons
    for yy in (-8, 8):
        p.rect(24, cy + yy - 1, 44, cy + yy + 1, dk(P['hull_d'], .25))
        p.rect(24, cy + yy, 44, cy + yy, P['hull_l'])
        p.rect(39, cy + yy - 1, 43, cy + yy + 1, P['hull_l'])
        p.set(43, cy + yy, '#ffe0a8')
    # cockpit
    p.ellipse(13, cy, 5, 4, dark)
    p.ellipse(13, cy, 3, 2, P['glass'])
    p.set(14, cy - 1, '#fff6d0')
    # flat deck
    bay(p, 16, 36, cy - 3, cy + 3, dk(mid, .2))
    p.line(16, cy - 3, 36, cy - 3, lit)
    for x in range(18, 36, 3):
        p.set(x, cy - 1, dk(mid, .45))
        p.set(x, cy + 1, dk(mid, .45))
    # engines
    for yy in (-4, 4):
        p.rect(1, cy + yy - 2, 4, cy + yy - 1, dark)
        p.rect(1, cy + yy - 1, 2, cy + yy - 1, P['trim'])
    p.outline(PAL['p_dark'])
    return p


def e_interceptor(w=29, h=21):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .34), P['hull'], P['hull_l']
    # swept blades
    p.poly([(4, cy - 2), (17, cy - 9), (21, cy - 8), (12, cy - 1)], dark)
    p.poly([(4, cy + 2), (17, cy + 9), (21, cy + 8), (12, cy + 1)], dark)
    p.poly([(6, cy - 2), (16, cy - 7), (18, cy - 6), (11, cy - 1)], mid)
    p.poly([(6, cy + 2), (16, cy + 7), (18, cy + 6), (11, cy + 1)], dk(mid, .5))
    p.line(7, cy - 3, 17, cy - 7, P['trim'])
    p.line(7, cy + 3, 17, cy + 7, P['trim'])
    # narrow hull
    prof = [(1, 1.6), (5, 2.6), (11, 3.2), (18, 2.8), (23, 1.8), (27, .8)]
    body(p, prof, cy, dark, mid, lit)
    # nose spike
    p.poly([(17, cy - 2), (26, cy), (17, cy + 2)], dk(mid, .5))
    p.set(25, cy, '#fff2c0')
    p.rect(1, cy - 1, 2, cy + 1, P['trim'])
    p.set(1, cy, '#ffe9c0')
    p.set(9, cy - 1, P['glass']); p.set(9, cy, P['glass'])
    p.outline(PAL['p_dark'])
    return p


def e_swarm(w=16, h=16):
    p = Pix(w, h); cy = h // 2; P = PIR
    p.poly([(1, cy), (5, cy - 4), (12, cy - 3), (15, cy), (12, cy + 3), (5, cy + 4)], P['hull_d'])
    p.poly([(2, cy), (6, cy - 3), (12, cy - 2), (14, cy), (12, cy + 2), (6, cy + 3)], P['hull'])
    p.poly([(3, cy - 1), (7, cy - 2), (12, cy - 1), (12, cy + 1), (7, cy + 2), (3, cy + 1)], P['hull_l'])
    p.poly([(1, cy - 1), (4, cy - 5), (6, cy - 2)], P['trim'])
    p.poly([(1, cy + 1), (4, cy + 5), (6, cy + 2)], P['trim'])
    p.set(6, cy, P['glass']); p.set(7, cy, P['glass'])
    p.outline(PAL['p_dark'])
    return p


# ------------------------------------------------------------ ally destroyer
def ally_destroyer(w=39, h=26):
    p = Pix(w, h); cy = h // 2; E = EARTH
    dark, mid, lit = E['hull_d'], E['hull'], E['hull_l']
    prof = [(1, 2), (4, 4), (9, 5), (18, 5.5), (26, 5), (32, 4), (36, 2.4), (38, 1)]
    body(p, prof, cy, dark, mid, lit)
    # bow gun that leaves the silhouette
    p.rect(30, cy - 1, 38, cy + 1, E['gun'])
    p.rect(30, cy, 38, cy, '#ffffff')
    # superstructure only in the middle
    bay(p, 8, 26, cy - 4, cy + 4, E['deck'])
    p.line(8, cy - 4, 26, cy - 4, lt(E['deck'], .35))
    p.line(8, cy + 4, 26, cy + 4, dk(E['deck'], .3))
    for x in (13, 18, 23):
        p.line(x, cy - 4, x, cy + 4, dk(E['deck'], .2))
    bay(p, 14, 22, cy - 7, cy - 4, E['deck'])
    p.line(14, cy - 7, 22, cy - 7, lt(E['deck'], .4))
    for x in range(15, 22, 2):
        p.set(x, cy - 6, E['glass'])
    # turret
    p.ellipse(26, cy - 6, 3, 2, dark)
    p.ellipse(26, cy - 7, 2, 1, E['gun'])
    p.rect(28, cy - 7, 33, cy - 6, E['gun'])
    # engine
    p.rect(1, cy - 3, 3, cy + 3, dark)
    p.rect(1, cy - 2, 2, cy + 2, E['engine'])
    p.set(1, cy, '#ffffff')
    p.outline(PAL['OUT'])
    return p
