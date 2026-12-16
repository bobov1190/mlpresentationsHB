import os, json, math
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
import build4 as F
B = F.B
from build4 import (INK, BLUE, ORG, GRAY, LINE, GRN, WARM, FAINT, LBLUE, LGRN, SOFT, ST, fT, mat, hair,
                    divider, card, dot, qa, page, title, badge, hbars, HERE, D3)

D1 = B.D1
D4 = json.load(open(os.path.join(HERE, "data4.json"), encoding="utf-8"))
D5 = json.load(open(os.path.join(HERE, "data5.json"), encoding="utf-8"))
PARENT = os.path.dirname(HERE)
OUT1 = os.path.join(PARENT, "LLM_GPT_slides_part1_v5.pdf")
OUT2 = os.path.join(PARENT, "LLM_GPT_slides_part2_v1.pdf")


def new_canvas(path):
    B.c = canvas.Canvas(path, pagesize=(B.W, B.H))
    B.c.setTitle("LLMs and GPT Models")
    ST["n"] = 0
    ST["cur"] = None


def runs(cx, y, size, parts, al="c"):
    """parts: (text, color, mode) with mode 0 normal, 1 subscript"""
    tot = sum(B.sw(s, "CB", size * (0.62 if m else 1)) for s, _, m in parts)
    x = cx - tot / 2 if al == "c" else cx
    for s, col, m in parts:
        sz = size * (0.62 if m else 1)
        B.T(x, y + (size * 0.2 if m else 0), s, sz, "CB", col)
        x += B.sw(s, "CB", sz)


def fmtv(v, d=0):
    return "(" + ", ".join((("%." + str(d) + "f") % q).replace("-", "\u2212") for q in v) + ")"


def num(n):
    return format(int(round(n)), ",")


# ----------------------------------------------------------------------
# New minimal title
# ----------------------------------------------------------------------
def s_title2(part, sub):
    c = B.c
    c.setFillColor(white); c.rect(0, 0, B.W, B.H, stroke=0, fill=1)
    c.setFillColor(ORG); c.rect(0, 0, 10, B.H, stroke=0, fill=1)
    c.drawImage(os.path.join(HERE, "logo.png"), 79, B.Y(98), 46, 50, mask=None)
    fT(138, 66, "Turin Polytechnic University in Tashkent", 13, BLUE, "CB")
    fT(138, 86, "Education \u00b7 Science \u00b7 Production", 10.5, GRAY)
    fT(881, 70, part, 11, ORG, "CB", "r")
    fT(79, 196, "LLMs AND GPT MODELS", 12, ORG, "CB")
    fT(79, 266, "How a machine", 40, GRAY)
    fT(79, 334, "finishes your sentence.", 58, INK, "CB")
    s = "The cat sat on the "
    fT(79, 410, s, 26, INK, "M")
    xw = 79 + B.sw(s, "M", 26)
    c.setFillColor(ORG); c.rect(xw, B.Y(410 + 5), 14, 31, stroke=0, fill=1)
    fT(xw + 24, 410, "floor", 26, SOFT, "M")
    fT(79, 440, sub, 13, GRAY)
    hair(464)
    fT(79, 486, "INSTRUCTOR", 8.5, GRAY, "CB"); fT(79, 507, "Shokhjakhon Abdufattokhov", 14, BLUE, "CB")
    fT(480, 486, "STUDENT", 8.5, GRAY, "CB"); fT(480, 507, "Bakhodir Khudoyorov", 14, BLUE, "CB")
    page()


# ----------------------------------------------------------------------
# Station 5: FFNN
# ----------------------------------------------------------------------
def s_ffnn_formula():
    title("The FFNN is the network you already know"); badge("FFNN")
    runs(480, 142, 30, [("FFNN(x) = ", INK, 0), ("W", GRN, 0), ("2", GRN, 1), (" \u00b7 ", INK, 0), ("act", ORG, 0), ("( ", INK, 0),
                        ("W", BLUE, 0), ("1", BLUE, 1), (" \u00b7 x + b", BLUE, 0), ("1", BLUE, 1), (" )", INK, 0),
                        (" + b", GRN, 0), ("2", GRN, 1)])
    cy = 300
    for x, h_, lb in [(130, 50, "x: 768 numbers"), (420, 200, "3072 numbers"), (710, 50, "output: 768 numbers")]:
        B.box(x, cy - h_ / 2, 46, h_, fill=ORG if h_ > 100 else SOFT, r=3)
        fT(x + 23, 422, lb, 12.5, GRAY, "C", "c")
    B.arrow(190, cy, 410, cy, BLUE, 2.2, 9); fT(300, cy - 12, "W1: expand \u00d74", 13.5, BLUE, "CB", "c")
    B.arrow(480, cy, 700, cy, GRN, 2.2, 9); fT(590, cy - 12, "W2: shrink back", 13.5, GRN, "CB", "c")
    fT(443, 190, "activation (GELU in GPT-2)", 13.5, ORG, "CB", "c")
    fT(480, 446, "GPT-2: W1 holds 768 \u00d7 3072 = %s numbers, W2 the same. With biases: %s per block." % (num(768 * 3072), num(D3["gpt2_params"]["mlp"])), 12, GRAY, "C", "c")
    qa("Where have you seen this before?", "In the FFNN lecture: linear layer, activation, linear layer. Only the sizes are bigger.")
    page()


def s_ffnn_vs_attn():
    title("Attention talks between words, the FFNN thinks inside one word"); badge("FFNN")
    fT(79, 122, "Attention is a meeting: every word hears its neighbours.", 15, BLUE, "CB")
    fT(79, 148, "The FFNN is homework: every word thinks alone about what it heard.", 15, ORG, "CB")
    cxs = [220, 480, 740]
    for cx, t in zip(cxs, ["The", " cat", " sat"]):
        w = B.sw(B.piece(t), "CB", 14) + 20
        B.chip(cx - w / 2, 392, B.piece(t), 14, fill=B.PALE, f="CB", h=32, pad=10)
        B.arrow(cx, 388, cx, 356, GRAY, 1.8, 7)
    B.box(130, 304, 700, 50, fill=LBLUE, stroke=BLUE, r=3)
    fT(480, 335, "Attention: words exchange information", 14.5, BLUE, "CB", "c")
    for cx in cxs:
        B.arrow(cx, 300, cx, 270, GRAY, 1.8, 7)
        B.box(cx - 75, 216, 150, 50, fill=WARM, stroke=ORG, r=3)
        fT(cx, 247, "FFNN", 15, ORG, "CB", "c")
    B.c.setStrokeColor(ORG); B.c.setLineWidth(1.2)
    B.c.line(145, B.Y(206), 815, B.Y(206))
    fT(480, 198, "the same W1 and W2 in all three boxes", 13, ORG, "CB", "c")
    qa("Does the FFNN ever look at another word?", "No. It reads one vector at a time. All mixing between words happens in attention.")
    page()


