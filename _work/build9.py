import os, json, math
from reportlab.lib.colors import white
import build8 as M

B, F, G, H, S7 = M.B, M.F, M.G, M.H, M.S7
fT = M.fT8
INK, BLUE, ORG, GRAY, LINE, GRN, WARM, FAINT, LBLUE = M.INK, M.BLUE, M.ORG, M.GRAY, M.LINE, M.GRN, M.WARM, M.FAINT, M.LBLUE
D3, TY, TK = F.D3, F.TY, F.TK
D2 = B.D2
D6 = json.load(open(os.path.join(S7.PARENT, "_work", "data6.json"), encoding="utf-8"))
OUT9 = os.path.join(S7.PARENT, "LLM_GPT_slides_full_v7.pdf")


def vdots(cx, y):
    B.c.setFillColor(GRAY)
    for k in range(3):
        B.c.circle(cx, B.Y(y + k * 6), 1.7, stroke=0, fill=1)


def s_params_count():
    F.title("Count the parameters of GPT-2 small: 124 million"); F.badge("The GPT Block")
    B.bullets(["Parameters are the tables that training changes. By now we have met every one of them",
               "They are the same for every text. Data (vectors, attention shares, probabilities) is new each time and is not counted here"],
              size=14.5, gap=6)
    gp = D3["gpt2_params"]
    rows = [("Word table (one row per token)", "50,257 \u00d7 768", "38.6M", "station 3"),
            ("Position table (one row per place)", "1,024 \u00d7 768", "0.79M", "station 3"),
            ("Attention: W_Q, W_K, W_V, W_O  (per block)", "4 tables", "2.36M", "station 4"),
            ("FFNN: W1 and W2  (per block)", "2 tables", "4.72M", "station 5"),
            ("Norm scale and shift  (per block)", "4 vectors of 768", "3,072", "station 6")]
    assert gp["wte"] == 38597376 and gp["wpe"] == 786432 and gp["attn"] == 2362368 and gp["mlp"] == 4722432
    assert gp["block"] == gp["attn"] + gp["mlp"] + 3072
    assert gp["total"] == gp["wte"] + gp["wpe"] + 12 * gp["block"] + 1536
    y0 = 214
    for x, t, al in [(79, "PARAMETERS IN GPT-2 SMALL", "l"), (470, "SHAPE", "l"), (740, "NUMBERS", "r"), (790, "WHERE", "l")]:
        fT(x, y0 - 8, t, 9.5, GRAY, "CB", al)
    for i, (a, b, c_, d) in enumerate(rows):
        y = y0 + i * 30; F.hair(y)
        fT(79, y + 20, a, 14, INK); fT(470, y + 20, b, 13, GRAY); fT(740, y + 20, c_, 14, BLUE, "CB", "r"); fT(790, y + 20, d, 12.5, GRAY)
    y = y0 + 5 * 30; F.hair(y)
    B.c.setFillColor(WARM); B.c.rect(79, B.Y(y + 32), 802, 32, stroke=0, fill=1)
    fT(88, y + 21, "All of GPT-2 small: 12 blocks + both tables + the last norm", 14, INK, "CB")
    fT(740, y + 21, format(gp["total"], ","), 14.5, ORG, "CB", "r")
    B.para(79, 418, "Every parameter starts as a random number. Station 7 shows the one rule that changes all of them: lower the loss on real text.", 14, "C", INK, mw=802, lead=18)
    F.qa("Is the position table something special?", "No. It is a parameter like all the others: it starts random and training changes it.", y=470)
    F.page()


