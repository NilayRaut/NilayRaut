"""Draws the README's map and project landmarks as pixel-art SVGs. Standard library only.

    python scripts/draw_map.py

A picture (Pic) is a dict of {(x, y): colour}. Each landmark is a function that draws around
its own origin (0, 0 = middle of its base), so the map and the project cards share the art.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H = 380, 190
INK, PAPER, LIGHT, SHADE = "#3b2417", "#ecd8a6", "#f7ebc8", "#d3b57c"
RED, DRED, BLUE, DBLUE, GREEN, DGREEN, GOLD = "#b5342a", "#7d1f1d", "#3c6e9e", "#244868", "#5c8444", "#36562c", "#dca437"
STONE, DSTONE, WOOD, DWOOD, SEA = "#d9cfb8", "#a2917a", "#a06a3c", "#6b4226", "#b4ccb8"


class Pic(dict):
    def dot(self, x, y, c): self[round(x), round(y)] = c

    def rect(self, x, y, w, h, c):
        for j in range(h):
            for i in range(w): self.dot(x + i, y + j, c)

    def line(self, x1, y1, x2, y2, c, t=1):
        n = int(max(abs(x2 - x1), abs(y2 - y1), 1))
        for k in range(n + 1): self.rect(round(x1 + (x2 - x1) * k / n), round(y1 + (y2 - y1) * k / n), t, t, c)

    def disc(self, cx, cy, r, c, ry=None):
        ry = ry or r
        for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
            for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
                if ((x - cx) / (r + .3)) ** 2 + ((y - cy) / (ry + .3)) ** 2 <= 1: self.dot(x, y, c)

    def poly(self, pts, c):
        for y in range(math.floor(min(p[1] for p in pts)), math.ceil(max(p[1] for p in pts)) + 1):
            xs = sorted(a + (y + .01 - b) * (d - a) / (e - b) for (a, b), (d, e) in zip(pts, pts[1:] + pts[:1]) if (b <= y + .01 < e) or (e <= y + .01 < b))
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(round(a), round(b) + 1): self.dot(x, y, c)

    def paste(self, other, x=0, y=0, outline=None):
        if outline:
            for a, b in other:
                for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if (a + i, b + j) not in other: self.dot(a + i + x, b + j + y, outline)
        for (a, b), c in other.items(): self.dot(a + x, b + y, c)

    def paths(self):
        runs = {}
        for (x, y), c in sorted(self.items(), key=lambda p: (p[0][1], p[0][0])):
            r = runs.setdefault(c, [])
            if r and r[-1][1] == y and r[-1][0] + r[-1][2] == x: r[-1][2] += 1
            else: r.append([x, y, 1])
        return "".join(f'<path fill="{c}" d="' + "".join(f"M{x} {y}h{n}v1h-{n}z" for x, y, n in rs) + '"/>' for c, rs in runs.items())


# ---------------------------------------------------------------- lettering
SERIF = {k: v.split("/") for k, v in {
    "A": "...#.../..##.../..#.#../.#..#../.####../.#...#./###.###", "B": "####./.#..#/.#..#/.###./.#..#/.#..#/####.",
    "C": ".####/#...#/#..../#..../#..../#...#/.###.", "D": "####../.#..#./.#...#/.#...#/.#...#/.#..#./####..",
    "E": "#####/.#..#/.#.#./.###./.#.#./.#..#/#####", "F": "#####/.#..#/.#.#./.###./.#.#./.#.../###..",
    "G": ".####./#....#/#...../#..###/#...#./#...#./.###..", "H": "###.###/.#...#./.#...#./.#####./.#...#./.#...#./###.###",
    "I": "###/.#./.#./.#./.#./.#./###", "L": "###../.#.../.#.../.#.../.#.../.#..#/#####", "M": "##...##/.##.##./.#.#.#./.#.#.#./.#...#./.#...#./###.###",
    "N": "##..###/.##..#./.#.#.#./.#.#.#./.#..##./.#..##./###..#.", "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.", "P": "####./.#..#/.#..#/.###./.#.../.#.../###..",
    "R": "####../.#..#./.#..#./.###../.#.#../.#..#./###..##", "S": ".####/#...#/#..../.###./....#/#...#/####.", "T": "#####/#.#.#/..#../..#../..#../..#../.###.",
    "U": "###.###/.#...#./.#...#./.#...#./.#...#./.#...#./..###..", "W": "###.###/.#...#./.#...#./.#.#.#./.#.#.#./.##.##./.#...#.", "?": ".###./#...#/....#/..##./..#../...../..#..", " ": "...",
}.items()}


def words(p, x, y, s, c, halo=None, middle=True):
    """Small serif capitals. middle=True centres them on x."""
    if middle: x -= (sum(len(SERIF[ch][0]) + 1 for ch in s) - 1) // 2
    q = Pic()
    for ch in s:
        for j, row in enumerate(SERIF[ch]):
            for i, b in enumerate(row):
                if b == "#": q.dot(x + i, y + j, c)
        x += len(SERIF[ch][0]) + 1
    if halo:
        for a, b in q:
            for i in (-1, 0, 1):
                for j in (-1, 0, 1): p.dot(a + i, b + j, halo)
    p.paste(q)


# Blackletter: strokes traced with a slanted pen nib, as a scribe's quill would. (strokes, advance)
QUILL = {
    "N": ([[(1, 19), (4, 22), (4, 2), (1, -1)], [(4, 21), (13, 3)], [(13, 22), (13, 0)], [(13, 22), (16, 20)]], 21),
    "i": ([[(-1, 12), (1, 14), (1, 1), (3, 0)], [(0, 20), (1, 19)]], 8), "l": ([[(-1, 20), (1, 22), (1, 1), (3, 0)]], 8),
    "a": ([[(0, 12), (3, 14), (8, 13), (8, 1), (10, 0)], [(8, 8), (3, 8), (0, 6), (0, 2), (3, 0), (8, 3)]], 15),
    "y": ([[(-1, 12), (1, 14), (1, 2), (4, 0), (8, 3)], [(8, 14), (8, -1), (5, -5), (0, -6)]], 14),
    "R": ([[(1, 19), (4, 22), (4, 2), (1, -1)], [(4, 21), (9, 22), (13, 19), (13, 14), (9, 11), (5, 11)], [(8, 11), (13, 2), (16, 0)]], 21),
    "u": ([[(-1, 12), (1, 14), (1, 2), (4, 0), (8, 3)], [(8, 14), (8, 1), (10, 0)]], 15),
    "t": ([[(3, 19), (3, 2), (5, 0), (8, 2)], [(-1, 14), (7, 14)]], 11), " ": ([], 9),
}


def quill(s, scale, nib):
    p, x = Pic(), 0
    for ch in s:
        for st in QUILL[ch][0]:
            for (x1, y1), (x2, y2) in zip(st, st[1:]):
                n = int(max(abs(x2 - x1), abs(y2 - y1)) * scale * 2) or 1
                for k in range(n + 1):
                    a, b = round(x + (x1 + (x2 - x1) * k / n) * scale), round(-(y1 + (y2 - y1) * k / n) * scale)
                    for i in range(nib): p[a + i, b - i // 2] = p[a + i, b - i // 2 + 1] = INK
        x += QUILL[ch][1] * scale + nib - 4
    return p


# ---------------------------------------------------------------- landmarks (origin: middle of the base)
def university():
    p = Pic()
    for i, y in enumerate((-2, -4, -6)): p.rect(-25 + i * 2, y, 51 - i * 4, 2, STONE); p.rect(-25 + i * 2, y + 1, 51 - i * 4, 1, DSTONE)
    p.rect(-19, -26, 39, 20, "#8c7a64")
    for x in (-18, -11, -4, 3, 10, 16): p.rect(x, -25, 4, 19, LIGHT); p.rect(x + 3, -25, 1, 19, DSTONE); p.rect(x - 1, -26, 6, 1, STONE); p.rect(x - 1, -7, 6, 1, STONE)
    p.rect(-1, -18, 3, 12, INK)
    p.rect(-22, -29, 45, 3, STONE); p.rect(-22, -27, 45, 1, DSTONE)
    p.poly([(-24, -29), (0, -41), (24, -29)], RED); p.poly([(-17, -30), (0, -38), (17, -30)], LIGHT);
    p.disc(0, -33, 2, GOLD); p.line(-24, -29, 24, -29, DRED)
    p.line(0, -50, 0, -42, INK); p.rect(1, -50, 9, 5, RED); p.rect(1, -46, 9, 1, DRED)
    return p


def castle():
    p = Pic()
    p.poly([(-28, 0), (-23, -7), (22, -8), (29, 0)], "#b89c6c"); p.poly([(6, 0), (14, -7), (22, -8), (29, 0)], "#927448")
    def tower(x, w, top, roof):
        p.rect(x, top, w, -5 - top, STONE); p.rect(x + w - max(2, w // 3), top, max(2, w // 3), -5 - top, DSTONE)
        for i in range(-1, w + 1, 3): p.rect(x + i, top - 2, 2, 3, STONE if i < w * .6 else DSTONE)
        if roof: p.poly([(x - 2, top - 2), (x + (w - 1) / 2, top - 2 - roof), (x + w + 1, top - 2)], BLUE); p.poly([(x + w / 2, top - 2), (x + (w - 1) / 2, top - 2 - roof), (x + w + 1, top - 2)], DBLUE)
        p.rect(x + w // 2 - 1, top + 5, 2, 4, INK)
    tower(-6, 13, -36, 10); p.rect(-15, -21, 31, 16, STONE); p.rect(-15, -21, 31, 1, LIGHT)
    for i in range(-15, 15, 4): p.rect(i, -23, 2, 2, STONE)
    for x, y in ((-12, -16), (9, -17), (-11, -9), (10, -10), (-13, -12), (12, -13)): p.rect(x, y, 3, 1, DSTONE)
    tower(-23, 10, -27, 10); tower(14, 10, -27, 10)
    p.rect(-4, -13, 9, 8, INK); p.rect(-3, -15, 7, 2, INK); p.line(-2, -13, -2, -6, WOOD); p.line(0, -14, 0, -6, WOOD); p.line(2, -13, 2, -6, WOOD)
    p.poly([(-4, -26), (4, -26), (4, -21), (0, -17), (-4, -21)], GOLD); p.poly([(-3, -25), (3, -25), (3, -21), (0, -18), (-3, -21)], BLUE); p.line(0, -25, 0, -19, LIGHT); p.line(-2, -23, 2, -23, LIGHT)
    p.line(0, -55, 0, -49, INK); p.poly([(1, -55), (10, -53), (1, -50)], RED)
    return p


def apothecary():
    p = Pic()
    p.rect(-20, -18, 34, 18, LIGHT); p.rect(9, -18, 5, 18, SHADE)
    for x in (-20, -9, 3, 13): p.rect(x, -18, 1, 18, DWOOD)
    p.rect(-20, -18, 34, 1, DWOOD); p.rect(-20, -1, 34, 1, DWOOD); p.line(-19, -2, -10, -16, WOOD)
    p.poly([(-24, -18), (-15, -37), (10, -37), (18, -18)], WOOD); p.poly([(6, -18), (4, -37), (10, -37), (18, -18)], DWOOD)
    for y in range(-34, -18, 4): p.line(-23 + (-18 - y) // 2 + 1, y, 16 - (-18 - y) // 2, y, DWOOD)
    p.poly([(-13, -20), (-4, -33), (5, -20)], LIGHT); p.line(-14, -20, -4, -34, DWOOD, 2); p.line(-4, -34, 6, -20, DWOOD, 2); p.rect(-7, -26, 6, 6, "#ffd66e"); p.line(-4, -26, -4, -21, DWOOD); p.line(-7, -23, -2, -23, DWOOD)
    p.rect(8, -45, 5, 9, DRED); p.rect(7, -46, 7, 2, RED)
    p.rect(-7, -13, 8, 13, DWOOD); p.rect(-6, -12, 6, 12, WOOD); p.dot(-1, -6, GOLD)
    p.rect(4, -14, 8, 9, DWOOD); p.rect(5, -13, 6, 7, "#ffd66e")
    for x, c in ((5, RED), (8, BLUE), (10, GREEN)): p.rect(x, -9, 2 if x < 10 else 1, 3, c)
    p.rect(14, -25, 14, 1, INK); p.line(18, -24, 18, -22, INK); p.line(26, -24, 26, -22, INK)
    p.rect(15, -22, 14, 14, LIGHT); p.rect(15, -9, 14, 1, SHADE); p.rect(20, -20, 4, 10, GREEN); p.rect(17, -17, 10, 4, GREEN); p.rect(20, -20, 1, 10, "#8cb468"); p.rect(17, -17, 10, 1, "#8cb468")
    return p


def marsh(trees=((-25, 30, 1), (27, 34, -1))):
    p = Pic()
    p.disc(0, -4, 33, "#466a5c", 9); p.disc(0, -5, 30, "#2c4c48", 7); p.disc(3, -5, 24, "#1f3a3c", 5)
    for x, y, n in ((-24, -2, 8), (12, -1, 9), (-6, 1, 7), (18, -6, 6), (-20, -8, 5)): p.rect(x, y, n, 1, "#7ea08a")
    for x, h, s in trees:                        # dead trees
        p.line(x, -4, x, -h, "#4a3628", 2); p.line(x, -h + 8, x + 8 * s, -h - 1, "#4a3628"); p.line(x + 8 * s, -h - 1, x + 11 * s, -h, "#4a3628"); p.line(x, -h + 14, x - 6 * s, -h + 6, "#4a3628"); p.line(x + 4 * s, -h + 4, x + 4 * s, -h - 3, "#4a3628"); p.line(x, -h, x - 3 * s, -h - 5, "#4a3628")
    for x in (-32, -15, 16, 32):
        for i in (-2, 0, 2): p.line(x + i, 1, x + i * 1.5, -7 - (x + i) % 3, DGREEN)
        p.rect(x, -10, 1, 3, WOOD)
    return p


def ghost():
    p = Pic(); w, s = "#fbf6e6", "#bcc8cc"
    p.disc(0, -25, 9, w, 9); p.rect(-9, -25, 19, 18, w); p.rect(6, -24, 4, 17, s); p.rect(8, -26, 2, 3, s)
    for x in (-9, -3, 3): p.rect(x, -7, 4, 3, w)
    p.rect(9, -7, 1, 2, s); p.rect(6, -7, 1, 3, s)
    p.rect(-6, -27, 4, 5, INK); p.rect(2, -27, 4, 5, INK); p.rect(-5, -27, 1, 2, w); p.rect(3, -27, 1, 2, w); p.disc(0, -18, 2, INK, 2.4)
    p.line(-10, -18, -14, -21, w, 3); p.line(8, -18, 13, -22, s, 3)
    return p


def seeker():
    """The traveller: cloak, hat, raised lantern."""
    p = Pic()
    p.poly([(-3, -13), (3, -13), (6, -1), (-6, -1)], RED); p.poly([(-3, -13), (-1, -13), (-2, -1), (-6, -1)], DRED); p.rect(-4, -1, 3, 2, INK); p.rect(2, -1, 3, 2, INK)
    p.rect(-3, -18, 7, 6, "#d9a070"); p.rect(2, -16, 1, 2, INK); p.rect(-6, -20, 13, 2, DWOOD); p.poly([(-3, -20), (-2, -24), (3, -24), (4, -20)], WOOD); p.rect(-3, -21, 8, 1, GOLD)
    p.line(3, -10, 9, -14, RED, 2); p.rect(11, -15, 1, 3, INK); p.rect(8, -12, 7, 8, INK); p.rect(9, -11, 5, 6, "#ffc84a"); p.rect(10, -10, 3, 4, "#fff6c8")
    return p


# ---------------------------------------------------------------- the map
def noise(seed):
    rnd = random.Random(seed); waves = [(rnd.uniform(.02, .2), rnd.uniform(0, 6.3), rnd.uniform(.4, 1)) for _ in range(9)]
    return lambda t: sum(a * math.sin(t * f + o) for f, o, a in waves) / 3


def curve(pts):
    """Smooth path through every point (a Catmull-Rom spline), about one step per pixel."""
    pts = [pts[0]] + pts + [pts[-1]]; out = []
    for a, b, c, d in zip(pts, pts[1:], pts[2:], pts[3:]):
        n = int(math.dist(b, c) * 1.1)
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    return out + [pts[-1]]


def mountain(p, x, y, h, seed):
    rnd, q, l, r, sp = random.Random(seed), Pic(), 0.0, 0.0, 0
    for k in range(h):
        l += rnd.uniform(.4, 1.25); r += rnd.uniform(.5, 1.35); sp += rnd.choice((-1, 0, 0, 1))
        for i in range(round(-l), round(r) + 1):
            c = LIGHT if i < sp else SHADE
            if i >= sp and (i - k) % 4 == 0 and k > 3: c = "#8a6540"
            if k < h * .28 + (i % 3): c = "#fffaf0" if i < sp else "#e4d4b0"
            q[i, k - h] = c
        q[round(-l), k - h] = INK; q[round(r), k - h] = INK
    q[0, -h - 1] = INK; p.paste(q, x, y)


def tree(p, x, y, kind):
    q = Pic(); q.rect(0, -2, 1, 3, DWOOD)
    if kind: q.poly([(-3, -2), (0, -10), (3, -2)], GREEN); q.poly([(1, -2), (0, -10), (3, -2)], DGREEN)
    else: q.disc(0, -5, 3, GREEN); q.disc(1, -4, 2, DGREEN); q.rect(-2, -7, 2, 2, "#86aa5c")
    p.paste(q, x, y, INK)


def the_map():
    p, rnd = Pic(), random.Random(11); t, b, l, r = (noise(k) for k in (1, 2, 3, 4)); sheet = set()
    for y in range(H):
        for x in range(W):
            d = min(x - 4 - 2 * l(y * 1.7), W - 5 - x - 2 * r(y * 1.7), y - 4 - 1.6 * t(x * 1.7), H - 5 - y - 1.6 * b(x * 1.7))
            if d < 0: continue
            sheet.add((x, y)); p.dot(x, y, INK if d < 1 else "#a87a44" if d < 2.4 else "#cfa968" if d < 5 else "#dfc48a" if d < 9 else PAPER)
    for _ in range(12):                                                   # a few faint stains, no speckle
        cx, cy, rr = rnd.randrange(20, W - 20), rnd.randrange(20, H - 20), rnd.randrange(8, 22); f = noise(rnd.random())
        for y in range(cy - rr, cy + rr):
            for x in range(cx - rr * 2, cx + rr * 2):
                if p.get((x, y)) == PAPER and math.hypot((x - cx) / 2, y - cy) < rr * (.75 + .2 * f(math.atan2(y - cy, x - cx) * 14)): p.dot(x, y, "#e8d19b")
    n = noise(9); shore = lambda x: 163 + 3.2 * n(x * .8) + 3 * math.sin(x * .021 + .5)
    for x in range(W):                                                    # sea with echo lines along the coast
        s = round(shore(x))
        for y in range(s, H):
            if (x, y) in sheet and p[x, y] in (PAPER, "#e8d19b", "#dfc48a"):
                p.dot(x, y, INK if y == s else "#7fa393" if y - s in (3, 7) and (x // 9 + y) % 5 else SEA)
    river = curve([(188, 72), (184, 92), (190, 104), (180, 118), (185, 134), (177, 148), (180, 166)])
    for i, (x, y) in enumerate(river):
        w = 3 + i // 40; p.rect(x - 1, y, w + 2, 2, INK)
    for i, (x, y) in enumerate(river): p.rect(x, y, 3 + i // 40, 2, "#6fa0b4")
    for x, y, h in sorted(((26, 76, 15), (43, 72, 20), (62, 75, 16), (81, 79, 13), (34, 85, 13), (174, 82, 13), (190, 80, 15), (207, 84, 13), (322, 60, 15), (338, 64, 19), (354, 70, 14)), key=lambda m: m[1]):
        mountain(p, x, y, h, x * 7 + y)
    for x, y in sorted([(161, 144), (167, 142), (171, 146), (160, 151), (166, 152), (172, 152)] + [(114, 148), (120, 146), (110, 153), (116, 155), (122, 154), (127, 151)] + [(98, 100), (103, 104), (94, 106)], key=lambda q: q[1]):
        tree(p, x, y, (x + y) % 2)

    # name on a ribbon
    for s in (-1, 1):
        cx = W // 2; p.poly([(cx + s * 84, 17), (cx + s * 112, 17), (cx + s * 104, 28), (cx + s * 112, 39), (cx + s * 84, 39)], INK); p.poly([(cx + s * 84, 18), (cx + s * 110, 18), (cx + s * 103, 28), (cx + s * 110, 38), (cx + s * 84, 38)], DRED)
    rib = Pic(); rib.rect(90, 8, 201, 41, LIGHT); rib.rect(90, 46, 201, 3, SHADE); p.paste(rib, outline=INK)
    p.rect(93, 10, 195, 1, RED)
    q = quill("Nilay Raut", 1.12, 5); wd = max(x for x, _ in q); p.paste(q, (W - wd) // 2, 38)
    plate = Pic(); plate.rect(122, 51, 137, 12, RED); plate.rect(122, 61, 137, 2, DRED); p.paste(plate, outline=INK); words(p, W // 2, 53, "AI RESEARCH ENGINEER", "#fff3d2")

    # places, then their labels
    spots = {"uni": (54, 134), "aegis": (136, 121), "fda": (228, 139), "marsh": (326, 120)}
    road = curve([(54, 137), (76, 138), (90, 130), (106, 125), (136, 124), (164, 126), (182, 127), (196, 128), (208, 137), (228, 143), (252, 143), (268, 136), (284, 129)])
    wash = Pic()
    for x, y in road: wash.rect(x - 1, y - 1, 4, 4, "#e3c58c")
    for (x, y), c in wash.items():
        if p.get((x, y)) not in (INK, None, "#6fa0b4"): p.dot(x, y, c)
    br = Pic(); br.rect(174, 124, 18, 8, WOOD); [br.rect(x, 124, 1, 8, DWOOD) for x in range(176, 192, 3)]; br.rect(173, 123, 20, 1, DWOOD); br.rect(173, 132, 20, 1, DWOOD); p.paste(br, outline=INK)
    for art, key in ((university(), "uni"), (castle(), "aegis"), (apothecary(), "fda"), (marsh([(27, 34, -1)]), "marsh")): p.paste(art, *spots[key], outline=INK)
    words(p, 56, 143, "NORTHEASTERN", INK, PAPER); words(p, 136, 130, "AEGIS", INK, PAPER); words(p, 228, 148, "FDA COPILOT", INK, PAPER)
    words(p, 322, 133, "HALLUCINATION", INK, PAPER); words(p, 322, 142, "RESEARCH", INK, PAPER)

    # sea serpent and compass
    q = Pic(); wl = 178                                                   # waterline
    for cx, rr in ((301, 9), (321, 7), (337, 5)):
        for y in range(rr + 1):
            for x in range(-rr, rr + 1):
                if rr - 5 < math.hypot(x, y) <= rr + .3: q.dot(cx + x, wl - y, "#8cb468" if math.hypot(x, y) < rr - 3 else GREEN if x < rr * .4 else DGREEN)
        q.poly([(cx - 2, wl - rr), (cx, wl - rr - 3), (cx + 2, wl - rr)], DGREEN)
    q.poly([(345, wl), (350, wl - 7), (354, wl - 4), (349, wl)], DGREEN)
    q.poly([(277, wl), (276, wl - 9), (274, wl - 14), (281, wl - 15), (285, wl - 8), (285, wl)], GREEN); q.poly([(282, wl - 12), (285, wl - 8), (285, wl), (283, wl)], DGREEN); q.line(278, wl - 8, 279, wl, "#8cb468")
    q.poly([(264, wl - 15), (270, wl - 20), (280, wl - 20), (283, wl - 15), (279, wl - 11), (265, wl - 11)], GREEN); q.line(265, wl - 12, 276, wl - 12, "#8cb468"); q.poly([(276, wl - 20), (281, wl - 25), (283, wl - 16)], DGREEN)
    p.paste(q, outline=INK); p.rect(271, wl - 18, 3, 3, LIGHT); p.rect(271, wl - 17, 1, 2, INK); p.line(263, wl - 13, 258, wl - 11, RED); p.dot(258, wl - 13, RED)
    for a, n in ((274, 15), (290, 9), (305, 7), (313, 5), (324, 5), (331, 3), (338, 5), (344, 8)): p.rect(a, wl + 1, n, 1, "#7fa393")
    words(p, 160, 173, "HERE BE UNSOURCED CLAIMS", "#17383a", SEA)
    cx, cy = 34, 32
    p.disc(cx, cy, 11, INK); p.disc(cx, cy, 10, LIGHT); p.disc(cx, cy, 7, SHADE); p.disc(cx, cy, 6, LIGHT)
    words(p, cx, cy - 21, "N", INK)
    for a, bb, c in ((0, 11, INK), (-11, 0, INK), (11, 0, INK), (0, -12, RED)): p.poly([(cx + a, cy + bb), (cx + (2 if bb else 0), cy + (2 if a else 0)), (cx - (2 if bb else 0), cy - (2 if a else 0))], c)

    # moving parts: the route inks itself in, the ghost drifts
    legs = [Pic() for _ in range(20)]
    for i, (x, y) in enumerate(road):
        if i % 7 < 4 and not (p.get((round(x), round(y))) == INK and y < 118): legs[min(19, i * 20 // len(road))].rect(x, y, 2, 2, RED)
    g = Pic(); g.paste(ghost(), 326, 115, INK)
    me = Pic(); me.paste(seeker(), 286, 129, INK)
    say = Pic(); box = Pic(); box.rect(260, 82, 52, 13, "#fffaf0"); box.poly([(284, 95), (290, 95), (287, 100)], "#fffaf0"); say.paste(box, outline=INK); words(say, 286, 85, "SOURCE?", RED)
    css = ("@keyframes ink{from{opacity:0}}.r{animation:ink .25s steps(2) backwards}@keyframes drift{50%{transform:translateY(-4px)}}.g{animation:drift 3.6s steps(4) infinite}"
           "@media(prefers-reduced-motion:reduce){.r,.g{animation:none}}")
    body = p.paths() + "".join(f'<g class="r" style="animation-delay:{.4 + i * .16:.2f}s">{q.paths()}</g>' for i, q in enumerate(legs))
    body += f'<g class="g">{g.paths()}</g>{me.paths()}<g class="r" style="animation-delay:3.7s">{say.paths()}</g>'
    save("map.svg", 0, 0, W, H, "Map of Nilay Raut's work", body, css, 4)


def save(name, x, y, w, h, title, body, css="", scale=3):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w*scale}" height="{h*scale}" shape-rendering="crispEdges" role="img"><title>{title}</title>'
                            + (f"<style>{css}</style>" if css else "") + body + "</svg>\n")


def cards():
    """Each landmark on its own scrap of parchment, for the project list."""
    for name, parts in (("aegis", [(castle(), 0, 0)]), ("fda", [(apothecary(), -3, -2)]), ("research", [(marsh(), 0, -3), (ghost(), 1, -8)])):
        p, n = Pic(), noise(len(name)); s = 86
        for y in range(s):
            for x in range(s):
                d = min(x - 2 - n(y), s - 3 - x - n(y + 90), y - 2 - n(x + 40), s - 3 - y - n(x + 170))
                if d >= 0: p.dot(x, y, INK if d < 1 else "#cfa968" if d < 3 else PAPER)
        for a, x, y in parts: p.paste(a, 43 + x, 74 + y, INK)
        save(f"{name}.svg", 0, 0, s, s, f"{name.title()} landmark", p.paths())


if __name__ == "__main__":
    the_map()
    cards()