def toy_ffnn():
    x = np.array([1., 2.]); W1 = np.array([[1, -1], [1, 1], [-1, 1]], float); W2 = np.array([[1, 0, 2], [0, 1, -1]], float)
    a = W1 @ x; h = np.maximum(a, 0); o = W2 @ h
    return x, W1, W2, a, h, o


def s_ffnn_toy():
    title("The FFNN on a tiny example: expand, activate, shrink"); badge("FFNN")
    x, W1, W2, a, h, o = toy_ffnn()
    col = lambda v: [[q] for q in v]
    fT(100, 148, "W1", 13, BLUE, "CB"); mat(100, 158, W1.tolist(), cw=44, ch=34, fs=14)
    op_y = 158 + 51 + 7
    fT(214, op_y, "\u00d7", 22, GRAY, "C", "c")
    fT(250, 148, "x", 13, INK, "CB"); mat(232, 175, col(x), cw=44, ch=34, fs=14)
    fT(306, op_y, "=", 22, GRAY, "C", "c")
    fT(342, 148, "W1 \u00b7 x", 13, INK, "CB"); mat(320, 158, col(a), cw=44, ch=34, fs=14, fill=lambda i, j: WARM if a[i] < 0 else None)
    B.arrow(380, 209, 450, 209, ORG, 2, 8); fT(415, 198, "ReLU", 13.5, ORG, "CB", "c")
    fT(494, 148, "h", 13, ORG, "CB"); mat(472, 158, col(h), cw=44, ch=34, fs=14, bold=lambda i, j: True)
    fT(100, 288, "W2", 13, GRN, "CB"); mat(100, 298, W2.tolist(), cw=44, ch=34, fs=14)
    fT(250, 349, "\u00d7", 22, GRAY, "C", "c")
    fT(292, 288, "h", 13, ORG, "CB"); mat(270, 298, col(h), cw=44, ch=34, fs=14, bold=lambda i, j: True)
    fT(342, 349, "=", 22, GRAY, "C", "c")
    fT(386, 288, "output", 13, INK, "CB"); mat(364, 315, col(o), cw=44, ch=34, fs=14, bold=lambda i, j: True)
    steps = [("1  Expand", "W1 turns 2 numbers into 3: %s." % fmtv(a), BLUE),
             ("2  Activate", "ReLU sets every negative number to 0: %s." % fmtv(h), ORG),
             ("3  Shrink", "W2 turns 3 numbers back into 2: %s." % fmtv(o), GRN)]
    for i, (hd, body, cl) in enumerate(steps):
        y = 150 + i * 92
        card(590, y, 291, 78, cl)
        fT(604, y + 30, hd, 15, cl, "CB"); B.para(604, y + 52, body, 13, "C", INK, mw=264, lead=16)
    fT(79, 440, "Biases are left out to keep the numbers small. A real FFNN does exactly this with 768 \u2192 3072 \u2192 768.", 12.5, GRAY)
    qa("Why must there be an activation between W1 and W2?", "Without it W2 \u00b7 (W1 \u00b7 x) is one linear map again. The activation is what makes the layer able to learn more.")
    page()


def gelu(x): return 0.5 * x * (1 + math.tanh(math.sqrt(2 / math.pi) * (x + 0.044715 * x ** 3)))
def silu(x): return x / (1 + math.exp(-x))
def relu(x): return max(0.0, x)


def plot(x0, y0, w, h, xr, yr, funcs):
    c = B.c
    B.box(x0, y0, w, h, fill=white, stroke=LINE, r=3)
    sx = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w
    sy = lambda v: y0 + h - (v - yr[0]) / (yr[1] - yr[0]) * h
    c.setStrokeColor(LINE); c.setLineWidth(1)
    c.line(sx(xr[0]), B.Y(sy(0)), sx(xr[1]), B.Y(sy(0))); c.line(sx(0), B.Y(sy(yr[0])), sx(0), B.Y(sy(yr[1])))
    for f, colr, lw in funcs:
        p = c.beginPath()
        for i, xv in enumerate(np.linspace(xr[0], xr[1], 140)):
            (p.moveTo if i == 0 else p.lineTo)(sx(xv), B.Y(sy(f(xv))))
        c.setStrokeColor(colr); c.setLineWidth(lw); c.drawPath(p, stroke=1, fill=0)


def s_activations():
    title("Activation: GPT-2 uses GELU, Qwen uses a gated SwiGLU"); badge("FFNN")
    plot(79, 126, 360, 250, (-4, 4), (-1, 4), [(relu, SOFT, 2.6), (gelu, BLUE, 2.6), (silu, ORG, 2.6)])
    fT(79, 398, "ReLU", 13, GRAY, "CB"); fT(150, 398, "GELU", 13, BLUE, "CB"); fT(225, 398, "SiLU", 13, ORG, "CB")
    fT(79, 418, "x from \u22124 to 4. Left of 0 the curves differ.", 11.5, GRAY)
    card(480, 126, 401, 172, BLUE)
    fT(496, 158, "GPT-2: GELU", 15, BLUE, "CB")
    B.para(496, 178, "A smooth ReLU. Small negative numbers are not cut to zero, a little of them leaks through.", 13, "C", INK, mw=370, lead=16)
    xs = [-1, 0, 1, 2]
    rows = [[("%g" % v).replace("-", "\u2212") for v in xs], [("%g" % relu(v)) for v in xs], [("%.2f" % gelu(v)).replace("-", "\u2212") for v in xs]]
    for i, lb in enumerate(["x", "ReLU", "GELU"]):
        fT(566, 220 + i * 24 + 17, lb, 12.5, GRAY, "CB", "r")
    mat(574, 220, rows, cw=60, ch=24, fs=13, fill=lambda i, j: LBLUE if i == 2 else None)
    card(480, 310, 401, 112, ORG)
    fT(496, 342, "Qwen: SwiGLU", 15, ORG, "CB")
    fT(496, 362, "W_down \u00b7 ( SiLU(W_gate \u00b7 x)  \u00d7  (W_up \u00b7 x) )", 13, INK, "MB")
    B.para(496, 384, "Two branches: one carries the content, the other (through SiLU) is a gate that decides how much passes. They are multiplied. 896 \u2192 4,864 \u2192 896, three matrices.", 12, "C", GRAY, mw=370, lead=14)
    qa("Which part is new compared with your FFNN lecture?", "Only the gate. The rest is linear layer, activation, linear layer.")
    page()


