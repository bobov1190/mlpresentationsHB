import os, json, math
import numpy as np
import build as B
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white

HERE = B.HERE
D3 = json.load(open(os.path.join(HERE, "data3.json"), encoding="utf-8"))
OUT = os.path.join(os.path.dirname(HERE), "LLM_GPT_slides_part1_v4.pdf")
B.c = canvas.Canvas(OUT, pagesize=(B.W, B.H))
B.c.setTitle("LLMs and GPT Models")

INK, BLUE, ORG, GRAY, LINE = B.TXT, B.BLUE, B.ORG, B.GRAY, B.LINE
GRN = HexColor("#2E7D5B")
WARM = HexColor("#FDEBDD")
FAINT = HexColor("#E3E8EE")
B.PUR, B.MAR, B.GRN, B.DATA, B.LIL = BLUE, INK, GRN, ORG, white

ST = {"cur": None, "n": 0}
STATIONS = [
    ("The Task", "What exactly does a language model do?", ""),
    ("Tokens", "How does text become numbers?", ""),
    ("Vectors", "How do numbers get meaning and order?", "known: linear layer"),
    ("Attention", "How do words look at each other?", "known: softmax"),
    ("FFNN", "What does each word do with what it saw?", "known: FFNN"),
    ("The GPT Block", "How do the pieces stack into a full GPT?", ""),
    ("Output and Training", "How do we get a word out, and how does it learn?", "known: cross-entropy, gradient descent"),
    ("Assistant and Limits", "How does GPT become a chat bot, and where does it fail?", ""),
]
SHORT = ["Task", "Tokens", "Vectors", "Attention", "FFNN", "GPT Block", "Training", "Assistant"]
TITLES = {
    "Your Phone Already Does It": "Your keyboard already predicts the next word",
    "The Whole Task in One Line": "A language model outputs a probability for every token",
    "Generate = Predict, Append, Repeat": "Text is generated one token at a time",
    "LLM vs GPT vs Transformer": "LLM is the category, GPT is one family inside it",
    "Before Transformers: Count Who Follows Whom": "The oldest language model is a counting table",
    "Where Counting Breaks": "Counting fails: it forgets context, or it explodes",
    "The Model Only Eats Numbers": "A network cannot read letters, only numbers",
    "Letters, Words or Pieces?": "Pieces of words are the compromise",
    "How Pieces Are Chosen: BPE": "BPE builds the pieces by gluing frequent pairs",
    "Same Meaning, Three Languages": "The same sentence costs a different number of tokens",
    "Vocabulary Size: Bigger Is Not Free": "A bigger dictionary shortens text but grows the table",
    "Special Tokens: Signs, Not Words": "Special tokens are control signs, not words",
    "Context Window": "The context window limits what the model can see",
    "Done With Tokens. Are Ids Enough?": "An id is only a label, it carries no meaning",
}


def title(t):
    B.T(79, 76, TITLES.get(t, t), 25, "CB", INK)


def badge(t, col=None):
    k = ("%02d  %s" % (ST["cur"], t.upper())) if ST["cur"] else t.upper()
    B.T(79, 44, k, 10.5, "CB", ORG)


def qa(q, a, y=462, h=66, size=13):
    while True:
        ql, al = B.wrap(q, "CB", size, 730), B.wrap(a, "C", size, 730)
        lead = size * 1.27
        if y + 22 + (len(ql) + len(al) - 1) * lead <= 528 or size <= 11:
            break
        size -= 0.5
    B.c.setStrokeColor(LINE); B.c.setLineWidth(1); B.c.line(79, B.Y(y + 2), 881, B.Y(y + 2))
    B.T(79, y + 22, "CHECK", 9, "CB", ORG)
    ty = y + 22
    for ln in ql: B.T(150, ty, ln, size, "CB", INK); ty += lead
    for ln in al: B.T(150, ty, ln, size, "C", INK); ty += lead


def page():
    ST["n"] += 1
    if ST["cur"] is not None:
        for i in range(8):
            col = BLUE if i + 1 < ST["cur"] else (ORG if i + 1 == ST["cur"] else FAINT)
            B.c.setFillColor(col); B.c.rect(i * 120, B.Y(5), 118, 5, stroke=0, fill=1)
        B.T(881, 534, str(ST["n"]), 9, "C", GRAY, "r")
    B.c.showPage()


_box, _hb = B.box, B.hbars


def box(x, y, w, h, fill=None, stroke=None, lw=1.3, r=10):
    _box(x, y, w, h, fill, stroke, min(lw, 1.2), min(r, 3))


def hbars(x, y, rows, lw, bw, maxv, rowh=30, col=None, fs=14, fmt="{:.1f}%", hl=None):
    _hb(x, y, rows, lw, bw, maxv, rowh, col or BLUE, fs, fmt, hl)


B.title, B.badge, B.qa, B.page, B.box, B.hbars = title, badge, qa, page, box, hbars


def fT(x, y, s, size=13, col=INK, f="C", al="l"):
    B.T(x, y, s, size, f, col, al)


def mat(x, y, data, cw=44, ch=28, fs=13, fmt="{:g}", fill=None, bold=None):
    c = B.c
    for i, row in enumerate(data):
        for j, v in enumerate(row):
            xx, yy = x + j * cw, y + i * ch
            fx = fill(i, j) if fill else None
            if fx is not None:
                c.setFillColor(fx); c.rect(xx, B.Y(yy + ch), cw, ch, stroke=0, fill=1)
            c.setStrokeColor(LINE); c.setLineWidth(0.8); c.rect(xx, B.Y(yy + ch), cw, ch, stroke=1, fill=0)
            s = v if isinstance(v, str) else fmt.format(v)
            fT(xx + cw / 2, yy + ch / 2 + fs * 0.34, s, fs, INK, "CB" if (bold and bold(i, j)) else "C", "c")
    return len(data[0]) * cw, len(data) * ch


def outline(x, y, w, h, col=ORG, lw=2.2):
    B.c.setStrokeColor(col); B.c.setLineWidth(lw); B.c.rect(x, B.Y(y + h), w, h, stroke=1, fill=0)


def op(x, y, s):
    fT(x, y, s, 22, GRAY, "C", "c")


def hair(y, x0=79, x1=881):
    B.c.setStrokeColor(LINE); B.c.setLineWidth(0.7); B.c.line(x0, B.Y(y), x1, B.Y(y))


def divider(num):
    ST["cur"] = num
    name, q, _ = STATIONS[num - 1]
    fT(79, 262, "%02d" % num, 130, ORG, "CB")
    fT(79, 332, name, 40, INK, "CB")
    fT(79, 370, q, 17, GRAY)
    xs = [79 + i * (802 / 7) for i in range(8)]
    B.c.setStrokeColor(LINE); B.c.setLineWidth(1.5); B.c.line(79, B.Y(450), 881, B.Y(450))
    for i, x in enumerate(xs):
        now, done = i + 1 == num, i + 1 < num
        B.c.setStrokeColor(ORG if now else (BLUE if done else LINE)); B.c.setLineWidth(1.6)
        B.c.setFillColor(ORG if now else (BLUE if done else white))
        B.c.circle(x, B.Y(450), 9 if now else 6, stroke=1, fill=1)
        fT(x, 478, SHORT[i], 11, ORG if now else GRAY, "CB" if now else "C", "c")
    page()


def s_agenda():
    ST["cur"] = 0
    title("Eight stations, one question each"); badge("Agenda")
    fT(79, 120, "PART 1", 9.5, GRAY, "CB")
    ys = [126 + i * 36 for i in range(5)] + [332 + i * 36 for i in range(3)]
    fT(79, 324, "PART 2", 9.5, GRAY, "CB")
    for i, ((name, q, tag), y) in enumerate(zip(STATIONS, ys)):
        fT(79, y + 24, "%02d" % (i + 1), 19, BLUE, "CB")
        fT(130, y + 24, name, 17, INK, "CB")
        fT(335, y + 24, q, 14, GRAY)
        if tag: fT(881, y + 24, tag, 11.5, GRN, "CB", "r")
        hair(y + 33)
    qa("Where do we use what we already know?",
       "FFNN is the thinking part of every block, softmax turns scores into probabilities, cross-entropy and gradient descent train the whole model.", y=466, h=58)
    page()