def s_two_kinds():
    F.title("Two kinds of numbers: data and parameters"); F.badge("The path")
    B.bullets(["Everything in the model is numbers. They come in two kinds, and we keep the two words apart in every slide",
               "Data is computed anew for every text. Parameters are learned once and are the same for every text"], size=14.5, gap=6)
    cols = [(79, "DATA", "changes with every text", ORG,
             ["ids of the pieces", "vectors of the words (T \u00d7 768)", "attention shares: \u201cit\u201d reads \u201ccat\u201d 4.6%", "probabilities of the next word"],
             "Nobody trains these. The model computes them while it reads."),
            (489, "PARAMETERS", "learned, then fixed", BLUE,
             ["word table: 50,257 \u00d7 768", "position table: 1,024 \u00d7 768", "W_Q, W_K, W_V, W_O in every attention", "W1, W2 in every FFNN"],
             "Training changes these. GPT-2 small has 124,439,808 of them.")]
    for x, h, sub, col, items, foot in cols:
        F.card(x, 204, 392, 196, col)
        fT(x + 14, 232, h, 16, col, "CB"); fT(x + 14 + B.sw(h, "CB", 16) + 10, 232, sub, 12.5, GRAY)
        for i, t in enumerate(items):
            fT(x + 14, 262 + i * 24, "\u2022  " + t, 13.5, INK)
        B.para(x + 14, 372, foot, 12.5, "C", GRAY, mw=364, lead=15)
    B.para(79, 424, "Quick test: change the sentence. Do the numbers change? Yes \u2192 data. No \u2192 parameters.", 14, "CB", INK, mw=802, lead=18)
    F.qa("Is \u201cit reads cat 4.6%\u201d a parameter?", "No. It is data: a measurement on one sentence. A parameter is something like W_Q.", y=470)
    F.page()


def s_ids():
    F.title("Each piece has a number: its place in the dictionary"); F.badge("Text \u2192 tokens")
    B.bullets(["Station 1 cut the text into pieces. The dictionary is a numbered list of all pieces",
               "The id of a piece is simply its place in that list. So text becomes a list of ids"], size=15)
    pcs, ids = D2["pieces"], D2["ids"]
    y = 206; x = 79
    fT(79, y - 8, "PIECES, AND THEIR IDS", 9.5, GRAY, "CB")
    for i, t in enumerate(pcs):
        w = B.sw(B.piece(t), "CB", 14) + 20
        B.chip(x, y, B.piece(t), 14, fill=B.PALE if i % 2 == 0 else WARM, f="CB", h=32, pad=10)
        cx = x + w / 2
        B.arrow(cx, y + 38, cx, y + 58, GRAY, 1.2, 5)
        fT(cx, y + 78, str(ids[i]), 13, INK, "MB", "c")
        x += w + 6
    fT(79, y + 112, "\u201cTashkent is the capital of Uzbekistan.\u201d: %d pieces, %d ids (real GPT-2)" % (len(pcs), len(ids)), 13, GRAY)
    cards = [("The dictionary", "A list with 50,257 places. Place %d holds the piece %s." % (ids[6], B.piece(pcs[6])), BLUE),
             ("Where 50,257 comes from", "256 single bytes, plus 50,000 pieces glued by BPE, plus 1 end-of-text token.", BLUE),
             ("What comes next", "An id is only a label. Station 3 turns it into a vector: id %d picks row %d of the word table." % (ids[6], ids[6]), ORG)]
    for i, (h, body, col) in enumerate(cards):
        x = 79 + i * 276
        F.card(x, 340, 250, 112, col)
        fT(x + 14, 370, h, 15, col, "CB"); B.para(x + 14, 392, body, 13, "C", INK, mw=222, lead=16)
    F.qa("Does an id mean anything?", "No. It is just a place in the list. Meaning has to come from the vector that station 3 attaches to it.", y=468)
    F.page()