def stack_bar(x, y, w, parts, h=46):
    tot = sum(v for v, _ in parts); cx = x
    for v, colr in parts:
        ww = w * v / tot
        B.c.setFillColor(colr); B.c.rect(cx, B.Y(y + h), ww, h, stroke=0, fill=1)
        if ww > 60: fT(cx + ww / 2, y + h / 2 + 5.5, "%d%%" % round(100 * v / tot), 16, white, "CB", "c")
        cx += ww


def s_params():
    title("The FFNN holds most of the numbers in a block"); badge("FFNN")
    g, q = D3["gpt2_params"], D3["qwen_params"]
    for i, (name, d, base) in enumerate([("GPT-2 small, one block: %s numbers" % num(g["block"]), g, 130), ("Qwen2.5-0.5B, one block: %s numbers" % num(q["block"]), q, 246)]):
        fT(79, base, name, 14.5, INK, "CB")
        stack_bar(79, base + 12, 802, [(d["attn"], BLUE), (d["mlp"], ORG)])
        tot = d["attn"] + d["mlp"]
        fT(79, base + 78, "attention  %s" % num(d["attn"]), 13, BLUE, "CB")
        fT(881, base + 78, "FFNN  %s" % num(d["mlp"]), 13, ORG, "CB", "r")
    B.bullets(["In both models most of the learned numbers of a block sit in the FFNN, not in attention",
               "One hypothesis from research (not a proven fact): the FFNN works like a memory where facts are stored"], y=372, size=14.5, gap=6)
    qa("Why is the FFNN share even bigger in Qwen?", "Qwen shares key and value heads (GQA), so its attention is small, and its FFNN is wider (4,864) with three matrices.")
    page()


# ----------------------------------------------------------------------
# Station 6: The GPT block
# ----------------------------------------------------------------------
def s_block_formula():
    title("One GPT block is two short lines"); badge("The GPT Block")
    runs(480, 150, 30, [("x  =  x + ", INK, 0), ("Attention", BLUE, 0), ("( ", INK, 0), ("Norm", GRAY, 0), ("(x) )", INK, 0)])
    runs(480, 198, 30, [("x  =  x + ", INK, 0), ("FFNN", ORG, 0), ("( ", INK, 0), ("Norm", GRAY, 0), ("(x) )", INK, 0)])
    fT(480, 234, "Here x is the table of vectors, one row per word. The block returns a table of the same shape.", 14, GRAY, "C", "c")
    items = [("Norm", "Rescale the numbers so they stay in a healthy range.", "like: tuning an instrument", GRAY),
             ("Attention", "Words exchange information (station 4).", "like: a meeting", BLUE),
             ("FFNN", "Each word thinks on its own (station 5).", "like: homework", ORG),
             ("x +", "Add the result to the input instead of replacing it.", "like: editing a draft", GRN)]
    for i, (hd, body, like, colr) in enumerate(items):
        x, y, w, h = 79 + i * 204, 262, 190, 150
        card(x, y, w, h, colr)
        dot(x + 24, y + 34, 13, colr, str(i + 1)); fT(x + 46, y + 40, hd, 16, colr, "CB")
        B.para(x + 14, y + 72, body, 13.5, "C", INK, mw=w - 26, lead=17)
        B.para(x + 14, y + 128, like, 12, "C", GRAY, mw=w - 26, lead=15)
    qa("What goes in and what comes out of one block?", "A T \u00d7 768 table goes in, a table of the same shape comes out. That is why blocks can be stacked.")
    page()


def s_residual():
    title("Residual: add the change, keep the original"); badge("The GPT Block")
    c = B.c; y = 250
    B.chip(79, y - 16, "x", 15, fill=B.PALE, f="CB", h=32, pad=14)
    c.setStrokeColor(GRAY); c.setLineWidth(2); c.line(118, B.Y(y), 188, B.Y(y))
    B.box(190, y - 28, 150, 56, fill=LBLUE, stroke=BLUE, r=3)
    fT(265, y + 5, "Norm + Attention", 13.5, BLUE, "CB", "c")
    B.arrow(340, y, 394, y, GRAY, 2, 8)
    dot(412, y, 16, ORG, "+")
    B.arrow(428, y, 470, y, GRAY, 2, 8)
    fT(478, y + 5, "new x", 14, INK, "CB")
    c.setStrokeColor(ORG); c.setLineWidth(2.2)
    c.line(150, B.Y(y), 150, B.Y(y - 90)); c.line(150, B.Y(y - 90), 412, B.Y(y - 90))
    B.arrow(412, y - 90, 412, y - 18, ORG, 2.2, 8)
    fT(281, y - 100, "the original x goes around the layer", 13, ORG, "CB", "c")
    x0 = np.array([1.0, 2.0]); f = np.array([0.3, -0.5])
    fT(600, 170, "input  x", 13, GRAY, "CB"); fT(881, 170, fmtv(x0, 1), 15, INK, "MB", "r")
    fT(600, 200, "layer output", 13, GRAY, "CB"); fT(881, 200, fmtv(f, 1), 15, INK, "MB", "r")
    hair(214, 600, 881)
    fT(600, 240, "replace", 13, GRAY, "CB"); fT(881, 240, fmtv(f, 1), 15, GRAY, "MB", "r")
    fT(600, 258, "x is gone", 12, GRAY)
    fT(600, 292, "add", 13, GRN, "CB"); fT(881, 292, fmtv(x0 + f, 1), 15, GRN, "MB", "r")
    fT(600, 310, "x is kept, plus a small edit", 12, GRN)
    B.bullets(["Every block writes only a small correction on top of what is already there",
               "Gradients also flow straight through the +, so 12 or even 100 blocks can still be trained"], y=352, size=14.5, gap=6)
    qa("Why not simply replace x by the layer output?", "Then each layer could destroy what earlier layers built. With adding, a layer only has to learn the change.")
    page()


def s_norm():
    title("Normalization keeps the numbers in a stable range"); badge("The GPT Block")
    x = np.array([2., 4., 6.]); mu, sd = x.mean(), x.std()
    ln = (x - mu) / sd; rms = math.sqrt((x ** 2).mean()); rn = x / rms
    fT(79, 134, "Input vector", 13.5, INK, "CB"); mat(79, 144, [list(x)], cw=56, ch=32, fs=15)
    fT(300, 166, "Both layers fix the scale of the numbers. After that a learned scale is applied.", 13.5, GRAY)
    for k, (hd, colr, l1, l2, res, note, mk) in enumerate([
            ("LayerNorm  (GPT-2)", BLUE, "mean = %g,  std = %.2f" % (mu, sd), "(x \u2212 mean) / std", ln, "centered at 0, spread 1", True),
            ("RMSNorm  (Qwen)", ORG, "rms = \u221a((4+16+36)/3) = %.2f" % rms, "x / rms", rn, "only rescaled, no mean step: simpler and a bit cheaper", False)]):
        xx = 79 + k * 410
        card(xx, 206, 392, 200, colr)
        fT(xx + 16, 238, hd, 16, colr, "CB")
        fT(xx + 16, 264, l1, 13.5, INK, "MB"); fT(xx + 16, 286, l2, 13.5, GRAY, "MB")
        mat(xx + 16, 304, [list(res)], cw=72, ch=34, fs=15, fmt="{:.2f}", fill=lambda i, j: LBLUE)
        B.para(xx + 16, 366, note, 12.5, "C", GRAY, mw=360, lead=15)
    qa("Why normalize at all?", "Numbers grow and shrink from layer to layer. Without a fixed scale, training of deep stacks becomes unstable.")
    page()


