"""Draw the TC's Lights Out icon and banner in a voxel style.

Usage: python3 tools/draw-art.py <folder>

Writes icon-512.png, icon-256.png, icon-64.png and banner.png. Only the
standard library.

The scene: a large voxel moon in the center of a night sky, with a cold
halo, craters and torn clouds. Dark hills and pine trees stand in fog
below it. A fixed seed gives the same picture each time.
"""
import math
import pathlib
import random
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


def noise1d(rng, length, step):
    """Smooth random values: random points every `step` cells, with cosine
    curves between them."""
    points = [rng.random() for _ in range(length // step + 3)]

    def value(x):
        i, f = int(x // step), (x % step) / step
        f = (1 - math.cos(f * math.pi)) / 2
        return points[i] * (1 - f) + points[i + 1] * f
    return value


class Canvas:
    def __init__(self, w, h, seed):
        self.w, self.h = w, h
        self.rng = random.Random(seed)
        self.img = [[(0, 0, 0, 255)] * w for _ in range(h)]

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.img[y][x] = c

    def blend(self, x, y, c, t):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.img[y][x] = lerp(self.img[y][x], c, t)

    def sky(self, top, low):
        for y in range(self.h):
            base = lerp(top, low, (y / (self.h - 1)) ** 1.4)
            for x in range(self.w):
                # A little grain, as in a hand-painted sky
                self.img[y][x] = shade(base, 1 + (self.rng.random() - 0.5) * 0.06)

    def stars(self, count, avoid):
        """Random stars: most are small and dim, a few are bright, and a
        very few have a cross of light. No star sits in the moon halo."""
        cx, cy, r = avoid
        for _ in range(count):
            x = self.rng.randrange(self.w)
            y = int(self.h * 0.75 * self.rng.random() ** 1.3)
            if math.hypot(x - cx, y - cy) < r:
                continue
            fade = 1 - y / (self.h * 0.75)
            roll = self.rng.random()
            if roll < 0.03:
                c = (236, 240, 255)
                self.blend(x, y, c, 1.0)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    self.blend(x + dx, y + dy, c, 0.45 * fade)
            elif roll < 0.25:
                self.blend(x, y, (214, 222, 240), 0.8 * fade + 0.2)
            else:
                self.blend(x, y, (170, 180, 210), 0.35 * fade + 0.1)

    def glow(self, cx, cy, r, color, strength):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = math.hypot(x - cx, y - cy)
                if d < r:
                    self.blend(x, y, color, strength * (1 - d / r) ** 2.2)

    def moon(self, cx, cy, r, cell):
        """A full voxel moon in square cells, lit from the top left, with
        dark seas, craters with a lit rim, and a soft halo."""
        rng = random.Random(7)  # the same face of the moon at each size
        light, dark = (238, 241, 248), (124, 132, 154)
        seas = [(-0.25, -0.15, 0.42), (0.30, 0.25, 0.30), (0.05, 0.55, 0.22)]
        craters = []
        while len(craters) < 9:
            kx, ky = rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8)
            kr = rng.uniform(0.07, 0.17)
            if kx * kx + ky * ky < (0.92 - kr) ** 2:
                craters.append((kx, ky, kr))
        self.glow(cx, cy, int(r * 2.6), (140, 160, 205), 0.5)
        for y0 in range(cy - r, cy + r + 1, cell):
            for x0 in range(cx - r, cx + r + 1, cell):
                dx = (x0 + cell / 2 - cx) / r
                dy = (y0 + cell / 2 - cy) / r
                d2 = dx * dx + dy * dy
                if d2 > 1:
                    continue
                # Light from the top left, and a darker edge
                lit = 0.12 + 0.5 * (dx + dy + 1.4) / 2.8 + 0.25 * d2 ** 2
                c = lerp(light, dark, lit + rng.uniform(-0.03, 0.03))
                for sx, sy, sr in seas:
                    if (dx - sx) ** 2 + (dy - sy) ** 2 < sr * sr:
                        c = shade(c, 0.9)
                for kx, ky, kr in craters:
                    k = math.hypot(dx - kx, dy - ky)
                    if k < kr:
                        # The floor is dark; the rim to the bottom right
                        # catches the light.
                        rim = k > kr * 0.6 and (dx - kx) + (dy - ky) > 0
                        c = shade(c, 1.08 if rim else 0.78)
                for y in range(y0, y0 + cell):
                    for x in range(x0, x0 + cell):
                        if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                            self.put(x, y, c)

    def clouds(self, y_mid, spread, count, color, rim, moon):
        """Torn clouds. Each cloud is a row of soft, flat puffs. The tops of
        the puffs near the moon catch its light."""
        mx, my, mr = moon
        k = self.h / 120
        for _ in range(count):
            y = y_mid + self.rng.uniform(-spread, spread)
            x = mx + self.rng.uniform(-1.6, 1.6) * mr
            for _ in range(self.rng.randint(4, 8)):
                px, py = x + self.rng.uniform(-14, 14) * k, y + self.rng.uniform(-2, 2) * k
                rx, ry = self.rng.uniform(5, 11) * k, self.rng.uniform(1.8, 3.2) * k
                for yy in range(int(py - ry) - 1, int(py + ry) + 2):
                    for xx in range(int(px - rx) - 1, int(px + rx) + 2):
                        d = ((xx - px) / rx) ** 2 + ((yy - py) / ry) ** 2
                        if d >= 1:
                            continue
                        near = max(0.0, 1 - math.hypot(xx - mx, yy - my) / (mr * 1.8))
                        top = max(0.0, (py - yy) / ry)
                        c = lerp(color, rim, near * (0.25 + 0.65 * top))
                        self.blend(xx, yy, c, 0.75 * (1 - d) ** 0.6)

    def hills(self, base, amp, color, seed, step):
        value = noise1d(random.Random(seed), self.w + step * 2, step)
        for x in range(self.w):
            top = int(base - amp * value(x))
            for y in range(top, self.h):
                self.put(x, y, color)

    def pines(self, base, count, height, color):
        """Pine trees of different heights. Each tree is a stack of rough
        tiers, wide at the bottom and narrow at the top."""
        xs = sorted(self.rng.uniform(-0.03, 1.03) * self.w for _ in range(count))
        for x0 in xs:
            h = height * self.rng.uniform(0.55, 1.0)
            width = h * self.rng.uniform(0.28, 0.36)
            tiers = self.rng.randint(4, 6)
            top = base - h
            for y in range(int(top), base + 1):
                f = (y - top) / h  # 0 at the top, 1 at the ground
                tier = (f * tiers) % 1  # each tier widens to its bottom
                half = width * (0.25 + 0.75 * f) * (0.55 + 0.45 * tier) / 2
                half += self.rng.uniform(-0.6, 0.6)
                for x in range(int(x0 - half), int(x0 + half) + 1):
                    self.put(x, y, color)

    def fog(self, y0, y1, color, strength):
        value = noise1d(self.rng, self.w + self.h + 40, 18)
        for y in range(max(0, y0), min(self.h, y1)):
            t = 1 - abs((y - y0) / max(1, y1 - y0) * 2 - 1)
            for x in range(self.w):
                self.blend(x, y, color, strength * t * (0.5 + 0.6 * value(x + y * 0.7)))


def scene(w, h, moon_xy, moon_r, cell, seed):
    cv = Canvas(w, h, seed)
    cv.sky((5, 7, 16), (26, 34, 50))
    cv.stars(w * h // 110, (moon_xy[0], moon_xy[1], moon_r * 1.5))
    cv.moon(moon_xy[0], moon_xy[1], moon_r, cell)
    cv.clouds(moon_xy[1] + moon_r * 0.5, moon_r * 0.3, 3, (30, 38, 54), (150, 162, 190), (moon_xy[0], moon_xy[1], moon_r))
    cv.hills(int(h * 0.84), h * 0.16, (18, 24, 36, 255), seed + 1, max(8, w // 10))
    cv.fog(int(h * 0.66), int(h * 0.90), (66, 78, 96), 0.45)
    cv.hills(int(h * 0.94), h * 0.10, (12, 16, 24, 255), seed + 2, max(6, w // 16))
    cv.pines(int(h * 1.0), max(6, w // 9), h * 0.36, (7, 10, 15, 255))
    cv.fog(int(h * 0.84), int(h * 1.12), (54, 64, 80), 0.5)
    return cv.img


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    # Icon: 128 x 128 drawn, 512 x 512 written
    icon = scene(128, 128, (64, 54), 34, 4, 11)
    png(out / "icon-512.png", icon, 4)
    png(out / "icon-256.png", icon, 2)
    small = scene(64, 64, (32, 27), 17, 2, 11)
    png(out / "icon-64.png", small, 1)
    # Banner: 380 x 120 drawn, 1520 x 480 written
    banner = scene(380, 120, (190, 50), 34, 4, 23)
    png(out / "banner.png", banner, 4)


if __name__ == "__main__":
    main()