def s_needs():
    title("Four weaknesses of the table, four stations"); badge("The Task")
    B.bullets(["The counting table has four weaknesses. Each one is fixed by one station of this lecture"], size=15.5)
    rows = [("It works on exact words, not on numbers", "turn text into numbers", "Station 2 \u00b7 Tokens"),
            ("Every word is unrelated: \u201cdog\u201d tells it nothing about \u201ccat\u201d", "numbers where similar words are close", "Station 3 \u00b7 Vectors"),
            ("It sees only the last word", "let every word look at all earlier words", "Station 4 \u00b7 Attention"),
            ("It only looks things up, it does not compute", "a small network that processes the mix", "Station 5 \u00b7 FFNN")]
    fT(79, 184, "WEAKNESS", 9.5, GRAY, "CB"); fT(420, 184, "WHAT WE NEED", 9.5, GRAY, "CB"); fT(724, 184, "FIXED IN", 9.5, GRAY, "CB")
    for i, (a, b, s) in enumerate(rows):
        y = 194 + i * 62
        for x, t, f, col, mw in [(79, a, "C", INK, 290), (420, b, "CB", BLUE, 270)]:
            ls = B.wrap(t, f, 15, mw); ty = y + (50 - len(ls) * 19) / 2 + 14
            for ln in ls: fT(x, ty, ln, 15, col, f); ty += 19
        B.arrow(378, y + 25, 408, y + 25, GRAY, 1.6, 7)
        fT(724, y + 30, s, 14, ORG, "CB")
        hair(y + 54)
    qa("Do we need one big new idea?", "No: four small pieces. You already know one of them (FFNN), and each of the others gets its own station.")
    page()


def s_onehot():
    title("One-hot makes every word equally different"); badge("Vectors")
    B.bullets(["The simplest vector for an id: as long as the dictionary, with a single 1. GPT-2 would need 50,257 numbers per token",
               "Here is a toy dictionary of 6 words. Row = one word"], size=15.5)
    words = ["the", "cat", "dog", "car", "sat", "on"]
    x0, y0 = 150, 222
    for j, w in enumerate(words): fT(x0 + j * 44 + 22, y0 - 8, w, 12, GRAY, "C", "c")
    for i, w in enumerate(words): fT(x0 - 10, y0 + i * 30 + 20, w, 13, INK, "CB", "r")
    mat(x0, y0, [[1 if i == j else 0 for j in range(6)] for i in range(6)], cw=44, ch=30, fs=14,
        fill=lambda i, j: WARM if i == j else None, bold=lambda i, j: i == j)
    fT(500, y0 + 4, "Compare two words (dot product)", 14, BLUE, "CB")
    for i, (a, b, v) in enumerate([("cat \u00b7 dog", "", 0), ("cat \u00b7 car", "", 0), ("cat \u00b7 sat", "", 0), ("cat \u00b7 cat", "", 1)]):
        fT(500, y0 + 40 + i * 34, a, 16, INK, "M"); fT(660, y0 + 40 + i * 34, "= %d" % v, 16, ORG if v else INK, "MB")
    B.para(500, y0 + 166, "Dot product: multiply the numbers side by side, then add them up. Different words never share a 1, so every pair gives 0. Nothing says that \u201ccat\u201d is closer to \u201cdog\u201d than to \u201ccar\u201d.", 13, "C", GRAY, mw=370, lead=17)
    qa("Can a network learn that \u201ccat\u201d and \u201cdog\u201d are alike from one-hot input?",
       "Not from the input: to it, cat is as far from dog as from car. We need vectors where distance can mean something.")
    page()


def s_lookup():
    title("An embedding is a row lookup, a linear layer in disguise"); badge("Vectors")
    B.bullets(["An embedding gives each id a vector of 768 numbers (GPT-2) or 896 (Qwen)",
               "Multiply a one-hot vector by a matrix and you simply pick one row of the matrix"], size=15.5)
    words = [" the", " cat", " sat", " on", " dog", " car"]
    E = [D3["lookup"][w][1] for w in words]
    y0 = 214
    ym = y0 + (6 * 28 - 28) / 2
    for j, w in enumerate(words): fT(100 + j * 34 + 17, ym - 6, B.piece(w), 10.5, GRAY, "C", "c")
    mat(100, ym, [[1 if j == 1 else 0 for j in range(6)]], cw=34, ch=28, fs=13, fill=lambda i, j: WARM if j == 1 else None, bold=lambda i, j: j == 1)
    op(324, ym + 20, "\u00d7")
    for j in range(4): fT(380 + j * 48 + 24, y0 - 6, "d%d" % (j + 1), 11, GRAY, "C", "c")
    for i, w in enumerate(words): fT(372, y0 + i * 28 + 19, B.piece(w), 12.5, INK, "CB", "r")
    mat(380, y0, E, cw=48, ch=28, fs=12.5, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None)
    outline(380, y0 + 28, 192, 28)
    op(598, ym + 20, "=")
    mat(620, ym, [E[1]], cw=48, ch=28, fs=12.5, fmt="{:.2f}", fill=lambda i, j: WARM)
    fT(620, ym - 6, "vector of \u201c\u00b7cat\u201d", 11, GRAY)
    fT(79, 408, "Real first 4 of 768 numbers from GPT-2. The table has 50,257 rows: 50,257 \u00d7 768 = 38.6M numbers.", 13, GRAY)
    qa("Why is an embedding \u201ca linear layer you already know\u201d?",
       "A one-hot vector times a table of parameters just selects one row. Same layer without bias; the code skips the multiplication and reads the row by its id.")
    page()


