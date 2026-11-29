"""Tiny pixel-art rasterizer for the Panthalassa sprite rebuild.

Everything is drawn on an integer pixel grid with hard edges (no AA), then
finished with an automatic 1px dark outline + bevel so every asset reads as
hand-pixelled.
"""
import zlib, struct, base64, io


# ---------------------------------------------------------------- colour utils
def hx(c):
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    A, B = hx(a) if isinstance(a, str) else a, hx(b) if isinstance(b, str) else b
    return tuple(int(round(A[i] + (B[i] - A[i]) * t)) for i in range(3))


def lt(c, t=.35):
    return mix(c, '#ffffff', t)


def dk(c, t=.35):
    return mix(c, '#000000', t)


def sat(c, t=.3):
    """push a colour toward more saturation (crude but fine for sprites)"""
    r, g, b = hx(c) if isinstance(c, str) else c
    m = (r + g + b) / 3
    return tuple(max(0, min(255, int(round(m + (v - m) * (1 + t))))) for v in (r, g, b))


# ---------------------------------------------------------------- canvas
class Pix:
    __slots__ = ('w', 'h', 'px')

    def __init__(self, w, h, bg=None):
        self.w, self.h = int(w), int(h)
        self.px = [[bg] * self.w for _ in range(self.h)]

    # --- primitives -----------------------------------------------------
    def set(self, x, y, c):
        if c is None:
            return
        x = int(x)
        y = int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[y][x] = c

    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[y][x]
        return None

    def rect(self, x0, y0, x1, y1, c):
        x0, x1 = int(round(min(x0, x1))), int(round(max(x0, x1)))
        y0, y1 = int(round(min(y0, y1))), int(round(max(y0, y1)))
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.set(x, y, c)

    def frame(self, x0, y0, x1, y1, c):
        for x in range(int(x0), int(x1) + 1):
            self.set(x, y0, c); self.set(x, y1, c)
        for y in range(int(y0), int(y1) + 1):
            self.set(x0, y, c); self.set(x1, y, c)

    def line(self, x0, y0, x1, y1, c):
        x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def poly(self, pts, c):
        """scanline fill, sampled at pixel centres -> hard edges"""
        if not pts:
            return
        ys = [p[1] for p in pts]
        y0, y1 = int(max(0, min(ys))), int(min(self.h - 1, max(ys)))
        n = len(pts)
        for y in range(y0, y1 + 1):
            sy = y + .5
            xs = []
            for i in range(n):
                ax, ay = pts[i]
                bx, by = pts[(i + 1) % n]
                if (ay <= sy < by) or (by <= sy < ay):
                    xs.append(ax + (sy - ay) / (by - ay) * (bx - ax))
            xs.sort()
            for j in range(0, len(xs) - 1, 2):
                for x in range(int(round(xs[j])), int(round(xs[j + 1]))):
                    self.set(x, y, c)

    def ellipse(self, cx, cy, rx, ry, c):
        pts = []
        steps = max(12, int((rx + ry) * 2.2))
        import math
        for i in range(steps):
            a = i / steps * math.tau
            pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry))
        self.poly(pts, c)

    def ring(self, cx, cy, rx, ry, c, t=1.0):
        import math
        steps = max(16, int((rx + ry) * 2.4))
        for i in range(steps):
            a0 = i / steps * math.tau
            a1 = (i + 1) / steps * math.tau
            self.line(cx + math.cos(a0) * rx, cy + math.sin(a0) * ry,
                      cx + math.cos(a1) * rx, cy + math.sin(a1) * ry, c)
            if t > 1.2:
                self.line(cx + math.cos(a0) * (rx - 1), cy + math.sin(a0) * (ry - 1),
                          cx + math.cos(a1) * (rx - 1), cy + math.sin(a1) * (ry - 1), c)

    # --- column profiles (ships) ---------------------------------------
    def columns(self, prof, c, cy=None):
        """prof: [(x, top, bot), ...] control points -> filled columns.
        top/bot are signed offsets from cy (top negative upward)."""
        cy = self.h // 2 if cy is None else cy
        pts = sorted(prof)
        for i in range(len(pts) - 1):
            x0, t0, b0 = pts[i]
            x1, t1, b1 = pts[i + 1]
            for x in range(int(x0), int(x1)):
                k = (x - x0) / (x1 - x0) if x1 != x0 else 0
                t = t0 + (t1 - t0) * k
                b = b0 + (b1 - b0) * k
                for y in range(int(round(cy + t)), int(round(cy + b)) + 1):
                    self.set(x, y, c)

    def mirror(self, cy=None):
        cy = self.h // 2 if cy is None else cy
        for y in range(1, cy + 1):
            src = cy - y
            dst = cy + y
            if 0 <= dst < self.h:
                self.px[dst] = list(self.px[src])

    # --- finishing ------------------------------------------------------
    def bevel(self, light=None, dark=None, w=1):
        """light on the top edge of each column, dark on the bottom"""
        for x in range(self.w):
            col = [y for y in range(self.h) if self.px[y][x] is not None]
            if not col:
                continue
            top, bot = col[0], col[-1]
            if light:
                for i in range(w):
                    if top + i <= bot and self.px[top + i][x] is not None:
                        self.px[top + i][x] = lt(self.px[top + i][x], light)
            if dark:
                for i in range(w):
                    if bot - i >= top and self.px[bot - i][x] is not None:
                        self.px[bot - i][x] = dk(self.px[bot - i][x], dark)

    def outline(self, c='#0a1018', diag=False):
        add = []
        nbrs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        if diag:
            nbrs += [(-1, -1), (1, -1), (-1, 1), (1, 1)]
        for y in range(self.h):
            for x in range(self.w):
                if self.px[y][x] is not None:
                    continue
                for dx, dy in nbrs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.w and 0 <= ny < self.h and self.px[ny][nx] is not None:
                        add.append((x, y)); break
        for x, y in add:
            self.px[y][x] = c
        return self

    def glow(self, c, a=.30):
        """soft dithered halo (cheap bloom) outside the silhouette"""
        halo = []
        for y in range(self.h):
            for x in range(self.w):
                if self.px[y][x] is not None:
                    continue
                near = 0
                for dx in (-2, -1, 0, 1, 2):
                    for dy in (-2, -1, 0, 1, 2):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and self.px[ny][nx] is not None:
                            near += 1
                if near >= 3 and (x + y) % 2 == 0:
                    halo.append((x, y))
        for x, y in halo:
            self.px[y][x] = c
        return self

    def crop(self, pad=0):
        xs = [x for y in range(self.h) for x in range(self.w) if self.px[y][x] is not None]
        ys = [y for y in range(self.h) for x in range(self.w) if self.px[y][x] is not None]
        if not xs:
            return self
        x0, x1 = max(0, min(xs) - pad), min(self.w - 1, max(xs) + pad)
        y0, y1 = max(0, min(ys) - pad), min(self.h - 1, max(ys) + pad)
        out = Pix(x1 - x0 + 1, y1 - y0 + 1)
        for y in range(y0, y1 + 1):
            out.px[y - y0] = self.px[y][x0:x1 + 1]
        return out

    # --- export ---------------------------------------------------------
    def png_bytes(self, scale=1):
        from PIL import Image
        img = Image.new('RGBA', (self.w, self.h))
        buf = []
        for y in range(self.h):
            for x in range(self.w):
                c = self.px[y][x]
                if c is None:
                    buf.append((0, 0, 0, 0))
                elif isinstance(c, tuple) and len(c) == 4:
                    buf.append(c)
                else:
                    r, g, b = hx(c) if isinstance(c, str) else c
                    buf.append((r, g, b, 255))
        img.putdata(buf)
        if scale != 1:
            img = img.resize((self.w * scale, self.h * scale), Image.NEAREST)
        out = io.BytesIO()
        img.save(out, 'PNG', optimize=True)
        return out.getvalue()

    def b64(self, scale=1):
        return base64.b64encode(self.png_bytes(scale)).decode('ascii')

    def image(self, scale=1):
        from PIL import Image
        img = Image.new('RGBA', (self.w, self.h))
        buf = []
        for y in range(self.h):
            for x in range(self.w):
                c = self.px[y][x]
                if c is None:
                    buf.append((0, 0, 0, 0))
                elif isinstance(c, tuple) and len(c) == 4:
                    buf.append(c)
                else:
                    r, g, b = hx(c) if isinstance(c, str) else c
                    buf.append((r, g, b, 255))
        img.putdata(buf)
        if scale != 1:
            img = img.resize((self.w * scale, self.h * scale), Image.NEAREST)
        return img
