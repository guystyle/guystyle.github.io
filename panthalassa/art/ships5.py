"""Panthalassa pixel-art sprites — v5: block-built pirate hulls (crisp rectangles)."""
import math
from pxl import Pix, hx, mix, lt, dk
from ships2 import PAL, PIR


def rect_ship(p, cy, blocks):
    for (x0, y0, x1, y1, c) in blocks:
        p.rect(x0, cy + y0, x1, cy + y1, c)


def e_interceptor(w=29, h=21):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .36), P['hull'], P['hull_l']
    # central fuselage (rectangles)
    rect_ship(p, cy, [
        (3, -3, 20, 3, dark),
        (4, -2, 20, 2, mid),
        (5, -1, 19, 0, lit),
        (21, -2, 24, 2, mid),
        (21, -1, 24, 1, dark),
        (25, -1, 27, 1, lit),          # nose
    ])
    # swept blades as stepped 45-degree shards
    for s in (-1, 1):
        rect_ship(p, cy, [
            (8, s * 4, 10, s * 6, dark),
            (9, s * 6, 13, s * 8, dark),
            (12, s * 8, 16, s * 9, dark),
            (13, s * 8, 16, s * 8, mid),
            (10, s * 5, 15, s * 6, mid),
        ])
        p.set(15, cy + s * 9, P['trim'])
        p.set(16, cy + s * 9, P['trim'])
    p.set(5, cy - 1, P['glass']); p.set(5, cy, P['glass'])
    p.rect(1, cy - 2, 2, cy + 2, dark)
    p.rect(1, cy - 1, 1, cy + 1, P['trim'])
    p.set(1, cy, '#ffe9c0')
    p.set(26, cy, '#fff2c0')
    p.outline(PAL['p_dark'])
    return p


def e_gunship(w=46, h=33):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .36), P['hull'], P['hull_l']
    rect_ship(p, cy, [
        # engine deck
        (1, -5, 7, 5, dark),
        (2, -3, 6, 3, mid),
        # main block
        (7, -6, 34, 6, dark),
        (8, -5, 34, 4, mid),
        (9, -4, 33, -1, lit),
        # armoured shoulders
        (10, -10, 30, -6, dark),
        (12, -9, 28, -7, mid),
        (10, 6, 30, 10, dark),
        (12, 7, 28, 9, dk(mid, .45)),
        # bow plating
        (35, -5, 38, 5, mid),
        (38, -3, 41, 3, dark),
        (39, -2, 41, 2, lit),
    ])
    # twin cannons
    for s in (-1, 1):
        p.rect(22, cy + s * 8 - 1, 43, cy + s * 8 + 1, dk(P['hull_d'], .2))
        p.rect(22, cy + s * 8, 43, cy + s * 8, P['hull_l'])
        p.set(43, cy + s * 8, '#ffe0a8')
        p.rect(37, cy + s * 8 - 1, 38, cy + s * 8 + 1, P['trim'])
    # cockpit + deck details
    p.rect(9, cy - 3, 14, cy + 3, dark)
    p.rect(10, cy - 2, 13, cy + 2, P['glass'])
    p.rect(11, cy - 1, 12, cy, '#fff6d0')
    for x in range(17, 33, 4):
        p.set(x, cy - 3, dk(mid, .4)); p.set(x, cy + 3, dk(mid, .4))
    for x in range(1, 7, 2):
        p.set(x, cy - 2, P['trim'])
    p.outline(PAL['p_dark'])
    return p


def e_raider(w=61, h=40):
    p = Pix(w, h); cy = h // 2; P = PIR
    dark, mid, lit = dk(P['hull'], .36), P['hull'], P['hull_l']
    rect_ship(p, cy, [
        # stern engine block
        (1, -6, 8, 6, dark),
        (2, -4, 7, 4, mid),
        # long hull
        (8, -7, 46, 7, dark),
        (9, -6, 45, 5, mid),
        (10, -5, 44, -2, lit),
        # upper armour blades
        (14, -12, 34, -7, dark),
        (16, -11, 32, -8, mid),
        (18, -10, 30, -9, lit),
        (14, 7, 34, 12, dark),
        (16, 8, 32, 11, dk(mid, .5)),
        # ram prow
        (46, -5, 52, 5, mid),
        (52, -4, 56, 4, dark),
        (55, -2, 58, 2, lit),
    ])
    # stepped bow wedge
    for i in range(4):
        p.rect(56 + i, cy - (3 - i), 58 + i, cy + (3 - i), mid if i < 2 else lit)
    p.rect(59, cy, 60, cy, P['trim'])
    # command spine + windows
    p.rect(20, cy - 4, 42, cy + 4, dk(mid, .25))
    p.rect(21, cy - 3, 41, cy + 3, P['deck'])
    p.line(21, cy - 3, 41, cy - 3, lt(P['deck'], .3))
    for x in range(23, 41, 3):
        p.set(x, cy - 1, P['glass']); p.set(x, cy + 1, P['glass'])
    # broadside guns (protruding)
    for x in (16, 26, 36):
        for s in (-1, 1):
            p.rect(x, cy + s * 9 - 1, x + 5, cy + s * 9, dk(P['hull_d'], .15))
            p.set(x + 5, cy + s * 9, P['trim'])
    # props / exhaust
    for y in (-4, 0, 4):
        p.set(1, cy + y, P['trim'])
        p.set(0, cy + y, '#ffe0a8')
    p.outline(PAL['p_dark'])
    return p
