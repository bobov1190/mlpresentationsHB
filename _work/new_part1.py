

# ======================================================================
#  v4: new title, formula-first attention
# ======================================================================
LBLUE = HexColor("#E3EEF7")
LGRN = HexColor("#E2F1EA")
SOFT = HexColor("#B8C1CC")
F_PARTS = [("softmax(", "sm", 0, INK), ("Q", "Q", 0, ORG), (" K", "K", 0, BLUE), ("T", "K", 1, BLUE),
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