def s_order9():
    F.title("Same words, other order: the vectors are the same"); F.badge("Vectors")
    B.bullets(["Attention compares vectors with vectors. It never reads where a word stands, only its vector",
               "And a word has one vector wherever it stands. Take two sentences with the same three words"], size=15)
    W = D6["words"]
    vec = {"dog": W["3290"], "bites": W["26081"], "man": W["582"]}
    for x0, tag, order in [(79, "A", ["dog", "bites", "man"]), (500, "B", ["man", "bites", "dog"])]:
        fT(x0, 214, tag, 15, ORG, "CB")
        x = x0 + 22
        for i, w in enumerate(order):
            x += B.chip(x, 198, "\u00b7" + w, 15, fill=B.PALE if w != "bites" else WARM, f="CB", h=30, pad=10) + 6
        y0 = 244
        for i, w in enumerate(order):
            fT(x0 + 86, y0 + i * 30 + 20, "\u00b7" + w, 13, INK, "CB", "r")
        F.mat(x0 + 96, y0, [vec[w] for w in order], cw=70, ch=30, fs=13, fmt="{:.3f}",
              fill=lambda i, j, o=order: WARM if o[i] == "dog" else None, bold=lambda i, j, o=order: o[i] == "dog")
        fT(x0 + 96, y0 + 112, "first 3 of 768 numbers per row", 11.5, GRAY)
    F.card(79, 372, 802, 62, ORG)
    B.para(95, 402, "The rows of \u00b7dog are the same in A and in B. The first row of A is the last row of B. Nothing inside a vector says \u201cI am first\u201d.", 14, "CB", INK, mw=770, lead=18)
    fT(79, 452, "(With the causal mask a little order leaks through, but not enough to rely on.)", 11.5, GRAY)
    F.qa("What does the model need?", "A number inside each vector that says where the word stands. That is the next slide.", y=472)
    F.page()


def s_pos1():
    F.title("The place in the text gets its own table, like the words"); F.badge("Vectors")
    B.bullets(["Station 2 gave each token an id. Its place in the text is a second number: 0, 1, 2, \u2026",
               "GPT-2 keeps a second table with 1,024 rows, one row per place. Row k is the position vector of place k"], size=15)
    p = D3["posdemo"]
    wl = ["%s  %d" % (B.piece(p["pieces"][i]), p["ids"][i]) for i in range(3)]
    for x, head, sub, labels, data, col in [
            (79, "Word table", "50,257 rows. The id picks the row", wl, p["tok"], BLUE),
            (500, "Position table", "1,024 rows. The place picks the row", ["place 0", "place 1", "place 2"], p["pos"], ORG)]:
        fT(x, 214, head, 15, col, "CB"); fT(x, 232, sub, 12, GRAY)
        y0 = 246
        for i, lb in enumerate(labels):
            fT(x + 100, y0 + i * 30 + 20, lb, 12.5, INK, "MB", "r")
        F.mat(x + 110, y0, data, cw=60, ch=30, fs=13, fmt="{:.2f}")
        vdots(x + 110 + 90, y0 + 98)
        fT(x + 110, y0 + 128, "first 3 of 768 numbers per row", 11.5, GRAY)
    F.card(79, 392, 802, 52, BLUE)
    B.para(95, 422, "Both are parameters: they start as random numbers and are trained (station 7). The position table is not built by hand.", 14, "C", INK, mw=770, lead=18)
    F.qa("Why can GPT-2 read only 1,024 tokens?", "The position table has 1,024 rows. There is no row for place 1,024. This is the context window of station 2.", y=468)
    F.page()


