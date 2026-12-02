"""Draw the TC's Lights Out icon and banner in a voxel style.

Usage: python3 tools/draw-art.py <folder>

Writes icon-512.png, icon-256.png, icon-64.png and banner.png. Only the
standard library.

The scene: a large voxel moon in the center of a night sky, with a cold
halo, craters and a band of cloud. Dark pine trees stand in fog below it.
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
            y = (i * 6271 + seed * 1299709) % int(self.h * 0.7)
            self.put(x, y, lerp(self.get(x, y), (200, 210, 230), 0.4 + (i % 3) * 0.2))

    def glow(self, cx, cy, r, color, strength):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = math.hypot(x - cx, y - cy)
                if d < r and 0 <= y < self.h and 0 <= x < self.w:
                    self.img[y][x] = lerp(self.img[y][x], color, strength * (1 - d / r) ** 2)

    def moon(self, cx, cy, r, cell):
        """A full voxel moon: square cells, lit from the top left."""
        light, dark = (236, 240, 248), (116, 124, 146)
        craters = [(-0.35, -0.25, 0.22), (0.30, 0.10, 0.28), (-0.10, 0.45, 0.16),
                   (0.20, -0.50, 0.12), (-0.55, 0.20, 0.10), (0.55, -0.15, 0.09)]
        self.glow(cx, cy, int(r * 2.4), (150, 170, 210), 0.45)
        for y0 in range(cy - r, cy + r + 1, cell):
            for x0 in range(cx - r, cx + r + 1, cell):
                dx = (x0 + cell / 2 - cx) / r
                dy = (y0 + cell / 2 - cy) / r
                if dx * dx + dy * dy > 1:
                    continue
                c = lerp(light, dark, 0.1 + 0.6 * (dx + dy + 1.4) / 2.8)
                for kx, ky, kr in craters:
                    if (dx - kx) ** 2 + (dy - ky) ** 2 < kr * kr:
                        c = shade(c, 0.8)
                for y in range(y0, y0 + cell):
                    for x in range(x0, x0 + cell):
                        if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                            self.put(x, y, c)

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


def scene(w, h, moon_xy, moon_r, cell):
    cv = Canvas(w, h)
    cv.sky((4, 6, 14), (22, 30, 44))
    cv.stars(w // 3, 5)
    cv.moon(moon_xy[0], moon_xy[1], moon_r, cell)
    # A thin band of cloud across the lower part of the moon
    cv.fog(int(moon_xy[1] + moon_r * 0.25), int(moon_xy[1] + moon_r * 0.6), (36, 46, 62), 0.65)
    cv.ridge(int(h * 0.88), h * 0.2, max(2, w // 64), (16, 22, 32, 255), 11)
    cv.fog(int(h * 0.64), int(h * 0.92), (70, 82, 98), 0.4)
    cv.pines(int(h * 1.02), max(14, w // 14), h * 0.34, (8, 11, 16, 255), 3)
    cv.fog(int(h * 0.82), int(h * 1.10), (58, 68, 84), 0.5)
    return cv.img


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    # Icon: 128 x 128 drawn, 512 x 512 written
    icon = scene(128, 128, (64, 54), 34, 4)
    png(out / "icon-512.png", icon, 4)
    png(out / "icon-256.png", icon, 2)
    small = scene(64, 64, (32, 27), 17, 2)
    png(out / "icon-64.png", small, 1)
    # Banner: 380 x 120 drawn, 1520 x 480 written
    banner = scene(380, 120, (190, 52), 36, 4)
    png(out / "banner.png", banner, 4)


if __name__ == "__main__":
    main()