def s_stack():
    title("Stack the block N times and you have a GPT"); badge("The GPT Block")
    c = B.c; cy = 214
    def small(x, w, t, fill, stroke, col):
        B.box(x, cy - 26, w, 52, fill=fill, stroke=stroke, r=3); fT(x + w / 2, cy + 5, t, 13.5, col, "CB", "c")
    small(79, 76, "tokens", B.PALE, LINE, INK); small(180, 116, "Embeddings", LBLUE, BLUE, BLUE)
    for k in (2, 1, 0):
        B.box(332 + 10 * k, cy - 40 - 10 * k + 20, 130, 84, fill=WARM if k == 0 else white, stroke=ORG, r=3)
    fT(397, cy + 12, "Block", 17, ORG, "CB", "c"); fT(397, cy + 34, "\u00d7 N", 14, ORG, "CB", "c")
    small(520, 76, "Norm", B.PALE, LINE, GRAY); small(632, 100, "LM head", WARM, ORG, ORG); small(772, 109, "probabilities", B.PALE, LINE, INK)
    for a, b in [(157, 178), (298, 330), (484, 518), (598, 630), (734, 770)]:
        B.arrow(a, cy, b, cy, GRAY, 1.8, 7)
    for cx, t in [(117, "T ids"), (238, "T \u00d7 768"), (407, "T \u00d7 768 in, T \u00d7 768 out"), (558, "T \u00d7 768"), (682, "T \u00d7 50,257"), (826, "softmax")]:
        fT(cx, cy + 76, t, 12, GRAY, "C", "c")
    cfg = D1["cfg"]; g, q = cfg["gpt2"], cfg["qwen"]
    heads = ["", "blocks", "width", "heads (q / kv)", "FFNN width", "vocabulary", "context"]
    xs = [79, 190, 270, 360, 500, 620, 770]
    rows = [("GPT-2 small", "12", "768", "12 / 12", "3,072", "50,257", "1,024"),
            ("Qwen2.5-0.5B", "24", "896", "14 / 2", "4,864", "151,936", "32,768")]
    assert g["n_layer"] == 12 and g["n_embd"] == 768 and q["num_hidden_layers"] == 24 and q["hidden_size"] == 896
    assert q["intermediate_size"] == 4864 and q["max_position_embeddings"] == 32768 and q["num_key_value_heads"] == 2
    for xx, h in zip(xs, heads): fT(xx, 350, h.upper(), 9.5, GRAY, "CB")
    for i, r in enumerate(rows):
        yy = 360 + i * 32; hair(yy)
        for j, (xx, v) in enumerate(zip(xs, r)): fT(xx, yy + 22, v, 14.5, INK if j else BLUE, "CB" if j == 0 else "C")
    hair(424)
    qa("What do early and late blocks do?", "Studies often find early layers handle local patterns and later ones more abstract features, but this is an observation, not a rule.", y=450)
    page()


def s_count():
    title("Count it: 124,439,808 numbers in GPT-2 small"); badge("The GPT Block")
    g, q = D3["gpt2_params"], D3["qwen_params"]; tot = D1["params"]
    gw = 50257 * 768; assert gw == g["wte"] and 1024 * 768 == g["wpe"] and g["block"] == g["attn"] + g["mlp"] + 3072
    grows = [("Token embeddings", "50,257 \u00d7 768", g["wte"]), ("Position embeddings", "1,024 \u00d7 768", g["wpe"]),
             ("One block", "attention %s + FFNN %s + norms 3,072" % (num(g["attn"]), num(g["mlp"])), g["block"]),
             ("12 blocks", "12 \u00d7 %s" % num(g["block"]), 12 * g["block"]), ("Final norm", "768 scale + 768 shift", 1536),
             ("Output layer", "reuses the token embedding table", 0)]
    gt = g["wte"] + g["wpe"] + 12 * g["block"] + 1536; assert gt == tot["gpt2"]
    qe = 151936 * 896; assert q["block"] == q["attn"] + q["mlp"] + 1792
    qrows = [("Token embeddings", "151,936 \u00d7 896", qe), ("Position table", "none: RoPE has no learned table", 0),
             ("One block", "attention %s + FFNN %s + norms 1,792" % (num(q["attn"]), num(q["mlp"])), q["block"]),
             ("24 blocks", "24 \u00d7 %s" % num(q["block"]), 24 * q["block"]), ("Final norm", "896 scale", 896),
             ("Output layer", "reuses the token embedding table", 0)]
    qt = qe + 24 * q["block"] + 896; assert qt == tot["qwen"]
    for k, (hd, colr, rows, total, emb) in enumerate([("GPT-2 small", BLUE, grows, gt, g["wte"]), ("Qwen2.5-0.5B", ORG, qrows, qt, qe)]):
        x0 = 79 + k * 416; w = 386
        fT(x0, 128, hd, 16, colr, "CB")
        for i, (lb, ex, v) in enumerate(rows):
            y = 138 + i * 44; hair(y, x0, x0 + w)
            fT(x0, y + 19, lb, 14, INK, "CB"); fT(x0, y + 36, ex, 11, GRAY)
            fT(x0 + w, y + 24, num(v) if v else "0", 14, INK, "CB", "r")
        y = 138 + 6 * 44; hair(y, x0, x0 + w)
        fT(x0, y + 26, "Total", 15, colr, "CB"); fT(x0 + w, y + 26, num(total), 15, colr, "CB", "r")
    fT(79, 456, "Both totals match the real models, counted with PyTorch. The embedding table is %d%% of GPT-2 and %d%% of Qwen." % (round(100 * g["wte"] / gt), round(100 * qe / qt)), 12.5, GRAY)
    page()


