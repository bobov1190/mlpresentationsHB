import json, os, math
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
os.environ["HF_HUB_OFFLINE"] = "1"
FD = r"C:\Windows\Fonts"
for n, f in [("C", "calibri.ttf"), ("CB", "calibrib.ttf"), ("CI", "calibrii.ttf"), ("M", "consola.ttf"), ("MB", "consolab.ttf")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f)))
W, H = 960, 540
HERE = os.path.dirname(os.path.abspath(__file__))
D1 = json.load(open(os.path.join(HERE, "data.json"), encoding="utf-8"))
D2 = json.load(open(os.path.join(HERE, "data2.json"), encoding="utf-8"))
BLUE, TXT, GRAY = HexColor("#1A5E80"), HexColor("#1F2D3D"), HexColor("#6B7785")
PUR, GRN, ORG, MAR = HexColor("#7030A0"), HexColor("#00A650"), HexColor("#F26B21"), HexColor("#7B0F4B")
LIL, CARD, DATA, LINE = HexColor("#F1E4F5"), HexColor("#F3F6FA"), HexColor("#1D8FD6"), HexColor("#C9D3DE")
PALE = HexColor("#E7F0F7")
OUT = os.path.join(os.path.dirname(HERE), "LLM_GPT_slides_part1_v1.pdf")
c = canvas.Canvas(OUT, pagesize=(W, H))
c.setTitle("LLMs and GPT Models")
Y = lambda y: H - y
sw = pdfmetrics.stringWidth


