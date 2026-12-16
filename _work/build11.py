"""v9: new design layer on top of the v8 chain (build10).
Patches the shared primitives (title, badge, qa, card, page) in every module,
then replaces cover, agenda, section dividers and adds a recap + appendix divider."""
import os, sys, math, random
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white

import build10 as X

N = X.N
B, F, G, H, M = N.B, N.F, N.G, N.H, N.M
HERE = X.HERE
FD = r"C:\Windows\Fonts"
for n, f in [("D", "georgia.ttf"), ("DB", "georgiab.ttf"), ("DI", "georgiai.ttf")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f)))
sw = pdfmetrics.stringWidth

# ------------------------------------------------------------------ palette
NAVY = HexColor("#0C1A2C")
PANEL = HexColor("#14283F")
PANEL2 = HexColor("#1B3452")
DLINE = HexColor("#2B4663")
DIM = HexColor("#8FA6BF")
SKY = HexColor("#6DB3DE")
PAPER = HexColor("#FAF9F6")
RAILOFF = HexColor("#E6E2D8")
SHADOW = HexColor("#ECE9E1")
EDGE = HexColor("#DDD9CE")
TINT = HexColor("#FFF3E8")
INK, BLUE, ORG, GRAY, LINE = F.INK, F.BLUE, F.ORG, F.GRAY, F.LINE
GRN = F.GRN
c_ = lambda: B.c


# ------------------------------------------------------------------ paper background on every page
_orig_start = canvas.Canvas._startPage


def _start(self):
    _orig_start(self)
    self.setFillColor(PAPER)
    self.rect(0, 0, 960, 540, stroke=0, fill=1)


canvas.Canvas._startPage = _start


