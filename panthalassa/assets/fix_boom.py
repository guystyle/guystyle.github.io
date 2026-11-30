#!/usr/bin/env python3
"""Rebuild the explosion strip so frame 0 is already a detonation.

The Foozle destruction sheet starts with two frames of the *intact* Kla'ed
fighter (hull shudder), so the old strip began with a clean enemy sprite. Every
kill therefore flashed that craft for ~80 ms - read in game as "another enemy
appears when one explodes".

The capital-ship sheet has the same problem on a larger scale (frames 0-9 are
the battlecruiser hull, burning or not). Since the large blast is shared by all
three bosses, that sheet is not used at all any more: big explosions reuse the
generic debris-only frames, drawn larger (see drawFx in index.html).

  Kla'ed Fighter destruction: 9 frames of 64 -> keep frames 2..8 (7, blast only)

Run: python3 fix_boom.py --src /workspace/downloads --out .
"""
import argparse, io, json, os, zipfile
from PIL import Image


def strip(sheet, size, first, count):
    frames = []
    for i in range(first, first + count):
        frames.append(sheet.crop((i * size[0], 0, i * size[0] + size[0], size[1])))
    boxes = [f.getbbox() for f in frames if f.getbbox()]
    u = (min(b[0] for b in boxes), min(b[1] for b in boxes),
         max(b[2] for b in boxes), max(b[3] for b in boxes))
    return [f.crop(u) for f in frames]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/workspace/downloads')
    ap.add_argument('--out', default='.')
    a = ap.parse_args()
    z = zipfile.ZipFile(os.path.join(a.src, 'Foozle_2DS0012_Void_FleetPack_1.zip'))

    def load(name):
        for n in z.namelist():
            if n.endswith(name):
                return Image.open(io.BytesIO(z.read(n))).convert('RGBA')
        raise FileNotFoundError(name)

    meta = json.load(open(os.path.join(a.out, 'sprites.json')))
    jobs = [('boom', load("Kla'ed - Fighter - Destruction.png"), (64, 64), 2, 7)]
    # the capital-ship hull sheet is no longer shipped: it always shows the ship
    for old in range(0, 12):
        fn = os.path.join(a.out, 'boom_big%d.png' % old)
        if os.path.exists(fn):
            os.remove(fn)
        meta.pop('boom_big%d' % old, None)
    for prefix, sheet, size, first, count in jobs:
        frames = strip(sheet, size, first, count)
        for i, fr in enumerate(frames):
            bb = fr.getbbox()
            fr = fr.crop(bb) if bb else fr
            name = '%s%d' % (prefix, i)
            fr.save(os.path.join(a.out, name + '.png'))
            meta[name] = {'src': 'assets/' + name + '.png', 'w': fr.width, 'h': fr.height,
                          'aw': fr.width, 'ah': fr.height, 'face': 'right'}
            print('%-10s %3dx%3d' % (name, fr.width, fr.height))
        for old in range(count, 12):
            fn = os.path.join(a.out, '%s%d.png' % (prefix, old))
            if os.path.exists(fn):
                os.remove(fn)
            meta.pop('%s%d' % (prefix, old), None)
    json.dump(meta, open(os.path.join(a.out, 'sprites.json'), 'w'), indent=0, sort_keys=True)


if __name__ == '__main__':
    main()