# ----------------------------------------------------------------------
# Station 7: Output and training
# ----------------------------------------------------------------------
def s_head():
    title("The last layer is softmax regression with 50,257 classes"); badge("Output and Training")
    runs(480, 132, 28, [("p  =  softmax( ", INK, 0), ("h", ORG, 0), (" \u00b7 ", INK, 0), ("W", BLUE, 0), (" )", INK, 0)])
    x = 79
    for t, w, fill, st_, colr in [("h: 768 numbers", 150, B.PALE, LINE, ORG), ("\u00d7 W: 768 \u00d7 50,257", 190, LBLUE, BLUE, BLUE),
                                  ("50,257 logits", 130, B.PALE, LINE, INK), ("softmax", 90, B.PALE, LINE, INK), ("50,257 probabilities", 170, WARM, ORG, ORG)]:
        B.box(x, 152, w, 38, fill=fill, stroke=st_, r=3); fT(x + w / 2, 176, t, 13.5, colr, "CB", "c")
        if x + w < 870: B.arrow(x + w + 2, 171, x + w + 16, 171, GRAY, 1.6, 6)
        x += w + 18
    fT(79, 222, "The digit classifier had 10 classes. Here the classes are tokens: same layer, same softmax.", 14, INK)
    lg = D4["logits"][:6]; tp = D1["topk"]["gpt2"]["The cat sat on the"][:6]
    assert [a for a, _ in lg] == [a for a, _ in tp]
    fT(205, 256, "TOKEN", 9.5, GRAY, "CB", "r"); fT(335, 256, "LOGIT", 9.5, GRAY, "CB", "r"); fT(365, 256, "PROBABILITY", 9.5, GRAY, "CB")
    for i, ((t, l), (_, p)) in enumerate(zip(lg, tp)):
        y = 262 + i * 26; hair(y)
        fT(205, y + 18, B.piece(t), 14, INK, "MB", "r"); fT(335, y + 18, ("%.2f" % l).replace("-", "\u2212"), 14, GRAY, "M", "r")
        B.c.setFillColor(BLUE if i else ORG); B.c.rect(365, B.Y(y + 21), 200 * p / 0.08, 16, stroke=0, fill=1)
        fT(365 + 200 * p / 0.08 + 8, y + 18, "%.1f%%" % (100 * p), 13, INK, "CB")
    fT(79, 434, "The average logit over all 50,257 tokens is %s. Only the differences between logits matter." % ("%.1f" % D4["logit_mean"]).replace("-", "\u2212"), 12.5, GRAY)
    card(640, 250, 241, 168, ORG)
    fT(656, 282, "Weight tying", 15, ORG, "CB")
    B.para(656, 304, "The output matrix W is the token-embedding table turned around. The same numbers read a token in and score tokens out.", 13, "C", INK, mw=212, lead=16.5)
    fT(656, 396, "Saves %.1fM numbers in GPT-2." % (D3["gpt2_params"]["wte"] / 1e6), 13, ORG, "CB")
    qa("Why are the logits near \u221280 and not like percentages?", "Logits are raw scores. Softmax compares them with each other and turns the differences into percentages.", y=462)
    page()


def s_temperature():
    title("Temperature sharpens or flattens the distribution"); badge("Output and Training")
    runs(480, 140, 28, [("softmax( logits / ", INK, 0), ("T", ORG, 0), (" )", INK, 0)])
    for i, (k, nm, colr) in enumerate([("T0.5", "T = 0.5   sharper", BLUE), ("T1.0", "T = 1.0   normal", INK), ("T2.0", "T = 2.0   flatter", ORG)]):
        d = D4[k]; x = 79 + i * 274
        card(x, 166, 254, 268, colr)
        fT(x + 14, 200, nm, 15, colr, "CB")
        rows = [(B.piece(t), p * 100) for t, p in d["top"][:4]]
        hbars(x + 14, 214, rows, 64, 100, 26, rowh=30, col=colr, fs=13, fmt="{:.1f}%")
        fT(x + 14, 356, "tokens needed to cover 90%:", 12, GRAY)
        fT(x + 14, 396, num(d["n90"]), 30, colr, "CB")
    qa("What happens at T \u2192 0 and at a very large T?", "T \u2192 0 always picks the top token (greedy). A very large T is close to random tokens.")
    page()


