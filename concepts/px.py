"""Small pixel-drawing toolkit (standard library only). A picture is {(x, y): "#rrggbb"}."""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from pixel_art import FONT  # noqa: E402

FONT = dict(FONT, **{
    "P": "11110 10001 10001 11110 10000 10000 10000", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001", "J": "00111 00010 00010 00010 00010 10010 01100",
    "'": "00100 00100 00000 00000 00000 00000 00000", ",": "00000 00000 00000 00000 00100 00100 01000",
    "0": "01110 10011 10101 10101 10101 11001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111",
    "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00001 01110",
    "%": "11001 11010 00010 00100 01000 01011 10011",
    "-": "00000 00000 00000 01110 00000 00000 00000",
    "+": "00000 00100 00100 11111 00100 00100 00000",
    "/": "00001 00001 00010 00100 01000 10000 10000",
    ">": "01000 00100 00010 00001 00010 00100 01000",
    ":": "00000 00100 00000 00000 00000 00100 00000",
    "_": "00000 00000 00000 00000 00000 00000 11111",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "X": "10001 10001 01010 00100 01010 10001 10001", ".": "00000 00000 00000 00000 00000 00000 00100",
})
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


class Pic(dict):
    def __init__(self, w=320, h=120):
        self.w, self.h = w, h

    def dot(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self[int(x), int(y)] = c

    def rect(self, x, y, w, h, c):
        for j in range(h):
            for i in range(w):
                self.dot(x + i, y + j, c)

    def grad(self, x, y, w, h, cols):
        """Vertical gradient with ordered (Bayer) dithering."""
        for j in range(h):
            t = j / h * (len(cols) - 1)
            k = min(int(t), len(cols) - 2)
            for i in range(w):
                self.dot(x + i, y + j, cols[k + ((t - k) * 16 > BAYER[(y + j) % 4][(x + i) % 4] + .5)])

    def glow(self, cx, cy, r, c, power=1.0):
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, y - cy) / r
                if d < 1 and (1 - d) * 16 * power > BAYER[y % 4][x % 4] + .5:
                    self.dot(x, y, c)

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(math.floor(min(ys)), math.ceil(max(ys)) + 1):
            xs = []
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                if (y1 <= y + .01 < y2) or (y2 <= y + .01 < y1):
                    xs.append(x1 + (y + .01 - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(round(a), round(b) + 1):
                    self.dot(x, y, c)

    def line(self, x1, y1, x2, y2, c, t=1):
        n = max(abs(x2 - x1), abs(y2 - y1), 1)
        for k in range(int(n) + 1):
            x, y = round(x1 + (x2 - x1) * k / n), round(y1 + (y2 - y1) * k / n)
            self.rect(x, y, t, t, c)

    def disc(self, cx, cy, r, c, ry=None):
        ry = ry or r
        for y in range(int(cy - ry), int(cy + ry) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if ((x - cx) / (r + .3)) ** 2 + ((y - cy) / (ry + .3)) ** 2 <= 1:
                    self.dot(x, y, c)

    def art(self, x, y, s, pal, flip=False):
        for j, row in enumerate(s.strip("\n").split("\n")):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in pal:
                    self.dot(x + i, y + j, pal[ch])

    def small(self, x, y, s, c, shadow=None):
        for ch in s:
            for r, bits in enumerate(FONT[ch].split()):
                for i, b in enumerate(bits):
                    if b == "1":
                        if shadow:
                            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                                if self.get((x + i + dx, y + r + dy)) != c:
                                    self.dot(x + i + dx, y + r + dy, shadow)
                        self.dot(x + i, y + r, c)
            x += 6

    def paste(self, other, x=0, y=0, outline=None):
        if outline:
            for (a, b) in other:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if (a + dx, b + dy) not in other:
                        self.dot(a + dx + x, b + dy + y, outline)
        for (a, b), c in other.items():
            self.dot(a + x, b + y, c)

    def ppm(self, path):
        with open(path, "wb") as f:
            f.write(b"P6 %d %d 255\n" % (self.w, self.h))
            f.write(b"".join(bytes.fromhex(self.get((x, y), "#000000")[1:])
                             for y in range(self.h) for x in range(self.w)))

    def paths(self):
        runs = {}
        for (x, y), c in sorted(self.items(), key=lambda p: (p[0][1], p[0][0])):
            r = runs.setdefault(c, [])
            if r and r[-1][1] == y and r[-1][0] + r[-1][2] == x:
                r[-1][2] += 1
            else:
                r.append([x, y, 1])
        return "".join(f'<path fill="{c}" d="' + "".join(f"M{x} {y}h{n}v1h-{n}z" for x, y, n in rs) + '"/>'
                       for c, rs in runs.items())


# Blackletter: strokes traced with a slanted "pen nib", the way a scribe's quill makes
# thick verticals and thin diagonals. y counts up from the baseline. (strokes, advance width)
QUILL = {
    "N": ([[(1, 19), (4, 22), (4, 2), (1, -1)], [(4, 21), (13, 3)], [(13, 22), (13, 0)], [(13, 22), (16, 20)]], 21),
    "i": ([[(-1, 12), (1, 14), (1, 1), (3, 0)], [(1, 19), (2, 20)]], 8),
    "l": ([[(-1, 20), (1, 22), (1, 1), (3, 0)]], 8),
    "a": ([[(0, 12), (3, 14), (8, 13), (8, 1), (10, 0)], [(8, 8), (3, 8), (0, 6), (0, 2), (3, 0), (8, 3)]], 15),
    "y": ([[(-1, 12), (1, 14), (1, 2), (4, 0), (8, 3)], [(8, 14), (8, -1), (5, -5), (0, -6)]], 14),
    "R": ([[(1, 19), (4, 22), (4, 2), (1, -1)], [(4, 21), (9, 22), (13, 19), (13, 14), (9, 11), (5, 11)],
           [(8, 11), (13, 2), (16, 0)]], 21),
    "u": ([[(-1, 12), (1, 14), (1, 2), (4, 0), (8, 3)], [(8, 14), (8, 1), (10, 0)]], 15),
    "t": ([[(3, 19), (3, 2), (5, 0), (8, 2)], [(-1, 14), (7, 14)]], 11),
    " ": ([], 9),
}


def quill(s, scale=1.0, nib=4):
    p = Pic(999, 999)
    x = 6
    for ch in s:
        strokes, adv = QUILL[ch]
        for st in strokes:
            for (x1, y1), (x2, y2) in zip(st, st[1:]):
                n = int(max(abs(x2 - x1), abs(y2 - y1)) * scale * 2) or 1
                for k in range(n + 1):
                    px = x + (x1 + (x2 - x1) * k / n) * scale
                    py = 40 - (y1 + (y2 - y1) * k / n) * scale
                    for i in range(nib):
                        p[round(px) + i, round(py) - i // 2] = "#"
                        p[round(px) + i, round(py) - i // 2 + 1] = "#"
        x += adv * scale + (nib - 4)
    return p


def title(pic, x, base, s, cols, outline, scale=1.0, nib=4, drop=None):
    q = quill(s, scale, nib)
    top, bot = min(y for _, y in q), max(y for _, y in q)
    out = Pic(999, 999)
    for (a, b) in q:
        out[a, b] = cols[min(len(cols) - 1, (b - top) * len(cols) // (bot - top + 1))]
        if (a, b - 1) not in q:
            out[a, b] = cols[0]
    if drop:
        for d in (2, 1):
            pic.paste(Pic_fill(q, drop), x - 6 + d, base - 40 + d, drop)
    pic.paste(out, x - 6, base - 40, outline)


def Pic_fill(q, c):
    p = Pic(999, 999)
    p.update({k: c for k in q})
    return p


def quill_width(s, scale=1.0, nib=4):
    q = quill(s, scale, nib)
    return max(x for x, _ in q) - 6