# ------------------------------------------------------------------ small drawing helpers (top-left coordinates)
def R(x, y, w, h, fill=None, stroke=None, lw=1, r=0):
    c = c_()
    if fill is not None: c.setFillColor(fill)
    if stroke is not None: c.setStrokeColor(stroke); c.setLineWidth(lw)
    if r:
        c.roundRect(x, B.Y(y + h), w, h, r, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    else:
        c.rect(x, B.Y(y + h), w, h, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)


def L(x1, y1, x2, y2, col, lw=1):
    c = c_(); c.setStrokeColor(col); c.setLineWidth(lw); c.line(x1, B.Y(y1), x2, B.Y(y2))


def Tt(x, y, s, size=13, col=INK, f="C", al="l"):
    B.T(x, y, s, size, f, col, al)


def spaced(x, y, s, size, col, f="CB", sp=1.5, al="l"):
    c = c_()
    w = sw(s, f, size) + sp * (len(s) - 1)
    if al == "r": x -= w
    elif al == "c": x -= w / 2
    t = c.beginText(x, B.Y(y)); t.setFont(f, size); t.setCharSpace(sp); t.setFillColor(col)
    t.textOut(s); c.drawText(t)


def circ(x, y, r, fill=None, stroke=None, lw=1):
    c = c_()
    if fill is not None: c.setFillColor(fill)
    if stroke is not None: c.setStrokeColor(stroke); c.setLineWidth(lw)
    c.circle(x, B.Y(y), r, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)


def display_font(t, bold=False):
    name = "DB" if bold else "D"
    cmap = pdfmetrics.getFont(name).face.charToGlyph
    return name if all(ord(ch) in cmap for ch in t) else ("CB" if bold else "C")


# ------------------------------------------------------------------ content-slide chrome
def title(t):
    t = F.TITLES.get(t, t)
    f = display_font(t)
    size = 28 if f == "D" else 26
    while sw(t, f, size) > 802 and size > 19:
        size -= 0.5
    Tt(79, 78, t, size, NAVY if f == "D" else INK, f)


def badge(t, col=None):
    k = ("%02d  %s" % (F.ST["cur"], t.upper())) if F.ST["cur"] else t.upper()
    R(79, 33, 3, 12, fill=ORG)
    spaced(90, 44, k, 9.5, ORG, "CB", 1.6)


def qa(q, a, y=462, h=66, size=13):
    mw = 695
    while True:
        ql, al = B.wrap(q, "CB", size, mw), B.wrap(a, "C", size, mw)
        lead = size * 1.3
        need = (len(ql) + len(al)) * lead + 18
        if y + need <= 530 or size <= 11:
            break
        size -= 0.5
    ph = max(need, 50)
    top = min(y, 532 - ph)
    R(79, top, 802, ph, fill=TINT)
    R(79, top, 4, ph, fill=ORG)
    spaced(98, top + ph / 2 + 3.5, "CHECK", 9.5, ORG, "CB", 1.8)
    ty = top + (ph - (len(ql) + len(al)) * lead) / 2 + size * 0.95
    for ln in ql: Tt(172, ty, ln, size, NAVY, "CB"); ty += lead
    for ln in al: Tt(172, ty, ln, size, INK, "C"); ty += lead


def card(x, y, w, h, col, fill=white):
    R(x + 2.5, y + 3, w, h, fill=SHADOW)
    R(x, y, w, h, fill=fill, stroke=EDGE, lw=0.8)
    R(x, y, w, 4, fill=col)


def page():
    st = F.ST
    st["n"] += 1
    c = c_()
    if st.pop("dark", False):
        c.showPage(); return
    if st["cur"] is not None:
        for i in range(8):
            col = BLUE if i + 1 < st["cur"] else (ORG if i + 1 == st["cur"] else RAILOFF)
            R(i * 120 + 1, 0, 118, 4, fill=col)
        Tt(79, 533, "LLMs and GPT models  \u00b7  Turin Polytechnic University in Tashkent", 8.5, GRAY)
        Tt(881, 533, str(st["n"]), 9, GRAY, "CB", "r")
    c.showPage()


# replace everywhere by identity (modules imported names with `from ... import`)
_ORIG = {id(F.title): title, id(F.badge): badge, id(F.qa): qa, id(F.page): page, id(F.card): card}
for _name, _mod in list(sys.modules.items()):
    if _name.startswith("build") and _mod is not None:
        for _k, _v in list(vars(_mod).items()):
            if id(_v) in _ORIG and callable(_v):
                setattr(_mod, _k, _ORIG[id(_v)])


# ------------------------------------------------------------------ dark slide helpers
def dark_bg():
    R(0, 0, 960, 540, fill=NAVY)
    F.ST["dark"] = True


def dim_grid(x0, y0, x1, y1, step=24):
    c = c_()
    c.setFillColor(DLINE)
    for gx in range(int(x0), int(x1), step):
        for gy in range(int(y0), int(y1), step):
            c.circle(gx, B.Y(gy), 0.9, stroke=0, fill=1)


# ------------------------------------------------------------------ cover
def s_title2(part, sub):
    dark_bg()
    dim_grid(560, 40, 940, 520, 26)
    R(0, 0, 10, 540, fill=ORG)
    R(79, 52, 56, 60, fill=white, r=6)
    c_().drawImage(os.path.join(HERE, "logo.png"), 85, B.Y(106), 44, 48, mask="auto")
    Tt(150, 77, "Turin Polytechnic University in Tashkent", 13, white, "CB")
    Tt(150, 97, "Education \u00b7 Science \u00b7 Production", 10.5, DIM)
    spaced(79, 190, "LLMs AND GPT MODELS", 11, ORG, "CB", 2.2)
    Tt(79, 256, "How a machine", 40, DIM, "D")
    t = "finishes your sentence."
    size = 60
    while sw(t, "DB", size) > 470 and size > 30: size -= 1
    Tt(79, 326, "finishes", size, white, "DB")
    Tt(79, 326 + size * 1.02, "your sentence.", size, white, "DB")
    # typing line
    y = 440
    s = "The cat sat on the "
    Tt(79, y, s, 24, white, "M")
    xw = 79 + sw(s, "M", 24)
    R(xw, y - 21, 13, 28, fill=ORG)
    Tt(79, y + 28, sub, 12.5, DIM)
    # right panel: the next-token distribution
    px, py, pw, ph = 600, 138, 281, 262
    R(px + 6, py + 6, pw, ph, fill=HexColor("#091523"))
    R(px, py, pw, ph, fill=PANEL, stroke=DLINE, lw=1)
    spaced(px + 20, py + 30, "NEXT TOKEN", 9.5, DIM, "CB", 1.8)
    Tt(px + 20, py + 56, "The cat sat on the ...", 14, white, "M")
    rows = [("floor", .076), ("bed", .065), ("couch", .054), ("ground", .052), ("edge", .048)]
    for i, (w, v) in enumerate(rows):
        yy = py + 90 + i * 30
        Tt(px + 78, yy + 14, w, 13.5, white if i == 0 else DIM, "CB" if i == 0 else "C", "r")
        R(px + 90, yy, 150 * v / .076, 18, fill=ORG if i == 0 else SKY)
        Tt(px + 96 + 150 * v / .076, yy + 14, "%.1f%%" % (100 * v), 11, white if i == 0 else DIM, "C")
    L(px + 20, py + 242, px + pw - 20, py + 242, DLINE, 1)
    Tt(px + 20, py + 255, "+ 50,252 other tokens: 70.4%", 10.5, DIM)
    # authors
    L(79, 478, 881, 478, DLINE, 1)
    spaced(79, 497, "INSTRUCTOR", 8, DIM, "CB", 1.6); Tt(79, 515, "Shokhjakhon Abdufattokhov", 14, white, "DB")
    spaced(480, 497, "STUDENT", 8, DIM, "CB", 1.6); Tt(480, 515, "Bakhodir Khudoyorov", 14, white, "DB")
    F.page()


# ------------------------------------------------------------------ agenda
def s_agenda2():
    F.ST["cur"] = 0
    title("Eight stations, one question each"); badge("Agenda")
    for i, (name, q, tag) in enumerate(F.STATIONS):
        col, row = i // 4, i % 4
        x = 79 + col * 410
        y = 106 + row * 82
        R(x, y, 392, 70, fill=white, stroke=EDGE, lw=0.8)
        R(x, y, 4, 70, fill=ORG if i in (3, 4, 6) else BLUE)
        Tt(x + 20, y + 47, "%02d" % (i + 1), 32, ORG if i in (3, 4, 6) else BLUE, "DB")
        Tt(x + 84, y + 28, name, 16.5, NAVY, "CB")
        for k, ln in enumerate(B.wrap(q, "C", 12, 292)[:2]):
            Tt(x + 84, y + 46 + k * 14, ln, 12, GRAY)
        if tag:
            w = sw(tag, "CB", 9) + 14
            R(x + 392 - w - 8, y + 8, w, 16, fill=HexColor("#E2F1EA"), r=3)
            Tt(x + 392 - w / 2 - 8, y + 19.5, tag, 9, GRN, "CB", "c")
    qa("Where do we use what we already know?",
       "FFNN is the thinking part of every block, softmax makes probabilities, cross-entropy and gradient descent train the model.", y=446)
    F.page()


# ------------------------------------------------------------------ section dividers
def motif(n):
    ids = (F.D3.get("posdemo") or {}).get("ids") or [464, 3797, 3332, 319, 262]
    toks = ["The", "cat", "sat", "on", "the"]
    X0 = 560
    rnd = random.Random(7 + n)
    if n == 1:
        cx = X0
        for t in toks:
            w = sw(t, "CB", 14) + 20
            R(cx, 130, w, 32, stroke=DIM, lw=1, r=4); Tt(cx + w / 2, 151, t, 14, white, "CB", "c"); cx += w + 8
        R(cx, 130, 32, 32, fill=ORG, r=4); Tt(cx + 16, 152, "?", 16, white, "CB", "c")
        L(X0, 190, 881, 190, DLINE, 1)
        for i, (w, v) in enumerate([("floor", .076), ("bed", .065), ("couch", .054), ("ground", .052)]):
            yy = 214 + i * 42
            Tt(X0 + 70, yy + 17, w, 14, white if i == 0 else DIM, "CB" if i == 0 else "C", "r")
            R(X0 + 82, yy, 220 * v / .076, 24, fill=ORG if i == 0 else SKY)
            Tt(X0 + 90 + 220 * v / .076, yy + 17, "%.1f%%" % (100 * v), 12, DIM)
    elif n == 2:
        cx = X0
        for t, i_ in zip(toks, ids):
            w = max(54, sw(t, "CB", 15) + 22)
            R(cx, 140, w, 38, stroke=DIM, lw=1, r=4); Tt(cx + w / 2, 164, t, 15, white, "CB", "c")
            L(cx + w / 2, 184, cx + w / 2, 236, ORG, 1.4)
            R(cx + w / 2 - 4, 232, 8, 8, fill=ORG)
            Tt(cx + w / 2, 268, str(i_), 17, ORG, "MB", "c")
            cx += w + 9
        Tt(X0, 330, "text  \u2192  a list of T numbers", 14, DIM)
    elif n == 3:
        for r_ in range(6):
            Tt(X0 + 28, 134 + r_ * 38 + 20, (toks + ["?"])[r_ % 5] if r_ < 5 else "...", 12, DIM, "C", "r")
            for c2 in range(8):
                v = rnd.uniform(-1, 1)
                col = HexColor("#E8761F") if v > 0 else HexColor("#3E8FC4")
                a = 0.15 + 0.85 * abs(v)
                base = (0x14, 0x28, 0x3F); tgt = (0xF2, 0x6B, 0x21) if v > 0 else (0x4A, 0xA3, 0xDF)
                mix = HexColor("#%02X%02X%02X" % tuple(int(b + (t_ - b) * a) for b, t_ in zip(base, tgt)))
                R(X0 + 40 + c2 * 34, 134 + r_ * 38, 31, 33, fill=mix)
        Tt(X0 + 40, 372, "each row: 768 numbers = one word", 13, DIM)
    elif n == 4:
        xs = [X0 + 30 + i * 70 for i in range(5)]
        for x, t in zip(xs, toks):
            circ(x, 330, 9, fill=ORG if x == xs[-1] else SKY)
            Tt(x, 360, t, 13, white if x == xs[-1] else DIM, "CB", "c")
        for x, wgt in zip(xs[:-1], [0.8, 3.6, 1.6, 2.6]):
            c = c_(); c.setStrokeColor(ORG); c.setLineWidth(wgt)
            hgt = 70 + (xs[-1] - x) * 0.45
            p = c.beginPath(); p.moveTo(x, B.Y(322)); p.curveTo(x, B.Y(322 - hgt), xs[-1], B.Y(322 - hgt), xs[-1], B.Y(322))
            c.drawPath(p, stroke=1, fill=0)
        Tt(X0 + 30, 140, "the last word looks back", 14, DIM)
    elif n == 5:
        cols = [(X0 + 30, 5, "768"), (X0 + 160, 11, "3072"), (X0 + 290, 5, "768")]
        pts = []
        for x, k, lb in cols:
            top = 230 - (k - 1) * 11
            pts.append([(x, top + i * 22) for i in range(k)])
            Tt(x, 372, lb, 15, DIM, "CB", "c")
        for a, b in zip(pts, pts[1:]):
            for (x1, y1) in a:
                for (x2, y2) in b:
                    L(x1, y1, x2, y2, DLINE, 0.6)
        for ci, col_ in enumerate(pts):
            for (x, y) in col_:
                circ(x, y, 6, fill=ORG if ci == 1 else SKY)
    elif n == 6:
        for i in range(3):
            y = 112 + i * 84
            R(X0 + 20, y, 250, 70, fill=PANEL, stroke=DLINE, r=4)
            R(X0 + 30, y + 10, 230, 22, fill=HexColor("#1F4A6E"), r=3); Tt(X0 + 145, y + 26, "Attention", 12, white, "CB", "c")
            R(X0 + 30, y + 38, 230, 22, fill=HexColor("#6B3A1C"), r=3); Tt(X0 + 145, y + 54, "FFNN", 12, white, "CB", "c")
        for k in range(3):
            circ(X0 + 145, 372 + k * 9, 1.8, fill=DIM)
        Tt(X0 + 300, 232, "\u00d7 12", 30, ORG, "DB", "c")
    elif n == 7:
        L(X0 + 20, 360, 881, 360, DIM, 1.2); L(X0 + 20, 360, X0 + 20, 120, DIM, 1.2)
        pts = []
        for i in range(0, 41):
            v = 200 * math.exp(-i / 9.0) + 28 + rnd.uniform(-6, 6) * math.exp(-i / 25.0)
            pts.append((X0 + 30 + i * 7.6, 354 - v))
        c = c_(); c.setStrokeColor(ORG); c.setLineWidth(2.6)
        p = c.beginPath(); p.moveTo(pts[0][0], B.Y(pts[0][1]))
        for x, y in pts[1:]: p.lineTo(x, B.Y(y))
        c.drawPath(p, stroke=1, fill=0)
        circ(*pts[-1], 5, fill=ORG)
        Tt(X0 + 28, 118, "loss", 13, DIM, "CB"); Tt(881, 384, "training steps", 12, DIM, "C", "r")
    elif n == 8:
        def bubble(x, y, w, text, fill, tc, stroke=None):
            ls = B.wrap(text, "C", 14, w - 28)
            h = len(ls) * 19 + 20
            R(x, y, w, h, fill=fill, stroke=stroke, r=10)
            for k, ln in enumerate(ls): Tt(x + 14, y + 26 + k * 19, ln, 14, tc)
            return h
        spaced(X0 + 20, 128, "USER", 8.5, DIM, "CB", 1.6)
        h1 = bubble(X0 + 20, 138, 260, "What is the capital of Uzbekistan?", HexColor("#1F4A6E"), white)
        spaced(X0 + 20, 138 + h1 + 36, "ASSISTANT", 8.5, ORG, "CB", 1.6)
        bubble(X0 + 20, 138 + h1 + 46, 290, "The capital of Uzbekistan is Tashkent.", PANEL, white, DLINE)
        Tt(X0 + 20, 380, "same blocks, new training data", 13, DIM)


def divider8(num):
    F.ST["cur"] = num
    dark_bg()
    R(0, 0, 10, 540, fill=ORG)
    name, q, _ = F.STATIONS[num - 1]
    spaced(79, 78, "STATION %d OF 8" % num, 10, ORG, "CB", 2.2)
    Tt(72, 244, "%02d" % num, 150, ORG, "DB")
    Tt(79, 306, name, 38, white, "DB")
    for k, ln in enumerate(B.wrap(q, "C", 17, 420)):
        Tt(79, 340 + k * 24, ln, 17, DIM)
    spaced(79, 410, "DATA SHAPE", 8.5, DIM, "CB", 1.8)
    for k, ln in enumerate(B.wrap(M.SHAPE[num], "CB", 14, 440)[:2]):
        Tt(79, 432 + k * 19, ln, 14, white, "CB")
    # motif panel
    R(540, 92, 341, 322, fill=PANEL, stroke=DLINE, lw=1, r=6)
    motif(num)
    # rail
    xs = [79 + i * (802 / 7) for i in range(8)]
    L(79, 482, 881, 482, DLINE, 1.5)
    L(79, 482, xs[num - 1], 482, ORG, 1.8)
    for i, x in enumerate(xs):
        now, done = i + 1 == num, i + 1 < num
        circ(x, 482, 8 if now else 5, fill=ORG if now else (SKY if done else NAVY), stroke=ORG if now else (SKY if done else DLINE), lw=1.5)
        Tt(x, 506, F.SHORT[i], 10.5, ORG if now else (white if done else DIM), "CB" if now else "C", "c")
    F.page()


# ------------------------------------------------------------------ recap + appendix divider
def s_recap():
    dark_bg()
    R(0, 0, 10, 540, fill=ORG)
    spaced(79, 62, "RECAP", 10, ORG, "CB", 2.2)
    Tt(79, 106, "One sentence, the whole model", 34, white, "DB")
    nodes = [("2", "Tokens", "T numbers"), ("3", "Vectors", "T \u00d7 768"), ("4", "Attention", "T \u00d7 768"),
             ("5", "FFNN", "T \u00d7 768"), ("6", "\u00d7 N blocks", "T \u00d7 768"), ("7", "Softmax", "50,257 numbers")]
    w, gap = 112, 26
    for i, (st, nm, sh) in enumerate(nodes):
        x = 79 + i * (w + gap)
        hot = nm in ("Attention", "FFNN")
        R(x, 150, w, 92, fill=PANEL, stroke=ORG if hot else DLINE, lw=1.4, r=5)
        Tt(x + 12, 172, "STATION " + st, 8, ORG if hot else DIM, "CB")
        Tt(x + w / 2, 207, nm, 15, white, "CB", "c")
        Tt(x + w / 2, 230, sh, 11, DIM, "C", "c")
        if i < len(nodes) - 1:
            B.arrow(x + w + 4, 196, x + w + gap - 4, 196, ORG, 1.6, 6)
    takes = [("1", "A GPT only guesses the next token.", "It gives a probability to every token, picks one, appends it and repeats."),
             ("2", "Everything inside is tables of numbers.", "Word table, W_Q W_K W_V, W1 W2. Gradient descent on cross-entropy sets them."),
             ("3", "A chat bot is the same model.", "More training on dialogues, plus special tokens that mark who speaks.")]
    for i, (n_, h_, b_) in enumerate(takes):
        x = 79 + i * 272
        Tt(x, 322, n_, 44, ORG, "DB")
        for k, ln in enumerate(B.wrap(h_, "CB", 14.5, 222)):
            Tt(x + 36, 304 + k * 18, ln, 14.5, white, "CB")
        for k, ln in enumerate(B.wrap(b_, "C", 12.5, 222)):
            Tt(x + 36, 346 + k * 16, ln, 12.5, DIM)
    L(79, 432, 881, 432, DLINE, 1)
    Tt(79, 478, "Thank you.", 36, white, "DI")
    Tt(260, 478, "Questions?", 36, ORG, "DI")
    Tt(881, 462, "Shokhjakhon Abdufattokhov", 11.5, DIM, "C", "r")
    Tt(881, 480, "Bakhodir Khudoyorov", 11.5, DIM, "C", "r")
    F.page()


def s_appendix_divider():
    dark_bg()
    R(0, 0, 10, 540, fill=ORG)
    dim_grid(560, 60, 920, 480, 26)
    spaced(79, 190, "APPENDIX", 11, ORG, "CB", 2.2)
    Tt(79, 262, "What Qwen changes", 44, white, "DB")
    Tt(79, 304, "Same blocks, six details: RoPE for position and grouped-query attention.", 16, DIM)
    F.page()


def appendix2():
    X.last()
    s_recap()
    s_appendix_divider()
    F.ST["cur"] = 0
    X.qwen(); X.rope(); X.gqa()


# ------------------------------------------------------------------ wire in
H.s_title2 = s_title2
H.s_agenda2 = s_agenda2
X._divider = divider8
N.H.s_gpt_only = appendix2
N.OUT9 = os.path.join(os.path.dirname(HERE), "LLM_GPT_slides_full_v9.pdf")

if __name__ == "__main__":
    N.build()