def s_learned():
    title("The table is learned, so similar words end up close"); badge("Vectors")
    B.bullets(["The table starts as random numbers and is trained like any other parameters",
               "Similarity of two vectors = cosine of the angle between them (1 = same direction)"], size=15.5)
    pk = {w: v for w, v, _ in D3["cos_picked"]}
    rows = [(B.piece(w), pk[w]) for w in [" dog", " kitten", " car", " capital", " table"]]
    fT(79, 206, "cosine with \u201c\u00b7cat\u201d (real GPT-2 embeddings)", 14, BLUE, "CB")
    x, y, lw, bw = 79, 218, 90, 290
    hbars(x, y, rows, lw, bw, 1.0, rowh=30, fs=14, fmt="{:.2f}", hl=ORG)
    ry = y + 5 * 30 + 8
    fT(x + lw, ry + 14, "two random tokens", 14, GRAY, "C", "r")
    B.c.setFillColor(GRAY); B.c.rect(x + lw + 10, B.Y(ry + 20), bw * D3["cos_random_mean"], 20, stroke=0, fill=1)
    fT(x + lw + 16 + bw * D3["cos_random_mean"], ry + 15, "%.2f" % D3["cos_random_mean"], 13, INK, "CB")
    fT(560, 206, "closest tokens to \u201c\u00b7cat\u201d in all 50,257", 14, BLUE, "CB")
    for i, (t, v) in enumerate(D3["nearest"][1:11]):
        fT(560 + (i // 5) * 160, 232 + (i % 5) * 26, B.piece(t), 14, INK, "CB"); fT(560 + (i // 5) * 160 + 110, 232 + (i % 5) * 26, "%.2f" % v, 13, GRAY, "C", "r")
    B.para(560, 376, "Raw GPT-2 vectors are far from perfect: even random pairs score about 0.27. What matters is the ranking.", 12.5, "C", GRAY, mw=320)
    qa("Who taught the model that a cat is like a dog?",
       "Nobody wrote it down. Rows of words used in similar contexts get pulled together, because that lowers the loss.")
    page()


def s_order():
    title("Adding up the vectors forgets the word order"); badge("Vectors")
    B.bullets(["The next station, attention, looks at all words at once and does not know their order by itself",
               "With token vectors only, a sentence would be a bag of words"], size=15.5)
    for k, (s, tag) in enumerate([(" dog bites man", "A"), (" man bites dog", "B")]):
        o = D3["order"][s]; y = 206 + k * 104
        fT(79, y + 18, tag, 15, ORG, "CB")
        x = 105
        for i, p in enumerate(o["pieces"]): x += B.chip(x, y, B.piece(p), 15, fill=B.PALE if i % 2 == 0 else WARM, f="CB", h=30, pad=10) + 6
        fT(105, y + 52, "ids: " + "  ".join(str(i) for i in o["ids"]), 13, GRAY, "M")
        fT(105, y + 72, "sum of the 3 vectors, first 3 numbers: " + str(o["sum"]), 13, INK, "MB")
    B.para(640, 250, "The same three numbers. The model cannot tell who bites whom.", 16, "CB", ORG, mw=240)
    qa("If the summed vectors are identical, can the model tell the two sentences apart?",
       "No. We must put the position of each token into its vector.")
    page()


def s_positions():
    title("A position vector is added to every token vector"); badge("Vectors")
    B.bullets(["Rows below: the first 3 of 768 numbers for the first 3 tokens of \u201cThe cat sat on the\u201d (real GPT-2)"], size=15)
    p = D3["posdemo"]
    y0 = 214
    for i in range(3): fT(150, y0 + i * 30 + 20, B.piece(p["pieces"][i]), 13, INK, "CB", "r")
    cols = [(160, p["tok"], "token vector", None), (384, p["pos"], "position vector", None), (612, p["sum"], "input to the block", WARM)]
    for x, d, h, fl in cols:
        fT(x, y0 - 8, h, 12, GRAY, "CB")
        mat(x, y0, d, cw=52, ch=30, fs=13, fmt="{:.2f}", fill=(lambda i, j: fl) if fl else None)
    fT(160 + 52 * 3 + 32, y0 + 52, "+", 24, GRAY, "C", "c"); fT(384 + 52 * 3 + 36, y0 + 52, "=", 24, GRAY, "C", "c")
    fT(79, 340, "GPT-2", 14, BLUE, "CB")
    B.para(79, 360, "learns its own table of 1,024 position vectors, like the token table: 1,024 \u00d7 768 = 0.79M numbers", 14, mw=380)
    fT(500, 340, "Qwen2.5", 14, BLUE, "CB")
    B.para(500, 360, "has no such table. It uses RoPE: positions rotate the query and key vectors inside attention (we see where next)", 14, mw=380)
    qa("After adding positions, are \u201cdog bites man\u201d and \u201cman bites dog\u201d still identical?",
       "No. The same word at a different position now gets a different vector, so order is part of the input.")
    page()


def s_input():
    title("Everything that follows works on one table of numbers"); badge("Vectors")
    B.bullets(["Tokens \u2192 ids \u2192 vectors (+ positions). For our 5-token sentence this gives 5 rows"], size=15.5)
    pcs = D3["posdemo"]["pieces"]
    x = 180
    for i, t in enumerate(pcs): x += B.chip(x, 176, B.piece(t), 14, fill=B.PALE if i % 2 == 0 else WARM, f="CB", h=30, pad=10) + 6
    fT(79, 196, "tokens", 12, GRAY)
    B.arrow(300, 214, 300, 246, GRAY, 1.8, 7); fT(314, 236, "look up + add position", 12, GRAY)
    fT(180, 266, "\u2190 768 numbers (GPT-2) per row \u2192", 12, GRAY)
    for i, t in enumerate(pcs):
        y = 274 + i * 32
        B.box(180, y, 460, 26, fill=B.PALE if i % 2 == 0 else HexColor("#EEF2F6"), stroke=LINE, r=2)
        fT(172, y + 18, B.piece(t), 12.5, INK, "CB", "r")
    fT(670, 300, "GPT-2", 14, BLUE, "CB"); fT(670, 322, "5 \u00d7 768 = 3,840 numbers", 14, INK)
    fT(670, 358, "Qwen2.5-0.5B", 14, BLUE, "CB"); fT(670, 380, "5 \u00d7 896 = 4,480 numbers", 14, INK)
    qa("What do the next stations work on?",
       "Only this table: one row of numbers per token. Attention, FFNN and all the blocks just transform it, keeping the shape.", y=470, h=58)
    page()


def s_it():
    title("A word needs the other words to know what it means"); badge("Attention")
    B.bullets(["\u201cit\u201d alone is ambiguous. Its meaning here depends on an earlier word",
               "Attention is the mechanism by which a token pulls information from earlier tokens"], size=15.5)
    pcs = D3["attn"]["pieces"]; a = D3["attn"]
    x, y, cx = 79, 330, []
    for i, t in enumerate(pcs):
        w = B.sw(B.piece(t), "CB", 14) + 20
        B.chip(x, y, B.piece(t), 14, fill=WARM if i in (a["it"], a["cat"]) else B.PALE, f="CB", h=32, pad=10)
        cx.append(x + w / 2); x += w + 6
    p = B.c.beginPath(); p.moveTo(cx[a["it"]], B.Y(y - 4)); p.curveTo(cx[a["it"]], B.Y(y - 100), cx[a["cat"]], B.Y(y - 100), cx[a["cat"]], B.Y(y - 4))
    B.c.setStrokeColor(ORG); B.c.setLineWidth(2.4); B.c.drawPath(p, stroke=1, fill=0)
    B.arrow(cx[a["cat"]], y - 22, cx[a["cat"]], y - 4, ORG, 2.4, 9)
    fT((cx[a["it"]] + cx[a["cat"]]) / 2, y - 82, "who is \u201cit\u201d?", 14, ORG, "CB", "c")
    qa("Does the model follow a rule that \u201cit\u201d means \u201ccat\u201d?",
       "No rule. It learns parameters (W_Q and W_K) that make \u201cit\u201d take most of its information from the right word. A real example comes in a few slides.")
    page()


def s_qkv():
    title("Each token makes a query, a key and a value"); badge("Attention")
    B.bullets(["All three come from the same input vector x, through three different learned linear layers"], size=15.5)
    B.box(79, 236, 90, 56, fill=B.PALE, stroke=LINE, r=3); fT(124, 270, "x", 20, INK, "CB", "c"); fT(124, 310, "768 numbers", 11, GRAY, "C", "c")
    for i, (w, o, col) in enumerate([("W_Q", "q", ORG), ("W_K", "k", BLUE), ("W_V", "v", GRN)]):
        y = 180 + i * 66
        B.arrow(172, 264, 248, y + 22, GRAY, 1.6, 7)
        B.box(252, y, 100, 44, fill=white, stroke=col, lw=1.6, r=3); fT(302, y + 28, w, 16, col, "CB", "c")
        B.arrow(356, y + 22, 396, y + 22, GRAY, 1.6, 7)
        B.box(400, y, 60, 44, fill=col, r=3); fT(430, y + 29, o, 18, white, "CB", "c")
    items = [("Query", "what this token is looking for", ORG), ("Key", "what each token advertises, the label on a book", BLUE),
             ("Value", "what a token hands over if it is chosen, the content of the book", GRN)]
    y = 186
    for h, d, col in items:
        fT(540, y, h, 17, col, "CB"); y = B.para(540, y + 21, d, 14, mw=340) + 14
    fT(540, y + 8, "1. score: q \u00b7 k says how well a label matches", 14, INK, "C")
    fT(540, y + 30, "2. mix: take the values, weighted by the scores", 14, INK, "C")
    qa("Why three different matrices instead of using x directly?",
       "So a token can ask for one thing, advertise another and hand over a third. The same vector plays three roles.")
    page()


def toy():
    X = np.array([[1, 0], [0, 1], [1, 1]]); Wq = np.array([[1, 0], [1, 1]]); Wk = np.array([[1, 1], [0, 1]]); Wv = np.array([[1, 0], [0, 2]])
    Q, K, V = X @ Wq, X @ Wk, X @ Wv
    S = Q @ K.T; Ss = S / np.sqrt(2)
    Sm = np.where(np.tril(np.ones((3, 3), bool)), Ss, -np.inf)
    E = np.exp(Sm - Sm.max(1, keepdims=True)); Wt = E / E.sum(1, keepdims=True)
    return dict(X=X, Wq=Wq, Wk=Wk, Wv=Wv, Q=Q, K=K, V=V, S=S, Ss=Ss, Wt=Wt, O=Wt @ V)


TY = toy()
TK = ["the", "cat", "sat"]


def s_toy_qkv():
    title("Tiny example: three tokens, two numbers each"); badge("Attention")
    B.bullets(["x is the input of three tokens. Each W is a learned 2\u00d72 matrix (here with small whole numbers)"], size=15.5)
    y0 = 214
    for i, t in enumerate(TK): fT(118, y0 + i * 32 + 21, t, 14, INK, "CB", "r")
    fT(124, y0 - 8, "x", 15, INK, "CB")
    mat(124, y0, TY["X"], cw=34, ch=32, fs=14)
    for b, (w, o, col) in enumerate([("Wq", "Q", ORG), ("Wk", "K", BLUE), ("Wv", "V", GRN)]):
        bx = 226 + b * 202
        op(bx - 18, y0 + 52, "\u00d7")
        fT(bx, y0 - 8, w, 15, col, "CB"); mat(bx, y0 + 32, TY[w], cw=34, ch=32, fs=14)
        op(bx + 86, y0 + 52, "=")
        fT(bx + 104, y0 - 8, o, 15, col, "CB"); mat(bx + 104, y0, TY[o], cw=34, ch=32, fs=14)
    fT(79, 362, "Example: cat has x = (0, 1), so q = (0, 1)\u00b7Wq = (1, 1), k = (0, 1)\u00b7Wk = (0, 1), v = (0, 1)\u00b7Wv = (0, 2)", 13.5, INK, "C")
    fT(79, 384, "Row by row, the same three small multiplications for every token: nothing new, just linear layers.", 13.5, GRAY, "C")
    qa("How many learned numbers are in W_Q, W_K, W_V here?",
       "3 matrices \u00d7 4 numbers = 12. In GPT-2 each is 768 \u00d7 768 (split into 12 heads), learned by gradient descent.")
    page()


def s_scores():
    title("Scores: how well does each query match each key"); badge("Attention")
    B.bullets(["Score = dot product q \u00b7 k, large when two vectors point the same way. Then divide by \u221ad (here \u221a2 \u2248 1.41)"], size=15.5)
    y0 = 222
    fT(125, y0 - 22, "Q", 15, ORG, "CB")
    for i, t in enumerate(TK): fT(118, y0 + i * 32 + 21, t, 13, INK, "CB", "r")
    mat(125, y0, TY["Q"], cw=44, ch=32, fs=14)
    op(236, y0 + 52, "\u00d7")
    fT(256, y0 - 22, "K\u1d40" if False else "K transposed", 13, BLUE, "CB")
    for j, t in enumerate(TK): fT(256 + j * 44 + 22, y0 - 6, t, 11, GRAY, "C", "c")
    mat(256, y0, TY["K"].T, cw=44, ch=32, fs=14)
    op(412, y0 + 52, "=")
    fT(432, y0 - 22, "scores", 13, INK, "CB")
    for j, t in enumerate(TK): fT(432 + j * 44 + 22, y0 - 6, t, 11, GRAY, "C", "c")
    mat(432, y0, TY["S"], cw=44, ch=32, fs=14, fill=lambda i, j: WARM if (i, j) == (1, 2) else None)
    fT(586, y0 + 46, "\u00f7 \u221a2", 15, GRAY, "CB"); B.arrow(582, y0 + 56, 640, y0 + 56, GRAY, 1.8, 7)
    fT(660, y0 - 22, "scaled", 13, INK, "CB")
    for j, t in enumerate(TK): fT(660 + j * 52 + 26, y0 - 6, t, 11, GRAY, "C", "c")
    mat(660, y0, TY["Ss"], cw=52, ch=32, fs=13, fmt="{:.2f}", fill=lambda i, j: WARM if (i, j) == (1, 2) else None)
    fT(79, 360, "Row = the token that asks, column = the token it looks at. Highlighted: cat asks sat.", 13.5, GRAY)
    fT(79, 384, "q = (1, 1), k = (1, 2):  q \u00b7 k = 1\u00d71 + 1\u00d72 = 3,   3 / 1.41 = 2.12", 14, INK, "CB")
    qa("What does a big score between two tokens mean?",
       "The query of the first token matches the key of the second: the first one will take a lot of the second one\u2019s value.")
    page()


def s_sqrt():
    title("Dividing by \u221ad keeps softmax from locking onto one token"); badge("Attention")
    rng = np.random.default_rng(3)
    d = 64
    q = rng.standard_normal(d); Kk = rng.standard_normal((5, d)); raw = Kk @ q

    def sm(z):
        e = np.exp(z - z.max()); return e / e.sum()
    pr, ps = sm(raw) * 100, sm(raw / np.sqrt(d)) * 100
    stds = {k: float(np.std((rng.standard_normal((20000, k)) * rng.standard_normal((20000, k))).sum(1))) for k in (2, 64, 768)}
    B.bullets(["Scores of long vectors get large: a dot product of two random vectors has size about \u221ad",
               "Same 5 random keys, d = 64. Left: softmax of raw scores. Right: after dividing by \u221a64 = 8"], size=15, gap=8)
    fT(79, 216, "without \u00f7\u221ad", 14, BLUE, "CB"); fT(500, 216, "with \u00f7\u221ad", 14, BLUE, "CB")
    hbars(79, 228, [("key %d" % (i + 1), v) for i, v in enumerate(pr)], 60, 250, 100, rowh=28, fmt="{:.0f}%", hl=None)
    hbars(500, 228, [("key %d" % (i + 1), v) for i, v in enumerate(ps)], 60, 250, 100, rowh=28, fmt="{:.0f}%", hl=None)
    fT(79, 386, "raw scores: " + ", ".join("%.1f" % v for v in raw), 12.5, GRAY, "M")
    fT(500, 386, "scaled:     " + ", ".join("%.1f" % v for v in raw / np.sqrt(d)), 12.5, GRAY, "M")
    fT(79, 414, "typical size of q \u00b7 k (measured on random vectors):   d = 2: %.1f     d = 64: %.1f     d = 768: %.1f" % (stds[2], stds[64], stds[768]), 13, INK, "C")
    qa("Why is it bad if softmax puts almost 100% on one token?",
       "The model attends to a single token and the gradients become tiny, so learning stalls. Dividing by \u221ad keeps scores in a friendly range.")
    page()


def s_mask():
    title("The mask hides the future, softmax turns each row into shares that sum to 1"); badge("Attention")
    B.bullets(["A token may only look at itself and earlier tokens. Hidden cells get \u2212\u221e, so softmax gives them exactly 0"], size=15.5)
    y0 = 222
    fT(190, y0 - 22, "scaled scores with mask", 13, INK, "CB")
    for j, t in enumerate(TK): fT(190 + j * 62 + 31, y0 - 6, t, 11, GRAY, "C", "c")
    for i, t in enumerate(TK): fT(182, y0 + i * 34 + 22, t, 13, INK, "CB", "r")
    Ss = TY["Ss"]
    mat(190, y0, [[("%.2f" % Ss[i, j]) if j <= i else "\u2212\u221e" for j in range(3)] for i in range(3)], cw=62, ch=34, fs=13,
        fill=lambda i, j: None if j <= i else FAINT)
    B.arrow(396, y0 + 52, 470, y0 + 52, GRAY, 1.8, 7); fT(433, y0 + 44, "softmax", 12, GRAY, "CB", "c"); fT(433, y0 + 74, "per row", 12, GRAY, "C", "c")
    fT(486, y0 - 22, "attention shares", 13, INK, "CB")
    for j, t in enumerate(TK): fT(486 + j * 62 + 31, y0 - 6, t, 11, GRAY, "C", "c")
    mat(486, y0, TY["Wt"], cw=62, ch=34, fs=13, fmt="{:.2f}", fill=lambda i, j: HexColor("#E3EEF7") if j <= i else FAINT, bold=lambda i, j: j <= i and TY["Wt"][i, j] == TY["Wt"][i].max())
    fT(690, y0 - 6, "row sum", 11, GRAY, "C")
    for i in range(3): fT(690, y0 + i * 34 + 22, "= %.2f" % TY["Wt"][i].sum(), 13, GRN, "CB")
    fT(79, 372, "The first token can only look at itself, so its row is (1, 0, 0).", 14, INK)
    fT(79, 396, "Each row is a recipe: how much of every earlier token to take.", 14, INK)
    qa("Why must the model not see future tokens during training?",
       "It must learn to predict the next token without peeking at it. With the mask, one pass trains the prediction at every position at once.")
    page()


def s_mix():
    title("The output is a weighted mix of the value vectors"); badge("Attention")
    B.bullets(["New vector of a token = sum over earlier tokens of (share \u00d7 value)"], size=15.5)
    y0 = 214
    W, V, O = TY["Wt"], TY["V"], TY["O"]
    fT(125, y0 - 10, "shares", 13, INK, "CB")
    for i, t in enumerate(TK): fT(118, y0 + i * 34 + 22, t, 13, INK, "CB", "r")
    mat(125, y0, W, cw=52, ch=34, fs=13, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None)
    op(298, y0 + 56, "\u00d7")
    fT(322, y0 - 10, "V", 13, GRN, "CB")
    mat(322, y0, V, cw=52, ch=34, fs=13)
    op(398 + 30, y0 + 56, "=")
    fT(470, y0 - 10, "new vectors", 13, INK, "CB")
    mat(470, y0, O, cw=62, ch=34, fs=13, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None)
    w1, w2 = W[1, 0], W[1, 1]
    fT(79, 352, "For \u201ccat\u201d (highlighted row):", 14, INK, "CB")
    fT(79, 376, "%.2f \u00d7 (1, 0)  +  %.2f \u00d7 (0, 2)  =  (%.2f, %.2f)" % (w1, w2, O[1, 0], O[1, 1]), 15, ORG, "MB")
    fT(79, 402, "\u201ccat\u201d now carries about two thirds of \u201cthe\u201d and one third of itself.", 14, GRAY)
    qa("What changed between the input of attention and its output?",
       "The shape is the same, but each row now contains information from earlier tokens, mixed by the shares.")
    page()


def heat(v):
    v = min(1.0, v) ** 0.65
    r0, g0, b0 = 1, 1, 1
    r1, g1, b1 = BLUE.red, BLUE.green, BLUE.blue
    return HexColor("#%02x%02x%02x" % tuple(int(255 * (a * (1 - v) + b * v)) for a, b in [(r0, r1), (g0, g1), (b0, b1)]))


def s_real_attn():
    a = D3["attn"]; M = a["matrix"]; pcs = a["pieces"]; n = len(pcs)
    title("In real GPT-2, one head sends \u201cit\u201d to \u201ccat\u201d"); badge("Attention")
    B.bullets(["Real attention shares for \u201cThe cat sat on the mat because it was tired.\u201d"], y=110, size=14.5)
    cell, x0, y0 = 22, 130, 206
    for j, t in enumerate(pcs):
        B.c.saveState(); B.c.translate(x0 + j * cell + 15, B.Y(y0 - 5)); B.c.rotate(90)
        B.c.setFillColor(INK); B.c.setFont("C", 11); B.c.drawString(0, 0, B.piece(t)); B.c.restoreState()
    for i, t in enumerate(pcs): fT(x0 - 6, y0 + i * cell + 16, B.piece(t), 11.5, INK, "C", "r")
    for i in range(n):
        for j in range(n):
            B.c.setFillColor(heat(M[i][j]) if j <= i else HexColor("#F3F6FA")); B.c.rect(x0 + j * cell, B.Y(y0 + (i + 1) * cell), cell, cell, stroke=0, fill=1)
            if j <= i and M[i][j] >= 0.3: fT(x0 + j * cell + cell / 2, y0 + i * cell + 15, "%d" % round(M[i][j] * 100), 8.5, white, "CB", "c")
    outline(x0 + a["cat"] * cell, y0 + a["it"] * cell, cell, cell, ORG, 2.2)
    rx = 470
    fT(rx, 134, "where \u201cit\u201d looks (layer %d, head %d, counting from 1)" % (a["layer"] + 1, a["head"] + 1), 13.5, BLUE, "CB")
    rows = [(B.piece(pcs[j]), M[a["it"]][j] * 100) for j in range(a["it"] + 1)]
    hbars(rx, 146, rows, 70, 260, 100, rowh=24, fs=12.5, fmt="{:.0f}%", hl=None)
    y = 352
    for t in ["This is 1 head out of 144 (12 layers \u00d7 12 heads). We picked the one that where \u201cit\u201d gives the largest share to \u201ccat\u201d: %d%%." % round(a["it_to_cat"] * 100),
              "A typical head does not do this: on average \u201cit\u201d gives \u201ccat\u201d only %.1f%%. That is why GPT-2 has many heads." % (a["mean_it_to_cat"] * 100)]:
        y = B.para(rx, y, t, 12.5, mw=410, lead=15.5) + 6
    qa("Does every head do something this clean?",
       "No. Most heads do other jobs. We searched all 144 heads to find this one.", y=470, h=58)
    page()


def s_heads():
    title("Twelve heads run in parallel, each with its own W_Q, W_K, W_V"); badge("Attention")
    B.bullets(["q, k and v (768 numbers each) are cut into 12 slices of 64: one slice per head"], size=15.5)
    for i in range(12):
        x = 79 + i * 67
        B.box(x, 172, 60, 40, fill=B.PALE if i % 2 == 0 else WARM, stroke=LINE, r=3); fT(x + 30, 197, "head %d" % (i + 1), 11.5, INK, "CB", "c")
        B.arrow(x + 30, 214, x + 30, 244, GRAY, 1.2, 5)
    fT(79, 266, "each head makes its own attention shares, so different heads can look for different things", 13, GRAY)
    B.box(79, 278, 802, 30, fill=B.PALE, stroke=LINE, r=3); fT(480, 298, "concatenate: 12 \u00d7 64 = 768 numbers", 14, INK, "CB", "c")
    B.arrow(480, 310, 480, 336, GRAY, 1.6, 7)
    B.box(330, 340, 300, 34, fill=white, stroke=BLUE, lw=1.6, r=3); fT(480, 362, "W_O: one more linear layer, 768 \u2192 768", 14, BLUE, "CB", "c")
    fT(79, 404, "GPT-2", 14, BLUE, "CB"); fT(170, 404, "12 heads \u00d7 64 = 768", 14, INK)
    fT(480, 404, "Qwen2.5-0.5B", 14, BLUE, "CB"); fT(610, 404, "14 query heads \u00d7 64 = 896", 14, INK)
    qa("Why many small heads instead of one big attention?",
       "Each head can specialise: one tracks who \u201cit\u201d refers to, another the previous word, another punctuation. Together they cost the same as one big head.", y=466, h=58)
    page()


def s_gqa():
    title("Qwen shares keys and values between heads (GQA)"); badge("Attention")
    qc = D3["qwen_cfg"]
    B.bullets(["Grouped-query attention: many query heads, few key/value heads"], size=15.5)
    fT(79, 176, "%d query heads (Qwen2.5-0.5B)" % qc["heads"], 13, GRAY, "CB")
    for g in range(2):
        gx = 79 + g * 240
        for k in range(7):
            B.box(gx + k * 31, 186, 26, 26, fill=ORG, r=2)
        B.c.setStrokeColor(GRAY); B.c.setLineWidth(1.2)
        B.c.line(gx, B.Y(224), gx + 212, B.Y(224)); B.c.line(gx + 106, B.Y(224), gx + 106, B.Y(246))
        B.box(gx, 250, 212, 40, fill=BLUE, r=3); fT(gx + 106, 275, "K, V head %d" % (g + 1), 14, white, "CB", "c")
    fT(79, 316, "only %d key/value heads, each shared by %d query heads" % (qc["kv"], qc["heads"] // qc["kv"]), 13.5, INK)
    fT(79, 342, "all heads still have their own queries, so they can still look for different things", 13, GRAY)
    x0 = 560
    fT(x0 + 150, 176, "GPT-2", 12.5, BLUE, "CB", "r"); fT(x0 + 240, 176, "Qwen", 12.5, BLUE, "CB", "r")
    gp = 12 * 2 * 12 * 64; qpn = qc["layers"] * 2 * qc["kv"] * 64
    rows = [("query heads", "12", str(qc["heads"])), ("key/value heads", "12", str(qc["kv"])),
            ("stored per token, one layer", format(2 * 12 * 64, ","), format(2 * qc["kv"] * 64, ",")),
            ("stored per token, all layers", format(gp, ","), format(qpn, ","))]
    for i, (a, b, c_) in enumerate(rows):
        y = 190 + i * 52; hair(y)
        B.para(x0 - 20, y + 20, a, 12.5, "C", GRAY, mw=110, lead=14)
        fT(x0 + 150, y + 32, b, 15, INK, "CB", "r"); fT(x0 + 240, y + 32, c_, 15, ORG, "CB", "r")
    qa("Why share keys and values?",
       "While generating, the model keeps keys and values of all earlier tokens in memory. Per layer that is %.0f times fewer numbers; Qwen has twice the layers, so %.0f times fewer in total (KV-cache comes later)." % (1536 / 256, gp / qpn))
    page()


def formula(x, y):
    parts = [("Attention(Q, K, V) = softmax( Q K", 22, 0), ("T", 14, 9), (" / \u221ad + mask ) V", 22, 0)]
    for s, sz, up in parts:
        B.T(x, y - up, s, sz, "CB" if up == 0 else "CB", INK); x += B.sw(s, "CB", sz)


def s_shapes():
    title("Attention in one formula and one set of shapes"); badge("Attention")
    steps = [("x", "T \u00d7 768"), ("Q, K, V", "T \u00d7 768 each"), ("split heads", "12 \u00d7 (T \u00d7 64)"), ("Q K T / \u221a64 + mask", "12 \u00d7 (T \u00d7 T)"),
             ("softmax, \u00d7 V", "12 \u00d7 (T \u00d7 64)"), ("concatenate", "T \u00d7 768"), ("W_O", "T \u00d7 768")]
    for i, (a, b) in enumerate(steps):
        x = 79 + i * 116
        B.box(x, 130, 106, 70, fill=B.PALE if i not in (3,) else WARM, stroke=LINE, r=3)
        B.para(x + 53, 152, a, 12.5, "CB", INK, mw=96, lead=14, al="c"); fT(x + 53, 188, b, 12, BLUE, "CB", "c")
        if i < 6: B.arrow(x + 107, 165, x + 115, 165, GRAY, 1.2, 4)
    fT(79, 256, "T = number of tokens. The only thing that changes in size is the T \u00d7 T table of scores.", 14, INK)
    formula(79, 312)
    fT(79, 360, "One attention layer of GPT-2 has %s numbers to learn (W_Q, W_K, W_V, W_O with biases)." % format(D3["gpt2_params"]["attn"], ","), 14, INK)
    fT(79, 384, "Double the text and the T \u00d7 T table becomes four times bigger: that is why long contexts are expensive.", 14, INK)
    qa("Which part of attention do we have to learn, and which is fixed?",
       "Learned: W_Q, W_K, W_V, W_O. Fixed: the dot product, \u221ad, the mask and softmax. The attention shares are not parameters: they are computed fresh for every text.")
    page()


def s_check():
    title("Check yourself before the next station"); badge("Attention")
    qs = [("Why do tokens need three roles: query, key, value?", "To ask for one thing, advertise another and hand over a third."),
          ("What is one row of the attention table?", "How much one token takes from each earlier token. It sums to 1."),
          ("Why is the first row of the toy example (1, 0, 0)?", "The mask leaves the first token nothing but itself."),
          ("What stays the same between input and output of attention?", "The shape: T \u00d7 768. Only the content of the rows changes.")]
    fT(79, 118, "QUESTION", 9.5, GRAY, "CB"); fT(440, 118, "ANSWER", 9.5, GRAY, "CB")
    for i, (q, a) in enumerate(qs):
        y = 128 + i * 64
        hair(y)
        B.para(79, y + 28, q, 15, "CB", INK, mw=330, lead=18); B.para(440, y + 28, a, 15, "C", INK, mw=440, lead=18)
    hair(128 + 4 * 64)
    qa("What is still missing?", "Attention only mixes information between tokens. Next station: the FFNN that thinks about each mixed vector on its own.", y=420, h=58)
    page()




# ======================================================================
#  v4: new title, formula-first attention
# ======================================================================
LBLUE = HexColor("#E3EEF7")
LGRN = HexColor("#E2F1EA")
SOFT = HexColor("#B8C1CC")
F_PARTS = [("softmax( ", "sm", 0, INK), ("Q", "Q", 0, ORG), (" K", "K", 0, BLUE), ("T", "K", 1, BLUE),
           (" / \u221ad", "sc", 0, GRAY), (" + mask", "mask", 0, GRAY), (" )", "sm", 0, INK), (" V", "V", 0, GRN)]


def mini_formula(active):
    size = 14
    tot = sum(B.sw(s, "CB", size * (0.65 if sup else 1)) for s, _, sup, _ in F_PARTS)
    x = 881 - tot
    for s, k, sup, _ in F_PARTS:
        sz = size * (0.65 if sup else 1)
        B.T(x, 44 - (5 if sup else 0), s, sz, "CB", ORG if k in active else SOFT)
        x += B.sw(s, "CB", sz)


def big_formula(cx, y, size):
    tot = sum(B.sw(s, "CB", size * (0.62 if sup else 1)) for s, _, sup, _ in F_PARTS)
    x = cx - tot / 2
    for s, k, sup, col in F_PARTS:
        sz = size * (0.62 if sup else 1)
        B.T(x, y - (size * 0.42 if sup else 0), s, sz, "CB", col)
        x += B.sw(s, "CB", sz)


def dot(cx, cy, r, col, txt):
    B.c.setFillColor(col); B.c.circle(cx, B.Y(cy), r, stroke=0, fill=1)
    fT(cx, cy + r * 0.36, txt, r * 1.15, white, "CB", "c")


def card(x, y, w, h, col, fill=white):
    B.box(x, y, w, h, fill=fill, stroke=LINE, r=3)
    B.c.setFillColor(col); B.c.rect(x, B.Y(y + 4), w, 4, stroke=0, fill=1)


def s_title():
    c = B.c
    c.setFillColor(B.CARD); c.rect(0, 0, B.W, B.H, stroke=0, fill=1)
    c.setFillColor(BLUE); c.rect(0, 0, 17, B.H, stroke=0, fill=1)
    c.setFillColor(ORG); c.rect(17, 0, 7, B.H, stroke=0, fill=1)
    B.box(34, 26, 896, 488, fill=white, r=3)
    c.drawImage(os.path.join(HERE, "logo.png"), 68, B.Y(130), 68, 74, mask=None)
    fT(158, 76, "Turin Polytechnic University", 16.5, BLUE, "CB"); fT(158, 98, "in Tashkent", 16.5, BLUE, "CB")
    fT(158, 128, "Education \u00b7 Science \u00b7 Production", 10.5, GRAY)
    fT(70, 232, "LLMs and", 54, BLUE, "CB"); fT(70, 300, "GPT Models", 54, BLUE, "CB")
    c.setFillColor(ORG); c.rect(70, B.Y(340), 70, 6, stroke=0, fill=1)
    fT(70, 378, "How a machine finishes your sentence", 16, GRAY)
    # right card: the whole lecture in one picture
    cx0, cy0, cw_, ch_ = 500, 58, 398, 336
    B.box(cx0, cy0, cw_, ch_, fill=HexColor("#F4F8FB"), stroke=LINE, r=3)
    c.setFillColor(ORG); c.rect(cx0, B.Y(cy0 + 4), cw_, 4, stroke=0, fill=1)
    fT(cx0 + 22, cy0 + 36, "PROMPT", 9.5, ORG, "CB")
    x = cx0 + 22
    for i, t in enumerate(["The", " cat", " sat", " on", " the"]):
        x += B.chip(x, cy0 + 48, B.piece(t), 14, fill=B.PALE if i % 2 == 0 else WARM, f="CB", h=30, pad=9) + 5
    B.chip(x + 3, cy0 + 48, "?", 15, fill=ORG, tc=white, f="CB", h=30, pad=13)
    fT(cx0 + 22, cy0 + 112, "NEXT TOKEN: REAL GPT-2 PROBABILITIES", 9.5, ORG, "CB")
    top = B.D1["topk"]["gpt2"]["The cat sat on the"][:5]
    hbars(cx0 + 22, cy0 + 124, [(B.piece(t), p * 100) for t, p in top], 72, 190, 10, rowh=32, fs=14, fmt="{:.1f}%", hl=ORG)
    s5 = sum(p for _, p in top) * 100
    B.para(cx0 + 22, cy0 + 304, "The top 5 hold only %d%% of the probability. The rest is spread over 50,252 other tokens." % round(s5), 11.5, "C", GRAY, mw=350, lead=14)
    c.setStrokeColor(LINE); c.setLineWidth(1); c.line(70, B.Y(408), 890, B.Y(408))
    fT(70, 438, "INSTRUCTOR", 9, ORG, "CB"); fT(532, 438, "STUDENT", 9, ORG, "CB")
    fT(70, 468, "Shokhjakhon Abdufattokhov", 15, BLUE, "CB"); fT(532, 468, "Bakhodir Khudoyorov", 15, BLUE, "CB")
    page()


# ---------------- Station 4, formula first ----------------
def s_formula():
    title("The whole of attention is one line"); badge("Attention")
    big_formula(480, 170, 38)
    fT(480, 206, "Do not memorize it. We take it apart in 5 small steps, one piece per slide.", 15, GRAY, "C", "c")
    steps = [("Q, K, V", "Every word makes three small vectors.", "a question, a label, a content", ORG),
             ("Q \u00b7 K", "Compare every question with every label.", "who matches whom?", BLUE),
             ("\u00f7 \u221ad + mask", "Keep numbers small. Hide the future.", "no peeking ahead", GRAY),
             ("softmax", "Turn the scores into percentages.", "you know this one", INK),
             ("\u00d7 V", "Mix the contents using those percentages.", "take 67% of this, 33% of that", GRN)]
    for i, (h, body, like, col) in enumerate(steps):
        x, y, w, hh = 79 + i * 163, 238, 150, 186
        card(x, y, w, hh, col)
        dot(x + 24, y + 34, 13, col, str(i + 1))
        fT(x + 46, y + 40, h, 15, col, "CB")
        B.para(x + 14, y + 74, body, 13.5, "C", INK, mw=w - 26, lead=17)
        B.para(x + 14, y + 140, "like: " + like, 12, "C", GRAY, mw=w - 26, lead=15)
    qa("What can you do after the 5 steps?", "Read this line and say in plain words what each part does, using real numbers.", y=462)
    page()


def s_why():
    title("A word needs its neighbours to be understood"); badge("Attention")
    B.bullets(["The word \u201cit\u201d means nothing alone: is it the cat or the mat?",
               "Attention lets every word look back at earlier words and borrow what it needs"], size=15.5)
    pcs = D3["attn"]["pieces"]; a = D3["attn"]
    x, y, cx = 79, 330, []
    for i, t in enumerate(pcs):
        w = B.sw(B.piece(t), "CB", 14) + 20
        B.chip(x, y, B.piece(t), 14, fill=WARM if i in (a["it"], a["cat"]) else B.PALE, f="CB", h=32, pad=10)
        cx.append(x + w / 2); x += w + 6
    p = B.c.beginPath(); p.moveTo(cx[a["it"]], B.Y(y - 4)); p.curveTo(cx[a["it"]], B.Y(y - 100), cx[a["cat"]], B.Y(y - 100), cx[a["cat"]], B.Y(y - 4))
    B.c.setStrokeColor(ORG); B.c.setLineWidth(2.4); B.c.drawPath(p, stroke=1, fill=0)
    B.arrow(cx[a["cat"]], y - 22, cx[a["cat"]], y - 4, ORG, 2.4, 9)
    fT((cx[a["it"]] + cx[a["cat"]]) / 2, y - 82, "who is \u201cit\u201d?", 14, ORG, "CB", "c")
    fT(79, 398, "So the model needs a rule for who to look at. That rule is the formula from the last slide.", 14.5, INK)
    qa("Did someone write the rule \u201cit = cat\u201d?", "No. The model learns it from data. A real example comes at the end of this station.")
    page()


def badge_step(n):
    B.T(79, 44, "04  ATTENTION  \u00b7  STEP %d OF 5" % n, 10.5, "CB", ORG)


def rlabels(x, y, ch, fs=14):
    for i, t in enumerate(TK): fT(x, y + i * ch + ch / 2 + fs * 0.36, t, fs, INK, "CB", "r")


def clabels(x, y, cw, fs=11):
    for j, t in enumerate(TK): fT(x + j * cw + cw / 2, y, t, fs, GRAY, "C", "c")


def s_step1():
    title("Step 1. Each word makes a question, a label, a content"); badge_step(1)
    mini_formula({"Q", "K", "V"})
    info = [("Query  (Q)", "what I am looking for", "library: the question you ask", ORG, "Q"),
            ("Key  (K)", "what I offer, my label", "library: the label on a book", BLUE, "K"),
            ("Value  (V)", "what I give if I am chosen", "library: the content of the book", GRN, "V")]
    for i, (h, b1, b2, col, key) in enumerate(info):
        x = 79 + i * 276
        card(x, 120, 250, 92, col)
        fT(x + 16, 152, h, 16, col, "CB"); fT(x + 16, 176, b1, 14, INK); fT(x + 16, 198, b2, 12, GRAY)
        mx = x + 125 - 60
        fT(x + 125, 244, key, 15, col, "CB", "c")
        mat(mx, 252, TY[key], cw=60, ch=34, fs=15, fill=lambda r, cc: WARM if r == 1 else None, bold=lambda r, cc: r == 1)
    rlabels(134, 252, 34, 14)
    fT(79, 386, "Real model: 64 numbers per vector. Here only 2, so we can calculate by hand.", 14, INK)
    fT(79, 408, "They come from the word vector through three learned linear layers (W_Q, W_K, W_V). You know that layer already.", 13.5, GRAY)
    qa("Why three vectors and not just one?", "So a word can ask for one thing, advertise another and hand over a third.")
    page()


def s_step2():
    title("Step 2. Score = how well a question matches a label"); badge_step(2)
    mini_formula({"Q", "K"})
    y0, ch, cw = 206, 40, 58
    fT(150, y0 - 28, "Q  (questions)", 13, ORG, "CB"); rlabels(142, y0, ch)
    mat(150, y0, TY["Q"], cw=cw, ch=ch, fs=15, fill=lambda i, j: WARM if i == 1 else None)
    op(290, y0 + 68, "\u00d7")
    fT(318, y0 - 28, "K flipped  (labels)", 13, BLUE, "CB"); clabels(318, y0 + 12, cw)
    mat(318, y0 + 20, TY["K"].T, cw=cw, ch=ch, fs=15, fill=lambda i, j: WARM if j == 2 else None)
    op(528, y0 + 68, "=")
    fT(590, y0 - 28, "scores", 13, INK, "CB"); clabels(590, y0 - 8, cw); rlabels(582, y0, ch, 13)
    mat(590, y0, TY["S"], cw=cw, ch=ch, fs=15, fill=lambda i, j: WARM if (i, j) == (1, 2) else None, bold=lambda i, j: (i, j) == (1, 2))
    fT(79, 360, "Row = the word that asks. Column = the word that answers. Big number = good match.", 14, GRAY)
    q, k = TY["Q"][1], TY["K"][2]
    fT(79, 390, "\u201ccat\u201d asks \u201csat\u201d:  q = (%d, %d),  k = (%d, %d)   \u2192   %d\u00d7%d + %d\u00d7%d = %d" % (q[0], q[1], k[0], k[1], q[0], k[0], q[1], k[1], TY["S"][1, 2]), 15, ORG, "MB")
    qa("Why multiply Q by K instead of comparing the words themselves?", "Q and K are learned, so the model itself decides what counts as a good match.")
    page()


def s_step3():
    title("Step 3. Shrink the scores and hide the future"); badge_step(3)
    mini_formula({"sc", "mask"})
    y0, ch = 196, 36
    Ss = TY["Ss"]
    fT(110, y0 - 28, "scores", 13, INK, "CB"); clabels(110, y0 - 8, 52); rlabels(102, y0, ch, 13)
    mat(110, y0, TY["S"], cw=52, ch=ch, fs=14)
    B.arrow(276, y0 + 54, 336, y0 + 54, GRAY, 1.8, 7); fT(306, y0 + 44, "\u00f7 \u221a2", 14, GRAY, "CB", "c")
    fT(350, y0 - 28, "scaled", 13, INK, "CB"); clabels(350, y0 - 8, 56)
    mat(350, y0, Ss, cw=56, ch=ch, fs=14, fmt="{:.2f}")
    B.arrow(532, y0 + 54, 592, y0 + 54, GRAY, 1.8, 7); fT(562, y0 + 44, "+ mask", 14, GRAY, "CB", "c")
    fT(606, y0 - 28, "masked", 13, INK, "CB"); clabels(606, y0 - 8, 56)
    mat(606, y0, [[("%.2f" % Ss[i, j]) if j <= i else "\u2212\u221e" for j in range(3)] for i in range(3)], cw=56, ch=ch, fs=14,
        fill=lambda i, j: None if j <= i else FAINT)
    st = {k: float(np.std((np.random.default_rng(1).standard_normal((20000, k)) * np.random.default_rng(2).standard_normal((20000, k))).sum(1))) for k in (2, 64, 768)}
    for x, h, body, col in [(79, "\u00f7 \u221ad: keep numbers small",
                             "Each score adds up d products, so scores grow when vectors get longer. Big scores make softmax pick one word and learning stalls. Dividing by \u221ad keeps the scores in the same range for any d (here d = 2, so \u221a2).", BLUE),
                            (489, "mask: no peeking",
                             "Training feeds the whole text at once, so later words are on the table too. A word must not use them, because they are the answer. We set those cells to \u2212\u221e, and softmax turns \u2212\u221e into 0%.", ORG)]:
        card(x, 322, 392, 120, col)
        fT(x + 16, 352, h, 15, col, "CB"); B.para(x + 16, 374, body, 13, "C", INK, mw=360, lead=16.5)
    qa("Why can the first word look only at itself?", "Nothing comes before it, and it must not see the word it is supposed to predict.", y=466)
    page()


def s_step4():
    title("Step 4. Softmax turns each row into percentages"); badge_step(4)
    mini_formula({"sm"})
    y0, ch = 196, 38
    Ss, W = TY["Ss"], TY["Wt"]
    fT(150, y0 - 28, "masked scores", 13, INK, "CB"); clabels(150, y0 - 8, 64); rlabels(142, y0, ch, 13)
    mat(150, y0, [[("%.2f" % Ss[i, j]) if j <= i else "\u2212\u221e" for j in range(3)] for i in range(3)], cw=64, ch=ch, fs=14,
        fill=lambda i, j: None if j <= i else FAINT)
    B.arrow(360, y0 + 58, 440, y0 + 58, GRAY, 1.8, 7); fT(400, y0 + 46, "softmax", 13, GRAY, "CB", "c"); fT(400, y0 + 78, "per row", 12, GRAY, "C", "c")
    fT(462, y0 - 28, "shares", 13, INK, "CB"); clabels(462, y0 - 8, 64)
    mat(462, y0, W, cw=64, ch=ch, fs=14, fmt="{:.2f}", fill=lambda i, j: LBLUE if j <= i else FAINT, bold=lambda i, j: j <= i and W[i, j] == W[i].max())
    fT(684, y0 - 8, "row sum", 11, GRAY)
    for i in range(3): fT(684, y0 + i * ch + 24, "= %.2f" % W[i].sum(), 14, GRN, "CB")
    e1, e2 = math.exp(Ss[1, 0]), math.exp(Ss[1, 1]); s = e1 + e2
    fT(79, 346, "Example, the row of \u201ccat\u201d:", 14, INK, "CB")
    fT(79, 374, "exp(%.2f) = %.1f,  exp(%.2f) = %.1f   \u2192   %.1f / %.1f = %.2f,  %.1f / %.1f = %.2f" % (Ss[1, 0], e1, Ss[1, 1], e2, e1, s, e1 / s, e2, s, e2 / s), 15, ORG, "MB")
    fT(79, 402, "Same softmax as in the digit classifier: scores in, percentages out. A hidden cell (\u2212\u221e) always gets 0%.", 14, GRAY)
    qa("What does one row of this table say?", "How much that word takes from each earlier word. The percentages add up to 1.")
    page()


def s_step5():
    title("Step 5. Mix the contents using these percentages"); badge_step(5)
    mini_formula({"V"})
    y0, ch = 200, 38
    W, V, O = TY["Wt"], TY["V"], TY["O"]
    fT(130, y0 - 28, "shares", 13, INK, "CB"); clabels(130, y0 - 8, 60); rlabels(122, y0, ch, 13)
    mat(130, y0, W, cw=60, ch=ch, fs=14, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None)
    op(346, y0 + 66, "\u00d7")
    fT(392, y0 - 28, "V  (contents)", 13, GRN, "CB"); rlabels(384, y0, ch, 13)
    mat(392, y0, V, cw=60, ch=ch, fs=14)
    op(538, y0 + 66, "=")
    fT(564, y0 - 28, "new vectors", 13, INK, "CB")
    mat(564, y0, O, cw=72, ch=ch, fs=14, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None, bold=lambda i, j: i == 1)
    w1, w2 = W[1, 0], W[1, 1]
    fT(79, 348, "Example, the row of \u201ccat\u201d:", 14, INK, "CB")
    fT(79, 376, "%.2f \u00d7 (1, 0)  +  %.2f \u00d7 (0, 2)  =  (%.2f, %.2f)" % (w1, w2, O[1, 0], O[1, 1]), 15, ORG, "MB")
    fT(79, 404, "\u201ccat\u201d is now a mix: about 67% of \u201cthe\u201d and 33% of itself. Every word gets a vector that knows its context.", 14, GRAY)
    qa("What changed between the input and the output of attention?", "The shape is the same. But each row now carries information from earlier words.")
    page()


def s_heads_gqa():
    title("Many small heads look for different things"); badge("Attention")
    B.bullets(["GPT-2 runs 12 small attentions in parallel. Each head takes a 64-number slice of q, k and v",
               "Each head learns its own pattern: one finds who \u201cit\u201d is, another the previous word"], size=14.5, gap=6)
    for i in range(12):
        x = 79 + i * 67
        B.box(x, 182, 60, 30, fill=B.PALE if i % 2 == 0 else WARM, stroke=LINE, r=3); fT(x + 30, 202, "head %d" % (i + 1), 11, INK, "CB", "c")
        B.arrow(x + 30, 214, x + 30, 232, GRAY, 1.2, 5)
    B.box(79, 234, 802, 26, fill=B.PALE, stroke=LINE, r=3); fT(480, 252, "glue together: 12 \u00d7 64 = 768 numbers", 13.5, INK, "CB", "c")
    B.arrow(480, 262, 480, 276, GRAY, 1.4, 6)
    B.box(340, 278, 280, 28, fill=white, stroke=BLUE, lw=1.4, r=3); fT(480, 297, "W_O: one more linear layer, 768 \u2192 768", 13, BLUE, "CB", "c")
    hair(322)
    qc = D3["qwen_cfg"]
    fT(79, 346, "Qwen trick (GQA): share keys and values", 14.5, ORG, "CB")
    for g in range(2):
        gx = 79 + g * 200
        for k in range(7): B.box(gx + k * 25, 360, 20, 20, fill=ORG, r=2)
        B.c.setStrokeColor(GRAY); B.c.setLineWidth(1.1)
        B.c.line(gx, B.Y(388), gx + 170, B.Y(388)); B.c.line(gx + 85, B.Y(388), gx + 85, B.Y(398))
        B.box(gx, 398, 170, 26, fill=BLUE, r=3); fT(gx + 85, 416, "K, V head %d" % (g + 1), 12.5, white, "CB", "c")
    fT(79, 440, "%d query heads share only %d key/value heads" % (qc["heads"], qc["kv"]), 12, GRAY)
    x0 = 540
    gp = 12 * 2 * 12 * 64; qpn = qc["layers"] * 2 * qc["kv"] * 64
    fT(x0 + 200, 346, "GPT-2", 12.5, BLUE, "CB", "r"); fT(x0 + 300, 346, "Qwen", 12.5, BLUE, "CB", "r")
    for i, (a, b, c_) in enumerate([("key/value heads", "12", str(qc["kv"])), ("stored per token, one layer", format(2 * 12 * 64, ","), format(2 * qc["kv"] * 64, ",")),
                                    ("stored per token, all layers", format(gp, ","), format(qpn, ","))]):
        y = 356 + i * 30; hair(y)
        fT(x0 - 20, y + 20, a, 12.5, GRAY); fT(x0 + 200, y + 21, b, 14, INK, "CB", "r"); fT(x0 + 300, y + 21, c_, 14, ORG, "CB", "r")
    fT(x0 - 20, 458, "About 3 times less memory while generating.", 12.5, INK, "CB")
    page()


def s_recap():
    title("Now you can read the whole formula"); badge("Attention")
    big_formula(480, 160, 30)
    Q1, K1, V1 = TY["Q"][1], TY["K"][1], TY["V"][1]; W1, O1 = TY["Wt"][1], TY["O"][1]
    rows = [("Q, K, V", "each word makes a question, a label and a content", "cat: q = (%d, %d), k = (%d, %d), v = (%d, %d)" % (Q1[0], Q1[1], K1[0], K1[1], V1[0], V1[1]), ORG),
            ("Q \u00b7 K", "compare every question with every label", "cat \u2192 sat: 1\u00d71 + 1\u00d72 = %d" % TY["S"][1, 2], BLUE),
            ("\u00f7 \u221ad + mask", "keep numbers small, hide the future", "%d \u2192 %.2f, future cells \u2192 \u2212\u221e" % (TY["S"][1, 2], TY["Ss"][1, 2]), GRAY),
            ("softmax", "scores become percentages", "cat: %d%% the, %d%% itself" % (round(W1[0] * 100), round(W1[1] * 100)), INK),
            ("\u00d7 V", "mix the contents with those percentages", "cat = (%.2f, %.2f)" % (O1[0], O1[1]), GRN)]
    fT(79, 198, "PART", 9.5, GRAY, "CB"); fT(250, 198, "WHAT IT DOES", 9.5, GRAY, "CB"); fT(590, 198, "OUR TOY EXAMPLE", 9.5, GRAY, "CB")
    for i, (a, b, c_, col) in enumerate(rows):
        y = 206 + i * 48
        hair(y)
        dot(92, y + 25, 11, col, str(i + 1)); fT(114, y + 30, a, 15, col, "CB")
        B.para(250, y + 30, b, 14, "C", INK, mw=320, lead=16.5); B.para(590, y + 30, c_, 13, "M", INK, mw=290, lead=16)
    hair(206 + 5 * 48)
    qa("What stays the same between input and output of attention?",
       "The shape, T \u00d7 768. Only the content of each row changes. One GPT-2 attention layer has %s numbers to learn." % format(D3["gpt2_params"]["attn"], ","), y=466)
    page()


if __name__ == "__main__":
    ST["cur"] = None
    s_title()
    s_agenda()
    divider(1); B.s_phone(); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); s_needs()
    divider(2); B.s_numbers(); B.s_units(); B.s_bpe(); B.s_langs(); B.s_vocab(); B.s_special(); B.s_context(); B.s_next()
    divider(3); s_onehot(); s_lookup(); s_learned(); s_order(); s_positions(); s_input()
    divider(4); s_formula(); s_why(); s_step1(); s_step2(); s_step3(); s_step4(); s_step5(); s_real_attn(); s_heads_gqa(); s_recap()
    B.c.save()
    print("saved", OUT, ST["n"])
