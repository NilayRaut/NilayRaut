"""ASCII concepts, strict 7-bit characters only. Run: python concepts/ascii_art.py OUTDIR
Writes a coloured SVG, the same picture as plain text, and an ASCII take on the chamber."""
import re
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
CSS = ("@keyframes f{50%{opacity:.35}}@keyframes b{50%{opacity:0}}.f{animation:f 1.6s steps(4) infinite}.g{animation:f 2.3s steps(4) -1s infinite}"
       ".b{animation:b 1.1s steps(1) infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}}")


class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.ch = [[" "] * w for _ in range(h)]; self.co = [["#9aa4b8"] * w for _ in range(h)]; self.an = [[""] * w for _ in range(h)]

    def put(self, x, y, s, c="#9aa4b8", anim=""):
        for i, ch in enumerate(s):
            assert 0 <= x + i < self.w and 0 <= y < self.h and ord(ch) < 127, (x, y, s)
            self.ch[y][x + i], self.co[y][x + i], self.an[y][x + i] = ch, c, anim

    def room(self, x, y, w, h, name, wall, floor="#3c4658"):
        for j in range(h):
            self.put(x, y + j, "|" + "." * (w - 2) + "|" if 0 < j < h - 1 else "+" + "-" * (w - 2) + "+", floor)
            for i in ((0, w - 1) if 0 < j < h - 1 else range(w)): self.co[y + j][x + i] = wall
        if name: self.put(x + (w - len(name) - 4) // 2, y, f"[ {name} ]", "#fff0c0")

    def say(self, x, y, s, c): self.put(x, y, f" {s} ", c)

    def text(self): return "\n".join("".join(r).rstrip() for r in self.ch)

    def svg(self, path, alt, cw=9.6, lh=19, fs=16, bg="#0b0d16", tint=None):
        out = []
        for y, row in enumerate(tint or []):
            x = 0
            while x < self.w:
                e = x
                while e < self.w and row[e] == row[x]: e += 1
                if row[x]: out.append(f'<path fill="{row[x]}" d="M{16+x*cw:.1f} {16+y*lh:.1f}h{(e-x)*cw:.1f}v{lh}h-{(e-x)*cw:.1f}z"/>')
                x = e
        for y, row in enumerate(self.ch):
            x = 0
            while x < self.w:
                if row[x] == " ": x += 1; continue
                e = x
                while e < self.w and row[e] != " " and (self.co[y][e], self.an[y][e]) == (self.co[y][x], self.an[y][x]): e += 1
                n = e - x; cl = f' class="{self.an[y][x]}"' if self.an[y][x] else ""
                fit = f' textLength="{n*cw:.1f}"' if n > 1 else ""        # pins columns whatever font the viewer has
                out.append(f'<text x="{16 + x*cw:.1f}" y="{16 + (y+.75)*lh:.1f}" fill="{self.co[y][x]}"{fit}{cl}>{escape("".join(row[x:e]))}</text>')
                x = e
        W, H = self.w * cw + 32, self.h * lh + 32
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img"><title>{alt}</title>'
                        f'<style>{CSS}text{{font:700 {fs}px ui-monospace,Menlo,Consolas,"DejaVu Sans Mono","Liberation Mono",monospace}}</style>'
                        f'<rect width="100%" height="100%" fill="{bg}"/>{"".join(out)}</svg>')


NAME = r"""
 _   _ _ _               ____             _
| \ | (_) | __ _ _   _  |  _ \ __ _ _   _| |_
|  \| | | |/ _` | | | | | |_) / _` | | | | __|
| |\  | | | (_| | |_| | |  _ < (_| | |_| | |_
|_| \_|_|_|\__,_|\__, | |_| \_\__,_|\__,_|\__|
                 |___/
""".strip("\n").split("\n")


def lettering(g, x, y):
    for r, row in enumerate(NAME):
        for i, ch in enumerate(row):
            if ch != " ": g.put(x + i, y + r, ch, ("#fffbe8", "#fff0c0", "#f4d88c", "#e8b850", "#c89438", "#a87830")[r])


GOLD, CY, GR, VI, RD, TX = "#e8b850", "#58d0e0", "#74e07c", "#c890ff", "#ff6a70", "#d8e4f0"


