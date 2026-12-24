"""Isometric action-roguelike concepts. Run: python concepts/chamber.py OUTDIR contributions.json

Isometric = a square floor seen from a corner. Grid cell (gx, gy) lands on screen at
  sx = OX + (gx - gy) * HW,   sy = OY + (gx + gy) * HH      (HW = 2 * HH gives the classic 2:1 look)
"""
import math, random
from px import Pic, title, quill_width, BAYER
from concepts import Off
import middle_earth as me
from middle_earth import save, mid

me.CSS += ("@keyframes hov{50%{transform:translateY(-3px)}}.hov{animation:hov 2.4s steps(3) infinite}.hov2{animation:hov 2.4s steps(3) -1.2s infinite}"
           "@keyframes cut{0%,55%{opacity:1}65%,90%{opacity:.15}to{opacity:1}}.cut{animation:cut 2s steps(6) infinite}")
W, H, OX, OY, HW, HH, N = 352, 204, 217, 66, 14, 7, 9
DARK, GOLD, MINT, VIO = "#0a0c14", "#e8b850", "#6ff0c0", "#b070f0"


def iso(gx, gy, z=0): return round(OX + (gx - gy) * HW), round(OY + (gx + gy) * HH - z)


def shade(x, y, k, cols):
    k = max(0, min(len(cols) - 1.01, k * (len(cols) - 1))); i = int(k)
    return cols[i + ((k - i) * 16 > BAYER[y % 4][x % 4] + .5)]


