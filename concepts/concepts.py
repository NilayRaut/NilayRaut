"""Four medieval banner directions. Run: python concepts/concepts.py [outdir]"""
import math, random, sys
from pathlib import Path
from px import Pic, title, quill_width

W, H = 320, 120
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent


def ridge(rnd, x0, x1, base, amp, rough):
    """Mountain skyline by midpoint displacement: split a line, nudge the middle, repeat."""
    pts = [base - rnd.random() * amp, base - rnd.random() * amp]
    while len(pts) < x1 - x0 + 1:
        new = []
        for a, b in zip(pts, pts[1:]):
            new += [a, (a + b) / 2 + (rnd.random() - .5) * amp]
        pts = new + [pts[-1]]
        amp *= rough
    n = x1 - x0
    return [pts[int(i * (len(pts) - 1) / n)] for i in range(n + 1)]


def peak(p, cx, top, base, spread, dark, light, snow=None, seed=0):
    """One mountain: lit left face, shaded right face, jagged spine and snow line."""
    rnd = random.Random(seed)
    spine = cx
    lw = rw = 0.0
    for y in range(top, base):
        spine += rnd.choice((-1, 0, 0, 1))
        lw += spread * rnd.uniform(.5, 1.5)
        rw += spread * rnd.uniform(.5, 1.5)
        for x in range(int(cx - lw), int(cx + rw) + 1):
            lit = x < spine
            c = light if lit else dark
            if snow and y - top < 9 + 4 * math.sin(x * .9 + seed) + 2 * math.sin(x * 2.3):
                c = snow[0] if lit else snow[1]
            p.dot(x, y, c)


def fire(p, x, y, s=1):
    p.disc(x, y - 2 * s, 2 * s, "#d8481e", 3 * s)
    p.disc(x, y - 2 * s, 1.3 * s, "#ff9a2e", 2 * s)
    p.disc(x, y - 1 * s, .6 * s, "#fff0a8", 1 * s)
    p.dot(x + s, y - 5 * s, "#ff9a2e"); p.dot(x - s, y - 6 * s, "#d8481e")


