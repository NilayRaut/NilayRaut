"""Second round of concepts, a fan homage drawn from scratch.
Run: python concepts/middle_earth.py OUTDIR contributions.json"""
import json, math, random, sys
from pathlib import Path
from px import Pic, title, quill_width
from concepts import Off, fire, parchment, doodle_knight, doodle_snail, INK, RED, GREEN, GOLD

OUT = Path(sys.argv[1])
USER = json.load(open(sys.argv[2]))["data"]["user"]
CAL = USER["contributionsCollection"]["contributionCalendar"]
WEEKS = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in CAL["weeks"]]
STARS = sum(r["stargazerCount"] for r in USER["repositories"]["nodes"])
CSS = ("@keyframes dawn{0%,12%{opacity:0}60%{opacity:1}72%{opacity:.75}84%,to{opacity:1}}"
       "@keyframes pulse{50%{opacity:.45}}@keyframes blink{50%{opacity:0}}"
       "@keyframes rise{from{transform:translateY(5px);opacity:1}to{transform:translateY(-14px);opacity:0}}"
       ".dawn{animation:dawn 4.5s ease-out both}.pulse{animation:pulse 3s steps(5) infinite}"
       ".blink{animation:blink 1.1s steps(1) infinite}.rise{animation:rise 2.6s steps(9) infinite}"
       ".rise2{animation:rise 2.6s steps(9) -1.3s infinite}"
       "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")


def save(name, alt, *layers):
    """layers: (picture, animation class or None), bottom first."""
    w, h = layers[0][0].w, layers[0][0].h
    flat = Pic(w, h)
    for p, _ in layers: flat.update(p)
    flat.ppm(OUT / f"{name}.ppm")
    body = "".join(f'<g class="{c}">{p.paths()}</g>' if c else p.paths() for p, c in layers)
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*4}" height="{h*4}" '
        f'shape-rendering="crispEdges" role="img"><title>{alt}</title><style>{CSS}</style>{body}</svg>')