def floor(p, rnd):
    tone = {(i, j): rnd.random() for i in range(N) for j in range(N)}
    for y in range(OY, OY + 2 * N * HH + 1):
        for x in range(W):
            a, b = (x - OX) / HW, (y - OY) / HH; gx, gy = (a + b) / 2, (b - a) / 2
            if not (0 <= gx < N and 0 <= gy < N): continue
            i, j = int(gx), int(gy); u, v = gx - i, gy - j
            light = 1 - math.hypot(gx - 4.6, gy - 4.4) / 6.4
            if u < .07 or v < .07: c = "#0f1a22"
            elif u < .15 or v < .15: c = shade(x, y, light * .9 + .25, ["#1c2c36", "#2c4a50", "#4c7870", "#7ca890"])
            elif min(i, j) == 0 or max(i, j) == N - 1:       # inlaid border
                c = GOLD if abs(u - .55) + abs(v - .55) < .16 else shade(x, y, light + .3, ["#231c38", "#34284e", "#4a3a68"])
            else: c = shade(x, y, light * .85 + tone[i, j] * .22, ["#14222c", "#1e343e", "#2c4c50", "#416a64", "#5c8874"])
            p.dot(x, y, c)
    for k in range(N * HW + 1):                              # front thickness of the slab
        for s in (-1, 1):
            x = OX + s * k; y = OY + 2 * N * HH - k // 2
            for d in range(1, 12): p.dot(x, y + d, "#e8b850" if d == 2 else ("#1a2632" if s < 0 else "#101822") if (k // 7 + d // 5) % 5 else "#0a1018")
    for _ in range(9):                                       # cracks
        gx, gy = rnd.uniform(1.4, 7.4), rnd.uniform(1.4, 7.4)
        for _ in range(9): x, y = iso(gx, gy); p.dot(x, y, "#0f1a22"); p.dot(x + 1, y, "#0f1a22"); gx += rnd.uniform(-.1, .22); gy += rnd.uniform(-.2, .2)


WH = 46


def wall(p, side, rnd):
    base = ["#141a30", "#202848", "#343c66", "#4c5684"] if side > 0 else ["#0e1224", "#181e38", "#262c50", "#383f68"]
    for u in range(N * HW + 1):
        for z in range(-1, WH + 6):
            x, y = OX + side * u, OY + u // 2 - z
            row = z // 9; off = (u + (row % 2) * 9) % 18
            if z > WH: c = "#5c6694" if z == WH + 5 else "#2c3458" if side > 0 else "#1e2444"
            elif z in (WH, 8): c = GOLD
            elif z < 8: c = "#1a2038"
            elif off == 0 or z % 9 == 0: c = "#0c1020"
            else: c = shade(x, y, .75 - u / 170 + (z / 160), base)
            p.dot(x, y, c)
    for u in (0, 42, 84, 126):                               # half columns
        for z in range(0, WH + 9):
            for d in range(-3, 4):
                uu = u + d
                if 0 <= uu <= N * HW + 2:
                    c = "#6c76a4" if d == -2 * side else "#48507c" if abs(d) < 3 else "#1c2240"
                    if z > WH + 4 or z < 5: c = "#8088b4" if z in (WH + 8, 4) else "#343c66"
                    p.dot(OX + side * uu, OY + uu // 2 - z, c)


ICON = {
    "shield": ("#58d0e0", lambda p, x, y: (p.poly([(x - 5, y - 5), (x + 5, y - 5), (x + 5, y + 1), (x, y + 6), (x - 5, y + 1)], "#58d0e0"), p.poly([(x, y - 5), (x + 5, y - 5), (x + 5, y + 1), (x, y + 6)], "#2c80b8"), p.line(x, y - 4, x, y + 4, "#ffffff"), p.line(x - 3, y - 1, x + 3, y - 1, "#ffffff"))),
    "leaf": ("#74e07c", lambda p, x, y: (p.rect(x - 2, y - 6, 4, 12, "#74e07c"), p.rect(x - 6, y - 2, 12, 4, "#74e07c"), p.rect(x - 1, y - 5, 1, 10, "#e0ffd8"), p.rect(x - 5, y - 1, 10, 1, "#e0ffd8"))),
    "eye": ("#c890ff", lambda p, x, y: (p.poly([(x - 8, y), (x, y - 5), (x + 8, y), (x, y + 5)], "#f4e8ff"), p.disc(x, y, 3, "#8a48d8"), p.disc(x, y, 1, "#140820"), p.dot(x - 1, y - 2, "#ffffff"))),
}


def door(p, glow, side, u0, kind):
    col, draw = ICON[kind]
    for u in range(-15, 16):
        top = 31 + round(7 * math.sqrt(max(0, 1 - (u / 15) ** 2)))
        for z in range(0, top + 1):
            uu = u0 + u; x, y = OX + side * uu, OY + uu // 2 - z
            edge = abs(u) > 12 or z > 28 + 7 * math.sqrt(max(0, 1 - (u / 13) ** 2))
            if edge: c = "#f4d88c" if abs(u) == 13 or z == top else "#a87830"
            else: c = shade(x, y, .95 - math.hypot(u / 13, (z - 13) / 26), ["#0c0818", "#1c1838", col])
            p.dot(x, y, c)
    cx, cy = OX + side * u0, OY + u0 // 2 - 17
    glow.disc(cx, cy, 10, DARK); glow.disc(cx, cy, 9, "#1c1838")
    for k in range(48): glow.dot(round(cx + 9 * math.cos(k * math.pi / 24)), round(cy + 9 * math.sin(k * math.pi / 24)), col)
    draw(glow, cx, cy)


def champion(o):
    """Original hero: teal half-cloak, gold greaves, moon-bladed spear, lunging right."""
    o.poly([(8, 12), (15, 11), (11, 24), (2, 31), (-6, 30), (2, 20)], "#1c6a68"); o.line(8, 12, -5, 29, "#48b8a4"); o.poly([(4, 24), (9, 25), (2, 31), (-6, 30)], "#124848")
    o.line(11, 25, 6, 31, "#2c2440", 3); o.line(6, 31, 1, 37, GOLD, 3); o.rect(-1, 38, 5, 2, "#a87830")
    o.line(15, 25, 21, 30, "#3c3258", 3); o.line(21, 30, 21, 37, "#f4d88c", 3); o.rect(21, 38, 6, 2, GOLD)
    o.poly([(9, 12), (18, 12), (18, 21), (20, 27), (9, 27), (10, 20)], "#4c3c74"); o.poly([(9, 12), (12, 12), (12, 27), (9, 27), (10, 20)], "#30264c")
    o.rect(9, 20, 10, 2, GOLD); o.line(10, 13, 17, 19, "#f4d88c")
    o.disc(9, 13, 3, GOLD); o.rect(8, 11, 3, 1, "#fff0c0")
    o.rect(11, 2, 8, 9, "#e2b07a"); o.rect(11, 2, 2, 9, "#b87c50"); o.rect(16, 5, 1, 2, DARK); o.rect(19, 6, 1, 2, "#e2b07a")
    o.poly([(8, 1), (12, -3), (19, -2), (20, 2), (14, 3), (11, 8), (7, 8)], "#2a1c34"); o.line(12, -2, 18, -1, "#5c4470"); o.rect(9, 2, 12, 1, GOLD)
    o.line(16, 15, 22, 18, "#e2b07a", 3); o.rect(17, 14, 3, 4, GOLD)
    o.line(3, 21, 39, 14, "#a87830"); o.line(3, 22, 39, 15, "#6a4820")
    o.poly([(38, 15), (43, 7), (50, 12), (44, 12), (43, 19), (39, 17)], "#e0fff4"); o.line(39, 15, 43, 8, MINT)


def shade_enemy(o, eye):
    a, b, c = "#241838", "#3c2858", "#7c54a8"
    o.poly([(4, 4), (9, -1), (15, 3), (18, 14), (20, 25), (16, 22), (13, 28), (9, 23), (5, 27), (3, 21), (-1, 24), (1, 12)], b)
    o.poly([(9, -1), (15, 3), (18, 14), (20, 25), (16, 22), (13, 28), (11, 12)], a); o.line(9, -1, 4, 4, c); o.line(4, 4, 0, 21, c)
    o.poly([(4, 5), (10, 3), (12, 7), (10, 11), (5, 11)], "#08060e"); o.rect(5, 6, 2, 2, eye); o.rect(9, 6, 2, 2, eye)
    o.line(2, 14, -6, 17, c, 2); o.dot(-7, 16, "#e0d0f0"); o.dot(-8, 18, "#e0d0f0"); o.dot(-6, 20, "#e0d0f0")


def sprite(p, f, x, y, *a, out=DARK):
    t = Pic(999, 999); f(Off(t, 60, 60), *a); p.paste(t, x - 60, y - 60, out)


def chamber():
    p, rnd = Pic(W, H), random.Random(21)
    p.grad(0, 0, W, H, ["#0a0818", "#140f2c", "#1c1838", "#101a2c", "#080c16"])
    for _ in range(70): p.dot(rnd.randrange(W), rnd.randrange(H), rnd.choice(("#3c3468", "#6c60a0", "#241f48")))
    p.glow(OX, OY + 60, 150, "#1c2c48", .45)
    wall(p, -1, rnd); wall(p, 1, rnd); floor(p, rnd)
    glow = Pic(W, H)
    door(p, glow, -1, 63, "shield"); door(p, glow, 1, 21, "leaf"); door(p, glow, 1, 105, "eye")
    # moonlight pools under the doors
    for gx, gy, c in ((.7, 4.5, "#3c98a8"), (1.5, .7, "#58a868"), (7.5, .7, "#8a60c0")):
        x, y = iso(gx, gy); 
        for j in range(-6, 7):
            for i in range(-14, 15):
                d = math.hypot(i / 14, j / 6.5)
                if d < 1 and (1 - d) * 13 > BAYER[(y + j) % 4][(x + i) % 4]: p.dot(x + i, y + j, c)
    # casting circle
    ring = Pic(W, H); cx, cy = iso(4.7, 4.7)
    for r, c in ((44, GOLD), (41, "#a87830"), (28, GOLD)):
        for k in range(720): t = k * math.pi / 360; ring.dot(round(cx + r * math.cos(t)), round(cy + r / 2 * math.sin(t)), c)
    for k in range(8):
        t, t2 = k * math.pi / 4 + .3, (k + 3) * math.pi / 4 + .3
        ring.line(round(cx + 28 * math.cos(t)), round(cy + 14 * math.sin(t)), round(cx + 28 * math.cos(t2)), round(cy + 14 * math.sin(t2)), "#a87830")
        ring.disc(round(cx + 35 * math.cos(t)), round(cy + 17.5 * math.sin(t)), 2, "#fff0b0", 1)
    # braziers and urns
    fl = Pic(W, H)
    for gx, gy in ((.8, .8), (.9, 8.1), (8.3, 8.3)):
        x, y = iso(gx, gy); p.disc(x, y + 1, 7, "#0c141c", 3); p.poly([(x - 2, y - 14), (x + 2, y - 14), (x + 4, y), (x - 4, y)], "#48507c"); p.line(x - 1, y - 13, x - 3, y - 1, "#8088b4")
        p.poly([(x - 7, y - 19), (x + 7, y - 19), (x + 4, y - 13), (x - 4, y - 13)], "#a87830"); p.rect(x - 7, y - 20, 15, 1, "#f4d88c")
        fl.glow(x, y - 25, 14, "#2c9c80", .5); fl.disc(x, y - 24, 4, "#28a884", 5); fl.disc(x, y - 23, 2, MINT, 4); fl.disc(x, y - 21, 1, "#f0fff8"); fl.dot(x + 2, y - 31, MINT)
    for gx, gy, s in ((6.3, 8.4, 0), (8.4, 6.6, 0), (4.6, 8.4, 1)):
        x, y = iso(gx, gy); p.disc(x, y + 1, 6, "#0c141c", 2); p.disc(x, y - 5, 5, DARK, 6); p.disc(x, y - 5, 4, "#9c4c38", 5); p.rect(x - 2, y - 12, 5, 2, "#c87850"); p.rect(x - 4, y - 6, 9, 1, GOLD); p.line(x - 3, y - 8, x - 3, y - 3, "#d88c60")
    # shadows, enemies, hero
    for gx, gy, r in ((3.5, 5.1, 13), (5.7, 3.7, 10), (6.2, 1.5, 10), (8, 4.3, 10)):
        x, y = iso(gx, gy); p.disc(x, y, r, "#0c141c", r // 3)
    foes, foes2 = Pic(W, H), Pic(W, H)
    x, y = iso(6.2, 1.5); sprite(foes2, shade_enemy, x - 9, y - 33, "#ff6a70")
    x, y = iso(5.7, 3.7); hx, hy = x, y; sprite(foes, shade_enemy, x - 9, y - 33, "#ffe070")
    x, y = iso(8, 4.3); sprite(foes2, shade_enemy, x - 9, y - 33, "#ff6a70")
    x, y = iso(3.5, 5.1); front = Pic(W, H); sprite(front, champion, x - 14, y - 39)
    arc = Pic(W, H)                                          # crescent slash
    for k in range(-75, 76):
        t = math.radians(k); th = 7 * math.cos(t * 1.15)
        for d in range(int(max(th, 0)) + 1):
            r = 40 - d; arc.dot(round(x + 2 + r * math.cos(t)), round(y - 20 + r * .72 * math.sin(t)), "#ffffff" if d < 2 else MINT if d < 4 else "#2c9c80")
    for _ in range(16): t = rnd.uniform(-1.2, 1.2); r = rnd.uniform(42, 52); arc.dot(round(x + r * math.cos(t)), round(y - 20 + r * .7 * math.sin(t)), MINT)
    pop = Pic(W, H); pop.small(hx - 38, hy - 53, "NO SOURCE", "#ffe070", DARK)
    # interface: zone name, honest loadout
    title(p, 8, 34, "Nilay Raut", ["#fffbe8", "#f4d88c", "#e8b850", "#a87830"], DARK, .9, 4, DARK)
    p.line(9, 45, 126, 45, "#a87830"); p.poly([(64, 45), (67, 42), (70, 45), (67, 48)], GOLD)
    p.small(9, 52, "AI RESEARCH", "#e0f4ec", DARK); p.small(9, 62, "ENGINEER", "#e0f4ec", DARK)
    p.small(6, 146, "LOADOUT", GOLD, DARK)
    for i, (s, c) in enumerate((("LANGGRAPH", VIO), ("PYTORCH", "#f0702c"), ("FASTAPI", "#38c8a8"), ("REACT", "#58b8f0"))):
        y = 157 + i * 11; p.poly([(9, y - 1), (13, y + 3), (9, y + 7), (5, y + 3)], DARK); p.poly([(9, y), (12, y + 3), (9, y + 6), (6, y + 3)], c); p.small(18, y, s, "#e0f4ec", DARK)
    lab = Pic(W, H)
    for s, side, u in (("AEGIS", -1, 63), ("FDA", 1, 21), ("SOURCE", 1, 105)):
        lx = OX + side * u; ly = OY + u // 2 - 52; w = len(s) * 6 + 5
        lx = min(lx, W - w // 2 - 3); lab.rect(lx - w // 2, ly, w, 11, GOLD); lab.rect(lx - w // 2 + 1, ly + 1, w - 2, 9, "#140f2c"); lab.small(lx - w // 2 + 3, ly + 2, s, "#fff0c0")
    e1, e2 = Pic(W, H), Pic(W, H)
    for k in range(60): (e1, e2)[k % 2].dot(rnd.randrange(80, W), rnd.randrange(50, 190), rnd.choice((MINT, "#fff0b0", VIO)))
    save("13-chamber", "Isometric game chamber: a hero with a moon-bladed spear strikes a shade, with three glowing doors named Aegis, FDA and Source",
         (p, None), (ring, "pulse"), (glow, "pulse"), (fl, "pulse"), (foes2, "hov"), (foes, "hov2"), (front, None), (arc, "cut"), (pop, "cut"), (lab, None), (e1, "rise"), (e2, "rise2"))


def boons():
    W, H = 320, 176; p, rnd = Pic(W, H), random.Random(4)
    p.grad(0, 0, W, H, ["#0a0818", "#1c1440", "#2c2058", "#142c40", "#0a1420"])
    for _ in range(90): p.dot(rnd.randrange(W), rnd.randrange(H), rnd.choice(("#4c4088", "#8878c8", "#2c2458")))
    p.glow(48, 92, 58, "#2c6c70", .6)
    p.disc(48, 82, 38, "#e8b850"); p.disc(48, 82, 36, "#fff0c0"); p.disc(48, 82, 35, "#e8d8a0")   # moon halo behind hero
    for x, y, r in ((30, 66, 5), (66, 62, 4), (24, 92, 4), (70, 98, 5)): p.disc(x, y, r, "#d0bc80")
    t = Pic(999, 999); champion(Off(t, 60, 60)); q = Pic(999, 999)
    for (x, y), c in t.items(): q.rect(x * 2, y * 2, 2, 2, c)
    big = Pic(W, H); big.paste(q, 4 - 120 + 14, 68 - 120 + 6, DARK); p.update({k: c for k, c in big.items() if k[0] < 104})
    p.poly([(2, 160), (94, 160), (86, 175), (10, 175)], "#1c1838"); p.rect(2, 158, 93, 2, GOLD); mid(p, 2, 96, 164, "NILAY RAUT", "#fff0c0", DARK)
    p.line(110, 18, 312, 18, "#a87830"); mid(p, 108, 316, 6, "CHOOSE A BOON", "#fff0c0", DARK); p.poly([(209, 18), (212, 15), (215, 18), (212, 21)], GOLD)
    sh = Pic(W, H)
    for i, (kind, n, tag, fact, dk) in enumerate((("shield", "AEGIS", "LLM GATEWAY", "40-60% CHEAPER THAN GPT-4O", "#12384c"), ("leaf", "FDA COPILOT", "AGENTS", "SCORES COME FROM EVIDENCE", "#143c24"), ("eye", "SOURCE CHECK", "RESEARCH", "TRUE CAN STILL BE UNSOURCED", "#341c54"))):
        y = 27 + i * 49; col, draw = ICON[kind]
        p.poly([(112, y), (312, y), (316, y + 4), (316, y + 39), (312, y + 43), (112, y + 43)], DARK)
        p.poly([(113, y + 1), (311, y + 1), (315, y + 5), (315, y + 38), (311, y + 42), (113, y + 42)], col); p.poly([(114, y + 2), (311, y + 2), (314, y + 5), (314, y + 38), (311, y + 41), (114, y + 41)], "#12101f")
        for yy in range(y + 3, y + 41):
            for xx in range(114, 314):
                k = 1 - (xx - 114) / 150
                if k * 16 > BAYER[yy % 4][xx % 4] + .5: p.dot(xx, yy, dk)
        cx, cy = 116, y + 21
        for r, c in ((23, DARK), (21, "#f4d88c"), (19, "#a87830"), (18, "#12101f")): p.poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], c)
        t = Pic(40, 40); draw(t, 20, 20)
        for (a, b), c in t.items(): p.rect(cx - 20 + (a - 10) * 2 , cy - 20 + (b - 10) * 2, 2, 2, c) if abs(a - 20) + abs(b - 20) < 10 else None
        p.small(142, y + 8, n, "#fff6dc", DARK); p.small(311 - len(tag) * 6, y + 8, tag, col, DARK)
        p.line(142, y + 19, 308, y + 19, col); p.small(142, y + 26, fact, "#d8e4f0", DARK)
        for k in range(5): sh.dot(cx - 9 + k, cy - 11 - k, "#ffffff")
    save("14-boons", "Choose a boon: Aegis, FDA Copilot or Source Check", (p, None), (sh, "blink"))


chamber(); boons()