def T(x, y, s, size=16, f="C", col=TXT, al="l"):
    c.setFillColor(col); c.setFont(f, size)
    {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[al](x, Y(y), s)


def wrap(s, f, size, mw):
    out = []
    for part in s.split("\n"):
        cur = ""
        for w in part.split(" "):
            t = (cur + " " + w) if cur else w
            if sw(t, f, size) <= mw or not cur:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    return out


def para(x, y, s, size=16, f="C", col=TXT, mw=800, lead=None, al="l"):
    lead = lead or size * 1.28
    for ln in wrap(s, f, size, mw):
        T(x, y, ln, size, f, col, al); y += lead
    return y


def box(x, y, w, h, fill=None, stroke=None, lw=1.3, r=10):
    if fill: c.setFillColor(fill)
    if stroke: c.setStrokeColor(stroke); c.setLineWidth(lw)
    c.roundRect(x, Y(y + h), w, h, r, stroke=1 if stroke else 0, fill=1 if fill else 0)


def chip(x, y, s, size=14, fill=PALE, stroke=None, tc=TXT, pad=8, h=None, f="C", w=None):
    h = h or size + 12
    w = w or sw(s, f, size) + 2 * pad
    box(x, y, w, h, fill=fill, stroke=stroke, r=6)
    T(x + w / 2, y + h / 2 + size * 0.34, s, size, f, tc, "c")
    return w


def title(t): T(79, 64, t, 27, "C", TXT)


def badge(t, col):
    w = max(104, sw(t, "CB", 14) + 34)
    box(881 - w, 36, w, 34, fill=col, r=9)
    T(881 - w / 2, 58, t, 14, "CB", white, "c")


def bullets(items, y=128, size=16, gap=12, x=79, mw=800):
    for it in items:
        T(x, y, "\u2022", size)
        y = para(x + 15, y, it, size, mw=mw - 15)
        y += gap
    return y


def qa(q, a, y=462, h=66, size=13.5):
    box(79, y, 802, h, fill=LIL, stroke=PUR, lw=1.6, r=12)
    ql, al_ = wrap("Question: " + q, "CB", size, 770), wrap("Answer: " + a, "CB", size, 770)
    lead = size * 1.3
    ty = y + (h - (len(ql) + len(al_)) * lead) / 2 + size * 0.95
    for ln in ql: T(95, ty, ln, size, "CB", PUR); ty += lead
    for ln in al_: T(95, ty, ln, size, "CB", GRN); ty += lead


def lab(t):
    t = t.strip()
    return "newline" if t == "" or t == "\n" else t


def hbars(x, y, rows, lw, bw, maxv, rowh=30, col=PUR, fs=14, fmt="{:.1f}%", hl=None):
    for i, (l, v) in enumerate(rows):
        yy = y + i * rowh
        T(x + lw, yy + 14, l, fs, "C", TXT, "r")
        ww = max(2, bw * v / maxv)
        c.setFillColor(hl if (hl is not None and i == 0) else col)
        c.rect(x + lw + 10, Y(yy + 20), ww, 20, stroke=0, fill=1)
        T(x + lw + 16 + ww, yy + 15, fmt.format(v), fs - 1, "CB", TXT)


def arrow(x1, y1, x2, y2, col=GRAY, lw=2.2, hs=8):
    c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    ex, ey = x2 - hs * 0.8 * math.cos(ang), y2 - hs * 0.8 * math.sin(ang)
    c.line(x1, Y(y1), ex, Y(ey))
    p = c.beginPath()
    p.moveTo(x2, Y(y2))
    p.lineTo(x2 - hs * math.cos(ang - 0.45), Y(y2 - hs * math.sin(ang - 0.45)))
    p.lineTo(x2 - hs * math.cos(ang + 0.45), Y(y2 - hs * math.sin(ang + 0.45)))
    p.close(); c.drawPath(p, stroke=0, fill=1)


def page(): c.showPage()


def divider(num, name, sub, line="text \u2192 tokens \u2192 vectors \u2192 attention \u2192 FFNN \u2192 probabilities"):
    box(415, 105, 130, 130, fill=MAR, r=26)
    T(480, 193, str(num), 56, "CB", white, "c")
    T(480, 296, name, 30, "C", TXT, "c")
    T(480, 336, sub, 15, "C", GRAY, "c")
    T(480, 410, line, 13, "C", GRN, "c")
    page()


def title_slide():
    c.setFillColor(CARD); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(BLUE); c.rect(0, 0, 17, H, stroke=0, fill=1)
    c.setFillColor(ORG); c.rect(17, 0, 7, H, stroke=0, fill=1)
    box(34, 26, 896, 488, fill=white, r=26)
    c.drawImage(os.path.join(HERE, "logo.png"), 68, Y(130), 68, 74, mask=None)
    T(158, 76, "Turin Polytechnic University", 16.5, "CB", BLUE); T(158, 98, "in Tashkent", 16.5, "CB", BLUE)
    T(158, 128, "Education \u00b7 Science \u00b7 Production", 10.5, "C", GRAY)
    c.drawImage(os.path.join(HERE, "ml.png"), 612, Y(290), 290, 182)
    T(70, 232, "LLMs and", 54, "CB", BLUE); T(70, 300, "GPT Models", 54, "CB", BLUE)
    c.setFillColor(ORG); c.rect(70, Y(340), 70, 6, stroke=0, fill=1)
    T(70, 378, "How does a machine finish your sentence? Text in, probabilities out", 15, "C", GRAY)
    c.setStrokeColor(LINE); c.setLineWidth(1); c.line(70, Y(408), 890, Y(408))
    T(70, 438, "INSTRUCTOR", 9, "CB", ORG); T(532, 438, "STUDENT", 9, "CB", ORG)
    T(70, 468, "Shokhjakhon Abdufattokhov", 15, "CB", BLUE); T(532, 468, "Bakhodir Khudoyorov", 15, "CB", BLUE)
    page()


# ---------- HOOK ----------
def s_hook1():
    title("Let\u2019s Ask a Model"); badge("Hook", ORG)
    bullets(["We give two small models the start of a sentence: \u201cThe cat sat on the\u201d",
             "They do not answer with one word. They score every token they know (top 5 shown)"])
    g = D1["topk"]["gpt2"]["The cat sat on the"][:5]; q = D1["topk"]["qwen"]["The cat sat on the"][:5]
    for x0, name, pr, rows in [(79, "GPT-2 (%dM parameters)" % round(D1["params"]["gpt2"] / 1e6), "", g),
                               (500, "Qwen2.5-0.5B (%dM parameters)" % round(D1["params"]["qwen"] / 1e6), "", q)]:
        T(x0, 218, name, 16, "CB", BLUE)
        hbars(x0, 236, [(lab(t), p * 100) for t, p in rows], 70, 215, 100, rowh=32, hl=ORG)
    T(79, 440, "Both charts use the same 0\u2013100% scale. These are the real outputs of both models.", 12, "C", GRAY)
    qa("Two models, one prompt. What does each model return?",
       "Not a word, but a probability for every token. GPT-2 is unsure (best guess %.1f%%), Qwen is sure (%.1f%%)." % (g[0][1] * 100, q[0][1] * 100))
    page()


def s_hook2():
    title("A Small Model Is Not a Fact Machine"); badge("Hook", ORG)
    bullets(["Prompt: \u201cThe capital of Uzbekistan is\u201d. Top 5 next tokens and the text each model writes by always taking the top token"], size=15)
    P = "The capital of Uzbekistan is"
    g = D1["topk"]["gpt2"][P][:5]; q = D1["topk"]["qwen"][P][:5]
    cont_g = D1["gen"]["gpt2"][P].strip().replace("\n", " ")
    cont_q = [s for s in D1["gen"]["qwen"][P].split("\n")]
    for x0, name, rows in [(79, "GPT-2", g), (500, "Qwen2.5-0.5B", q)]:
        T(x0, 196, name, 16, "CB", BLUE)
        hbars(x0, 208, [(lab(t), p * 100) for t, p in rows], 70, 215, 30, rowh=28, hl=ORG)
    box(79, 358, 380, 92, fill=CARD, stroke=LINE, r=8)
    T(91, 378, P, 12.5, "M", GRAY)
    yy = 396
    for ln in wrap(cont_g, "M", 12.5, 356): T(91, yy, ln, 12.5, "MB", PUR); yy += 16
    box(500, 358, 381, 92, fill=CARD, stroke=LINE, r=8)
    T(512, 376, P + " " + cont_q[0].strip(), 12.5, "M", GRAY)
    yy = 394
    for ln in cont_q[1:]: T(512, yy, ln.strip(), 12.5, "MB", PUR); yy += 16
    T(740, 192, "scale 0\u201330%", 11, "C", GRAY, "c")
    qa("Qwen continues with a blank and answer options A, B. Why not just \u201cTashkent\u201d?",
       "A language model continues the text in the style it has seen, here a quiz. It predicts likely text, not true facts.")
    page()


def s_map():
    title("The Road From Text to the Next Token"); badge("Map", ORG)
    bullets(["Six steps, one section each. Today we walk the whole road with real models: GPT-2 and Qwen2.5-0.5B",
             "Green marks pieces you already know from earlier lessons"])
    names = ["Text", "Tokens", "Vectors", "Blocks \u00d7 N", "Probabilities", "Next token"]
    subs = ["", "section 2", "section 3", "sections 4\u20136", "section 7", ""]
    cols = [GRAY, BLUE, BLUE, PUR, MAR, GRAY]
    bw, gap, x0, y0 = 112, 26, 79, 230
    for i, (n, s, col) in enumerate(zip(names, subs, cols)):
        x = x0 + i * (bw + gap)
        box(x, y0, bw, 64, fill=col, r=12)
        T(x + bw / 2, y0 + 39, n, 16, "CB", white, "c")
        if s: T(x + bw / 2, y0 + 86, s, 12, "C", GRAY, "c")
        if i < 5: arrow(x + bw + 3, y0 + 32, x + bw + gap - 3, y0 + 32, GRAY)
    x = x0 + 3 * (bw + gap)
    T(x + bw / 2, y0 + 108, "attention + FFNN", 13, "CB", PUR, "c")
    chip(x + 6, y0 + 120, "FFNN you know", 13, fill=HexColor("#E3F6EA"), stroke=GRN, tc=GRN, f="CB")
    x = x0 + 4 * (bw + gap)
    chip(x - 4, y0 + 120, "softmax you know", 13, fill=HexColor("#E3F6EA"), stroke=GRN, tc=GRN, f="CB")
    chip(x - 8, y0 + 156, "cross-entropy: the loss", 13, fill=HexColor("#E3F6EA"), stroke=GRN, tc=GRN, f="CB")
    qa("Where in this road does the model learn anything?",
       "Mostly in the middle: the vectors and the blocks are numbers that gradient descent tunes. Tokens are fixed in advance.", y=470, h=58)
    page()


# ---------- SECTION 1: MEET THE TASK ----------
def s_phone():
    title("Your Phone Already Does It"); badge("Meet the Task", MAR)
    box(120, 104, 190, 342, fill=HexColor("#16222E"), r=26)
    box(130, 124, 170, 302, fill=white, r=14)
    T(142, 162, "I am going to", 17, "C", TXT)
    c.setFillColor(ORG); c.rect(142 + sw("I am going to", "C", 17) + 3, Y(168), 2, 22, stroke=0, fill=1)
    ph = D2["phone"]
    for i, (t, p) in enumerate(ph):
        chip(140, 330 + i * 30 - 12, "%s    %.1f%%" % (t.strip(), p * 100), 14, fill=PALE, tc=TXT, w=150, h=26)
    T(215, 316, "keyboard suggestions", 11, "C", GRAY, "c")
    bullets(["Your keyboard guesses the next word after every word you type",
             "A language model does the same job, only with a much bigger model",
             "The three suggestions on the phone are GPT-2\u2019s real top 3 after \u201cI am going to\u201d"], y=140, mw=520, x=360)
    T(360, 292, "The same numbers as bars (GPT-2 after \u201cI am going to\u201d)", 14, "CB", BLUE)
    rest_ = 100 - 100 * sum(p for _, p in ph)
    hbars(360, 304, [(lab(t), p * 100) for t, p in ph] + [("50,254 other tokens", rest_)], 130, 260, 100, rowh=28, hl=ORG)
    qa("Is the job of ChatGPT different from the job of the keyboard?",
       "No. Same job: guess the next piece of text. A chat model just does it again and again, with a far larger model.")
    page()


def s_task():
    title("The Whole Task in One Line"); badge("Meet the Task", MAR)
    bullets(["Input: the tokens so far. Output: one probability for every token in the vocabulary",
             "GPT-2 knows 50,257 tokens, so one prediction is 50,257 numbers that add up to 100%"])
    x = 79
    for t in ["The", "cat", "sat", "on", "the"]:
        x += chip(x, 232, t, 15, fill=PALE) + 6
    T(79, 222, "context", 12, "C", GRAY)
    arrow(130, 282, 130, 322, GRAY)
    box(79, 330, 190, 56, fill=BLUE, r=12); T(174, 365, "language model", 16, "CB", white, "c")
    arrow(270, 358, 340, 358, GRAY)
    t5 = D2["top5"]; rest = 100 - D2["top5_sum"] * 100
    rows = [(lab(t), p * 100) for t, p in t5] + [("%s other tokens" % format(50257 - 5, ","), rest)]
    T(345, 216, "probability of the next token", 14, "CB", BLUE)
    hbars(345, 228, rows, 150, 300, 100, rowh=30, hl=ORG)
    T(345, 428, "top 5 add up to %.1f%%; all 50,257 add up to 100%%" % (D2["top5_sum"] * 100), 12, "C", GRAY)
    qa("What must the model be good at?",
       "Giving a high probability to the token that really comes next in real text. Training pushes it exactly there.")
    page()


def s_llm_gpt():
    title("LLM vs GPT vs Transformer"); badge("Meet the Task", MAR)
    box(79, 110, 440, 340, fill=CARD, stroke=LINE, r=18)
    T(95, 138, "LLM: Large Language Model", 15, "CB", BLUE)
    T(95, 158, "any big model that predicts text", 12.5, "C", GRAY)
    box(99, 174, 400, 258, fill=LIL, stroke=PUR, r=14)
    T(115, 200, "Transformer-based LLMs", 14.5, "CB", PUR)
    T(115, 219, "built from blocks of attention + FFNN", 12.5, "C", GRAY)
    box(119, 236, 360, 178, fill=HexColor("#FDEBDD"), stroke=ORG, r=12)
    T(135, 262, "GPT-style (decoder-only)", 14.5, "CB", ORG)
    T(135, 281, "reads left to right, predicts the next token", 12.5, "C", GRAY)
    x = 135
    for n in ["GPT-2", "Qwen2.5", "Llama"]:
        x += chip(x, 300, n, 14, fill=white, stroke=ORG, f="CB") + 8
    T(135, 358, "other transformers exist too (BERT, T5):", 12.5, "C", GRAY)
    T(135, 376, "we meet them in the last section", 12.5, "C", GRAY)
    T(560, 136, "Reading the name G-P-T", 16, "CB", BLUE)
    y = 168
    for k, v in [("Generative", "it writes new text, token by token"), ("Pre-trained", "first it learns from a huge pile of text"),
                 ("Transformer", "the architecture: attention + FFNN blocks")]:
        T(560, y, k, 15, "CB", PUR); y = para(560, y + 20, v, 14, mw=320) + 12
    T(560, 330, "Our two example models", 15, "CB", BLUE)
    for h_, x_ in [("model", 560), ("made by", 665), ("layers", 770), ("size", 835)]: T(x_, 352, h_, 12, "C", GRAY)
    c.setStrokeColor(LINE); c.line(560, Y(360), 881, Y(360))
    cf = D1["cfg"]
    for i, r_ in enumerate([("GPT-2", "OpenAI, 2019", cf["gpt2"]["n_layer"], "%dM" % round(D1["params"]["gpt2"] / 1e6)),
                            ("Qwen2.5-0.5B", "Alibaba, 2024", cf["qwen"]["num_hidden_layers"], "%dM" % round(D1["params"]["qwen"] / 1e6))]):
        y_ = 382 + i * 30
        T(560, y_, r_[0], 14, "CB", PUR); T(665, y_, r_[1], 13, "C", TXT); T(770, y_, str(r_[2]), 14, "CB", TXT); T(835, y_, r_[3], 14, "CB", TXT)
    qa("Is Qwen a GPT?",
       "Not made by OpenAI, but built the same way: a decoder-only transformer. Our comparison is about details inside, not a new idea.")
    page()


def s_generate():
    title("Generate = Predict, Append, Repeat"); badge("Meet the Task", MAR)
    bullets(["One run of the model gives one token. We append it to the text and run the model again",
             "Real GPT-2, always taking the most likely token"])
    steps = D1["steps"]
    T(79, 214, "text so far", 12.5, "CB", GRAY); T(420, 214, "model picks", 12.5, "CB", GRAY); T(560, 214, "probability", 12.5, "CB", GRAY)
    for i, (txt, tk) in enumerate(steps):
        y = 228 + i * 52
        box(79, y, 330, 38, fill=CARD, stroke=LINE, r=8)
        T(91, y + 25, txt, 14.5, "C", TXT)
        arrow(412, y + 19, 440, y + 19, GRAY, 1.8, 7)
        chip(446, y + 6, "\u00b7" + tk[0][0].strip() if tk[0][0].startswith(" ") else tk[0][0], 15, fill=HexColor("#FDEBDD"), stroke=ORG, f="CB", w=90, h=26)
        c.setFillColor(PUR); c.rect(560, Y(y + 26), 280 * tk[0][1] / 0.3, 18, stroke=0, fill=1)
        T(566 + 280 * tk[0][1] / 0.3, y + 22, "%.1f%%" % (tk[0][1] * 100), 13, "CB", TXT)
    T(560, 442, "bar scale: 30% = full width. \u00b7 marks a space inside the token", 11, "C", GRAY)
    qa("The story wanders: floor, then \u201cand the\u201d. Why?",
       "Each step only picks a likely next token. Nothing checks that the whole text makes sense, and small models wander.")
    page()


def s_bigram():
    title("Before Transformers: Count Who Follows Whom"); badge("Meet the Task", MAR)
    bullets(["The oldest language model is a counting table: which word follows which",
             "Training text: three tiny sentences. We look only at what follows \u201cthe\u201d"])
    sents = [("the cat sat on the mat", [0, 4]), ("the dog sat on the rug", [0, 4]), ("the cat ate the fish", [0, 3])]
    for i, (s, hl) in enumerate(sents):
        y = 214 + i * 56
        box(79, y, 380, 44, fill=CARD, stroke=LINE, r=8)
        x = 94
        for j, w in enumerate(s.split()):
            col = PUR if (j in hl) else TXT
            T(x, y + 29, w, 16, "CB" if j in hl else "C", col); x += sw(w + " ", "CB", 16) + 6
    T(79, 400, "purple = \u201cthe\u201d, the word we count what follows", 12, "C", GRAY)
    cnt = {"cat": 2, "mat": 1, "dog": 1, "rug": 1, "fish": 1}; tot = sum(cnt.values())
    T(520, 230, "after \u201cthe\u201d", 15, "CB", BLUE); T(640, 230, "count", 14, "CB", GRAY); T(730, 230, "probability", 14, "CB", GRAY)
    for i, (w, n) in enumerate(cnt.items()):
        y = 250 + i * 32
        T(520, y + 20, w, 16, "C", TXT); T(650, y + 20, str(n), 16, "CB", PUR)
        T(735, y + 20, "%.1f%%" % (100 * n / tot), 16, "CB", GRN if i == 0 else TXT)
    T(520, 428, "%d times we saw \u201cthe\u201d followed by something" % tot, 12, "C", GRAY)
    qa("After the word \u201cthe\u201d, which word does this model predict?",
       "\u201ccat\u201d, with 2 of 6 (33.3%). It is a probability table, the same kind of output as the big models, just built by counting.")
    page()


def s_break():
    title("Where Counting Breaks"); badge("Meet the Task", MAR)
    bullets(["The table sees only the last word. It cannot tell these two cases apart:"], size=16)
    for i, (ctx, right) in enumerate([("the cat ate the  \u2192  ?", "fish"), ("the dog sat on the  \u2192  ?", "rug")]):
        y = 168 + i * 58
        box(79, y, 340, 46, fill=CARD, stroke=LINE, r=8); T(94, y + 30, ctx, 16, "C", TXT)
        arrow(424, y + 23, 468, y + 23, GRAY, 1.8, 7)
        box(474, y, 170, 46, fill=HexColor("#FBE9E7"), stroke=HexColor("#D9534F"), r=8)
        T(559, y + 30, "table says: cat", 15, "CB", HexColor("#D9534F"), "c")
        T(660, y + 30, "right: %s" % right, 15, "CB", GRN)
    T(79, 308, "Remember longer contexts? The number of rows explodes (vocabulary = 50,257 tokens):", 15, "CB", BLUE)
    rows = [("1 previous token", "50,257 contexts"), ("2 previous tokens", "50,257\u00b2 \u2248 2.5 billion contexts"),
            ("3 previous tokens", "50,257\u00b3 \u2248 127 trillion contexts")]
    for i, (a, b) in enumerate(rows):
        y = 330 + i * 34
        T(95, y + 20, a, 16, "C", TXT); T(330, y + 20, b, 16, "CB", PUR)
    qa("Can we fix it by remembering longer contexts?",
       "No: a table is impossible. We need a model that squeezes the context into numbers instead of listing every context.")
    page()


# ---------- SECTION 2: TEXT TO TOKENS ----------
def piece(t): return "\u00b7" + t[1:] if t.startswith(" ") else t


def s_numbers():
    title("The Model Only Eats Numbers"); badge("Text \u2192 Tokens", BLUE)
    bullets(["A network multiplies numbers, it cannot read letters",
             "A tokenizer cuts the text into pieces (tokens) and swaps each piece for its id in a fixed dictionary"])
    box(79, 206, 802, 38, fill=CARD, stroke=LINE, r=8); T(480, 231, D2["sent"], 17, "C", TXT, "c")
    arrow(480, 246, 480, 278, GRAY); T(496, 268, "cut into pieces", 12.5, "C", GRAY)
    pcs, ids = D2["pieces"], D2["ids"]
    for i, (p, d) in enumerate(zip(pcs, ids)):
        x = 79 + i * 73
        chip(x, 284, piece(p), 14, fill=PALE if i % 2 == 0 else HexColor("#FDEBDD"), w=68, h=34, f="CB")
        box(x, 356, 68, 34, fill=white, stroke=PUR, lw=1.4, r=6); T(x + 34, 379, str(d), 14, "CB", PUR, "c")
    arrow(480, 322, 480, 352, GRAY); T(496, 344, "look up each piece in the dictionary", 12.5, "C", GRAY)
    T(480, 420, "11 pieces become 11 numbers. This list of ids is all the model ever reads.", 14, "CB", BLUE, "c")
    qa("Who builds the dictionary: the tokenizer or the model?",
       "The tokenizer, before training (next slides). The model never changes it, it only learns what to do with the ids.")
    page()


def s_units():
    title("Letters, Words or Pieces?"); badge("Text \u2192 Tokens", BLUE)
    bullets(["Same sentence, three ways to cut it. How long does the token list get, and how big is the dictionary?"], size=15.5)
    cards = [("Letters (bytes)", "38", "tokens for our sentence", ["dictionary: 256 byte values", "very long lists, slow"], LINE),
             ("Whole words", "6", "tokens for our sentence", ["dictionary: hundreds of thousands", "a new word or typo = unknown"], LINE),
             ("Pieces (BPE)", "11", "tokens for our sentence", ["dictionary: 50,257 pieces", "a new word is spelled from known pieces"], GRN)]
    for i, (h, n, sub, ls, col) in enumerate(cards):
        x = 79 + i * 272
        box(x, 176, 258, 236, fill=CARD, stroke=col, lw=2.4 if col == GRN else 1.2, r=14)
        T(x + 129, 208, h, 17, "CB", BLUE, "c")
        T(x + 129, 282, n, 54, "CB", PUR if col != GRN else GRN, "c")
        T(x + 129, 306, sub, 12.5, "C", GRAY, "c")
        yy = 340
        for l in ls: yy = para(x + 129, yy, l, 13, mw=230, al="c") + 4
    qa("Which way is the compromise?",
       "Pieces: short lists like words, but never stuck on a new word, because any text can be spelled from pieces.")
    page()


def chips_row(x, y, pcs, size=13, h=28):
    for i, p in enumerate(pcs):
        x += chip(x, y, piece(p), size, fill=PALE if i % 2 == 0 else HexColor("#FDEBDD"), f="CB", h=h, pad=7) + 4
    return x


def s_tokens_real():
    title("Tokens in Real Life"); badge("Text \u2192 Tokens", BLUE)
    bullets(["\u00b7 marks a space that belongs to the token: the tokenizer glues the space to the word after it"], size=15)
    gk, qk = D1["tokenize"]["gpt2"], D1["tokenize"]["qwen"]
    s = "Tashkent is the capital of Uzbekistan."
    T(79, 196, "GPT-2 and Qwen cut this sentence the same way (%d tokens)" % len(gk[s][1]), 13, "CB", GRAY)
    chips_row(79, 204, gk[s][0], 13)
    T(79, 266, "\u201cunbelievably\u201d", 14, "CB", BLUE)
    T(79, 290, "GPT-2", 12.5, "CB", GRAY); chips_row(140, 273, gk["unbelievably"][0], 14); T(300, 292, "%d tokens" % len(gk["unbelievably"][1]), 13, "CB", PUR)
    T(79, 326, "Qwen", 12.5, "CB", GRAY); chips_row(140, 309, qk["unbelievably"][0], 14); T(300, 328, "%d tokens" % len(qk["unbelievably"][1]), 13, "CB", PUR)
    T(560, 266, "\u201cChatGPT\u201d (both models)", 14, "CB", BLUE); chips_row(560, 273, gk["ChatGPT"][0], 14)
    T(79, 374, "GPT-2 ids of three look-alike tokens:", 13, "CB", GRAY)
    for i, (n, d) in enumerate([("the", D2["the"][0][0]), ("\u00b7the", D2["the"][1][0]), ("The", D2["the"][2][0])]):
        x = 330 + i * 150
        chip(x, 358, n, 15, fill=PALE, f="CB", w=60, h=30); T(x + 68, 379, "= %d" % d, 15, "CB", PUR)
    qa("Why are \u201cthe\u201d, \u201c\u00b7the\u201d and \u201cThe\u201d three different tokens?",
       "The tokenizer cuts pieces of characters, not meanings. Different characters (space, capital letter) give different pieces and ids.")
    page()


def s_bpe():
    title("How Pieces Are Chosen: BPE"); badge("Text \u2192 Tokens", BLUE)
    bullets(["Start with single characters. Repeat: find the most frequent neighboring pair and glue it into a new token",
             "When two pairs tie we just pick one: e+s ties with s+t at 9, we took e+s"], size=15, gap=8)
    words = [("low", 5), ("lower", 2), ("newest", 6), ("widest", 3)]
    T(79, 212, "start: characters", 14, "CB", BLUE)
    for i, (w, n) in enumerate(words):
        x = 79
        for ch_ in w: x += chip(x, 224 + i * 40, ch_, 13, fill=PALE, f="CB", w=22, h=26) + 3
        T(x + 6, 243 + i * 40, "\u00d7%d" % n, 13, "CB", PUR)
    T(345, 212, "merge steps (most frequent pair)", 14, "CB", BLUE)
    for i, (a, b, cnt, _) in enumerate(D2["bpe"][:5]):
        y = 232 + i * 31
        T(345, y + 14, "%d" % (i + 1), 14, "CB", GRAY)
        T(368, y + 14, "%s + %s  \u2192  %s" % (a, b, a + b), 15, "CB", TXT)
        T(520, y + 14, "%d times" % cnt, 13, "C", GRAY)
    T(650, 212, "after 5 merges", 14, "CB", BLUE)
    for i, row in enumerate(D2["bpe"][4][3]):
        toks_, n = row.split("  x")
        x = 650
        for t in toks_.split(" "): x += chip(x, 224 + i * 40, t, 13, fill=HexColor("#FDEBDD"), f="CB", h=26, pad=6) + 3
        T(x + 6, 243 + i * 40, "\u00d7%s" % n, 13, "CB", PUR)
    qa("Why did \u201cest\u201d become one piece?",
       "e+s appears 9 times (newest 6 + widest 3), then es+t 9 times. GPT-2 repeats this 50,000 times on huge text: 256 bytes + 50,000 merges + 1 special token = 50,257.")
    page()


def s_langs():
    title("Same Meaning, Three Languages"); badge("Text \u2192 Tokens", BLUE)
    bullets(["Same sentence in English, Uzbek and Russian: how many tokens does each tokenizer need?"], size=15.5)
    langs = [("English", "Tashkent is the capital of Uzbekistan."), ("Uzbek", "Toshkent - O'zbekiston poytaxti."), ("Russian", "\u0422\u0430\u0448\u043a\u0435\u043d\u0442 \u2014 \u0441\u0442\u043e\u043b\u0438\u0446\u0430 \u0423\u0437\u0431\u0435\u043a\u0438\u0441\u0442\u0430\u043d\u0430.")]
    g = [len(D1["tokenize"]["gpt2"][s][1]) for _, s in langs]; q = [len(D1["tokenize"]["qwen"][s][1]) for _, s in langs]
    base, sc = 420, 6.0
    c.setStrokeColor(LINE); c.setLineWidth(1); c.line(79, Y(base), 520, Y(base))
    for i, (nm, s) in enumerate(langs):
        x = 100 + i * 140
        for j, (v, col) in enumerate([(g[i], PUR), (q[i], DATA)]):
            c.setFillColor(col); c.rect(x + j * 46, Y(base), 40, v * sc, stroke=0, fill=1)
            c.rect(x + j * 46, Y(base) , 0, 0)
            T(x + j * 46 + 20, base - v * sc - 6, str(v), 15, "CB", TXT, "c")
        T(x + 43, base + 20, nm, 14, "CB", TXT, "c")
    chip(560, 196, "GPT-2", 14, fill=PUR, tc=white, f="CB", w=80, h=26); chip(650, 196, "Qwen2.5", 14, fill=DATA, tc=white, f="CB", w=90, h=26)
    for i, (nm, s) in enumerate(langs):
        T(560, 262 + i * 46, nm, 13, "CB", GRAY); T(560, 282 + i * 46, s, 15, "C", TXT)
    qa("Why does GPT-2 need %d tokens for the Russian sentence, Qwen only %d?" % (g[2], q[2]),
       "GPT-2\u2019s pieces were learned mostly from English text, so Cyrillic falls apart into raw bytes. More tokens = slower, costlier, and less text fits in the window.")
    page()


def s_vocab():
    title("Vocabulary Size: Bigger Is Not Free"); badge("Text \u2192 Tokens", BLUE)
    bullets(["Every token gets a row of numbers in a big table (next section). The table grows with the dictionary",
             "Both numbers below come from the real model configs"], size=15.5)
    gp, qp = D1["params"]["gpt2"], D1["params"]["qwen"]
    ge, qe = D2["sizes"]["gpt2_emb"], D2["sizes"]["qwen_emb"]
    hdr = [("model", 79), ("tokens in dictionary", 230), ("table of numbers", 470), ("share of the model", 720)]
    for h, x in hdr: T(x, 214, h, 13, "C", GRAY)
    c.setStrokeColor(LINE); c.line(79, Y(224), 881, Y(224))
    rows = [("GPT-2", "%s" % format(D1["tok_len"]["gpt2"], ","), "768 \u00d7 %s = %.1fM" % (format(50257, ","), ge / 1e6), "%.1f%% of %.1fM" % (100 * ge / gp, gp / 1e6)),
            ("Qwen2.5-0.5B", "%s" % format(D1["tok_len"]["qwen"], ","), "896 \u00d7 %s = %.1fM" % (format(151936, ","), qe / 1e6), "%.1f%% of %.1fM" % (100 * qe / qp, qp / 1e6))]
    for i, r in enumerate(rows):
        y = 250 + i * 62
        T(79, y + 24, r[0], 17, "CB", BLUE); T(230, y + 24, r[1], 17, "CB", PUR); T(470, y + 24, r[2], 16, "CB", TXT); T(720, y + 24, r[3], 17, "CB", GRN)
    T(230, 392, "(the Qwen table has 151,936 rows; 151,665 are real tokens)", 12, "C", GRAY)
    T(79, 420, "Russian sentence from the last slide: %d tokens with the small dictionary, %d with the big one." % (len(D1["tokenize"]["gpt2"]["\u0422\u0430\u0448\u043a\u0435\u043d\u0442 \u2014 \u0441\u0442\u043e\u043b\u0438\u0446\u0430 \u0423\u0437\u0431\u0435\u043a\u0438\u0441\u0442\u0430\u043d\u0430."][1]), len(D1["tokenize"]["qwen"]["\u0422\u0430\u0448\u043a\u0435\u043d\u0442 \u2014 \u0441\u0442\u043e\u043b\u0438\u0446\u0430 \u0423\u0437\u0431\u0435\u043a\u0438\u0441\u0442\u0430\u043d\u0430."][1])), 13.5, "CB", BLUE)
    qa("A bigger dictionary: good or bad?",
       "Both. Token lists get shorter (Russian: 34 \u2192 15), but the table to store and learn grows: it is already %.0f%% of Qwen2.5-0.5B." % (100 * qe / qp))
    page()


def s_special():
    title("Special Tokens: Signs, Not Words"); badge("Text \u2192 Tokens", BLUE)
    bullets(["Besides pieces of text, the dictionary holds control tokens. They are never cut into pieces"], size=15.5)
    rows = [("<|endoftext|>", "GPT-2, Qwen", "a document ends here; training texts are glued with it"),
            ("<|im_start|>", "Qwen", "a chat message starts (who speaks comes next)"),
            ("<|im_end|>", "Qwen", "a chat message ends")]
    for h, x in [("token", 79), ("in", 270), ("meaning", 390)]: T(x, 204, h, 13, "C", GRAY)
    c.setStrokeColor(LINE); c.line(79, Y(214), 881, Y(214))
    for i, (a, b, d) in enumerate(rows):
        y = 230 + i * 44
        T(79, y + 18, a, 14, "MB", PUR); T(270, y + 18, b, 14, "C", TXT); T(390, y + 18, d, 14, "C", TXT)
    T(79, 384, "How a chat looks to a Qwen chat model (simplified):", 13, "CB", BLUE)
    box(79, 392, 400, 62, fill=CARD, stroke=LINE, r=8)
    for i, ln in enumerate(["<|im_start|>user", "Hello<|im_end|>", "<|im_start|>assistant"]): T(92, 410 + i * 16, ln, 12.5, "M", TXT)
    T(500, 410, "The model then continues the text after \u201cassistant\u201d.", 13.5, "C", TXT)
    T(500, 430, "A chat is still just one long text.", 13.5, "C", TXT)
    qa("Why does a chat model need <|im_start|> and <|im_end|>?",
       "They mark who speaks and where a message ends, so a whole conversation fits into one stream of tokens.", y=466, h=58)
    page()


def s_context():
    title("Context Window"); badge("Text \u2192 Tokens", BLUE)
    bullets(["The context window is how many tokens the model can look at in one go",
             "Everything the model reads, and everything it writes, has to fit in it"], size=15.5)
    T(79, 214, "GPT-2", 14, "CB", PUR); T(79, 252, "Qwen2.5-0.5B", 14, "CB", DATA)
    cw = D1["cfg"]
    a, b = cw["gpt2"]["n_positions"], cw["qwen"]["max_position_embeddings"]
    full = 640
    c.setFillColor(PUR); c.rect(200, Y(222), full * a / b, 16, stroke=0, fill=1); T(206 + full * a / b, 218, format(a, ",") + " tokens", 14, "CB", TXT)
    c.setFillColor(DATA); c.rect(200, Y(260), full, 16, stroke=0, fill=1); T(200 + full - 6, 256, "", 12)
    T(200 + full + 8, 258, format(b, ",") + " tokens (%dx)" % (b // a), 14, "CB", TXT) if False else T(206, 282, format(b, ",") + " tokens: %d times more than GPT-2" % (b // a), 14, "CB", TXT)
    T(79, 326, "A long text slides through the window. The model sees only the last N tokens:", 14, "CB", BLUE)
    n, cell = 36, 22
    for i in range(n):
        inside = i >= n - 20
        box(79 + i * (cell + 2), 340, cell, 30, fill=PALE if inside else HexColor("#ECEEF1"), stroke=None, r=3)
    x0 = 79 + (n - 20) * (cell + 2) - 2
    box(x0, 334, 20 * (cell + 2) + 2, 42, fill=None, stroke=GRN, lw=2.6, r=6)
    T(79 + 8 * (cell + 2), 396, "older tokens: invisible to the model", 13, "C", GRAY, "c")
    T(x0 + 10 * (cell + 2), 396, "the window: the model sees only this", 13, "CB", GRN, "c")
    T(79, 432, "Our 11-token sentence fills %.1f%% of the GPT-2 window." % (100 * 11 / a), 13, "C", GRAY)
    qa("What happens when the text is longer than the window?",
       "The model sees only the last N tokens. Anything earlier is simply invisible to it.", y=466, h=58)
    page()


def s_next():
    title("Done With Tokens. Are Ids Enough?"); badge("Text \u2192 Tokens", BLUE)
    from transformers import AutoTokenizer
    tk = AutoTokenizer.from_pretrained("gpt2")
    bullets(["Text \u2192 tokens \u2192 ids is finished. But an id is only a label in a dictionary",
             "Neighbors in the dictionary have nothing in common: look at the ids around \u201c\u00b7capital\u201d"], size=15.5)
    for i, d in enumerate([3138, 3139, 3140]):
        t = tk.decode([d]); x = 150 + i * 220
        mid = d == 3139
        box(x, 214, 190, 100, fill=HexColor("#FDEBDD") if mid else CARD, stroke=ORG if mid else LINE, lw=2 if mid else 1.2, r=12)
        T(x + 95, 250, "id %d" % d, 14, "CB", PUR, "c")
        T(x + 95, 286, "\u201c" + piece(t) + "\u201d", 22, "CB", TXT, "c")
    T(480, 352, "ids are just positions in a list: no order, no meaning, no closeness", 14.5, "CB", BLUE, "c")
    T(480, 380, "Next section: every id gets its own vector of numbers (768 numbers in GPT-2) that the model can learn", 13.5, "C", GRAY, "c")
    qa("Is token 3140 close to token 3139 in meaning?",
       "No. Ids are only labels. That is why the next step turns each id into a vector, where closeness can mean something.")
    page()


if __name__ == "__main__":
    title_slide()
    s_hook1(); s_hook2(); s_map()
    divider(1, "Meet the Task", "Predict the next token")
    s_phone(); s_task(); s_llm_gpt(); s_generate(); s_bigram(); s_break()
    divider(2, "From Text to Tokens", "How a sentence becomes numbers")
    s_numbers(); s_units(); s_tokens_real(); s_bpe(); s_langs(); s_vocab(); s_special(); s_context(); s_next()
    c.save()
    print("saved", OUT)