def s_sampling():
    title("Choosing the next token: greedy, random, top-k, top-p"); badge("Output and Training")
    gq = D1["gen"]["qwen"]["The cat sat on the"].replace("\n", " ")
    top1 = D1["topk"]["gpt2"]["The cat sat on the"][0]
    cards = [("Greedy", BLUE, "Always take the top token. Repeatable, but it can loop. Qwen on our prompt:", "The cat sat on the" + gq),
             ("Random sampling", ORG, "Draw a token following the probabilities. Run it twice and you get different text. GPT-2 gives %s only %.1f%%, so most draws are something else." % (B.piece(top1[0]), 100 * top1[1]), None),
             ("Top-k", INK, "Keep only the k most likely tokens, renormalize, then draw. k = 50 is a common choice.", None),
             ("Top-p", GRN, "Keep the smallest set of tokens whose probabilities add up to p. Common choice: p = 0.9.", None)]
    for i, (hd, colr, body, ex) in enumerate(cards):
        x, y = 79 + (i % 2) * 410, 122 + (i // 2) * 160
        card(x, y, 392, 146, colr)
        fT(x + 16, y + 34, hd, 16, colr, "CB")
        yy = B.para(x + 16, y + 56, body, 13, "C", INK, mw=360, lead=16.5)
        if ex: B.para(x + 16, yy + 6, ex, 11.5, "M", GRAY, mw=360, lead=14.5)
        t6 = D1["topk"]["gpt2"]["The cat sat on the"]
        if hd == "Top-k":
            fT(x + 16, yy + 20, "GPT-2, k = 3: the first three stay, the rest is dropped", 12, GRAY)
            cx_ = x + 16
            for j, (t, p) in enumerate(t6[:4]):
                cx_ += B.chip(cx_, yy + 30, "%s %.1f%%" % (B.piece(t), 100 * p), 12, fill=LBLUE if j < 3 else FAINT, tc=INK if j < 3 else SOFT, h=24, pad=7) + 5
        if hd == "Top-p":
            cum = np.cumsum([p for _, p in t6[:3]])
            fT(x + 16, yy + 20, "GPT-2, p = 0.15: stop when the running total passes 15%", 12, GRAY)
            fT(x + 16, yy + 40, "  \u2192  ".join("%s %.1f%%" % (B.piece(t), 100 * c_) for (t, _), c_ in zip(t6[:3], cum)) + "   stop", 12.5, INK, "CB")
    qa("Why not always use greedy?", "Greedy is repeatable but dull and can loop, as Qwen did here. A little randomness gives more natural text.", y=462)
    page()


def s_train_formula():
    title("Training needs no labels: the text is its own answer sheet"); badge("Output and Training")
    runs(480, 140, 26, [("loss  =  \u2212ln( ", INK, 0), ("p of the correct next token", ORG, 0), (" )", INK, 0)])
    rows = D4["loss_gpt2_good"]["rows"]; seq = [r[0] for r in rows]
    fT(300, 176, "MODEL SEES", 9.5, GRAY, "CB", "r"); fT(330, 176, "TARGET", 9.5, GRAY, "CB"); fT(470, 176, "P(TARGET)", 9.5, GRAY, "CB", "r"); fT(490, 176, "LOSS", 9.5, GRAY, "CB")
    for i, (t, p, l) in enumerate(rows):
        y = 182 + i * 32; hair(y)
        ctx = "".join(seq[:i]) or "<|endoftext|>"
        if len(ctx) > 24: ctx = "\u2026" + ctx[-22:]
        fT(300, y + 22, ctx, 13, GRAY, "M", "r")
        B.chip(330, y + 5, B.piece(t), 13, fill=WARM, h=22, pad=7)
        fT(470, y + 22, "%.4f" % p, 13, INK, "M", "r")
        B.c.setFillColor(ORG if l > 5 else BLUE); B.c.rect(490, B.Y(y + 24), 14 * l, 16, stroke=0, fill=1)
        fT(490 + 14 * l + 6, y + 22, "%.2f" % l, 13, INK, "CB")
    d = D4["loss_gpt2_good"]
    card(690, 176, 191, 232, ORG)
    fT(704, 208, "mean loss", 12, GRAY, "CB"); fT(704, 240, "%.2f" % d["mean"], 30, ORG, "CB")
    fT(704, 270, "perplexity", 12, GRAY, "CB"); fT(704, 302, "%.1f" % d["ppl"], 30, ORG, "CB")
    B.para(704, 330, "e^loss. Like guessing among about %.1f equally likely tokens at every step." % d["ppl"], 12, "C", INK, mw=165, lead=15)
    qa("Why is the loss for \u201ccat\u201d so high (%.1f)?" % rows[1][2], "After \u201cThe\u201d GPT-2 gave \u201ccat\u201d only about 0.01%%. A surprise is punished: loss = \u2212ln %.4f." % rows[1][1], y=462)
    page()


def s_loss_compare():
    title("Cross-entropy tells normal text from nonsense"); badge("Output and Training")
    good, bad, qw = D4["loss_gpt2_good"], D4["loss_gpt2_shuffled"], D4["loss_qwen_good"]
    s1 = "".join(r[0] for r in good["rows"]); s2 = "".join(r[0] for r in bad["rows"])
    fT(79, 136, "normal:", 13, GRAY, "CB"); fT(150, 136, "The" + s1[3:] if False else "The cat sat on the mat.", 14, INK, "MB")
    fT(79, 162, "shuffled:", 13, GRAY, "CB"); fT(150, 162, s2, 14, INK, "MB")
    fT(345, 206, "MEAN LOSS  (lower is better)", 9.5, GRAY, "CB"); fT(881, 206, "PERPLEXITY", 9.5, GRAY, "CB", "r")
    items = [("random guess, 50,257 tokens", math.log(50257), 50257, SOFT), ("GPT-2, shuffled words", bad["mean"], bad["ppl"], ORG),
             ("GPT-2, normal sentence", good["mean"], good["ppl"], BLUE), ("Qwen, normal sentence", qw["mean"], qw["ppl"], BLUE)]
    for i, (lb, l, pp, colr) in enumerate(items):
        y = 216 + i * 44
        fT(330, y + 22, lb, 14, INK, "C", "r")
        B.c.setFillColor(colr); B.c.rect(345, B.Y(y + 30), 34 * l, 24, stroke=0, fill=1)
        fT(345 + 34 * l + 8, y + 22, "%.2f" % l, 14, INK, "CB")
        fT(881, y + 22, num(pp) if pp > 1000 else "%.1f" % pp, 14, INK, "CB", "r")
    fT(79, 408, "Perplexity = e^loss. Qwen's number covers 6 predictions (no start token) and a different tokenizer, so compare numbers within one model.", 12, GRAY)
    fT(79, 428, "This is the same cross-entropy as in the digit classifier. Only the number of classes changed: 10 \u2192 50,257.", 12, GRAY)
    qa("Is a lower loss always better?", "On the training text, yes. But we also check on texts the model never saw, otherwise it could just memorize.", y=456)
    page()


def s_train_loop():
    title("Training is the loop you already know"); badge("Output and Training")
    items = [("Forward", "Run the text through the model. Get probabilities at every position.", BLUE), ("Loss", "Cross-entropy between those probabilities and the real next tokens.", ORG),
             ("Backward", "Backpropagation: how much did every number add to the loss?", GRN), ("Update", "AdamW nudges every number a little to lower the loss.", INK)]
    for i, (hd, body, colr) in enumerate(items):
        x = 79 + i * 208
        card(x, 124, 176, 128, colr)
        dot(x + 22, 158, 12, colr, str(i + 1)); fT(x + 42, 164, hd, 15, colr, "CB")
        B.para(x + 14, 194, body, 12.5, "C", INK, mw=150, lead=15.5)
        if i < 3: B.arrow(x + 178, 188, x + 206, 188, GRAY, 1.8, 7)
    B.c.setStrokeColor(GRAY); B.c.setLineWidth(1.5)
    B.c.line(791, B.Y(254), 791, B.Y(270)); B.c.line(791, B.Y(270), 167, B.Y(270))
    B.arrow(167, 270, 167, 255, GRAY, 1.5, 7)
    fT(479, 288, "repeat for many steps over a lot of text", 12.5, GRAY, "C", "c")
    fT(79, 328, "Teacher forcing: all positions are trained in one pass", 15, INK, "CB")
    toks = ["The", " cat", " sat", " on", " the"]; nxt = [" cat", " sat", " on", " the", " mat"]
    fT(79, 366, "input", 12, GRAY, "CB"); fT(79, 412, "target", 12, GRAY, "CB")
    for i, (a, b) in enumerate(zip(toks, nxt)):
        x = 140 + i * 76
        B.chip(x, 350, B.piece(a), 13, fill=B.PALE, h=26, pad=9)
        B.arrow(x + 24, 380, x + 24, 396, ORG, 1.6, 6)
        B.chip(x, 398, B.piece(b), 13, fill=WARM, h=26, pad=9)
    B.para(560, 358, "5 predictions come from one forward pass. The causal mask hides the future: at \u201csat\u201d the model cannot peek at \u201con\u201d. The model always gets the true words, not its own guesses.", 13, "C", INK, mw=321, lead=17)
    qa("What is different from your earlier lectures?", "Nothing in the recipe: model, loss, optimizer. The model is bigger and the data is text.", y=450)
    page()


# ----------------------------------------------------------------------
# Station 8: Assistant and limits
# ----------------------------------------------------------------------
def clean(s):
    return s.replace("\n", " ")


def s_base_vs_chat():
    title("A base model continues text, a chat model answers"); badge("Assistant and Limits")
    fT(79, 124, "Prompt:  " + D5["question"], 14.5, INK, "CB")
    cols = [("Base model", "plain prompt", BLUE, D5["base_raw"]), ("Base model", "inside the chat template", GRAY, D5["base_on_template"]),
            ("Instruct model", "inside the chat template", ORG, D5["instruct_chat"])]
    for i, (hd, sub, colr, out) in enumerate(cols):
        x = 79 + i * 274
        card(x, 138, 254, 158, colr)
        fT(x + 14, 170, hd, 15, colr, "CB"); fT(x + 14, 188, sub, 11.5, GRAY)
        B.para(x + 14, 214, clean(out), 12, "M", INK, mw=228, lead=15)
    fT(79, 324, "Prompt 2:  " + D5["q2"], 14, INK, "CB")
    fT(79, 350, "base", 12, BLUE, "CB"); B.para(150, 350, clean(D5["base_q2"]), 12, "M", INK, mw=730, lead=15)
    fT(79, 378, "instruct", 12, ORG, "CB"); B.para(150, 378, clean(D5["instruct_q2"]), 12, "M", INK, mw=730, lead=15)
    B.para(79, 424, "Honest note: this small base model already answers correctly. The visible differences are format and stopping. Only the instruct model ends with its own stop sign, <|im_end|>.", 13, "C", GRAY, mw=802, lead=16)
    qa("Is the instruct model a different architecture?", "No. Same blocks, same shapes. It is the base model trained further on chat-style examples.", y=462)
    page()


def s_template():
    title("A chat is just text with special tokens"); badge("Assistant and Limits")
    pcs = D5["template_pieces"]; i_end = pcs.index("<|im_end|>")
    x, y = 79, 130
    for i, p in enumerate(pcs):
        t = "\\n" if p == "\n" else p.replace(" ", "\u00b7")
        grp = 0 if i <= 20 else (1 if i <= 33 else 2)
        w = B.sw(t, "M", 11.5) + 14
        if x + w > 881: x, y = 79, y + 34
        B.chip(x, y, t, 11.5, fill=[FAINT, LBLUE, WARM][grp], stroke=ORG if p.startswith("<|") else None, tc=ORG if p.startswith("<|") else INK, pad=7, h=24, f="M")
        x += w + 5
    ly = y + 52
    for k, (lb, fl) in enumerate([("system prompt", FAINT), ("user message", LBLUE), ("the model starts writing here", WARM)]):
        xx = 79 + k * 230
        B.box(xx, ly - 12, 16, 16, fill=fl, r=2); fT(xx + 24, ly, lb, 12.5, GRAY)
    B.bullets(["The model never sees \u201croles\u201d, only one list of %d tokens. It continues the list after \u201cassistant\u201d." % len(pcs),
               "<|im_start|> and <|im_end|> are ordinary ids in the vocabulary. Generation stops when the model itself writes <|im_end|>.",
               "The system prompt (%d tokens here) is paid for from the context window in every request." % (i_end - 3)], y=ly + 34, size=14, gap=6)
    by = ly + 90
    B.box(79, by, 802, 108, fill=HexColor("#F4F8FB"), stroke=LINE, r=3)
    fT(93, by + 20, "WHAT THE MODEL READS, LINE BREAKS INCLUDED", 9, ORG, "CB")
    for k, ln in enumerate([l for l in D5["template"].split(chr(10)) if l]):
        fT(93, by + 40 + k * 15, ln, 11.5, INK, "M")
    qa("Where does the \u201cchat\u201d live?", "Only in the data: the model is trained on many examples in this format and learns to continue it like an assistant.", y=462)
    page()


def s_pipeline():
    title("From GPT to assistant: three training stages"); badge("Assistant and Limits")
    items = [("Pre-training", BLUE, "Huge amounts of plain text", "cross-entropy on the next token", "Continues text. Knows language and many facts."),
             ("Supervised fine-tuning", ORG, "Example conversations: question \u2192 good answer, written by people", "the same cross-entropy, only the data changed", "Follows the chat format, answers, stops."),
             ("Preference tuning", GRN, "Pairs of answers where people say which one is better", "a preference signal (RLHF, DPO and similar)", "More helpful, polite and safer answers.")]
    for i, (hd, colr, data, loss, res) in enumerate(items):
        x = 79 + i * 279
        card(x, 124, 244, 262, colr)
        dot(x + 22, 160, 12, colr, str(i + 1)); fT(x + 42, 166, hd, 15, colr, "CB")
        for j, (lb, tx) in enumerate([("DATA", data), ("LOSS", loss), ("RESULT", res)]):
            fT(x + 16, 206 + j * 58, lb, 9.5, GRAY, "CB"); B.para(x + 16, 222 + j * 58, tx, 13, "C", INK, mw=214, lead=16)
        if i < 2: B.arrow(x + 246, 255, x + 277, 255, GRAY, 2, 8)
    fT(79, 412, "Qwen2.5-0.5B-Instruct, the model we used, is the base model after the later stages.", 13.5, INK)
    qa("Which stage uses the most data?", "Pre-training, by far. The later stages use much smaller, carefully chosen data.", y=440)
    page()


def s_kv():
    title("The KV cache: do not recompute the past"); badge("Assistant and Limits")
    n = 5; cell = 30
    for k, (gx, hd, nm) in enumerate([(100, "without cache: 15 computations", "nc"), (320, "with cache: 5 computed, 10 reused", "c")]):
        fT(gx, 132, hd, 13, INK, "CB")
        for s in range(n):
            for j in range(n):
                if j > s: continue
                new = (nm == "nc") or (j == s)
                B.c.setFillColor(ORG if new else LBLUE); B.c.rect(gx + j * cell, B.Y(150 + s * cell + cell - 2), cell - 2, cell - 2, stroke=0, fill=1)
        for s in range(n): fT(gx - 8, 150 + s * cell + 20, "step %d" % (s + 1), 10, GRAY, "C", "r")
    fT(100, 322, "Each square: keys and values of one token, in one step.", 12, GRAY)
    B.box(100, 340, 14, 14, fill=ORG, r=2); fT(120, 352, "computed", 12, GRAY)
    B.box(210, 340, 14, 14, fill=LBLUE, r=2); fT(230, 352, "taken from the cache", 12, GRAY)
    fT(100, 392, "For 1,000 tokens: %s computations without cache, %s with it." % (num(1000 * 1001 / 2), num(1000)), 13, INK, "CB")
    g_tok = 12 * 2 * 12 * 64; q_tok = 24 * 2 * 2 * 64; full = 24 * 2 * 14 * 64
    ctx = 32768; byte = 2
    card(520, 124, 361, 290, ORG)
    fT(536, 156, "What the cache costs in memory", 15, ORG, "CB")
    lines = [("per token, all layers:", None), ("GPT-2   12 \u00d7 2 \u00d7 12 \u00d7 64 = %s" % num(g_tok), "M"), ("Qwen    24 \u00d7 2 \u00d7 2 \u00d7 64 = %s" % num(q_tok), "M")]
    yy = 184
    for t, f in lines:
        fT(536, yy, t, 13 if f else 12.5, INK if f else GRAY, f or "C"); yy += 22
    B.para(536, yy + 8, "Qwen at its full %s-token context, in 16-bit numbers:" % num(ctx), 12.5, "C", GRAY, mw=330, lead=15)
    fT(536, yy + 52, "%s \u00d7 %s \u00d7 2 bytes \u2248 %d MB" % (num(q_tok), num(ctx), round(q_tok * ctx * byte / 1e6)), 13.5, ORG, "MB")
    B.para(536, yy + 82, "Without GQA (14 key/value heads) it would be 7 times more: about %.1f GB." % (full * ctx * byte / 1e9), 12.5, "C", INK, mw=330, lead=15)
    B.para(536, yy + 126, "The parameters themselves: %s \u00d7 2 bytes \u2248 %d MB." % (num(D1["params"]["qwen"]), round(D1["params"]["qwen"] * 2 / 1e6)), 12.5, "C", GRAY, mw=330, lead=15)
    qa("Why does a long chat get slower and more expensive?", "The cache grows with every token, and each new token must look at all of it.", y=440)
    page()


def s_limits():
    title("Where it breaks: the model predicts text, not truth"); badge("Assistant and Limits")
    tr = D4["traps"]
    notes = {" strawberry": "one token: the letters are invisible", " 9.11": "numbers get chopped into pieces", " 12345678": "each tokenizer cuts digits differently"}
    for r, k in enumerate([" strawberry", " 9.11", " 12345678"]):
        y = 126 + r * 100
        fT(79, y + 14, k.strip(), 15, INK, "CB"); fT(79 + B.sw(k.strip(), "CB", 15) + 12, y + 14, notes[k], 12, GRAY)
        for j, (nm, key) in enumerate([("GPT-2", "gpt2"), ("Qwen", "qwen")]):
            fT(79, y + 44 + j * 28, nm, 11.5, GRAY, "CB")
            x = 130
            for t in tr[k][key]:
                x += B.chip(x, y + 28 + j * 28, B.piece(t), 12.5, fill=LBLUE if j == 0 else WARM, h=24, pad=7) + 4
    gen = D1["gen"]["gpt2"]["The capital of Uzbekistan is"].replace("\n", " ")
    cards = [("Hallucination", ORG, "Training rewards likely text, not true text. GPT-2 continued \u201cThe capital of Uzbekistan is\u201d with \u201c%s\u201d." % gen.strip()),
             ("Frozen, biased knowledge", BLUE, "The model knows only its training text, with its gaps and biases. Newer events are missing."),
             ("Limited memory", GRN, "Text outside the context window is simply not seen: 1,024 tokens for GPT-2.")]
    for i, (hd, colr, body) in enumerate(cards):
        y = 122 + i * 108
        card(520, y, 361, 96, colr)
        fT(536, y + 28, hd, 14.5, colr, "CB"); B.para(536, y + 48, body, 12.5, "C", INK, mw=330, lead=15.5)
    qa("Why can a model fail at counting letters yet write a poem?", "It sees tokens, not letters, and it is trained to continue text plausibly, not to compute.", y=452)
    page()


def s_final():
    title("The whole path, and what you already knew"); badge("Assistant and Limits")
    fT(79, 128, "STATION", 9.5, GRAY, "CB"); fT(250, 128, "WHAT HAPPENS", 9.5, GRAY, "CB"); fT(700, 128, "YOU ALREADY KNEW", 9.5, GRAY, "CB")
    rows = [("The Task", "Predict a probability for the next token, one token at a time", "softmax"),
            ("Tokens", "Text becomes pieces (BPE) and then ids", ""),
            ("Vectors", "An id picks a row of a learned table, positions are added", "linear layer"),
            ("Attention", "softmax( Q K^T / \u221ad + mask ) V mixes context into each word", "softmax"),
            ("FFNN", "768 \u2192 3,072 \u2192 768 on every word separately", "FFNN"),
            ("The GPT Block", "x + Attention(Norm x), then x + FFNN(Norm x), N times", "FFNN"),
            ("Training", "Cross-entropy on the next token, gradient descent (AdamW)", "cross-entropy, GD"),
            ("Assistant", "Chat template, then fine-tuning on answers and preferences", "cross-entropy")]
    for i, (nm, tx, kn) in enumerate(rows):
        y = 134 + i * 36; hair(y)
        dot(92, y + 19, 10, ORG if kn else BLUE, str(i + 1)); fT(114, y + 24, nm, 14.5, INK, "CB")
        fT(250, y + 24, tx, 13, INK); fT(700, y + 24, kn, 13, GRN, "CB")
    hair(134 + 8 * 36)
    qa("What do you take home?", "A GPT is a stack of pieces you already know, trained to guess the next token.", y=466)
    page()


# ----------------------------------------------------------------------
def build_part1():
    new_canvas(OUT1)
    s_title2("PART 1", "Tokens, vectors, attention and the network inside every word")
    F.s_agenda()
    divider(1); B.s_phone(); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); F.s_needs()
    divider(2); B.s_numbers(); B.s_units(); B.s_bpe(); B.s_langs(); B.s_vocab(); B.s_special(); B.s_context(); B.s_next()
    divider(3); F.s_onehot(); F.s_lookup(); F.s_learned(); F.s_order(); F.s_positions(); F.s_input()
    divider(4); F.s_formula(); F.s_why(); F.s_step1(); F.s_step2(); F.s_step3(); F.s_step4(); F.s_step5(); F.s_real_attn(); F.s_heads_gqa(); F.s_recap()
    divider(5); s_ffnn_formula(); s_ffnn_vs_attn(); s_ffnn_toy(); s_activations(); s_params()
    B.c.save(); print("saved", OUT1, ST["n"])


def build_part2():
    new_canvas(OUT2)
    s_title2("PART 2", "The GPT block, training, and how a chat bot is made")
    F.s_agenda()
    divider(6); s_block_formula(); s_residual(); s_norm(); s_stack(); s_count()
    divider(7); s_head(); s_temperature(); s_sampling(); s_train_formula(); s_loss_compare(); s_train_loop()
    divider(8); s_base_vs_chat(); s_template(); s_pipeline(); s_kv(); s_limits(); s_final()
    B.c.save(); print("saved", OUT2, ST["n"])


if __name__ == "__main__":
    build_part1()
    build_part2()