def tagline(p, c, shadow):
    s = "AI RESEARCH ENGINEER"
    p.small((W - len(s) * 6) // 2, 109, s, c, shadow)


def centred(s, scale=1.0, nib=4):
    return (W - quill_width(s, scale, nib)) // 2


# ---------------------------------------------------------------- 1. beacons
def beacons():
    p = Pic(W, H)
    p.grad(0, 0, W, 92, ["#0b1526", "#13263d", "#1f4257", "#3f6b74", "#8f9a7c", "#e0b36a", "#f2cf8a"])
    rnd = random.Random(3)
    for _ in range(60):
        x, y = rnd.randrange(W), rnd.randrange(40)
        p.dot(x, y, rnd.choice(("#dfe9e6", "#6f93a0", "#40677a")))
    for cx, top, sp in ((30, 52, .9), (78, 54, .8), (128, 56, 1), (170, 53, .8), (222, 53, .9), (268, 54, .9), (312, 48, .8)):
        peak(p, cx, top, 100, sp, "#46707a", "#5f8a8c", ("#e9dcb6", "#8fb0ac"), cx)
    for cx, top, sp in ((4, 62, 1.1), (56, 64, 1.0), (110, 70, 1.2), (150, 66, 1), (200, 68, 1.2), (246, 62, 1), (296, 66, 1.1)):
        peak(p, cx, top, 110, sp, "#1f3c4c", "#2f5563", ("#a8bdb4", "#4f7a84"), cx + 9)
    for x, y, s in ((222, 52, 1), (170, 52, 1), (78, 53, 1), (150, 65, 1), (110, 69, 1)):
        p.glow(x, y - 2, 9, "#e0803a", .7); fire(p, x, y, s)
    # near ridge, dark
    r = ridge(random.Random(12), 0, W, 104, 12, .55)
    for x in range(W):
        lift = 16 * math.exp(-((x - 268) / 26) ** 2) + 9 * math.exp(-((x - 52) / 30) ** 2)
        y0 = int(r[x] - lift)
        for y in range(y0, H):
            p.dot(x, y, "#3d5a52" if y == y0 else "#14232c" if (x * 7 + y * 3) % 11 else "#1c313a")
    # great beacon brazier, right
    bx = 270; by = min(y for y in range(60, H) if p[bx, y] == "#3d5a52")
    p.glow(bx, by - 18, 26, "#a8552c", .55); p.glow(bx, by - 18, 15, "#ee9440", .6)
    for k in range(4):
        w = 14 - k * 2
        p.rect(bx - w // 2, by - 2 - k * 3, w, 3, "#5b4a44"); p.rect(bx - w // 2, by - 2 - k * 3, w, 1, "#9a7a5c")
        for i in range(k % 2 * 2, w, 5): p.rect(bx - w // 2 + i, by - 2 - k * 3, 1, 3, "#2b2526")
    fire(p, bx, by - 13, 3)
    # cloaked wanderer with staff, left
    wx = 48; wy = min(y for y in range(60, H) if p[wx, y] == "#3d5a52") + 2
    t = Pic(999, 999)
    t.poly([(20, 6), (24, 6), (28, 14), (31, 30), (12, 30), (16, 14)], "#4a5a48")
    t.poly([(22, 7), (24, 7), (28, 14), (31, 30), (24, 30)], "#7a8a5c")
    t.poly([(20, 0), (25, 1), (27, 6), (26, 9), (18, 9), (17, 5)], "#4a5a48")
    t.poly([(23, 3), (26, 4), (27, 8), (24, 8)], "#e2b07a")
    t.rect(23, 6, 3, 3, "#d8cfc0"); t.rect(24, 9, 2, 3, "#d8cfc0")
    t.line(12, 30, 10, 24, "#33423a"); t.line(15, 20, 19, 12, "#33423a")
    t.line(33, 2, 32, 31, "#8a5f3a"); t.rect(32, 0, 3, 2, "#c8915a"); t.rect(28, 15, 5, 2, "#e2b07a")
    t.rect(17, 31, 3, 1, "#2a1f1c"); t.rect(25, 31, 3, 1, "#2a1f1c")
    p.paste(t, wx - 20, wy - 32, "#0b1526")
    title(p, centred("Nilay Raut", 1.15, 5), 38, "Nilay Raut", ["#fff4cf", "#f6d98a", "#dca548", "#a86a28"], "#0b1526", 1.15, 5, "#0b1526")
    tagline(p, "#e9dcb6", "#0b1526")
    return p


# ---------------------------------------------------------------- 2. duel
def knight(t):
    steel, lit, dk = "#8a93a3", "#d5dbe2", "#4c5464"
    red, rdk = "#a8262e", "#651a26"
    t.poly([(10, 12), (18, 11), (16, 28), (10, 44), (-3, 47), (4, 28)], rdk)            # cloak
    t.poly([(10, 12), (13, 12), (8, 32), (3, 46), (-3, 47), (4, 28)], red)
    t.poly([(13, 32), (19, 32), (17, 46), (12, 46)], dk); t.poly([(21, 32), (27, 32), (30, 46), (25, 46)], steel)
    t.rect(11, 46, 8, 2, dk); t.rect(25, 46, 8, 2, steel); t.rect(25, 46, 8, 1, lit)
    t.rect(26, 37, 4, 3, lit); t.rect(14, 37, 4, 2, steel)
    t.poly([(12, 13), (26, 13), (27, 26), (28, 38), (21, 36), (13, 38), (12, 26)], red)    # tabard
    t.poly([(12, 13), (17, 13), (17, 37), (13, 38), (12, 26)], rdk)
    t.rect(12, 26, 16, 2, "#5b3a22"); t.rect(20, 26, 3, 2, "#e8b84a")
    t.rect(21, 15, 2, 9, "#e8b84a"); t.rect(19, 17, 6, 2, "#e8b84a")
    t.disc(12, 15, 4, steel, 3); t.disc(27, 15, 4, steel, 3)
    t.line(9, 13, 14, 12, lit); t.line(24, 13, 30, 13, lit)
    t.rect(14, 1, 12, 11, steel); t.rect(15, 0, 10, 1, lit); t.rect(14, 1, 3, 11, dk)      # great helm
    t.rect(21, 1, 2, 11, "#e8b84a"); t.rect(17, 5, 9, 2, "#14101a"); t.rect(21, 5, 2, 2, "#e8b84a")
    for y in (8, 10): t.rect(24, y, 1, 1, "#14101a"); t.rect(19, y, 1, 1, "#14101a")
    t.line(27, 17, 33, 23, steel, 3); t.line(14, 19, 32, 25, dk, 3); t.rect(32, 22, 4, 5, lit)
    # greatsword: pommel, grip, cross-guard, blade
    t.line(32, 28, 36, 20, "#5b3a22", 2); t.rect(31, 28, 3, 3, "#e8b84a")
    t.line(32, 17, 41, 21, "#e8b84a", 2)
    t.line(37, 18, 49, -8, dk, 3); t.line(37, 18, 49, -8, lit, 2); t.dot(50, -10, lit)


def wraith(t):
    a, b, c = "#1c2434", "#2f4058", "#5a7f98"
    t.poly([(14, 2), (22, 0), (29, 5), (32, 18), (37, 34), (34, 46), (30, 41), (26, 48), (21, 42), (15, 47), (12, 41), (6, 46), (7, 30), (10, 16)], b)
    t.poly([(22, 0), (29, 5), (32, 18), (37, 34), (34, 46), (30, 41), (26, 48), (23, 30)], a)
    t.line(14, 3, 9, 28, c); t.line(9, 28, 7, 42, c); t.line(17, 14, 15, 40, a); t.line(21, 0, 14, 3, c)
    t.poly([(12, 5), (19, 3), (22, 8), (20, 14), (13, 14), (11, 10)], "#070a12")
    t.rect(12, 8, 2, 2, "#8ff5e4"); t.rect(16, 8, 2, 2, "#8ff5e4"); t.dot(13, 8, "#ffffff"); t.dot(17, 8, "#ffffff")
    t.line(12, 20, 0, 22, b, 4); t.line(12, 20, 0, 21, c)
    for i in range(3): t.line(0, 21 + i * 2, -4, 20 + i * 3, "#a9c4c8")
    # crooked spectral blade
    t.line(-2, 27, -5, 16, "#3a2c3a", 2); t.line(-6, 15, 1, 14, "#a9c4c8")
    t.line(-5, 13, -14, -7, "#3f8f94", 3); t.line(-5, 13, -14, -7, "#8ff5e4")


def duel():
    p = Pic(W, H); rnd = random.Random(5)
    p.grad(0, 0, W, 100, ["#120d18", "#241320", "#45182a", "#7c2430", "#c4482e", "#f08a3c"])
    for _ in range(26):                                                                  # smoke
        x, y = rnd.randrange(W), rnd.randrange(8, 62)
        p.glow(x, y, rnd.randrange(8, 20), rnd.choice(("#241320", "#1a101c", "#38182a")), .5)
    c1, c2 = "#3a1626", "#22101e"                                                        # burning castle
    def tower(x, w, h, c, roof=False):
        p.rect(x, 98 - h, w, h, c)
        if roof: p.poly([(x - 2, 98 - h), (x + w // 2, 84 - h), (x + w + 1, 98 - h)], c)
        else:
            for i in range(-1, w + 1, 4): p.rect(x + i, 95 - h, 2, 3, c)
        for j in range(98 - h + 5, 90, 9): p.rect(x + w // 2, j, 1, 3, "#f8b24e")
    for a in ((60, 14, 38, c1), (84, 10, 50, c1, True), (226, 14, 40, c1), (212, 9, 52, c1, True)): tower(*a)
    p.rect(66, 74, 60, 24, c1); p.rect(190, 76, 44, 22, c1)
    for x in list(range(66, 126, 5)) + list(range(190, 234, 5)): p.rect(x, 72 if x < 130 else 74, 3, 3, c1)
    for a in ((0, 18, 46, c2), (24, 11, 34, c2, True), (300, 20, 50, c2), (284, 11, 36, c2, True)): tower(*a)
    for x, y in ((67, 57), (108, 70), (204, 72), (233, 55)):
        p.glow(x, y, 9, "#f08a3c", .6); fire(p, x, y + 2, 2)
    for x in range(W):                                                                   # ash and snow field
        y0 = int(96 + 2 * math.sin(x * .05) + math.sin(x * .21))
        for y in range(y0, H):
            t = (y - y0) / (H - y0)
            cols = ("#e2c3b4", "#b58a8a", "#6c4f62", "#3a2a40")
            k = t * 3; i = min(int(k), 2)
            p.dot(x, y, cols[i + ((k - i) * 16 > [0, 8, 2, 10, 12, 4, 14, 6][(x + y * 5) % 8] + 1)])
    # planted spears and torn banners
    for x, top, col, dk in ((30, 50, "#c8963a", "#8a5a24"), (290, 48, "#2d6f7a", "#1c4654"), (56, 66, "#a8262e", "#651a26"), (262, 64, "#a8262e", "#651a26")):
        p.line(x, top, x, 104, "#1a0f16", 2); p.poly([(x, top - 6), (x + 2, top), (x - 1, top)], "#d5dbe2")
        d = 1 if x < 160 else -1
        for k in range(15):
            h = 15 - (k * 5 % 7 if k > 9 else 0)
            y0 = top + 3 + round(1.5 * math.sin(k * .6))
            p.rect(x + (2 + k if d > 0 else -1 - k), y0, 1, h, col if k % 6 < 4 else dk)
    for x in (120, 138, 183, 205, 88): p.line(x, 108, x + rnd.choice((-3, 4)), 97, "#2a1a28"); p.dot(x, 97, "#d5dbe2")
    p.disc(127, 107, 22, "#6c4f62", 1); p.disc(200, 107, 20, "#5a4660", 1)
    k = Pic(999, 999)
    shift = lambda f, ox, oy: [k2 for k2 in [Pic(999, 999)] if (f(Off(k2, ox, oy)) or True)][0]
    p.glow(198, 80, 26, "#2f6f74", .4)
    p.paste(shift(knight, 20, 20), 88, 39, "#120d18"); p.paste(shift(wraith, 20, 20), 164, 38, "#0b0a14")
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(96)
        if 98 < x < 226 and y > 48: continue                                             # keep faces clear
        p.dot(x, y, rnd.choice(("#ffcf6a", "#f08a3c", "#e0562e")))
    title(p, centred("Nilay Raut", 1.15, 5), 36, "Nilay Raut", ["#ffffff", "#d5dbe2", "#9aa4b4", "#5f687a"], "#120d18", 1.15, 5, "#120d18")
    tagline(p, "#fff0dc", "#241826")
    return p


class Off:
    """Draw into a picture with an offset, so sprites can use negative coordinates."""
    def __init__(self, p, ox, oy): self.p, self.ox, self.oy = p, ox, oy
    def poly(self, pts, c): self.p.poly([(x + self.ox, y + self.oy) for x, y in pts], c)
    def rect(self, x, y, w, h, c): self.p.rect(x + self.ox, y + self.oy, w, h, c)
    def dot(self, x, y, c): self.p.dot(x + self.ox, y + self.oy, c)
    def disc(self, x, y, r, c, ry=None): self.p.disc(x + self.ox, y + self.oy, r, c, ry)
    def line(self, a, b, c, d, col, t=1): self.p.line(a + self.ox, b + self.oy, c + self.ox, d + self.oy, col, t)


# ---------------------------------------------------------------- 3 & 4 share parchment
INK, RED, BLUE, GOLD, GREEN = "#3a2418", "#a82a22", "#24508a", "#dca02c", "#4a7038"


def parchment(p, seed):
    rnd = random.Random(seed)
    p.rect(0, 0, W, H, "#e9d5a4")
    for _ in range(26): p.glow(rnd.randrange(W), rnd.randrange(H), rnd.randrange(12, 34), rnd.choice(("#f1e2b8", "#dfc68e", "#f1e2b8")), .55)
    for x in range(W):
        for y in range(H):
            d = min(x, y, W - 1 - x, H - 1 - y)
            if d < 7 and (7 - d) * 2.3 > [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5][y % 4 * 4 + x % 4]:
                p.dot(x, y, "#c9a566" if d > 2 else "#a87c42")
    for _ in range(170): p.dot(rnd.randrange(W), rnd.randrange(H), "#cfb27a")


def flipped(t, axis):
    out = Pic(999, 999)
    out.update({(2 * axis - x, y): c for (x, y), c in t.items()})
    return out


def doodle_knight(p, x, y, flip=False):
    t = Pic(999, 999); o = Off(t, 60, 40)
    st, lt, dk = "#8e97a4", "#dfe4e8", "#565f70"
    o.poly([(2, 10), (12, 10), (13, 22), (1, 22)], RED); o.rect(6, 10, 2, 12, GOLD)
    o.poly([(1, 22), (6, 22), (3, 32), (-1, 32)], st); o.poly([(8, 22), (13, 22), (15, 32), (11, 32)], lt)
    o.rect(-1, 32, 6, 2, dk); o.rect(11, 32, 6, 2, dk)
    o.disc(7, 5, 5, st); o.rect(3, 3, 5, 5, lt); o.rect(7, 4, 5, 2, INK); o.line(7, -1, 2, -5, BLUE, 2); o.line(2, -5, -2, -2, BLUE, 2)
    o.line(-14, 18, 44, 11, "#7a4a28", 2); o.poly([(44, 9), (50, 11), (44, 14)], lt)
    o.poly([(8, 12), (17, 12), (17, 19), (12, 24), (8, 19)], BLUE); o.rect(12, 13, 1, 9, GOLD); o.rect(9, 16, 8, 1, GOLD)
    p.paste(flipped(t, 60) if flip else t, x - 60, y - 40, INK)


def doodle_snail(p, x, y, flip=False):
    t = Pic(999, 999); o = Off(t, 60, 40)
    o.poly([(-20, 25), (30, 25), (36, 30), (-22, 30)], "#b89a62"); o.poly([(-22, 30), (-23, 14), (-16, 12), (-12, 26)], "#cfb27a")
    o.rect(-20, 29, 54, 1, "#8a6c3e")
    o.line(-21, 13, -26, 4, "#cfb27a"); o.line(-17, 12, -17, 3, "#cfb27a"); o.disc(-26, 3, 1, INK); o.disc(-17, 2, 1, INK)
    o.dot(-20, 19, INK); o.line(-22, 23, -19, 22, INK)
    for r, c in ((15, "#a84a2c"), (12, "#dc8a3c"), (9, "#a84a2c"), (6, "#dc8a3c"), (3, "#a84a2c")):
        o.disc(9 + (15 - r) * .25, 12 + (15 - r) * .2, r, c)
    p.paste(flipped(t, 60) if flip else t, x - 60, y - 40, INK)


def manuscript():
    p = Pic(W, H); parchment(p, 2)
    # vine border along the top and right, with leaves, berries and gold dots
    def vine(fx, n, seed):
        rnd = random.Random(seed); prev = None
        for i in range(n):
            x, y, nx, ny = fx(i); p.dot(x, y, INK); p.dot(x + 1, y, GREEN)
            if i % 9 == 4:
                s = 1 if (i // 9) % 2 else -1
                lx, ly = x + nx * 4 * s, y + ny * 4 * s
                p.line(x, y, lx, ly, GREEN); k = (i // 9) % 4
                if k in (0, 2):
                    c, l = ((RED, "#d8604a"), (BLUE, "#5f8cc4"))[k // 2]
                    p.disc(lx, ly, 2, c); p.dot(lx - 1, ly - 1, l); p.dot(lx, ly, GOLD)
                elif k == 1:
                    p.poly([(lx - 3, ly), (lx, ly - 2), (lx + 3, ly), (lx, ly + 2)], GREEN); p.line(lx - 2, ly, lx + 2, ly, "#7fa05a")
                else:
                    p.disc(lx, ly, 1, GOLD); p.dot(lx, ly, "#fff0b0")
    vine(lambda i: (74 + i, round(11 + 2.5 * math.sin(i * .14)), 0, 1), 226, 1)
    vine(lambda i: (round(303 + 2.5 * math.sin(i * .16)), 14 + i, 1, 0), 78, 2)
    # illuminated initial
    x0, y0, s = 14, 12, 54
    p.rect(x0 - 2, y0 - 2, s + 4, s + 4, INK); p.rect(x0 - 1, y0 - 1, s + 2, s + 2, GOLD)
    p.rect(x0 + 2, y0 + 2, s - 4, s - 4, INK); p.rect(x0 + 3, y0 + 3, s - 6, s - 6, BLUE)
    for i in range(s - 6):
        for j in range(s - 6):
            if (i + j) % 8 == 0 or (i - j) % 8 == 0: p.dot(x0 + 3 + i, y0 + 3 + j, "#1a3a68")
            if i % 8 == 4 and j % 8 == 0: p.dot(x0 + 3 + i, y0 + 3 + j, "#e9d5a4")
    for cx, cy in ((x0, y0), (x0 + s - 1, y0), (x0, y0 + s - 1), (x0 + s - 1, y0 + s - 1)):
        p.disc(cx, cy, 3, INK); p.disc(cx, cy, 2, RED); p.dot(cx - 1, cy - 1, "#f0a088")
    title(p, x0 + 8, y0 + 46, "N", ["#fff0b0", "#f2c64e", "#dca02c", "#b87a1c"], INK, 1.75, 8)
    title(p, 78, 54, "ilay Raut", [INK, INK, "#4e3222"], "#e9d5a4", 1.4, 6)
    p.line(78, 67, 288, 67, RED); p.line(78, 69, 288, 69, RED)
    # bas-de-page: knight against a giant snail, a real joke found in medieval margins
    for x in range(12, 308):
        y = round(108 + 1.2 * math.sin(x * .07)); p.dot(x, y, GREEN); p.dot(x, y + 1, INK)
        if x % 13 == 0: p.line(x, y, x - 1, y - 3, GREEN); p.line(x, y, x + 2, y - 2, GREEN)
    doodle_knight(p, 106, 74); doodle_snail(p, 212, 77)
    p.small(14, 78, "SHOW ME", RED); p.small(14, 87, "THY SOURCE", RED)
    return p


def atlas():
    p = Pic(W, H); parchment(p, 9)
    sea, coast = "#9fb8a4", {}
    for x in range(4, W - 4):                                                            # southern sea
        y0 = int(99 + 3 * math.sin(x * .035 + 1) + 2 * math.sin(x * .11) + 1.2 * math.sin(x * .37))
        for y in range(y0, H - 4):
            if y == y0: p.dot(x, y, INK)
            elif y - y0 in (3, 6) : p.dot(x, y, "#7f9c8c") if (x // 3) % 4 else None
            elif (x + y) % 2 == 0 and y - y0 < 3: p.dot(x, y, sea)
            elif (x + 2 * y) % 5 == 0: p.dot(x, y, sea)
    def mt(x, y, s=1):
        h = 11 * s
        p.poly([(x - h * .8, y), (x, y - h), (x + h * .8, y)], "#f1e2b8")
        for k in range(int(h)):
            a = round(k * .8); p.dot(x - a, y - h + k, INK); p.dot(x + a, y - h + k, INK)
            for i in range(1, a):
                if (i + k) % 3 == 0 and i > a * .15: p.dot(x + i, y - h + k, "#7a5636")
    for x, y, s in ((36, 33, 1), (20, 42, 1.1), (48, 44, 1.2), (34, 54, 1), (262, 32, 1.1), (284, 30, 1), (300, 40, 1.2), (274, 44, 1.2)): mt(x, y, s)
    def tree(x, y):
        p.disc(x, y - 4, 2, GREEN); p.dot(x - 1, y - 5, "#7fa05a"); p.line(x, y - 1, x, y, INK); p.dot(x + 2, y - 3, INK); p.dot(x + 1, y - 2, INK)
    rnd = random.Random(4)
    for x, y in sorted(((rnd.randrange(128, 172), rnd.randrange(60, 76)) for _ in range(26)), key=lambda q: q[1]): tree(x, y)
    for i in range(62):                                                                  # river
        x = 104 + i * .5 + 4 * math.sin(i * .15); p.dot(x, 46 + i * .9, BLUE); p.dot(x + 1, 46 + i * .9, "#5f8cc4")
    def keep(x, y):
        for dx, h in ((-7, 10), (5, 10), (-1, 15)):
            p.rect(x + dx, y - h, 4, h, "#d8c9a8"); p.rect(x + dx + 3, y - h, 1, h, "#8a6c4e")
            p.line(x + dx - 1, y - h, x + dx - 1, y, INK); p.line(x + dx + 4, y - h, x + dx + 4, y, INK)
            p.poly([(x + dx - 1, y - h), (x + dx + 1, y - h - 5), (x + dx + 4, y - h)], BLUE)
        p.rect(x - 3, y - 6, 8, 6, "#d8c9a8"); p.rect(x, y - 4, 2, 4, INK); p.line(x - 8, y, x + 9, y, INK)
        p.line(x + 1, y - 26, x + 1, y - 20, INK); p.rect(x + 2, y - 26, 5, 3, RED)
    # places: apothecary, keep, haunted marsh
    route = [(34, 74), (62, 66), (100, 74), (124, 72), (150, 82), (188, 70), (232, 64), (266, 72)]
    n = 0
    for (a, b), (c, d) in zip(route, route[1:]):
        L = int(math.hypot(c - a, d - b))
        for k in range(L):
            if n % 6 < 3: p.rect(round(a + (c - a) * k / L), round(b + (d - b) * k / L), 1, 2, RED)
            n += 1
    x, y = 34, 76                                                                        # university: start
    p.rect(x - 8, y - 8, 17, 8, "#d8c9a8"); p.poly([(x - 10, y - 8), (x, y - 15), (x + 11, y - 8)], RED); p.line(x - 9, y, x + 9, y, INK)
    for i in (-6, -2, 2, 6): p.line(x + i, y - 7, x + i, y - 1, INK)
    x, y = 100, 74
    p.rect(x - 6, y - 8, 13, 8, "#d8c9a8"); p.poly([(x - 8, y - 8), (x - 4, y - 14), (x + 5, y - 14), (x + 9, y - 8)], "#8a5a34"); p.rect(x - 1, y - 5, 3, 5, INK)
    p.rect(x + 9, y - 11, 6, 6, "#f1e2b8"); p.rect(x + 11, y - 11, 2, 6, GREEN); p.rect(x + 9, y - 9, 6, 2, GREEN); p.line(x - 7, y, x + 8, y, INK)
    keep(196, 71)
    x, y = 272, 73
    for dx in (-13, -7, 9, 15): p.line(x + dx, y + 2, x + dx, y - 7, "#5a4a36"); p.line(x + dx, y - 5, x + dx + 3, y - 8, "#5a4a36"); p.line(x + dx, y - 3, x + dx - 2, y - 6, "#5a4a36")
    for k in range(4): p.line(x - 16 + k * 9, y + 3 + k % 2, x - 10 + k * 9, y + 3 + k % 2, "#5f8c84")
    p.disc(x, y - 6, 4, "#f6f0dc"); p.rect(x - 4, y - 6, 9, 6, "#f6f0dc")
    for i in (-4, -1, 2): p.dot(x + i, y, "#f6f0dc"); p.dot(x + i + 1, y, "#f6f0dc")
    for i, j in ((-2, -7), (2, -7), (0, -4)): p.rect(x + i, y + j, 1, 2, INK)
    for lab, lx, ly in (("ACADEMY", 14, 80), ("APOTHECARY", 71, 80), ("AEGIS KEEP", 167, 80), ("MIRAGE MARSH", 236, 80)):
        p.small(lx, ly, lab, INK, "#e9d5a4")
    # sea serpent, compass
    for i, (a, r) in enumerate(((150, 5), (163, 4), (174, 3))):
        for k in range(181):
            t = math.radians(k); q = (a + r * math.cos(t), 114 - r * 1.3 * math.sin(t))
            p.rect(round(q[0]), round(q[1]), 2, 2, GREEN); p.dot(round(q[0]), round(q[1]) - 1, INK)
    p.line(138, 113, 136, 105, GREEN, 3); p.rect(131, 103, 7, 4, GREEN); p.dot(133, 104, INK); p.line(130, 106, 128, 107, RED)
    cx, cy = 299, 104
    p.disc(cx, cy, 9, INK); p.disc(cx, cy, 8, "#f1e2b8")
    for a, b in ((0, -10), (0, 10), (-10, 0), (10, 0)):
        p.poly([(cx + a, cy + b), (cx + (b and 2), cy + (a and 2)), (cx - (b and 2), cy - (a and 2))], RED if b < 0 else INK)
    # cartouche
    w = quill_width("Nilay Raut", 1.05, 4) + 22; x0 = (W - w) // 2 - 4
    p.poly([(x0 - 11, 13), (x0 + 6, 13), (x0 + 6, 43), (x0 - 11, 43), (x0 - 5, 28)], "#7a1e1a"); p.poly([(x0 + w + 11, 13), (x0 + w - 6, 13), (x0 + w - 6, 43), (x0 + w + 11, 43), (x0 + w + 5, 28)], "#7a1e1a")
    p.rect(x0 - 1, 5, w + 2, 36, INK); p.rect(x0, 6, w, 34, "#f6e9c4"); p.rect(x0 + 2, 8, w - 4, 1, GOLD); p.rect(x0 + 2, 38, w - 4, 1, GOLD)
    title(p, x0 + 10, 31, "Nilay Raut", [INK, INK, "#4e3222"], "#f6e9c4", 1.05, 4)
    return p


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for i, f in enumerate((beacons, duel, manuscript, atlas), 1):
        pic = f(); pic.ppm(OUT / f"{i}-{f.__name__}.ppm")
        (OUT / f"{i}-{f.__name__}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="1280" height="480" shape-rendering="crispEdges">{pic.paths()}</svg>')
