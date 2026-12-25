"""Animated ASCII, 7-bit characters only. Run: python concepts/ascii_motion.py OUTDIR

A flip-book: every frame is a grid of characters, all frames sit on top of each other in one
SVG, and CSS shows them one at a time. No scripts, so GitHub will play it.
"""
import math, random, sys
from html import escape
from pathlib import Path
from px import FONT

OUT = Path(sys.argv[1]); CW, LH, FS = 9, 17, 15


class Sheet(dict):
    """{(col, row): (character, colour)}"""
    def put(self, x, y, s, c):
        for i, ch in enumerate(s):
            assert ord(ch) < 127
            if ch != " ": self[x + i, y] = (ch, c)
        return self

    def art(self, x, y, s, c, solid=False):
        for j, row in enumerate(s.strip("\n").split("\n")):
            for i, ch in enumerate(row):
                if ch != " ": self[x + i, y + j] = (ch, c)
        return self

    def draw(self):
        rows = {}
        for (x, y), (ch, c) in self.items(): rows.setdefault((y, c), {})[x] = ch
        out = []
        for (y, c), r in sorted(rows.items()):              # one <text> per row and colour, spaces kept
            a, b = min(r), max(r); s = "".join(r.get(i, " ") for i in range(a, b + 1))
            fit = f' textLength="{(b-a+1)*CW}"' if b > a else ""
            out.append(f'<text x="{a*CW+14}" y="{y*LH+27}" fill="{c}"{fit}>{escape(s)}</text>')
        return "".join(out)


