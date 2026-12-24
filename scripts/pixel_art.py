"""Draws every pixel-art SVG in assets/. Standard library only.

    python scripts/pixel_art.py

Each picture is a dict of {(x, y): colour}. to_path() turns it into SVG, joining
neighbouring same-colour pixels in a row into one rectangle to keep files small.
Lettering is drawn as pixels too, because GitHub blocks web fonts inside images.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

PAL = {
    "K": "#14122b", "N": "#1f1d45", "P": "#3b2f6b", "V": "#7a4fa3", "M": "#c4568f",
    "R": "#e8505b", "O": "#f7934c", "Y": "#ffd75e", "W": "#fff6e0", "C": "#5fd4d0",
    "B": "#3a7bd5", "G": "#6ac46a", "S": "#e0a070", "H": "#33202e", "L": "#b8bfe6",
    "T": "#7680b0", "D": "#a8323e",
}

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01111 10000 10000 10000 10000 10000 01111", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01111 10000 10000 10011 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111", "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111", "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10101 10011 10001 10001", "O": "01110 10001 10001 10001 10001 10001 01110",
    "R": "11110 10001 10001 11110 10100 10010 10001", "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100", "U": "10001 10001 10001 10001 10001 10001 01110",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "?": "01110 10001 00001 00110 00100 00000 00100",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def rect(g, x, y, w, h, c):
    for j in range(y, y + h):
        for i in range(x, x + w):
            g[i, j] = c


def text(g, x, y, s, colour, scale=1):
    """colour is a palette key, or a function of the glyph row (0-6)."""
    for ch in s:
        for r, bits in enumerate(FONT[ch].split()):
            for c, bit in enumerate(bits):
                if bit == "1":
                    rect(g, x + c * scale, y + r * scale, scale, scale,
                         colour(r) if callable(colour) else colour)
        x += 6 * scale


def text_width(s, scale=1):
    return (len(s) * 6 - 1) * scale


def stamp(g, x, y, art):
    rows = art.strip("\n").split("\n")
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in ". ":
                g[x + i, y + j] = ch


def to_path(g):
    runs = {}
    for (x, y), c in sorted(g.items(), key=lambda p: (p[0][1], p[0][0])):
        row = runs.setdefault(c, [])
        if row and row[-1][1] == y and row[-1][0] + row[-1][2] == x:
            row[-1][2] += 1
        else:
            row.append([x, y, 1])
    return "".join(
        f'<path fill="{PAL[c]}" d="' + "".join(f"M{x} {y}h{w}v1h-{w}z" for x, y, w in rs) + '"/>'
        for c, rs in runs.items())


def save(name, w, h, title, body, scale, style=""):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*scale}" '
        f'height="{h*scale}" shape-rendering="crispEdges" role="img"><title>{title}</title>'
        f"{style}{body}</svg>\n")


# ---------- sprites ----------

GHOST = """
.....KKKKKK.....
...KKWWWWWWKK...
..KWWWWWWWWWWK..
.KWWWWWWWWWWWLK.
.KWWKKWWWWKKWLK.
KWWWKKWWWWKKWWLK
KWWWKKWWWWKKWWLK
KWWWWWWWWWWWWWLK
KWMMWWWKKWWWMMLK
KWWWWWWKKWWWWWLK
KWWWWWWWWWWWWWLK
KWWWWWWWWWWWWLLK
KWWWWWWWWWWWWLLK
KWWWWWWWWWWWLLLK
KWWLLWWWLLWWLLLK
KWLKKLWLKKLWLKLK
.KK..KKK..KKK.K.
"""

HERO = """
....HHHHHH......
...HHHHHHHH.....
..HHHHHHHHHH....
..HHHHSSSSSH....
..HHSSSSKSS.....
..HHSSSSKSSS....
...HSSSSSSS.....
....SSSSSS......
...CCCCCCC......
..CCCCCCCCC.....
..CCCCCCCCCCSS..
..CCCBCCCCCCSS..
..CCCCBBBBB.....
..CCCCCCCCC.....
..BCCCCCCCB.....
...BBBBBBB......
...PPPPPPP......
...PPPPPPP......
...PPP.PPP......
...PPP.PPP......
...PPP.PPP......
...WWWWWWWW.....
"""

CRT = """
KKKKKKKKKKKKKKKKKK
KLLLLLLLLLLLLLLLTK
KLKKKKKKKKKKKKKLTK
KLKNNNNNNNNNNNKLTK
KLKNGGGNGGNNNNKLTK
KLKNNNNNNNNNNNKLTK
KLKNNCCCCNCCNNKLTK
KLKNNNNNNNNNNNKLTK
KLKNYYNNNNNNNNKLTK
KLKNNNNNNNNNNNKLTK
KLKKKKKKKKKKKKKLTK
KLLLLLLLLLLLLRLLTK
KTTTTTTTTTTTTTTTTK
KKKKKKKKKKKKKKKKKK
....KTTTTTTTTK....
"""

TROPHY = """
..KKKKKKKKKK..
KKKYYYYYYOOKKK
KYKYWYYYYOOKYK
KYKYWYYYYOOKYK
KYKYWYYYYOOKYK
.KKYYYYYYOOKK.
...KYYYYOOK...
....KYYOOK....
.....KYOK.....
.....KYOK.....
...KKYYOOKK...
...KVVVVVVK...
...KKKKKKKK...
"""

CHEST = """
..KKKKKKKKKK..
.KOOOOOOOOOOK.
KOOYOOOOOOYOOK
KOOYOOOOOOYOOK
KKKKKKKKKKKKKK
KDDYDKYYKDYDDK
KDDYDKYYKDYDDK
KDDYDDKKDDYDDK
KDDYDDDDDDYDDK
KDDYDDDDDDYDDK
KKKKKKKKKKKKKK
"""

SCROLL = """
.KKKKKKKKKKK..
KWWLKWWWWWWWK.
KWLLKWWWWWWWK.
.KKKKWTTTTTWK.
....KWWWWWWWK.
....KWTTTTTWK.
....KWWWWWWWK.
....KWTTTWWWK.
....KWWWWWWWK.
....KWWWWKKKKK
....KWWWKWWLLK
.....KKKKKKKK.
"""

FLOPPY = """
KKKKKKKKKKKKK.
KBBLLLLLLKLBBK
KBBLLLLLLKLBBK
KBBLLLLLLKLBBK
KBBLLLLLLLLBBK
KBBBBBBBBBBBBK
KBWWWWWWWWWWBK
KBWTTTTTTTWWBK
KBWWWWWWWWWWBK
KBWTTTTTWWWWBK
KBWWWWWWWWWWBK
KKKKKKKKKKKKKK
"""


def pill():
    g = {}
    for y in range(18):
        for x in range(18):
            t = max(0, min(1, ((x - 5.5) * 6 + (11.5 - y) * 6) / 72))
            d = ((x - 5.5 - 6 * t) ** 2 + (y - 11.5 + 6 * t) ** 2) ** 0.5
            if d <= 5.1:
                left = x - y < 0
                shade = x + y > 20
                g[x, y] = "K" if d > 4.1 else (("D" if shade else "R") if left else ("L" if shade else "W"))
    for p in ((3, 10), (4, 9), (5, 8)):
        g[p] = "W"
    return g


def shield():
    half = [8, 8, 8, 8, 8, 8, 8, 8, 8, 7, 7, 6, 5, 4, 3, 1]
    g = {}
    for y, h in enumerate(half):
        for x in range(8 - h, 8 + h):
            below = half[y + 1] if y + 1 < len(half) else 0
            edge = y == 0 or x in (8 - h, 7 + h) or not 8 - below <= x < 8 + below
            g[x, y] = "K" if edge else ("C" if x < 8 else "B")
    # one request in on the left, three possible models on the right
    rect(g, 4, 7, 7, 1, "W")
    rect(g, 7, 3, 1, 8, "W")
    rect(g, 7, 3, 4, 1, "W")
    rect(g, 7, 10, 3, 1, "W")
    rect(g, 2, 6, 3, 3, "Y")
    for x, y in ((11, 3), (11, 6), (10, 9)):
        rect(g, x, y, 2, 2, "Y")
    return g


def tile(sprite, size, frame):
    """Centre a sprite on a dark framed square, so it works on light and dark GitHub."""
    g = {}
    rect(g, 1, 0, size - 2, size, "K")
    rect(g, 0, 1, size, size - 2, "K")
    rect(g, 1, 1, size - 2, size - 2, frame)
    rect(g, 2, 2, size - 4, size - 4, "P")
    w = max(x for x, _ in sprite) + 1
    h = max(y for _, y in sprite) + 1
    ox, oy = (size - w) // 2, (size - h) // 2
    g.update({(x + ox, y + oy): c for (x, y), c in sprite.items()})
    return g


def art(s):
    g = {}
    stamp(g, 0, 0, s)
    return g


# ---------- banner ----------

W, H, GROUND = 240, 100, 86


def banner():
    rnd = random.Random(7)
    sky = {}
    bands = [(0, "K"), (22, "N"), (52, "P"), (68, "V"), (79, "M")]
    for y in range(H):
        for x in range(W):
            idx = max(i for i, (top, _) in enumerate(bands) if y >= top)
            c = bands[idx][1]
            if idx + 1 < len(bands):  # checker dither just above the next band
                gap = bands[idx + 1][0] - y
                if (gap <= 2 and (x + y) % 2 == 0) or (gap in (3, 4) and x % 4 == (y % 2) * 2):
                    c = bands[idx + 1][1]
            sky[x, y] = c

    # moon
    for y in range(18):
        for x in range(18):
            d = ((x - 8.5) ** 2 + (y - 8.5) ** 2) ** 0.5
            if d <= 8.3:
                sky[214 + x, 6 + y] = "O" if x + y > 23 else "Y"
    for x, y, w, h in ((218, 11, 3, 2), (224, 15, 2, 2), (221, 18, 2, 1)):
        rect(sky, x, y, w, h, "O")

    # stars, in two sets that twinkle out of step
    stars = [{}, {}]
    for i in range(70):
        x, y = rnd.randrange(3, W - 3), rnd.randrange(2, 50)
        near_words = 28 < x < 212 and 5 < y < 46
        if not near_words and (x < 208 or y > 28):
            stars[i % 2][x, y] = rnd.choice("WWLT")

    # Boston skyline: (x, width, height)
    city = {}
    for x, w, h in ((0, 12, 20), (12, 9, 28), (21, 13, 16), (34, 10, 33), (44, 9, 21), (53, 12, 26),
                    (65, 11, 14), (158, 10, 18), (168, 13, 29), (181, 9, 22), (190, 11, 35),
                    (201, 12, 19), (213, 10, 27), (223, 17, 17)):
        rect(city, x, GROUND - h, w, h, "N")
        for j in range(GROUND - h + 2, GROUND - 2, 3):
            for i in range(x + 2, x + w - 2, 3):
                if rnd.random() < 0.33:
                    city[i, j] = rnd.choice("YYO")
    rect(city, 38, GROUND - 39, 1, 6, "N")   # antenna masts
    rect(city, 195, GROUND - 42, 1, 7, "N")
    # Zakim bridge: two towers with fanned cables
    rect(city, 76, GROUND - 7, 82, 2, "N")
    for tx in (98, 135):
        rect(city, tx, GROUND - 31, 2, 14, "N")
        for k in range(17):
            rect(city, tx - 1 - k // 4, GROUND - 17 + k, 2, 1, "N")
            rect(city, tx + 1 + k // 4, GROUND - 17 + k, 2, 1, "N")
        for reach, top in ((18, 29), (13, 25), (8, 21)):
            for k in range(reach + 1):
                y = GROUND - top + round(k * (top - 7) / reach)
                city[tx - k, y] = "N"
                city[tx + 1 + k, y] = "N"

    # brick rooftop
    roof = {}
    rect(roof, 0, GROUND, W, H - GROUND, "D")
    rect(roof, 0, GROUND, W, 1, "O")
    rect(roof, 0, GROUND + 1, W, 1, "R")
    for r, y in enumerate(range(GROUND + 2, H, 4)):
        rect(roof, 0, y, W, 1, "K")
        for x in range((r % 2) * 5, W, 10):
            rect(roof, x, y, 1, 4, "K")

    # desk, computer, hero
    fg = {}
    rect(fg, 9, GROUND - 9, 27, 2, "O")
    rect(fg, 9, GROUND - 7, 27, 1, "D")
    rect(fg, 11, GROUND - 6, 2, 6, "D")
    rect(fg, 32, GROUND - 6, 2, 6, "D")
    stamp(fg, 12, GROUND - 24, CRT)
    rect(fg, 32, GROUND - 12, 3, 3, "W")     # mug
    hx, hy = 48, GROUND - 22
    outline = {}
    stamp(outline, hx, hy, HERO)
    rect(outline, hx + 14, hy + 10, 4, 2, "T")
    rect(outline, hx + 18, hy + 9, 2, 4, "Y")
    for x, y in list(outline):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in outline and y + dy < GROUND:
                fg[x + dx, y + dy] = "K"
    fg.update(outline)

    # speech bubble
    bw = text_width("SOURCE?") + 8
    bx, by = hx + 10, hy - 17
    rect(fg, bx + 1, by, bw - 2, 13, "K")
    rect(fg, bx, by + 1, bw, 11, "K")
    rect(fg, bx + 1, by + 1, bw - 2, 11, "W")
    for k in range(3):
        rect(fg, bx + 3, by + 12 + k, 4 - k, 1, "W")
        fg[bx + 2, by + 12 + k] = "K"
        fg[bx + 7 - k, by + 12 + k] = "K"
    text(fg, bx + 4, by + 3, "SOURCE?", "K")

    # flashlight beam
    x0, x1, mid = hx + 20, 203, hy + 11
    beam = ""
    for spread, op in ((13, .22), (8, .22)):
        g = {}
        for x in range(x0, x1):
            half = 2 + round((x - x0) / (x1 - x0) * spread)
            for y in range(mid - half, min(mid + half, GROUND)):
                # round off the far end so it reads as a pool of light
                if x < x1 - 9 or ((x - x1 + 9) / 9) ** 2 + ((y - mid) / half) ** 2 <= 1:
                    g[x, y] = "Y"
        beam += f'<g opacity="{op}">{to_path(g)}</g>'

    ghost = {}
    stamp(ghost, 178, GROUND - 23, GHOST)

    # lettering
    title = {}
    name, tag = "NILAY RAUT", "AI RESEARCH ENGINEER"
    tx = (W - text_width(name, 3)) // 2
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 2), (2, 2), (2, 3)):
        text(title, tx + dx, 8 + dy, name, "D", 3)
    text(title, tx, 8, name, lambda r: "WYYYOOO"[r], 3)
    gx = (W - text_width(tag)) // 2
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
        text(title, gx + dx, 35 + dy, tag, "K")
    text(title, gx, 35, tag, "C")

    cursor = {}
    rect(cursor, 19, GROUND - 16, 2, 1, "W")

    style = ("<style>.a{animation:t 3s steps(2) infinite}.b{animation:t 3s steps(2) -1.5s infinite}"
             ".g{animation:f 3s steps(4) infinite alternate}.c{animation:k 1.2s steps(1) infinite}"
             "@keyframes t{50%{opacity:.35}}@keyframes f{to{transform:translateY(-4px)}}"
             "@keyframes k{50%{opacity:0}}"
             "@media (prefers-reduced-motion:reduce){.a,.b,.g,.c{animation:none}}</style>")
    body = (to_path(sky) + f'<g class="a">{to_path(stars[0])}</g><g class="b">{to_path(stars[1])}</g>'
            + to_path(city) + to_path(roof) + beam + f'<g class="g">{to_path(ghost)}</g>'
            + to_path(fg) + f'<g class="c">{to_path(cursor)}</g>' + to_path(title))
    save("banner.svg", W, H, "Nilay Raut, AI Research Engineer", body, 5, style)


def button(name, label, colour, ink="K"):
    w, h = text_width(label) + 14, 17
    g = {}
    rect(g, 1, 0, w - 2, h, "K")
    rect(g, 0, 1, w, h - 2, "K")
    rect(g, 1, 1, w - 2, h - 4, colour)
    rect(g, 1, 1, w - 2, 1, "W")
    rect(g, 1, h - 3, w - 2, 2, "T")
    text(g, 7, 4, label, ink)
    save(name, w, h, label.title(), to_path(g), 2)


if __name__ == "__main__":
    banner()
    for name, sprite, title, frame in (
            ("ghost", art(GHOST), "Pixel ghost", "M"),
            ("pill", pill(), "Pixel pill", "R"),
            ("shield", shield(), "Pixel shield", "C")):
        save(f"{name}.svg", 26, 26, title, to_path(tile(sprite, 26, frame)), 4)
    for name, sprite in (("trophy", TROPHY), ("chest", CHEST), ("scroll", SCROLL), ("floppy", FLOPPY)):
        save(f"icon-{name}.svg", 20, 20, f"Pixel {name}", to_path(tile(art(sprite), 20, "V")), 2)
    button("btn-email.svg", "EMAIL", "Y")
    button("btn-linkedin.svg", "LINKEDIN", "C")
    button("btn-huggingface.svg", "HUGGING FACE", "O")
    button("btn-substack.svg", "SUBSTACK", "L")
