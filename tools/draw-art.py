"""Draw the TC's Lights Out icon and banner in a voxel style.

Usage: python3 tools/draw-art.py <folder>

Writes icon-512.png, icon-256.png, icon-64.png and banner.png. Only the
standard library.

The scene: a small voxel island at night. One torch lights a circle of
grass. Pine trees stand in fog, and two white eyes look out from the dark
between them. A thin moon hangs in the sky.
"""
import math
import pathlib
import struct
import sys
import zlib


def png(path, img, scale):
    h, w = len(img), len(img[0])
    raw = bytearray()
    for y in range(h * scale):
        raw.append(0)
        row = img[y // scale]
        for x in range(w * scale):
            raw.extend(row[x // scale])

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    pathlib.Path(path).write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w * scale, h * scale, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def lerp(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = [[(0, 0, 0, 255)] * w for _ in range(h)]

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.img[y][x] = c

    def get(self, x, y):
        return self.img[min(self.h - 1, max(0, y))][min(self.w - 1, max(0, x))]

    def sky(self, top, low):
        for y in range(self.h):
            c = lerp(top, low, y / (self.h - 1))
            for x in range(self.w):
                self.img[y][x] = c

    def stars(self, count, seed):
        for i in range(count):
            x = (i * 7919 + seed * 104729) % self.w
            y = (i * 6271 + seed * 1299709) % int(self.h * 0.55)
            self.put(x, y, lerp(self.get(x, y), (200, 210, 230), 0.5 + (i % 3) * 0.2))

    def moon(self, cx, cy, r, c):
        """A thin moon: a disc with a second disc cut out of it."""
        for y in range(cy - r - 3, cy + r + 4):
            for x in range(cx - r - 3, cx + r + 4):
                d = math.hypot(x - cx, y - cy)
                cut = math.hypot(x - cx - r * 0.45, y - cy + r * 0.25)
                if d <= r and cut > r * 0.85:
                    self.put(x, y, c)
                elif r < d <= r + 3 and 0 <= y < self.h and 0 <= x < self.w:
                    self.img[y][x] = lerp(self.img[y][x], c, 0.12)

    def ridge(self, base, amp, step, color, seed):
        """A blocky hill line: columns `step` pixels wide."""
        for x0 in range(0, self.w, step):
            n = (math.sin((x0 + seed) * 0.045) + 0.6 * math.sin((x0 + seed * 3) * 0.11)
                 + 0.3 * math.sin((x0 + seed * 7) * 0.23))
            top = int(base - amp * (n + 1.9) / 3.8)
            for x in range(x0, min(x0 + step, self.w)):
                for y in range(top, self.h):
                    self.put(x, y, color)

    def pines(self, base, step, height, color, seed):
        """A row of blocky pine trees, `step` pixels between trunks."""
        for i, x0 in enumerate(range(-step // 2, self.w + step, step)):
            h = int(height * (0.7 + 0.3 * ((i * 37 + seed) % 7) / 6))
            x0 += (i * 13 + seed) % max(1, step // 3)
            for row in range(h):
                half = max(1, int((row / h) * step * 0.45))
                for x in range(x0 - half, x0 + half + 1):
                    self.put(x, base - h + row, color)

    def fog(self, y0, y1, color, strength):
        for y in range(max(0, y0), min(self.h, y1)):
            t = 1 - abs((y - y0) / max(1, y1 - y0) * 2 - 1)
            for x in range(self.w):
                wave = 0.7 + 0.3 * math.sin(x * 0.07 + y * 0.3)
                self.img[y][x] = lerp(self.img[y][x], color, strength * t * wave)

    def glow(self, cx, cy, r, color, strength):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = math.hypot(x - cx, (y - cy) * 1.4)
                if d < r and 0 <= y < self.h and 0 <= x < self.w:
                    self.img[y][x] = lerp(self.img[y][x], color, strength * (1 - d / r) ** 1.6)

    def eyes(self, cx, cy, size, gap):
        for dx in (-gap, gap):
            for y in range(cy, cy + size):
                for x in range(cx + dx, cx + dx + size * 2):
                    self.put(x, y, (246, 246, 250, 255))
            self.glow(cx + dx + size, cy + size // 2, size * 4, (230, 236, 255), 0.25)

    def poly(self, pts, col):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)) - 1, int(max(ys)) + 2):
            for x in range(int(min(xs)) - 1, int(max(xs)) + 2):
                if inside(x + 0.5, y + 0.5, pts):
                    self.put(x, y, col)


def inside(px, py, poly):
    n = len(poly)
    c = False
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            if px < x1 + (py - y1) * (x2 - x1) / (y2 - y1):
                c = not c
    return c


GRASS, DIRT, STONE = (40, 62, 44), (52, 40, 34), (52, 54, 62)
LOG, LEAF = (40, 30, 24), (18, 34, 28)
TORCH, FLAME = (120, 88, 50), (255, 196, 92)
WARM = (255, 170, 80)


def island(cv, ox, oy, hw, hh, ch, n=7):
    """A dark island of isometric cubes. Top left of the grid is (ox, oy).
    The torch at grid cell (3, 3) warms the cubes near it."""
    torch = (3, 3)

    def light(gx, gy, z):
        d = math.hypot(gx - torch[0], gy - torch[1]) + abs(z) * 0.5
        return max(0.0, 1 - d / 3.2)

    def cube(gx, gy, z, top, side=None):
        side = side or top
        warm = light(gx, gy, z)
        top_c = lerp(top, WARM, warm * 0.55)
        side_c = lerp(side, WARM, warm * 0.35)
        x = ox + (gx - gy) * hw
        y = oy + (gx + gy) * hh - z * ch
        cv.poly([(x - hw, y + hh), (x, y + 2 * hh), (x, y + 2 * hh + ch), (x - hw, y + hh + ch)], shade(side_c, 0.78))
        cv.poly([(x, y + 2 * hh), (x + hw, y + hh), (x + hw, y + hh + ch), (x, y + 2 * hh + ch)], shade(side_c, 0.6))
        cv.poly([(x, y), (x + hw, y + hh), (x, y + 2 * hh), (x - hw, y + hh)], shade(top_c, 1.0))

    height = {(0, 0): 2, (1, 0): 1, (0, 1): 1, (2, 0): 1}
    trees = {(0, 2): 2, (1, 5): 1, (5, 1): 2, (2, 0): 1, (6, 4): 1, (0, 5): 2}
    for _, gx, gy in sorted((gx + gy, gx, gy) for gx in range(n) for gy in range(n)):
        depth = 1 + ((gx * 3 + gy * 5) % 3 if gx + gy >= n - 1 else 0)
        for z in range(-depth, 0):
            cube(gx, gy, z, DIRT, STONE if z < -1 else DIRT)
        top = height.get((gx, gy), 0)
        for z in range(top + 1):
            cube(gx, gy, z, GRASS if z == top else STONE, DIRT)
        if (gx, gy) in trees:
            h = trees[(gx, gy)]
            for z in range(1, h + 1):
                cube(gx, gy, z + top, LOG)
            cube(gx, gy, h + 1 + top, LEAF)
            cube(gx, gy, h + 2 + top, LEAF)
        if (gx, gy) == torch:
            x = ox + (gx - gy) * hw
            y = oy + (gx + gy) * hh + hh
            stick = max(1, hw // 4)
            for yy in range(y - ch * 2, y):
                for xx in range(x - stick // 2, x + stick - stick // 2):
                    cv.put(xx, yy, TORCH + (255,))
            for yy in range(y - ch * 2 - stick * 2, y - ch * 2):
                for xx in range(x - stick, x + stick):
                    cv.put(xx, yy, FLAME + (255,))
            cv.glow(x, y - ch * 2, hw * 6, WARM, 0.35)


def scene(w, h, ox, oy, hw, hh, ch, moon_xy, moon_r, eyes_xy, eye):
    cv = Canvas(w, h)
    cv.sky((6, 8, 18), (22, 30, 44))
    cv.stars(w // 3, 5)
    cv.moon(moon_xy[0], moon_xy[1], moon_r, (214, 222, 236, 255))
    cv.ridge(int(h * 0.80), h * 0.26, max(2, w // 64), (16, 22, 32, 255), 11)
    cv.fog(int(h * 0.55), int(h * 0.85), (70, 82, 98), 0.45)
    cv.pines(int(h * 0.92), max(14, w // 14), h * 0.42, (10, 14, 20, 255), 3)
    cv.eyes(eyes_xy[0], eyes_xy[1], eye, eye * 2)
    cv.fog(int(h * 0.70), int(h * 1.05), (58, 68, 84), 0.55)
    island(cv, ox, oy, hw, hh, ch)
    return cv.img


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    # Icon: 128 x 128 drawn, 512 x 512 written
    icon = scene(128, 128, 64, 58, 6, 3, 5, (98, 24), 11, (8, 70), 2)
    png(out / "icon-512.png", icon, 4)
    png(out / "icon-256.png", icon, 2)
    small = scene(64, 64, 32, 29, 3, 2, 3, (49, 12), 6, (4, 35), 1)
    png(out / "icon-64.png", small, 1)
    # Banner: 380 x 120 drawn, 1520 x 480 written
    banner = scene(380, 120, 190, 46, 8, 4, 6, (310, 30), 13, (92, 66), 2)
    png(out / "banner.png", banner, 4)


if __name__ == "__main__":
    main()