def dungeon():
    g = Grid(96, 37)
    lettering(g, 25, 0)
    R = 7
    for x, name, c, lines in ((0, "AEGIS", CY, ("LLM gateway", "40-60% cheaper", "than GPT-4o only")), (33, "FDA COPILOT", GR, ("agents + critic", "live FDA data,", "computed scores")), (66, "SOURCE CHECK", VI, ("RAG research", "true can still", "be unsourced"))):
        g.room(x, R, 30, 9, name, c)
        for i, s in enumerate(lines): g.say(x + 2, R + 2 + i * 2, s, c if i == 0 else TX)
    # emblem in each room: shield, cross, eye
    for x, c, art in ((21, CY, ("/---\\", "| | |", "|-+-|", "\\ | /", " \\_/ ")), (54, GR, ("  _  ", "_| |_", "|_ _|", " |_| ", "     ")), (87, VI, (" .-. ", "/ _ \\", "|(@)|", "\\ - /", " '-' "))):
        for j, s in enumerate(art): g.put(x + 1, R + 2 + j, s, c, "f" if c == VI and j == 2 else "")
    # hall with the hero
    g.room(28, 20, 40, 11, "", "#8088b4")
    for x, y in ((30, 21), (65, 21), (30, 29), (65, 29)): g.put(x, y, "*", "#6ff0c0", "f" if x < 40 else "g")
    for j, s in enumerate(("  .-----------.  ", " /  .  /^\\  .  \\ ", "|  .  < + >  .  |", " \\  .  \\v/  .  / ", "  '-----------'  ")): g.put(39, 23 + j, s, "#8a6830")
    g.put(42, 25, "@", "#ffffff"); g.put(43, 25, "--", GOLD); g.put(45, 25, ">", "#ffffff"); g.put(46, 24, "\\", "#6ff0c0", "b"); g.put(47, 25, ")", "#6ff0c0", "b"); g.put(46, 26, "/", "#6ff0c0", "b")
    g.put(49, 25, "h", RD, "g"); g.put(58, 23, "h", RD, "f"); g.put(60, 27, "h", RD, "g"); g.put(34, 27, "!", "#f0a0c0"); g.put(62, 25, "?", GOLD); g.put(35, 23, "$", GOLD)
    # doors and corridors
    for x in (14, 47, 80): g.put(x, R + 8, "+", GOLD)
    for x, d in ((34, 14), (47, 47), (61, 80)):
        g.put(x, 20, "+", GOLD); g.put(x, 19, "#", "#5c6694"); g.put(x, 18, "#", "#5c6694")
        a, b = sorted((x, d)); g.put(a, 17, "#" * (b - a + 1), "#5c6694"); g.put(d, 16, "#", "#5c6694")
    # inventory and log
    g.put(0, 20, "INVENTORY", GOLD)
    for i, (k, s, c) in enumerate((("a", "LangGraph", VI), ("b", "PyTorch", "#f0702c"), ("c", "FastAPI", "#38c8a8"), ("d", "React / TypeScript", "#58b8f0"), ("e", "DPO + LoRA", "#f0a0c0"), ("f", "SLURM + Dask", "#e0c040"))):
        g.put(0, 22 + i, f"{k})", "#7c88a0"); g.put(3, 22 + i, s, c)
    g.put(71, 20, "LEGEND", GOLD)
    for i, (k, s, c) in enumerate((("@", "you are here", "#ffffff"), ("h", "hallucination", RD), ("+", "door to a project", GOLD), ("*", "moonfire", "#6ff0c0"), ("?", "unread paper", GOLD), ("!", "coffee", "#f0a0c0"))):
        g.put(71, 22 + i, k, c); g.put(73, 22 + i, s, "#aab4c8")
    g.put(0, 32, "-" * 96, "#3c4658")
    g.put(0, 33, "The hallucination makes a confident claim! You ask for its source. It has none.", TX)
    g.put(0, 34, "Nilay the AI Research Engineer", "#ffffff"); g.put(33, 34, "Open to: ML, GenAI, Applied AI, backend roles", GOLD)
    g.put(0, 35, "What do you do?", TX); g.put(16, 35, "_", "#ffffff", "b")
    g.svg(OUT / "15-ascii-dungeon.svg", "ASCII dungeon map: the hero stands in a hall with doors to three project rooms, Aegis, FDA Copilot and Source Check")
    (OUT / "15-ascii-dungeon.txt").write_text(g.text() + "\n")


def chamber():
    """Re-read the pixel chamber: each cell of pixels becomes one character, picked by brightness."""
    raw = (OUT / "13-chamber.ppm").read_bytes(); m = re.match(rb"P6 (\d+) (\d+) 255\n", raw); W, H = int(m[1]), int(m[2]); d = raw[m.end():]
    cw, ch = 2, 4; g = Grid(W // cw, H // ch); tint = [[None] * g.w for _ in range(g.h)]; ramp = " .:-=+*#%@"
    for y in range(g.h):
        for x in range(g.w):
            px = [d[3 * ((y * ch + j) * W + x * cw + i):][:3] for j in range(ch) for i in range(cw)]
            r, gg, b = (sum(p[k] for p in px) / len(px) for k in range(3))
            lum = (.3 * r + .59 * gg + .11 * b) / 255; pk = max(max(p) for p in px) / 255
            v = min(.999, (lum * .75 + pk * .25) ** .8 * 1.12)
            dx = abs(x * cw - 217)
            if dx > 129 or not 3 + dx / 2 < y * ch < 203 - dx / 2: continue      # keep only the room itself             # lettering is set as real text below
            f = min(255 / max(r, gg, b, 1), 1.75); q = lambda c: min(255, int(c * f) // 28 * 28 + 12)
            tint[y][x] = "#%02x%02x%02x" % tuple(min(255, int(k * .62) // 10 * 10 + 5) for k in (r, gg, b))
            c = ramp[int(v * len(ramp))]
            if c != " ": g.put(x, y, c, f"#{q(r):02x}{q(gg):02x}{q(b):02x}")
    def label(x, y, t, c):
        g.put(x, y, t, c)
        for i in range(-1, len(t) + 1): tint[y][x + i] = "#0b0d16"
    lettering(g, 3, 2)
    g.put(4, 10, "AI Research Engineer", TX); g.put(2, 37, "LOADOUT", GOLD)
    for i, (t, c) in enumerate((("LangGraph", VI), ("PyTorch", "#f0702c"), ("FastAPI", "#38c8a8"), ("React", "#58b8f0"))): g.put(2, 39 + i * 2, f"* {t}", c)
    for t, x, y, c in (("[ AEGIS ]", 72, 12, CY), ("[ FDA ]", 115, 7, GR), ("[ SOURCE ]", 155, 17, VI), ("NO SOURCE!", 110, 20, "#ffe070")): label(x, y, t, c)
    g.svg(OUT / "16-ascii-chamber.svg", "The isometric chamber drawn in coloured ASCII characters", 6, 11, 10, tint=tint)


dungeon(); chamber()