def s_pos2():
    F.title("Add the two rows: the vector now says what and where"); F.badge("Vectors")
    B.bullets(["Add the word row and the position row number by number: 768 additions per word",
               "The result is the input of the first block. It still has 768 numbers per word, so nothing after this changes shape"], size=14.5, gap=6)
    p = D3["posdemo"]; y0 = 214
    for i in range(3):
        fT(150, y0 + i * 30 + 20, B.piece(p["pieces"][i]), 13, INK, "CB", "r")
    for x, d, h, fl in [(160, p["tok"], "word row", None), (384, p["pos"], "position row", None), (612, p["sum"], "input to the block", WARM)]:
        fT(x, y0 - 8, h, 12, GRAY, "CB")
        F.mat(x, y0, d, cw=52, ch=30, fs=13, fmt="{:.2f}", fill=(lambda i, j, f_=fl: f_) if fl else None)
    fT(160 + 52 * 3 + 32, y0 + 52, "+", 24, GRAY, "C", "c"); fT(384 + 52 * 3 + 36, y0 + 52, "=", 24, GRAY, "C", "c")
    wn, pn = D6["norm_wte_the_cat"], D6["norm_wpe_1_10"]
    cards = [("Why add, and not glue side by side?", "Gluing would make every vector 1,536 long and double all later tables. Adding keeps 768. A long vector has room for both signals, and training teaches the model to read each one.", BLUE),
             ("Does one signal drown the other?", "No. Both rows have a similar size. Real GPT-2: word rows have length about %d, position rows about %d (places 1 to 10)." % (round((wn[0] + wn[1]) / 2), round(pn)), ORG)]
    for i, (h, body, col) in enumerate(cards):
        x = 79 + i * 410
        F.card(x, 334, 392, 100, col)
        fT(x + 14, 362, h, 14.5, col, "CB"); B.para(x + 14, 384, body, 12.5, "C", INK, mw=364, lead=16)
    fT(79, 452, "Qwen adds nothing here. It uses RoPE instead (see the appendix).", 12.5, GRAY)
    F.qa("After adding places, are \u201cdog bites man\u201d and \u201cman bites dog\u201d still the same?", "No. \u00b7dog at place 0 and \u00b7dog at place 2 now give different input vectors.", y=472)
    F.page()


def s_pos3():
    F.title("Nobody wrote the position table: training shaped it"); F.badge("Vectors")
    B.bullets(["At the start every row is random noise. The table is trained like all parameters: nudged so that the next token gets a higher probability",
               "Did it learn anything? Compare the position vectors of real GPT-2 with a random start"], size=14.5, gap=6)
    av = D6["avg"]
    rows = [("random start", abs(D6["rand_adj"])), ("1 place apart", av["1"]), ("5 places apart", av["5"]),
            ("20 places apart", av["20"]), ("100 places apart", av["100"]), ("500 places apart", av["500"])]
    fT(79, 214, "average cosine between two position vectors", 13.5, BLUE, "CB")
    F.hbars(79, 224, rows, 140, 250, 1.0, rowh=30, fs=13.5, fmt="{:.2f}")
    F.card(530, 206, 351, 196, BLUE)
    fT(546, 238, "What this shows", 14.5, BLUE, "CB")
    B.para(546, 262, "Nobody told the table that place 5 is next to place 6. It started as noise. Lowering the loss on real text pulled the rows of nearby places together, and far places stay different. So the model gets a smooth ruler, not just 1,024 labels.", 13, "C", INK, mw=322, lead=17)
    fT(79, 424, "All rows share one common direction, so every value is raised. The drop with distance is what matters.", 11.5, GRAY)
    F.qa("How is the position table trained?", "Like the word table: it starts random, and each training step nudges the rows that were used, so the next token gets more probability.", y=462)
    F.page()