def save(name, alt, w, h, back, frames=(), secs=3, extra="", css="", bg="#07080f", front=None):
    n = len(frames); W, H = w * CW + 28, h * LH + 28
    st = ('text{font:700 %dpx ui-monospace,Menlo,Consolas,"DejaVu Sans Mono","Liberation Mono",monospace;white-space:pre}' % FS) + css
    if n:
        st += f"@keyframes k{{0%{{opacity:1}}{100/n:.3f}%,to{{opacity:0}}}}.k{{opacity:0;animation:k {secs}s steps(1) infinite}}"
    st += "@media(prefers-reduced-motion:reduce){*{animation:none!important}.k0{opacity:1}}"
    body = back.draw() + "".join(f'<g class="k{" k0" if i == 0 else ""}" style="animation-delay:{(i-n)*secs/n:.3f}s">{f.draw()}</g>' for i, f in enumerate(frames))
    body += extra + (front.draw() if front else "")
    (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{alt}</title><style>{st}</style><rect width="100%" height="100%" fill="{bg}"/>{body}</svg>')


# ------------------------------------------------ 1. donut + profile card
def donut():
    N, frames = 30, []
    cols = ["#3b2a8c", "#5a3cc8", "#8a4ce8", "#d050d8", "#ff5fa8", "#ff8f7a", "#ffc878", "#fff4c8"]
    for f in range(N):
        A = .55 + .4 * math.sin(2 * math.pi * f / N); B = 2 * math.pi * f / N; z, s = {}, Sheet()
        for i in range(150):
            t = i * 2 * math.pi / 150; ct, st = math.cos(t), math.sin(t)
            for j in range(360):
                p = j * 2 * math.pi / 360; cp, sp = math.cos(p), math.sin(p); R = 2 + ct
                def turn(x, y, zz):
                    y, zz = y * math.cos(A) - zz * math.sin(A), y * math.sin(A) + zz * math.cos(A)
                    return x * math.cos(B) - y * math.sin(B), x * math.sin(B) + y * math.cos(B), zz
                x, y, d = turn(R * cp, R * sp, st); nx, ny, nz = turn(ct * cp, ct * sp, st)
                k = 1 / (d + 6); c, r = round(23 + 41 * k * x), round(14 - 21.7 * k * y)
                if k > z.get((c, r), 0):
                    z[c, r] = k; L = max(0, min(.999, (-.35 * nx + .55 * ny - .76 * nz) * .5 + .5)) ** 2.1
                    s[c, r] = (".,-~:;=!*#$@"[int(L * 12)], cols[int(L * 8)])
        frames.append(s)
    b = Sheet(); x = 50; P, W, D = "#ff5fa8", "#eceaf6", "#5c5880"
    b.put(x, 1, "nilay", P); b.put(x + 5, 1, "@", D); b.put(x + 6, 1, "github", P); b.put(x, 2, "-" * 48, D)
    rows = [("Role", "AI Research Engineer, Humanitarians AI"), ("Degree", "MS Information Systems, Northeastern"), ("Focus", "RAG, hallucination checks, agents"), None,
            ("Aegis", "LLM gateway, 5 model tiers"), ("FDA", "agents + critic on live FDA data"), ("Research", "is the claim really in the source?"), None,
            ("Build", "Python, FastAPI, LangGraph, React"), ("Train", "PyTorch, LoRA, DPO, SLURM"), ("Models", "6 models, 3 datasets on Hugging Face"), ("Cert", "Azure AI Apps and Agents (AI-103)"), None,
            ("Writes", "substack.com/@nilayraut"), ("Mail", "nilayr.raut@gmail.com")]
    for i, r in enumerate(rows):
        if r: b.put(x, 4 + i, r[0], "#ffc878"); b.put(x + 9, 4 + i, r[1], W if i < 13 else "#7af0c0")
    for i, c in enumerate(cols): b.put(x + i * 4, 21, "####", c); b.put(x + i * 4, 22, "####", c)
    b.put(x, 25, "$", "#7af0c0"); b.put(x + 2, 25, "cat motto.txt", W); b.put(x, 26, "Build it. Then try to prove it wrong.", "#ffc878")
    cur = Sheet().put(x + 38, 26, "_", W)
    save("17-donut", "A spinning ASCII donut beside a terminal profile card for Nilay Raut", 100, 28, b, frames, 4.5,
         f'<g class="c">{cur.draw()}</g>', "@keyframes c{50%{opacity:0}}.c{animation:c 1.1s steps(1) infinite}")


# ------------------------------------------------ 2. black hole
def hole():
    """Trace light backwards from each character. Gravity bends the ray, so the far side of the
    disc appears lifted over the top and tucked underneath, as in a real black hole image."""
    w, h, N = 108, 42, 24; tilt = .16; hits = {}
    for r in range(h):
        for c in range(w):
            for q in (.25, .75):                             # two samples per character
                X = (c + .5 - w / 2) / 6.0; Y = -(r + q - h / 2 - 1) / 3.18
                pos = [X, 24 * math.sin(tilt) + Y * math.cos(tilt), -24 * math.cos(tilt) + Y * math.sin(tilt)]
                v = [0, -math.sin(tilt), math.cos(tilt)]
                L = [pos[1]*v[2]-pos[2]*v[1], pos[2]*v[0]-pos[0]*v[2], pos[0]*v[1]-pos[1]*v[0]]; h2 = sum(k * k for k in L)
                for _ in range(700):
                    r2 = sum(k * k for k in pos); R = math.sqrt(r2)
                    if R < 1.0: hits.setdefault((c, r), []).append(None); break
                    if R > 27: break
                    dt = .05 * R if R > 2.4 else .06; a = -1.5 * h2 / r2 ** 2.5
                    v = [v[k] + a * pos[k] * dt for k in range(3)]; old = pos; pos = [pos[k] + v[k] * dt for k in range(3)]
                    if old[1] * pos[1] < 0:
                        t = old[1] / (old[1] - pos[1]); x, z = old[0] + t * (pos[0] - old[0]), old[2] + t * (pos[2] - old[2]); d = math.hypot(x, z)
                        if 2.6 < d < 8.2: hits.setdefault((c, r), []).append((d, math.atan2(z, x), x / d))
    cols = ["#3a1410", "#7a2414", "#c04418", "#f07828", "#ffb048", "#ffe098", "#fffbe8"]
    frames = []
    for f in range(N):
        s = Sheet()
        for (c, r), hs in hits.items():
            e = 0
            for hh in hs:
                if not hh: continue
                d, a, side = hh; sw = 2 * math.pi * f / N
                swirl = .62 + .23 * math.sin(2 * a + 5.5 * math.log(d) * 2 + sw) + .15 * math.sin(5 * a + d * 3.1 + 2 * sw)
                e += swirl * (3.1 / d) ** 1.25 * min(1, (d - 2.5) * 3) * min(1, (8.3 - d) / 2) * (1 - .55 * side) * .72
            e = min(.999, e)
            if e > .05: s[c, r] = (".:-=+*%#@"[int(e * 9)], cols[int(e ** .8 * 7)])
        frames.append(s)
    b, rnd = Sheet(), random.Random(5); dark = {k for k in hits}
    for _ in range(170):
        k = rnd.randrange(w), rnd.randrange(h)
        if k not in dark: b[k] = (rnd.choice(".....+*'"), rnd.choice(("#4c5478", "#7c86b0", "#c8d0f0")))
    t = Sheet(); s = "N I L A Y   R A U T"; t.put((w - len(s)) // 2, 1, s, "#fffbe8")
    s = "Many answers fall in. Only the sourced ones escape."; t.put((w - len(s)) // 2, h - 2, s, "#ffb048")
    for (x, y) in list(t):
        for i in (-1, 0, 1): b.pop((x + i, y), None)
    save("18-black-hole", "An ASCII black hole with a swirling, gravity-bent disc of light", w, h, b, frames, 3.2, front=t, bg="#040407")


# ------------------------------------------------ 3. solid 3D name
def solid():
    w, h, N = 104, 33, 28; pts = []
    for word, y0 in (("NILAY", 4.6), ("RAUT", -4.6)):
        lit = {(k * 6 + i, j) for k, ch in enumerate(word) for j, bits in enumerate(FONT[ch].split()) for i, b in enumerate(bits) if b == "1"}
        ox = (len(word) * 6 - 1) / 2; g = [(k + .5) / 7 for k in range(7)]; D = 1.7
        for i, j in lit:
            X, Y = i - ox, y0 + 3.5 - j
            for a in g:
                for b in g: pts.append((X + a, Y - b, -D, 0, 0, -1, j)); pts.append((X + a, Y - b, D, 0, 0, 1, j))
                for k in range(13):
                    z = -D + 2 * D * k / 12
                    if (i - 1, j) not in lit: pts.append((X, Y - a, z, -1, 0, 0, j))
                    if (i + 1, j) not in lit: pts.append((X + 1, Y - a, z, 1, 0, 0, j))
                    if (i, j - 1) not in lit: pts.append((X + a, Y, z, 0, 1, 0, j))
                    if (i, j + 1) not in lit: pts.append((X + a, Y - 1, z, 0, -1, 0, j))
    face = ["#eafcff", "#b8f4ff", "#7ce4ff", "#48c8ff", "#3c9cff", "#5c78ff", "#8060f8"]
    frames = []
    for f in range(N):
        t = 2 * math.pi * f / N; A, B = .62 * math.sin(t), .2 * math.cos(t); ca, sa, cb, sb = math.cos(A), math.sin(A), math.cos(B), math.sin(B); z, s = {}, Sheet()
        def turn(x, y, d): x, d = x * ca + d * sa, -x * sa + d * ca; return x, y * cb - d * sb, y * sb + d * cb
        for x, y, d, nx, ny, nz, j in pts:
            X, Y, Z = turn(x, y, d); n = turn(nx, ny, nz)
            if n[2] > .12: continue
            k = 44 / (Z + 44); c, r = round(w / 2 + X * 3.05 * k), round(h / 2 - .5 - Y * 1.62 * k)
            if k > z.get((c, r), 0):
                z[c, r] = k
                if nz < 0: s[c, r] = ("#", face[j])
                elif ny: s[c, r] = ("=", "#c860b0") if ny > 0 else ("-", "#3a1c50")
                else: s[c, r] = (":" , "#a03c90" if n[0] < 0 else "#6c2c78")
        frames.append(s)
    b, rnd = Sheet(), random.Random(1)
    for _ in range(130): b[rnd.randrange(w), rnd.randrange(h)] = (rnd.choice("..'+"), rnd.choice(("#2c2c50", "#444878")))
    for f in frames:                                         # stars must not show through the letters
        for k in f: b.pop(k, None)
    s = "AI Research Engineer / LLM systems, tested until they tell the truth"; t = Sheet().put((w - len(s)) // 2, h - 1, s, "#b8f4ff")
    save("19-solid-name", "The name Nilay Raut as solid three-dimensional ASCII letters swinging in space", w, h, b, frames, 5, front=t)


# ------------------------------------------------ 4. aquarium
def tank():
    w, h = 108, 40; b = Sheet(); rnd = random.Random(3)
    from ascii_name import NAME
    for r, row in enumerate(NAME): b.put(31, r, row, "#fff0b8")
    for y, ch, c in ((7, "~", "#a8f0ff"), (8, "^~", "#58c8f0"), (9, "~  ^ ", "#3088c0")): b.put(0, y, (ch * w)[:w], c)
    for x in range(w):
        k = int(1.6 + 1.2 * math.sin(x * .13) + .7 * math.sin(x * .41))
        for y in range(h - 1 - k, h): b[x, y] = (rnd.choice(".:.,o") if y > h - 1 - k else ".", "#c8a868" if y > h - 1 - k else "#f0d898")
    b.art(80, 26, r"""
           |>
     |>    |
  _  |  _ _|_ _
 | |_|_| |_|_| |_
 |  _   _   _   |
 | |_| |_| |_|  |_
 |   _______    | |
 |  /  .-.  \   | |
_|_|__| 0 |__|__|_|
""", "#a8a0c8")
    b.put(83, 35, "HOME LAB", "#ffe08c")
    b.art(5, 32, r"""
     ____
  .-'    '-.
 /__________\
 |[] $ $$ []|
 |__________|
""", "#d08c48")
    def body(sheet):                                         # opaque silhouette, so creatures pass in front of things
        rows = {}
        for x, y in sheet: rows.setdefault(y, []).append(x)
        return '<path fill="#06182c" d="' + "".join(f"M{min(v)*CW+14} {y*LH+14}h{(max(v)-min(v)+1)*CW}v{LH}h-{(max(v)-min(v)+1)*CW}z" for y, v in rows.items()) + '"/>'

    def g(cls, sheet, style="", solid=False): return f'<g class="{cls}" style="{style}">{body(sheet) if solid else ""}{sheet.draw()}</g>'
    ex = ""
    for i, (x, n) in enumerate(((22, 9), (26, 6), (47, 11), (51, 7), (68, 9), (72, 5), (103, 12))):     # kelp, two poses
        for pose in (0, 1):
            s = Sheet()
            for k in range(n): s.put(x + (k + pose) % 2, 36 - k, ")" if (k + pose) % 2 else "(", ("#3cb870", "#2c9458", "#70d888")[i % 3])
            ex += g("sw" + str(pose), s, f"animation-delay:-{i*.3:.1f}s")
    for i in range(16):
        s = Sheet().put(rnd.choice((28, 53, 76, 14, 88)) + rnd.randrange(4), 34, rnd.choice("oO.°"[:3]), "#a8f0ff"); ex += g("bub", s, f"animation-delay:-{rnd.uniform(0,9):.1f}s")
    fish = lambda rows, lab, c, lc, lx, ly: Sheet().art(0, 0, rows, c).put(lx, ly, lab, lc)
    whale = fish(r'''
             .-""""""""""-.
 \  /     .-'              '-.
  \ \_.--'                 o  \
  / /  '-.                 ___/
 /_/      '-.___________.-'
                \__/
''', "AEGIS GATEWAY", "#58b8ff", "#ffffff", 12, 3)
    whale = Sheet({(x, y): v for (x, y), v in whale.items()})
    fda = fish(r"""
            /`-.__
  |\    .--'      '--.
  | \_.'            o \
  | /-.               <
  |/   '--._____..--'
           \/
""", "FDA COPILOT", "#74f0a0", "#ffffff", 9, 3)
    src = fish(r"""
     .-'''''-.
   .'  _____  '.
  /   ( (O) )   \
  \_____________/
   ) ( ) ( ) ( )
  ( ) ( ) ( ) (
   ) (   ) (   )
""", "", "#d8a0ff", "#ffffff", 0, 0); src.put(3, 7, "SOURCE CHECK", "#ffffff")
    rent = fish(r"""
   __
|\/ o\
|/\__/
""", "RENTSENTRY", "#ffd060", "#ffe8a8", 7, 1)
    small = fish("><(((o>", "", "#ff9c6c", "", 0, 0); school = Sheet()
    for x, y in ((0, 1), (10, 0), (9, 3), (20, 1), (19, 3)): school.put(x, y, "><((o>", "#ff9c6c")
    school.put(27, 2, "DPO + LoRA", "#ffd0b0")
    shark = fish(r"""
                                   ,
                  __             .' )
  _.-----------""   ''-----.._.-'  /
 /  o                              (
 \_vvvvv_    )))             __.-.  \
    ^^^^^               __.-'     '. )
  '-.____________....--'            '
          \  )
           \/
""", "HALLUCINATION", "#ff5c68", "#ffd8d8", 21, 3)
    def swim(s, y, wd, secs, delay, back=False):
        a, z = -(wd + 2) * CW, (w + 2) * CW
        if back: a, z = z, a
        i = f"s{y}{wd}"; return f"@keyframes {i}{{from{{transform:translate({a}px,{y*LH}px)}}to{{transform:translate({z}px,{y*LH}px)}}}}.{i}{{animation:{i} {secs}s linear -{delay}s infinite;transform:translate({(a+(z-a)*delay/secs):.0f}px,{y*LH}px)}}", g(i, s, "", wd != 38 or back)
    css = "@keyframes u{from{transform:translateY(0);opacity:1}90%{opacity:1}to{transform:translateY(-408px);opacity:0}}.bub{animation:u 9s linear infinite}@keyframes a{50%{opacity:0}}.sw0{animation:a 1.6s steps(1) infinite}@keyframes z{0%,to{opacity:0}50%{opacity:1}}.sw1{opacity:0;animation:z 1.6s steps(1) infinite}"
    for args in ((whale, 11, 32, 46, 19), (shark, 19, 39, 30, 11, True), (fda, 28, 24, 38, 17), (src, 11, 17, 60, 13, True), (rent, 24, 18, 26, 4), (school, 20, 38, 34, 9)):
        c, e = swim(*args); css += c; ex += e
    save("20-aquarium", "ASCII aquarium where the fish are projects and the shark is a hallucination", w, h, b, extra=ex, css=css, bg="#06182c")


# ------------------------------------------------ 5. the source-checking machine
def machine():
    w, h = 108, 36; b = Sheet(); G, Y, R, D, W, C = "#6cf09c", "#ffd45c", "#ff6470", "#5c6890", "#e4eaff", "#6cc8ff"
    s = "HOW DO YOU CATCH AN AI MAKING THINGS UP?"; b.put((w - len(s)) // 2, 0, s, W); b.put(0, 1, "=" * w, D)
    b.art(0, 10, r"""
   ||||  ||||  ||||
 .------------------.
 |   .----------.   |
=|   |  o    o  |   |
=|   |    __    |   |
=|   |   \__/   |   |===
=|   '----------'   |
 |    A LANGUAGE    |===
 |       MODEL      |
 '------------------'
   ||||  ||||  ||||
""", C)
    b.put(1, 22, "It answers a question", "#98a4c8"); b.put(1, 23, "one claim at a time.", "#98a4c8")
    b.put(24, 17, "=" * 25, D); b.put(24, 19, "(o)" + "--(o)" * 4 + "--", D)
    b.art(48, 3, r"""
   __________________
 / \                 \
|   |  THE SOURCE    |
 \_ |  ------------  |
    |  Snails have   |
    |  one foot.     |
    |  ------------  |
    |   _____________|__
    |  /               /
    \_/_______________/
""", "#f0dca8")
    b.put(57, 13, "||", "#f0dca8"); b.put(57, 14, "\\/", "#f0dca8")
    b.art(49, 15, r"""
.------------------.
|                  |
|                  |
|                  |
|                  |
|                  |
'------------------'
 /_\            /_\
""", W); b.put(52, 16, "SOURCE CHECK", W)
    trays = ((6, "SUPPORTED", "The source says so.", G), (16, "TRUE, BUT UNSOURCED", "Right, yet no proof here.", Y), (26, "MADE UP", "Wrong, and no proof.", R))
    for y, t, n, c in trays:
        b.put(80, y, "." + "-" * 26 + ".", c); b.put(80, y + 6, "'" + "-" * 26 + "'", c)
        for j in range(1, 6): b.put(80, y + j, "|", c); b.put(107, y + j, "|", c)
        b.put(82, y + 1, t, c); b.put(82, y + 2, n, "#98a4c8")
    for y in range(9, 30): b.put(74, y, "|", D)
    b.put(69, 19, "-" * 5 + "+", D)
    for y, *_ in trays: b.put(74, y + 3, "+" + "-" * 4 + ">", D)
    b.put(1, 33, "The middle tray is my research: 74% of one RAGTruth error type is labeled true, just not in the source.", Y)
    claims = (("one foot", G, 6, "YES, LINE 1"), ("no backbone", Y, 16, "NOT IN HERE"), ("can drive", R, 26, "NOT IN HERE"))
    frames = []; per = 16
    for i, (cl, c, ty, verdict) in enumerate(claims):
        box = f"[{cl}]"
        for k in range(per):
            s = Sheet()
            for m, (l2, c2, y2, _) in enumerate(claims):     # claims already sorted stay in their tray
                if m < i: s.put(83, y2 + 4, f"[{l2}]", c2)
            if k < 7: s.put(24 + round(k * (24 - len(box)) / 6), 16, box, W)
            elif k < 12:
                s.put(52, 18, box, W if k < 9 else c); s.put(52, 20, ("reading" + "." * (k - 6)) if k < 9 else verdict, "#98a4c8" if k < 9 else c)
            elif k == 12: s.put(70, 18, "*", c); s.put(71, 19, "o", c)
            elif k == 13: s.put(74, (19 + ty + 3) // 2, "O", c)
            else: s.put(83, ty + 4, box, c)
            if k in (0, 1, 2): s.put(10, 15, "OO" if k == 1 else "oo", W)
            frames.append(s)
    for _ in range(5): frames.append(Sheet().put(83, 10, "[one foot]", G).put(83, 20, "[no backbone]", Y).put(83, 30, "[can drive]", R))
    save("21-machine", "An ASCII machine sorts an AI's claims about snails into supported, true but unsourced, and made up", w, h, b, frames, 14)


if __name__ == "__main__":
    parts = dict(donut=donut, hole=hole, solid=solid, tank=tank, machine=machine)
    for name in sys.argv[2:] or parts: parts[name]()