def mid(p, x0, x1, y, s, c, sh=None): p.small(x0 + (x1 - x0 - len(s) * 6 + 1) // 2, y, s, c, sh)


def rune(p, x, y, k, c):
    """Decorative, elvish-looking letter. Not a real transcription."""
    p.line(x, y + (-2 if k % 3 == 0 else 1), x, y + (6 if k % 3 else 4), c)
    for i in range(1 + k % 2):
        p.line(x + 1 + i * 3, y + 1, x + 2 + i * 3, y + 1, c); p.line(x + 3 + i * 3, y + 2, x + 3 + i * 3, y + 4, c)
        if k % 4: p.line(x + 1 + i * 3, y + 4, x + 2 + i * 3, y + 4, c)
    if k % 5 in (1, 3): p.dot(x + 2, y - 2, c)
    if k % 5 == 3: p.dot(x + 4, y - 2, c)


def rock(p, x, y, w, h, rnd, base, hi, lo):
    p.rect(x, y, w, h, base)
    for _ in range(w * h // 90):
        a, b, r = x + rnd.randrange(w), y + rnd.randrange(h), rnd.randrange(5, 16)
        pts = [(a, b), (a + r, b + r // 4), (a + r - 3, b + r // 2), (a + 2, b + r // 2 - 1)]
        q = Pic(p.w, p.h); q.poly(pts, lo)
        for (i, j) in list(q):
            if (i, j - 1) not in q: q[i, j] = hi
        for (i, j), c in q.items():
            if x <= i < x + w and y <= j < y + h: p[i, j] = c


# ------------------------------------------------ 1. doors
def doors():
    W, H = 320, 132; p, rnd = Pic(W, H), random.Random(8)
    rock(p, 0, 0, W, 112, rnd, "#1b2233", "#2c3850", "#141a28")
    for x in range(W):                                     # overhanging cliff edge and night sky
        y0 = int(9 + 4 * math.sin(x * .05) + 3 * math.sin(x * .17) + 2 * math.sin(x * .6))
        for y in range(y0): p.dot(x, y, "#0a1020")
        p.dot(x, y0, "#4a5c7c")
    for _ in range(26): p.dot(rnd.randrange(W), rnd.randrange(5), "#cfe0f0")
    cx, top, bot = 66, 20, 110
    p.poly([(cx - 41, bot), (cx - 41, 52), (cx - 30, 30), (cx, 16), (cx + 30, 30), (cx + 41, 52), (cx + 41, bot)], "#232d42")
    p.line(cx, 22, cx, bot, "#0c111c"); p.rect(cx - 46, bot - 2, 93, 3, "#36445e"); p.rect(cx - 50, bot + 1, 101, 3, "#28344a")
    # the inlay that only shows by moonlight
    g, a, b, w = Pic(W, H), "#7fd8f0", "#4a9cc4", "#f0fdff"
    for r, c in ((40, a), (37, b), (29, a)):
        for k in range(361):
            t = math.radians(k / 2); g.dot(cx + r * math.cos(t), 56 - r * .9 * math.sin(t), c)
        for y in range(56, 107): g.dot(cx - r, y, c); g.dot(cx + r, y, c)
    for k in range(11):                                    # arch lettering
        t = math.radians(171 - k * 16.2); rune(g, round(cx + 33 * math.cos(t)) - 2, round(56 - 30 * math.sin(t)) - 2, k * 7 + 3, w)
    for s in (-1, 1):                                      # pillars, each wrapped by a vine
        for y in range(60, 104): g.dot(cx + s * (33 + round(2 * math.sin(y * .42))), y, a)
        g.rect(cx + s * 33 - 5, 104, 11, 1, a); g.rect(cx + s * 33 - 4, 57, 9, 1, a)
        tx = cx + s * 15                                   # tree with curling boughs
        g.line(tx, 104, tx, 66, a, 2); g.line(tx, 104, tx - 5, 107, a); g.line(tx + 1, 104, tx + 6, 107, a)
        for y0, L, up in ((92, 8, 5), (83, 10, 7), (74, 9, 8), (67, 6, 8)):
            for d in (-1, 1):
                for k in range(L + 1):
                    y = y0 - up * math.sin(k / L * 1.5); g.dot(tx + d * k, y, a)
                ex, ey = tx + d * L, round(y0 - up)
                for i, j in ((0, 1), (0, 2), (-d, 3), (-2 * d, 2), (-2 * d, 1)): g.dot(ex + i, ey + j, b)
                g.dot(ex, ey - 1, w); g.dot(tx + d * (L // 2), y0 - up // 2 - 2, w)
        g.disc(tx, 59, 2, w)
    for k in range(8):                                     # star
        t = k * math.pi / 4; L = 9 if k % 2 == 0 else 5
        g.line(cx, 44, round(cx + L * math.cos(t)), round(44 + L * math.sin(t)), w)
    g.disc(cx, 44, 2, w)
    # dark lake with reflection
    p.grad(0, 112, W, 20, ["#101a2c", "#16283e", "#0a1220"])
    for (x, y), c in list(g.items()):
        if y > 70 and (x + y) % 3 == 0 and y % 2: g.dot(x + (y // 3 % 3) - 1, 114 + (110 - y) // 3 + 1, b)
    for _ in range(60):
        x, y = rnd.randrange(W), rnd.randrange(115, 131); p.rect(x, y, rnd.randrange(3, 11), 1, "#24405c")
    halo = Pic(W, H)
    for (x, y) in list(g):
        if y < 112:
            for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (x + i, y + j) not in g and (x + y) % 2: halo.dot(x + i, y + j, "#2c5c80")
    # traveller at the threshold
    t = Pic(999, 999)
    t.poly([(8, 5), (13, 5), (17, 14), (19, 29), (2, 29), (4, 14)], "#4d5564"); t.poly([(4, 14), (8, 5), (9, 5), (6, 29), (2, 29)], "#9ab8cc")
    t.poly([(10, -7), (13, 1), (17, 3), (2, 3), (7, 0)], "#5b6474"); t.rect(6, 3, 7, 4, "#d9dfe6"); t.line(-2, -4, -2, 29, "#8a6a48"); t.disc(-2, -6, 1, "#f0fdff")
    q = Pic(999, 999); q.update({(x + 20, y + 20): c for (x, y), c in t.items()})
    q.line(18, 16, 18, 49, "#8a6a48"); q.disc(18, 14, 1, "#f0fdff"); q.rect(18, 32, 6, 2, "#5b6474")
    q.poly([(30, 13), (33, 21), (37, 23), (22, 23), (27, 20)], "#5b6474")
    p.glow(116, 77, 12, "#3f6f94", .6); p.paste(q, 98, 63, "#0a0e18")
    n = Pic(W, H)
    title(p, 140, 58, "Nilay Raut", ["#5a6a86", "#465672", "#36445e"], "#0c111c", 1.05, 4)
    title(n, 140, 58, "Nilay Raut", ["#ffffff", "#c8f2ff", "#7fd8f0", "#58acd0"], "#0c111c", 1.05, 4)
    mid(n, 140, 312, 72, "AI RESEARCH ENGINEER", "#e6f4fa", "#0c111c")
    mid(p, 140, 312, 91, "SPEAK, FRIEND, AND ENTER", "#7f93b4", "#0c111c")
    cur = Pic(W, H); cur.rect(302, 97, 5, 1, "#f0fdff")
    save("5-doors", "Moonlit stone doors that glow with silver trees and a star, beside a traveller and the name Nilay Raut",
         (p, None), (halo, "dawn"), (g, "dawn"), (n, "dawn"), (cur, "blink"))


# ------------------------------------------------ 2. ring of contributions
def ring():
    W, H = 320, 140; p, rnd = Pic(W, H), random.Random(2)
    p.grad(0, 0, W, H, ["#0c0808", "#1a0c0a", "#38120c", "#7a2410", "#c8481a"])
    for x in range(W):
        y0 = int(122 + 5 * math.sin(x * .06) + 3 * math.sin(x * .19))
        for y in range(y0, H): p.dot(x, y, "#ffb040" if y == y0 else "#e8641e" if (x + y * 2) % 5 else "#ffd878")
    cx, cy = 76, 68; p.glow(cx, cy, 74, "#7a2410", .5)
    top = max(WEEKS); hot = Pic(W, H)
    for y in range(H):
        for x in range(150):
            d = math.hypot(x - cx, y - cy); an = math.atan2(x - cx, cy - y) % (2 * math.pi)
            if not 34 <= d <= 58: continue
            light = math.cos(an - 5.5)
            if d > 56.8 or d < 35.2: c = "#5a2e0c"
            elif d > 54: c = "#fff0b0" if light > .5 else "#f0c050" if light > -.3 else "#b87820"
            elif d < 38: c = "#8a5414" if light > 0 else "#f0c050"
            else:                                          # 53 weekly cells, clockwise from the top
                f = an / (2 * math.pi) * len(WEEKS); n = WEEKS[int(f) % len(WEEKS)]
                if f % 1 < .16 or d > 53 or d < 39: c = "#8a5414"
                elif n == 0: c = "#c88c2c"
                else:
                    c = ("#8e1c0c", "#d83c14", "#ff8420", "#fff0a0")[min(3, int(4 * math.sqrt(n / top) * .999))]
                    hot.dot(x, y, c)
            p.dot(x, y, c)
    for k in range(9): rune(p, 50 + k * 6, 60, k * 5 + 2, "#ff9a3c")
    p.small(49, 71, "ONE YEAR", "#f0c050")
    e1, e2 = Pic(W, H), Pic(W, H)
    for i, n in enumerate(WEEKS):                          # one ember per 6 contributions, from its own week
        a = (i + .5) / len(WEEKS) * 2 * math.pi
        for _ in range(n // 6):
            r = rnd.uniform(56, 66)
            (e1 if rnd.random() < .5 else e2).dot(round(cx + r * math.sin(a)), round(cy - r * math.cos(a)) - rnd.randrange(8), rnd.choice(("#ffd878", "#ff8420")))
    title(p, 162, 48, "Nilay Raut", ["#fff0b0", "#f0c050", "#c88c2c"], "#140806", .9, 4)
    for i, s in enumerate((f"{CAL['totalContributions']} CONTRIBUTIONS", f"BUSIEST WEEK: {top}")): p.small(164, 66 + i * 12, s, "#ffe8b8", "#140806")
    for i, (c, s) in enumerate((("#c88c2c", "QUIET"), ("#d83c14", "WARM"), ("#fff0a0", "BLAZING"))):
        x = (164, 206, 242)[i]; p.rect(x, 96, 5, 5, c); p.small(x + 7, 95, s, "#e8b890", "#140806")
    save("6-ring", "A gold ring whose 53 segments glow by weekly GitHub contributions", (p, None), (hot, "pulse"), (e1, "rise"), (e2, "rise2"))


# ------------------------------------------------ 3. fellowship party
SKIN, SKD = "#e2b07a", "#b87c50"


def hero(o, kind):
    def body(c, d, l, w=8):
        o.poly([(18 - w + 2, 20), (18 + w - 2, 20), (18 + w + 1, 46), (18 - w - 1, 46)], c)
        o.poly([(18 - w + 2, 20), (18 - w + 5, 20), (18 - w + 3, 46), (18 - w - 1, 46)], d); o.line(18 + w - 3, 21, 18 + w - 1, 44, l)
    def face(y=8, h=12):
        o.rect(13, y, 11, h, SKIN); o.rect(13, y, 2, h, SKD); o.rect(17, y + 4, 1, 2, INK); o.rect(21, y + 4, 1, 2, INK); o.rect(19, y + 6, 1, 1, SKD)
    if kind == "ranger":
        body("#3f5a3a", "#2a3f2c", "#6d8a52"); o.rect(11, 32, 14, 2, "#5b3a22"); o.rect(17, 32, 3, 2, GOLD); face()
        o.poly([(12, 6), (18, 2), (25, 6), (27, 19), (23, 20), (23, 9), (14, 9), (13, 20), (9, 19)], "#3f5a3a"); o.line(12, 6, 18, 2, "#6d8a52")
        o.rect(14, 14, 9, 4, "#4a3020"); o.rect(17, 14, 4, 1, SKD)
        o.line(28, 44, 28, 14, "#c8d0d8", 2); o.rect(25, 34, 8, 2, GOLD); o.rect(28, 36, 2, 6, "#5b3a22")
        for k in range(31): o.dot(4 - round(5 * math.sin(k / 30 * math.pi)), 12 + k, "#8a5a34"); o.dot(5 - round(5 * math.sin(k / 30 * math.pi)), 12 + k, "#5b3a22")
        o.line(5, 12, 5, 42, "#d8d0b8")
    elif kind == "healer":
        body("#f0ead8", "#b8b0a8", "#ffffff"); o.rect(15, 26, 7, 2, RED); o.rect(17, 24, 3, 6, RED)
        o.poly([(10, 6), (18, 1), (26, 6), (27, 26), (23, 26), (23, 8), (13, 8), (13, 26), (9, 26)], "#e0b450"); o.line(10, 8, 9, 24, "#a87828"); face()
        o.rect(12, 7, 13, 1, "#dfe8ee"); o.rect(18, 6, 2, 2, "#4aa8d0")
        o.line(31, 46, 31, 12, "#8a5a34", 2); o.disc(32, 10, 3, "#58c890"); o.dot(31, 9, "#e0fff0"); o.rect(24, 28, 7, 3, "#f0ead8"); o.rect(30, 28, 3, 3, SKIN)
    elif kind == "wizard":
        body("#7a8494", "#525c70", "#a8b4c0", 9); face(10, 8)
        o.poly([(20, -7), (24, 6), (30, 9), (6, 9), (13, 5)], "#5c6880"); o.line(13, 5, 19, -6, "#8c9ab0"); o.rect(11, 6, 14, 2, "#3c465c")
        o.poly([(13, 16), (24, 16), (22, 32), (18, 37), (14, 30)], "#e8e8e8"); o.line(14, 18, 17, 34, "#b0b8c0"); o.rect(16, 16, 5, 1, "#ffffff")
        o.line(31, 46, 31, 8, "#6a4a30", 2); o.disc(31, 5, 3, "#8fe8ff"); o.disc(31, 5, 1, "#ffffff"); o.rect(26, 27, 7, 3, "#7a8494")
        o.rect(2, 28, 10, 8, "#7a2420"); o.rect(3, 29, 8, 6, "#e9d5a4"); o.line(7, 28, 7, 35, INK)
    elif kind == "scout":
        o.poly([(12, 24), (25, 24), (26, 37), (11, 37)], "#b88a3c"); o.poly([(12, 24), (16, 24), (16, 37), (11, 37)], "#8a6428"); o.rect(12, 37, 5, 7, "#6a4a34"); o.rect(20, 37, 5, 7, "#6a4a34")
        o.rect(10, 44, 7, 3, SKIN); o.rect(20, 44, 7, 3, SKIN); o.dot(12, 44, "#5a3820"); o.dot(22, 44, "#5a3820")
        face(12); o.disc(18, 11, 7, "#6b4020", 4)
        for x in (12, 15, 19, 23): o.disc(x, 9 + x % 2, 2, "#84522c")
        o.poly([(9, 22), (28, 22), (30, 40), (26, 36), (24, 25), (13, 25), (9, 38), (6, 40)], "#4a6a48")
        o.rect(27, 30, 5, 2, SKIN); o.rect(31, 27, 1, 4, INK); o.rect(29, 31, 5, 7, INK); o.rect(30, 32, 3, 5, "#ffd060"); o.dot(31, 34, "#ffffff")
    elif kind == "smith":
        o.poly([(8, 25), (28, 25), (30, 41), (6, 41)], "#8c3c24"); o.rect(11, 29, 14, 12, "#5b3a22"); o.rect(9, 41, 7, 6, "#3a3038"); o.rect(20, 41, 7, 6, "#3a3038")
        o.disc(8, 27, 3, "#8e97a4"); o.disc(28, 27, 3, "#8e97a4"); o.rect(12, 14, 13, 9, SKIN); o.rect(16, 17, 1, 2, INK); o.rect(21, 17, 1, 2, INK); o.rect(18, 18, 2, 3, SKD)
        o.poly([(10, 14), (12, 8), (18, 6), (25, 8), (27, 14)], "#8e97a4"); o.rect(10, 13, 17, 2, GOLD); o.line(13, 9, 17, 7, "#dfe4e8")
        o.poly([(10, 19), (15, 22), (22, 22), (27, 19), (26, 31), (22, 38), (18, 34), (14, 38), (11, 31)], "#c8642c"); o.line(14, 25, 15, 34, "#e89048"); o.line(22, 25, 21, 34, "#8c3c18")
        o.line(32, 46, 32, 20, "#6a4a30", 2); o.rect(27, 14, 12, 7, "#8e97a4"); o.rect(27, 14, 12, 1, "#dfe4e8"); o.rect(27, 20, 12, 1, "#565f70")
    else:                                                  # locked slot
        s = "#2c2a38"; o.poly([(12, 20), (24, 20), (27, 46), (9, 46)], s); o.disc(18, 12, 7, s); o.rect(4, 27, 12, 9, s); o.rect(15, 17, 7, 6, s)


def party():
    W, H = 320, 178; p, rnd = Pic(W, H), random.Random(6)
    p.rect(0, 0, W, H, "#2a1c18")
    for y in range(0, H, 11):
        for x in range(W): p.dot(x, y, "#170e0e"); p.dot(x, y + 1, "#46302a" if (x + y) % 5 else "#2a1c18")
    p.rect(3, 3, W - 6, H - 6, "#170e0e")
    for i, c in enumerate(("#8a5a24", "#e0a83c", "#8a5a24")): 
        q = 4 + i; p.rect(q, q, W - 2*q, 1, c); p.rect(q, H-1-q, W-2*q, 1, c); p.rect(q, q, 1, H-2*q, c); p.rect(W-1-q, q, 1, H-2*q, c)
    p.rect(66, 1, 188, 15, "#170e0e"); p.rect(67, 2, 186, 13, "#7a1e1a"); p.rect(67, 2, 186, 1, "#c84a3a"); mid(p, 66, 254, 5, "THE FELLOWSHIP OF THE REPO", "#ffe8b0", "#3a0c0c")
    cards = [("AEGIS", "RANGER", "5 TIERS", "ranger", "#3f6a4a", ["#14281c", "#24482c", "#5a7a3c"]), ("FDA COPILOT", "HEALER", "6 SOURCES", "healer", "#a83c34", ["#301418", "#6a2a2c", "#c87848"]),
             ("SOURCE CHECK", "WIZARD", "2527 SPANS", "wizard", "#5870a8", ["#10162c", "#24345c", "#6080a8"]), ("RENTSENTRY", "SCOUT", "TEAM OF 4", "scout", "#b88a3c", ["#1c1a30", "#4a3444", "#b87848"]),
             ("VIDEO HPC", "SMITH", "-70% TIME", "smith", "#c8642c", ["#1a0c0c", "#58200f", "#e0741e"]), ("LIBRARIAN", "? ? ?", "LOCKED", "lock", "#4a4658", ["#14131c", "#1c1a26", "#242230"])]
    glint = Pic(W, H)
    for i, (n, role, stat, kind, col, bg) in enumerate(cards):
        x, y = 10 + i % 3 * 101, 20 + i // 3 * 76
        p.rect(x, y, 98, 73, "#0c0808"); p.rect(x + 1, y + 1, 96, 71, col); p.rect(x + 2, y + 2, 94, 69, "#e9d5a4" if kind != "lock" else "#38343f")
        p.rect(x + 2, y + 2, 94, 11, col); mid(p, x + 2, x + 96, y + 4, n, "#fff6dc", "#1c1010")
        p.rect(x + 4, y + 15, 42, 54, "#0c0808"); p.grad(x + 5, y + 16, 40, 52, bg)
        for j in range(5): p.rect(x + 5, y + 63 + j, 40, 1, bg[0])
        if kind == "smith": p.glow(x + 12, y + 56, 14, "#ff9a2e", .7)
        t = Pic(999, 999); hero(Off(t, 20, 20), kind)
        t2 = Pic(999, 999); t2.update({k: c for k, c in t.items() if 20 + -5 <= k[0] <= 20 + 38})
        q = Pic(W, H); q.paste(t2, x + 6 - 20, y + 19 - 20, "#0c0808")
        for (a, b), c in q.items():
            if x + 5 <= a < x + 45 and y + 16 <= b < y + 68: p[a, b] = c
        ink = INK if kind != "lock" else "#8a8498"
        # role, one true fact, crest; no invented power levels
        fx = x + 48
        mid(p, fx, x + 95, y + 20, role, ink)
        p.line(fx + 3, y + 30, x + 91, y + 30, col)
        for k, wd in enumerate(stat.split(" ", 1)): mid(p, fx, x + 95, y + 36 + k * 10, wd, ink)
        if kind == "lock":
            p.rect(x + 66, y + 54, 11, 9, "#8a8498"); p.rect(x + 68, y + 49, 1, 5, "#8a8498"); p.rect(x + 74, y + 49, 1, 5, "#8a8498"); p.rect(x + 68, y + 48, 7, 1, "#8a8498"); p.rect(x + 71, y + 57, 1, 3, INK)
        else:
            p.disc(x + 71, y + 62, 4, INK); p.disc(x + 71, y + 62, 3, col); p.dot(x + 70, y + 60, "#fff6dc"); glint.dot(x + 72, y + 61, "#ffffff"); glint.dot(x + 73, y + 60, "#ffffff")
    save("7-fellowship", "Party screen: Aegis the Ranger, FDA Copilot the Healer, hallucination research the Wizard, RentSentry the Scout, Video HPC the Smith and a locked Librarian", (p, None), (glint, "blink"))


# ------------------------------------------------ 4. seeing stone
def orb():
    W, H = 320, 140; p, rnd = Pic(W, H), random.Random(3)
    p.grad(0, 0, W, H, ["#0a0a14", "#12101e", "#1c1628", "#0e0a14"])
    for x in (6, 48, 262, 304):                            # pillars of the tower chamber
        p.rect(x, 0, 11, H, "#1e1a2e"); p.rect(x, 0, 2, H, "#332c4a"); p.rect(x + 9, 0, 2, H, "#0c0a14")
        for y in range(8, H, 18): p.rect(x, y, 11, 1, "#0c0a14")
    cx, cy, R = 160, 58, 48; p.glow(cx, cy, 78, "#4a1c48", .6)
    p.poly([(118, 104), (202, 104), (212, 114), (108, 114)], "#3a3450"); p.rect(108, 114, 105, 4, "#5a5278"); p.poly([(122, 118), (198, 118), (206, 140), (114, 140)], "#28233a")
    for s in (-1, 1): p.line(cx + s * 38, 106, cx + s * 47, 84, "#8a7a4c", 3); p.line(cx + s * 47, 84, cx + s * 44, 78, "#c8b070", 2)
    core = Pic(W, H)
    for y in range(cy - R, cy + R + 1):
        for x in range(cx - R, cx + R + 1):
            d = math.hypot(x - cx, y - cy)
            if d > R: continue
            a = math.atan2(y - cy, x - cx); u = d / R
            v = .5 + .5 * math.sin(a * 2 + u * 9 + math.sin(a * 3) * .8); v = v * (1 - u) ** .5 * 1.25
            cols = ["#0c0818", "#28103c", "#5a1c4c", "#a83434", "#ec7428", "#ffcc58"]
            k = max(0, min(4.99, v * 5)); i = int(k)
            c = cols[i + ((k - i) * 16 > [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5][y % 4 * 4 + x % 4] + .5)]
            p.dot(x, y, "#050308" if d > R - 1 else "#5c3c78" if d > R - 2.5 and a < -.8 and a > -2.6 else c)
            if i >= 3: core.dot(x, y, c)
    for x, y, w in ((132, 26, 10), (129, 29, 7), (127, 33, 3)): p.rect(x, y, w, 2, "#c8b0e0")
    n = str(CAL["totalContributions"])
    p.rect(cx - 31, cy - 8, 62, 25, "#0c0818")
    for i, ch in enumerate(n):                             # doubled digits inside the stone
        q = Pic(9, 9); q.small(0, 0, ch, "#ffffff")
        for (a, b) in q: p.rect(cx - 17 + i * 12 + a * 2, cy - 6 + b * 2, 2, 2, "#ffe8a8")
    mid(p, cx - 30, cx + 31, cy + 10, "IN A YEAR", "#ffcc58")
    for k in list(core):
        if cx - 32 <= k[0] <= cx + 32 and cy - 9 <= k[1] <= cy + 18: del core[k]
    for x, y, a, b in ((4, 22, USER["repositories"]["totalCount"], "PUBLIC REPOS"), (4, 74, STARS, "STARS"), (228, 22, 6, "HF MODELS"), (228, 74, 3, "HF DATASETS")):
        p.rect(x, y, 88, 32, "#0c0a14"); p.rect(x + 1, y + 1, 86, 30, "#8a7a4c"); p.rect(x + 2, y + 2, 84, 28, "#1c1830")
        s = str(a)
        for i, ch in enumerate(s):
            q = Pic(9, 9); q.small(0, 0, ch, "#ffffff")
            for (i2, j2) in q: p.rect(x + 44 - len(s) * 6 + i * 12 + i2 * 2, y + 4 + j2 * 2, 2, 2, "#ffcc58")
        mid(p, x, x + 88, y + 21, b, "#e0d4f0")
    save("8-seeing-stone", "A glowing seeing stone showing GitHub contributions, repositories, stars and Hugging Face counts", (p, None), (core, "pulse"))


# ------------------------------------------------ 5. garden
def garden():
    W, H = 320, 150; p, rnd = Pic(W, H), random.Random(10)
    p.grad(0, 0, W, 70, ["#5cb0d8", "#8ccce0", "#c8e8d8", "#fbf0c0"])
    p.disc(276, 18, 9, "#fff6c8"); p.disc(276, 18, 7, "#ffe27a")
    for x, y in ((40, 14), (112, 9), (222, 24)):
        for dx, r in ((0, 5), (8, 7), (17, 5), (24, 3)): p.disc(x + dx, y - r // 2, r, "#ffffff", r * .7)
    for amp, base, c, l in ((9, 52, "#8cba78", "#a8d08c"), (7, 60, "#6aa058", "#88bc6c")):
        for x in range(W):
            y0 = int(base + amp * math.sin(x * .03 + base) + 2 * math.sin(x * .09))
            for y in range(y0, 80): p.dot(x, y, l if y < y0 + 2 else c)
    for x in range(W):                                     # the burrow's hill
        y0 = int(74 - 44 * math.exp(-((x - 160) / 58) ** 2))
        for y in range(y0, H): p.dot(x, y, "#a4cc5c" if y < y0 + 2 else "#5a9440" if (x * 5 + y * 7) % 23 else "#74ac50")
    p.disc(160, 58, 19, "#6a4a30"); p.disc(160, 58, 17, "#c89a5c"); p.disc(160, 58, 14, "#2c5c34"); p.disc(159, 57, 13, "#3e8048")
    for x in range(150, 172, 5): p.line(x, 47, x, 69, "#2c5c34")
    p.disc(160, 58, 2, "#8a5a10"); p.disc(160, 57, 1, "#ffe27a"); p.rect(146, 74, 29, 4, "#b8a888"); p.rect(146, 74, 29, 1, "#dcd0b4")
    for x in (120, 200):
        p.disc(x, 62, 7, "#6a4a30"); p.disc(x, 62, 5, "#ffd878"); p.line(x, 57, x, 67, "#6a4a30"); p.line(x - 5, 62, x + 5, 62, "#6a4a30")
        for k in range(-6, 7, 3): p.disc(x + k, 71, 1, rnd.choice((RED, "#f0a0c0", "#ffe27a")))
    p.rect(182, 26, 7, 14, "#a86a4c"); p.rect(181, 25, 9, 2, "#6a4030")
    smoke = Pic(W, H)
    for k in range(4): smoke.disc(186 + k * 3, 20 - k * 5, 2 + k // 2, "#f4f4ec")
    # eight labelled beds: python sunflower, etc.
    beds = [("PYTHON", 0), ("PYTORCH", 1), ("LANGGRAPH", 2), ("FASTAPI", 3), ("RAG", 4), ("REACT", 5), ("SLURM", 6), ("SQL", 7)]
    for i, (lab, k) in enumerate(beds):
        x, y = 6 + i % 4 * 78, 100 + i // 4 * 34
        p.rect(x, y - 2, 74, 6, "#4a2e1c"); p.rect(x, y - 2, 74, 1, "#7a5030")
        for a in range(x + 2, x + 72, 5): p.dot(a, y, "#7a5030"); p.dot(a + 2, y + 2, "#33200f")
        for j in range(5):
            a, b = x + 8 + j * 14, y - 2; h = 9 + (j * 3 + k) % 4; p.line(a, b, a, b - h, "#2e6a2c")
            if k == 0: p.disc(a, b - h, 3, "#ffce30"); p.disc(a, b - h, 1, "#6a3c14"); p.rect(a + 1, b - 4, 2, 1, "#4c9438")
            elif k == 1: p.poly([(a - 3, b - h + 2), (a, b - h - 4), (a + 3, b - h + 2)], "#f0602c"); p.dot(a, b - h, "#ffd060")
            elif k == 2: p.line(a - 4, b - h + 3, a, b - h, "#2e6a2c"); p.line(a, b - h, a + 4, b - h + 3, "#2e6a2c"); [p.disc(a + d, b - h + e, 1, "#b06ad8") for d, e in ((-4, 3), (0, 0), (4, 3))]
            elif k == 3: p.disc(a, b - h, 2, "#38c8a8"); p.dot(a, b - h, "#f0fff8"); p.rect(a - 2, b - 4, 2, 1, "#4c9438")
            elif k == 4: p.disc(a, b - 3, 4, "#e88a28", 3); p.line(a, b - 6, a, b, "#b85c14"); p.rect(a, b - 8, 1, 2, "#2e6a2c"); p.line(a, b - 9, a, b - h, "#5a9440")
            elif k == 5: [p.disc(a + d, b - h + e, 1, "#58b8f0") for d, e in ((-2, 0), (2, 0), (0, -2), (0, 2))]; p.dot(a, b - h, "#ffffff")
            elif k == 6: [p.rect(a - 1, b - h + e, 3, 2, "#e0c040") for e in (0, 3, 6)]; p.rect(a, b - h - 2, 1, 2, "#f4e08c")
            else: p.disc(a, b - 4, 3, "#c83830"); p.dot(a - 1, b - 5, "#ffb0a0"); p.rect(a, b - 8, 1, 2, "#2e6a2c")
        w = len(lab) * 6 + 5; sx = x + 37 - w // 2
        p.rect(sx, y + 3, w, 11, "#4a2e1c"); p.rect(sx + 1, y + 4, w - 2, 9, "#e0b878"); p.rect(sx + 1, y + 4, w - 2, 1, "#f6dca8"); p.small(sx + 3, y + 5, lab, INK)
    save("9-garden", "A hillside burrow with a round green door; each garden bed is labelled with a technology", (p, None), (smoke, "pulse"))


# ------------------------------------------------ 6. mines terminal
def mines():
    W, H = 320, 150; p, rnd = Pic(W, H), random.Random(13)
    rock(p, 0, 0, W, H, rnd, "#1a1a20", "#30303a", "#121218")
    for x in (2, 288):                                     # carved dwarf-style columns
        p.rect(x, 0, 30, H, "#24242e"); p.rect(x + 3, 0, 24, H, "#3a3a48"); p.rect(x + 3, 0, 3, H, "#58586c"); p.rect(x + 22, 0, 5, H, "#282832")
        for y in (4, 128): p.rect(x, y, 30, 16, "#48485a"); p.rect(x, y, 30, 1, "#74748c"); p.rect(x, y + 15, 30, 1, "#16161c")
        for y in range(28, 124, 24):
            p.poly([(x + 14, y), (x + 22, y + 9), (x + 14, y + 18), (x + 7, y + 9)], "#1a1a20"); p.poly([(x + 14, y + 4), (x + 18, y + 9), (x + 14, y + 14), (x + 11, y + 9)], "#5a7ca0")
    p.rect(36, 8, 248, 134, "#0a0a0e"); p.rect(38, 10, 244, 130, "#6a6a80"); p.rect(38, 10, 244, 1, "#a0a0b8"); p.rect(41, 13, 238, 124, "#0a0a0e"); p.rect(42, 26, 236, 110, "#08120e")
    p.rect(42, 14, 236, 11, "#34343f")
    for i, c in enumerate(("#d84a3a", "#e0b040", "#58b060")): p.disc(48 + i * 8, 19, 2, c)
    mid(p, 70, 278, 16, "MINES OF MORIA - /ABOUT", "#d0d0e0")
    for y in range(27, 136, 2):
        for x in range(42, 278, 2): p.dot(x, y, "#0c1c14")
    G, L, Y = "#5ce08c", "#d8f4e0", "#f0c050"
    for i, (c, s) in enumerate(((G, "> WHOAMI"), (L, "NILAY RAUT, AI RESEARCH ENGINEER"), (G, "> CAT QUEST.TXT"), (L, "DOES THE SOURCE SUPPORT THE CLAIM?"),
                                (G, "> LS PACK/"), (L, "LANGGRAPH  FASTAPI  PYTORCH  REACT"), (G, "> STATUS"), (Y, "OPEN TO ML, GENAI, BACKEND ROLES"), (G, ">"))): p.small(50, 31 + int(i * 11.6), s, c)
    cur = Pic(W, H); cur.rect(62, 124, 5, 7, G)
    fl = Pic(W, H)
    for x in (17, 303): fl.glow(x, 26, 14, "#a84a1c", .55); fire(fl, x, 30, 2); p.rect(x - 1, 32, 3, 7, "#5b3a22"); p.rect(x - 3, 31, 7, 2, "#8a8aa0")
    save("10-mines", "A stone-framed terminal in a torchlit hall answering whoami", (p, None), (fl, "pulse"), (cur, "blink"))


# ------------------------------------------------ margin doodles
def margin(name, chase):
    W, H = 320, 46; p = Pic(W, H)
    import concepts; old = concepts.H; concepts.H = H; p.rect(0, 0, W, H, "#e9d5a4"); parchment(p, 4 + chase); concepts.H = old
    for x in range(8, 312):
        y = round(39 + 1.2 * math.sin(x * .07)); p.dot(x, y, GREEN); p.dot(x, y + 1, INK)
        if x % 13 == 0: p.line(x, y, x - 1, y - 3, GREEN); p.line(x, y, x + 2, y - 2, GREEN)
    if chase:
        doodle_snail(p, 84, 8, True); doodle_knight(p, 190, 5)
        for k in range(3): p.line(172 - k * 3, 14 + k * 7, 180 - k * 3, 14 + k * 7, INK)
    else: doodle_knight(p, 96, 5); doodle_snail(p, 204, 8)
    for x in (24, 292):
        p.line(x, 39, x, 22, GREEN); p.disc(x, 19, 3, RED); p.disc(x, 19, 1, GOLD); p.line(x, 32, x - 5, 28, GREEN); p.line(x, 30, x + 5, 26, GREEN)
    save(name, "Margin doodle of a knight and a giant snail", (p, None))


if __name__ == "__main__":
    for f in (doors, ring, party, orb, garden, mines): f()
    margin("11-margin-charge", 0); margin("12-margin-retreat", 1)