def s_step1_9():
    F.title("Step 1. Each word makes a question, a label, a content"); F.badge_step(1)
    F.mini_formula({"Q", "K", "V"})
    X = TY["X"]
    info = [("Query  Q", "what I am looking for", "like the question you ask in a library", ORG, TY["Wq"], TY["Q"], "W_Q"),
            ("Key  K", "what I offer, my label", "like the label on a book", BLUE, TY["Wk"], TY["K"], "W_K"),
            ("Value  V", "what I give if I am chosen", "like the content of the book", GRN, TY["Wv"], TY["V"], "W_V")]
    xx, wx, rx, ch = 215, 345, 475, 26
    hi = lambda i, j: WARM if i == 1 else None
    for k, (h, b1, b2, col, Wm, R, wn) in enumerate(info):
        y = 128 + k * 90
        fT(79, y + 30, h, 16, col, "CB"); fT(79, y + 50, "", 11, GRAY)
        for i in range(3):
            fT(xx - 6, y + i * ch + ch / 2 + 4.7, TK[i], 12, INK, "CB", "r")
            fT(rx + 92 + 8, y + i * ch + ch / 2 + 4.7, TK[i], 12, INK, "CB", "l")
        F.mat(xx, y, X, cw=46, ch=ch, fs=14, fill=hi, bold=lambda i, j: i == 1)
        F.op(326, y + 47, "\u00d7")
        F.mat(wx, y + 13, Wm, cw=46, ch=ch, fs=14)
        fT(wx + 46, y + 13 + 52 + 14, wn, 12, col, "CB", "c")
        F.op(456, y + 47, "=")
        F.mat(rx, y, R, cw=46, ch=ch, fs=14, fill=hi, bold=lambda i, j: i == 1)
        fT(640, y + 34, b1, 14, INK, "CB"); fT(640, y + 56, b2, 12.5, GRAY)
    fT(xx + 46, 120, "x: word vectors", 11, GRAY, "CB", "c"); fT(wx + 46, 120, "parameters", 11, GRAY, "CB", "c"); fT(rx + 46, 120, "result", 11, GRAY, "CB", "c")
    B.para(79, 408, "x is the table of word vectors from station 3. Here 3 words with 2 numbers each. In GPT-2 it is T \u00d7 768: word row plus position row.", 13, "C", INK, mw=802, lead=17)
    B.para(79, 444, "W_Q, W_K, W_V are parameters: tables that start random and are trained. In a real head W is 768 \u00d7 64, so q, k, v have 64 numbers per word.", 13, "C", GRAY, mw=802, lead=17)
    F.qa("Why three different W and not one vector?", "So a word can ask for one thing, wear another label and hand over a third. All three are learned.", y=478)
    F.page()


def s_rope():
    F.title("Extra \u00b7 RoPE: position as a rotation (Qwen)"); F.badge("The GPT Block")
    B.bullets(["Qwen adds no position vector. It turns q and k by an angle that grows with the place",
               "Then the score q \u00b7 k depends only on how far apart two words are"], size=15)
    cx, cy, r = 150, 420, 160
    B.c.setStrokeColor(LINE); B.c.setLineWidth(1.2); B.c.setDash(3, 3)
    B.c.arc(cx - r, B.Y(cy) - r, cx + r, B.Y(cy) + r, 0, 90); B.c.setDash()
    for m in range(4):
        a = math.radians(30 * m)
        ex, ey = cx + r * math.cos(a), cy - r * math.sin(a)
        B.arrow(cx, cy, cx + (r - 8) * math.cos(a), cy - (r - 8) * math.sin(a), BLUE if m == 0 else ORG, 2.6, 9)
        lx = ex + (6 if m < 3 else -34); ly = ey + (4 if m < 3 else -10)
        fT(lx, ly, "place %d" % m, 12.5, BLUE if m == 0 else ORG, "CB")
    fT(cx + 62, cy - 10, "30\u00b0 per place", 11.5, GRAY)
    fT(500, 218, "Score between two words (q and k both start as the same vector)", 13, BLUE, "CB")
    rows = [("same place", 1.0)] + [("%d place%s apart" % (d, "" if d == 1 else "s"), round(math.cos(math.radians(30 * d)), 2)) for d in (1, 2, 3)]
    F.hbars(500, 232, rows, 130, 200, 1.0, rowh=30, fs=13.5, fmt="{:.2f}")
    B.para(500, 376, "Move both words ten places to the right: the score does not change. The model learns \u201chow far back\u201d, not \u201cwhich place\u201d.", 13, "C", INK, mw=381, lead=17)
    fT(500, 430, "Real RoPE turns many pairs of numbers by different angles, in every attention layer.", 11.5, GRAY)
    F.qa("Where is the position table in Qwen?", "There is none. The place lives in the rotation of q and k.", y=472)
    F.page()


def s_gqa():
    F.title("Extra \u00b7 GQA: query heads share keys and values (Qwen)"); F.badge("The GPT Block")
    B.bullets(["When the model writes text, it keeps K and V of all earlier words so it need not recompute them. That memory is called the cache",
               "Fewer key/value heads means a smaller cache. Every query head keeps its own question"], size=14.5, gap=6)
    fT(79, 216, "Qwen2.5-0.5B: 14 query heads, 2 key/value heads", 13, ORG, "CB")
    for i in range(14):
        x = 79 + i * 30
        B.box(x, 226, 26, 22, fill=WARM, stroke=ORG, r=3)
        B.arrow(x + 13, 250, x + 13, 288, GRAY, 1, 4)
    for k in range(2):
        x = 79 + k * 210
        B.box(x, 290, 206, 30, fill=LBLUE, stroke=BLUE, r=3); fT(x + 103, 310, "K, V head %d" % (k + 1), 12.5, BLUE, "CB", "c")
    fT(79, 352, "GPT-2: 12 query heads, 12 key/value heads", 13, GRAY, "CB")
    for i in range(12):
        x = 79 + i * 30
        B.box(x, 362, 26, 22, fill=WARM, stroke=ORG, r=3)
        B.arrow(x + 13, 386, x + 13, 400, GRAY, 1, 4)
        B.box(x, 402, 26, 22, fill=LBLUE, stroke=BLUE, r=3)
    F.card(540, 214, 341, 212, BLUE)
    fT(556, 246, "Cache per token, per layer", 14.5, BLUE, "CB")
    fT(556, 282, "GPT-2", 13, GRAY, "CB"); fT(556, 304, "12 \u00d7 64 \u00d7 2 = 1,536 numbers", 15, INK, "MB")
    fT(556, 340, "Qwen2.5-0.5B", 13, ORG, "CB"); fT(556, 362, "2 \u00d7 64 \u00d7 2 = 256 numbers", 15, ORG, "MB")
    B.para(556, 392, "64 numbers per head, times 2 for K and V. Qwen keeps 6 times less.", 12.5, "C", GRAY, mw=312, lead=16)
    F.qa("Do the 14 heads still look for different things?", "Yes. Each has its own query. Only the keys and values, what is offered, are shared by 7 heads.", y=468)
    F.page()


def build():
    G.new_canvas(OUT9)
    H.s_title2("", "From text to a chat bot: the transformer, step by step")
    H.s_agenda2()
    M.s_journey(); s_two_kinds()
    M.divider8(1); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); F.s_needs()
    M.divider8(2); B.s_units(); B.s_bpe(); s_ids(); B.s_langs(); B.s_context()
    M.divider8(3); F.s_onehot(); F.s_lookup(); M.s_learned8(); M.s_analogy(); s_order9(); s_pos1(); s_pos2(); s_pos3()
    M.divider8(4); S7.s_formula7(); F.s_why(); s_step1_9(); F.s_step2(); F.s_step3(); F.s_step4(); F.s_step5(); F.s_real_attn(); M.s_heads8(); S7.s_recap7()
    M.divider8(5); G.s_ffnn_formula(); G.s_ffnn_vs_attn(); G.s_ffnn_toy(); G.s_activations()
    M.divider8(6); G.s_block_formula(); G.s_residual(); G.s_norm(); M.s_stack8(); s_params_count(); M.s_qwen8(); s_rope(); s_gqa()
    M.divider8(7); G.s_head(); G.s_train_formula(); H.s_train_step(); G.s_train_loop(); G.s_temperature(); G.s_sampling()
    M.divider8(8); H.s_chat_base2(); M.s_template8(); H.s_pipeline2(); H.s_limits2(); S7.s_formulas7()
    F.ST["cur"] = 9
    H.s_picture(); H.s_gpt_only()
    B.c.save(); print("saved", OUT9, F.ST["n"])


if __name__ == "__main__":
    build()

