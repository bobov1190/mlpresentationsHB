import os, json
from reportlab.lib.colors import white
import build as B
import build4 as F
import build5 as G
import build6 as H
import build7 as S7
from build7 import TX, t_, frac

INK, BLUE, ORG, GRAY, LINE, GRN, WARM, FAINT, LBLUE = F.INK, F.BLUE, F.ORG, F.GRAY, F.LINE, F.GRN, F.WARM, F.FAINT, F.LBLUE
D3, D1, D5 = F.D3, G.D1, H.D5
OUT8 = os.path.join(S7.PARENT, "LLM_GPT_slides_full_v5.pdf")

# ---------------------------------------------------------------- small wording helpers
_fT7 = F.fT
RENAME = {"Weight tying": "Extra: weight tying", "perplexity": "extra: perplexity"}


def fT8(x, y, s, size=13, col=INK, f="C", al="l"):
    _fT7(x, y, RENAME.get(s, s), size, col, f, al)


F.fT = G.fT = H.fT = fT8


# ---------------------------------------------------------------- dividers with the data shape
SHAPE = {1: "in: text     out: a probability for every next token",
         2: "text  \u2192  ids: a list of T numbers",
         3: "ids (T)  \u2192  vectors (T \u00d7 768)",
         4: "T \u00d7 768  \u2192  T \u00d7 768: every row now knows its context",
         5: "T \u00d7 768  \u2192  T \u00d7 768: every row has thought alone",
         6: "T \u00d7 768  \u2192  T \u00d7 768, repeated N times, then 50,257 probabilities",
         7: "probabilities  \u2192  loss  \u2192  small changes of all the numbers",
         8: "same blocks, new training data"}


def divider8(num):
    F.ST["cur"] = num
    name, q, _ = F.STATIONS[num - 1]
    fT8(79, 262, "%02d" % num, 130, ORG, "CB")
    fT8(79, 332, name, 40, INK, "CB")
    fT8(79, 370, q, 17, GRAY)
    fT8(79, 404, "DATA SHAPE", 9.5, GRAY, "CB")
    fT8(79, 424, SHAPE[num], 14.5, INK, "CB")
    xs = [79 + i * (802 / 7) for i in range(8)]
    B.c.setStrokeColor(LINE); B.c.setLineWidth(1.5); B.c.line(79, B.Y(466), 881, B.Y(466))
    for i, x in enumerate(xs):
        now, done = i + 1 == num, i + 1 < num
        B.c.setStrokeColor(ORG if now else (BLUE if done else LINE)); B.c.setLineWidth(1.6)
        B.c.setFillColor(ORG if now else (BLUE if done else white))
        B.c.circle(x, B.Y(466), 9 if now else 6, stroke=1, fill=1)
        fT8(x, 494, F.SHORT[i], 11, ORG if now else GRAY, "CB" if now else "C", "c")
    F.page()


# ---------------------------------------------------------------- new: the path of one sentence
def s_journey():
    F.ST["cur"] = 0
    F.title("One sentence travels through the whole model"); F.badge("The path")
    ids = D3["posdemo"]["ids"]; cat = D3["lookup"][" cat"][1]
    cards = [("STATION 2 \u00b7 TOKENS", "text becomes ids", "\u201cThe cat sat on the\u201d \u2192 " + "  ".join(str(i) for i in ids), "T = %d numbers" % len(ids), BLUE),
             ("STATION 3 \u00b7 VECTORS", "each id becomes a vector", "\u00b7cat = (%s, \u2026) + its place" % ", ".join("%g" % v for v in cat), "%d \u00d7 768" % len(ids), BLUE),
             ("STATION 4 \u00b7 ATTENTION", "words look at each other", "each row becomes a mix of the earlier words", "%d \u00d7 768" % len(ids), ORG),
             ("STATION 5 \u00b7 FFNN", "each word thinks alone", "768 \u2192 3,072 \u2192 768 for every row", "%d \u00d7 768" % len(ids), ORG),
             ("STATION 6 \u00b7 BLOCKS", "attention + FFNN, again and again", "12 times in GPT-2, 24 times in Qwen", "%d \u00d7 768" % len(ids), GRAY),
             ("STATION 7 \u00b7 OUTPUT", "the last row becomes probabilities", "\u00b7floor 7.6%,  \u00b7bed 6.5%, \u2026", "50,257 numbers", GRN)]
    w, gap = 124, 11.6
    for i, (tag, name, ex, shape, col) in enumerate(cards):
        x = 79 + i * (w + gap); y = 124
        F.card(x, y, w, 196, col)
        fT8(x + 10, y + 28, tag, 8.5, col, "CB")
        B.para(x + 10, y + 52, name, 13.5, "CB", INK, mw=w - 18, lead=16.5)
        B.para(x + 10, y + 106, ex, 11, "C", GRAY, mw=w - 18, lead=14)
        fT8(x + 10, y + 180, shape, 14, col, "CB")
        if i < len(cards) - 1:
            B.arrow(x + w + 1, y + 98, x + w + gap - 1, y + 98, GRAY, 1.4, 5)
    B.bullets(["Only the first and the last step change the shape. In the middle it is always T \u00d7 768 in, T \u00d7 768 out.",
               "That is why one block can be repeated: GPT-2 stacks 12 of them, Qwen2.5-0.5B stacks 24.",
               "Station 1 is the task, station 8 turns this model into a chat bot. Each station gets one question and one picture."],
              y=346, size=14.5, gap=8)
    F.qa("Where are the FFNN, softmax and cross-entropy you already know?",
         "FFNN is station 5. Softmax turns the last row into probabilities (station 7). Cross-entropy measures the error and trains everything.", y=466)
    F.page()


# ---------------------------------------------------------------- station 3: simpler cosine slide
def s_learned8():
    F.title("The table is learned, so similar words end up close"); F.badge("Vectors")
    B.bullets(["The table starts as random numbers and is trained like any other parameters",
               "Similarity of two vectors = cosine of the angle between them (1 = same direction)"], size=15.5)
    pk = {w: v for w, v, _ in D3["cos_picked"]}
    rows = [(B.piece(w), pk[w]) for w in [" dog", " kitten", " car", " capital", " table"]]
    fT8(79, 206, "cosine with \u201c\u00b7cat\u201d (real GPT-2 embeddings)", 14, BLUE, "CB")
    x, y, lw, bw = 79, 214, 110, 270
    F.hbars(x, y, rows, lw, bw, 1.0, rowh=28, fs=14, fmt="{:.2f}", hl=ORG)
    ry = y + 5 * 28 + 6
    fT8(x + lw, ry + 14, "two random tokens", 14, GRAY, "C", "r")
    B.c.setFillColor(GRAY); B.c.rect(x + lw + 10, B.Y(ry + 20), bw * D3["cos_random_mean"], 20, stroke=0, fill=1)
    fT8(x + lw + 16 + bw * D3["cos_random_mean"], ry + 15, "%.2f" % D3["cos_random_mean"], 13, INK, "CB")
    r = D3["cos_random_mean"]
    above = [w for w in [" dog", " kitten", " car", " capital", " table"] if pk[w] > r]
    below = [w for w in [" dog", " kitten", " car", " capital", " table"] if pk[w] <= r]
    F.card(560, 206, 321, 150, BLUE)
    fT8(576, 238, "How to read the bars", 14.5, BLUE, "CB")
    B.para(576, 262, "The grey bar is the baseline: two random tokens already score %.2f." % r, 13, "C", INK, mw=290, lead=17)
    B.para(576, 306, "Above it: " + ", ".join("%s %.2f" % (B.piece(w), pk[w]) for w in above) + ".", 13, "C", GRN, mw=290, lead=17)
    B.para(576, 342, "At or below it: " + ", ".join("%s %.2f" % (B.piece(w), pk[w]) for w in below) + ".", 13, "C", GRAY, mw=290, lead=17)
    F.qa("Who taught the model that a cat is like a dog?",
         "Nobody wrote it down. Rows of words used in similar contexts get pulled together, because that lowers the loss.")
    F.page()



# ---------------------------------------------------------------- station 3: directions carry meaning
AN = json.load(open(os.path.join(S7.PARENT, "_work", "data_analogy2.json"), encoding="utf-8"))


def s_analogy():
    F.title("King \u2212 man + woman lands next to queen"); F.badge("Vectors")
    B.box(79, 112, 400, 282, fill=FAINT, stroke=LINE, r=4)
    xy = AN["xy"]
    sx, sy = 71, 66
    P = [(279 + x * sx, 262 - (y + 0.15) * sy) for x, y in xy]
    (kx, ky), (mx, my), (wx, wy), (qx, qy) = P
    B.c.setStrokeColor(GRAY); B.c.setLineWidth(1.1); B.c.setDash(3, 3)
    B.c.line(kx, B.Y(ky), mx, B.Y(my)); B.c.line(qx, B.Y(qy), wx, B.Y(wy))
    B.c.setDash()
    def shorten(x1, y1, x2, y2, d=10):
        L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        return x2 - (x2 - x1) * d / L, y2 - (y2 - y1) * d / L
    for (x1, y1), (x2, y2) in [((mx, my), (wx, wy)), ((kx, ky), (qx, qy))]:
        ex, ey = shorten(x1, y1, x2, y2)
        B.arrow(x1, y1, ex, ey, ORG, 2.6, 9)
    for (x, y), nm, col in [((kx, ky), "\u00b7king", BLUE), ((mx, my), "\u00b7man", BLUE), ((wx, wy), "\u00b7woman", ORG), ((qx, qy), "\u00b7queen", ORG)]:
        B.c.setFillColor(col); B.c.circle(x, B.Y(y), 6, stroke=0, fill=1)
    fT8(kx - 6, ky + 26, "\u00b7king", 14, BLUE, "CB"); fT8(mx - 4, my + 26, "\u00b7man", 14, BLUE, "CB")
    fT8(wx - 4, wy - 14, "\u00b7woman", 14, ORG, "CB"); fT8(qx - 6, qy - 14, "\u00b7queen", 14, ORG, "CB")
    fT8(279, 266, "almost the same arrow", 12, GRAY, "C", "c")
    fT8(79, 414, "Real GPT-2 vectors, flattened from 768 numbers to 2 (PCA, keeps %d%%)." % round(100 * AN["var2"]), 11.5, GRAY)
    fT8(79, 432, "In all 768 numbers the two arrows have cosine %.2f: similar, not equal." % AN["cos_arrows"], 11.5, GRAY)
    g = AN["gpt2"]; k = g[" king"]
    fT8(510, 128, "\u00b7king \u2212 \u00b7man + \u00b7woman", 16, ORG, "CB")
    B.para(510, 148, "Add and subtract the three vectors, then look for the closest token among all 50,257. The three words themselves are left out.", 12.5, "C", INK, mw=371, lead=16)
    rows = [(B.piece(w), v) for w, v in k["top"][:5]]
    F.hbars(510, 196, rows, 90, 190, 1.0, rowh=28, fs=13, fmt="{:.2f}", hl=ORG)
    fT8(510, 360, "cosine with the result", 11, GRAY)
    b = g[" bigger"]; q = AN["qwen"][" king"]; pr = g[" Paris"]
    fT8(510, 380, "Same trick: bigger \u2212 big + small \u2192 %s first (%.2f)." % (B.piece(b["top"][0][0]), b["top"][0][1]), 12, INK)
    fT8(510, 402, "Qwen2.5: king \u2212 man + woman \u2192 %s first too (%.2f)." % (B.piece(q["top"][0][0]), q["top"][0][1]), 12, INK)
    fT8(510, 424, "Not always: Paris \u2212 France + Italy puts %s only %dth." % (B.piece(pr["want"]), pr["want_rank"]), 12, GRAY)
    F.qa("Did anyone teach the model what \u201cgender\u201d is?",
         "No. It only learned to predict the next token. The man \u2192 woman direction came from how the words are used in text.", y=462)
    F.page()


# ---------------------------------------------------------------- station 4: heads only, with real counts
def s_heads8():
    F.title("Many small heads look for different things"); F.badge("Attention")
    B.bullets(["GPT-2 runs 12 small attentions in parallel. Each head has its own small W_Q, W_K, W_V (768 \u2192 64) and does the 5 steps alone",
               "Each head learns its own pattern: one finds who \u201cit\u201d is, another the previous word"], size=14.5, gap=6)
    for i in range(12):
        x = 79 + i * 67
        B.box(x, 182, 60, 30, fill=B.PALE if i % 2 == 0 else WARM, stroke=LINE, r=3); fT8(x + 30, 202, "head %d" % (i + 1), 11, INK, "CB", "c")
        B.arrow(x + 30, 214, x + 30, 232, GRAY, 1.2, 5)
    B.box(79, 234, 802, 26, fill=B.PALE, stroke=LINE, r=3); fT8(480, 252, "glue together: 12 \u00d7 64 = 768 numbers", 13.5, INK, "CB", "c")
    B.arrow(480, 262, 480, 276, GRAY, 1.4, 6)
    B.box(340, 278, 280, 28, fill=white, stroke=BLUE, lw=1.4, r=3); fT8(480, 297, "W_O: one more linear layer, 768 \u2192 768", 13, BLUE, "CB", "c")
    F.hair(322)
    a = D3["attn"]
    fT8(79, 346, "Does every head find \u201cit \u2192 cat\u201d? We checked all of them on our sentence.", 14.5, ORG, "CB")
    stats = [("144", "heads in GPT-2: 12 layers \u00d7 12 heads"),
             (str(a["heads_above_10pct"]), "heads give \u201ccat\u201d more than 10% of what \u201cit\u201d reads"),
             (str(a["heads_above_30pct"]), "heads give \u201ccat\u201d more than 30%"),
             ("%.1f%%" % (100 * a["mean_it_to_cat"]), "average share on \u201ccat\u201d over all heads")]
    for i, (big, small) in enumerate(stats):
        x = 79 + i * 205
        F.card(x, 360, 190, 84, ORG if i else BLUE)
        fT8(x + 14, 404, big, 28, ORG if i else BLUE, "CB")
        B.para(x + 14, 422, small, 11, "C", GRAY, mw=165, lead=13)
    F.qa("Why many heads and not one big one?", "Each head can learn its own pattern. Most heads do other jobs, so we need many to catch things like \u201cit \u2192 cat\u201d.", y=466)
    F.page()


# ---------------------------------------------------------------- station 6: stack (GPT-2 only) and one Qwen slide
def s_stack8():
    F.title("Stack the block N times and you have a GPT"); F.badge("The GPT Block")
    cy = 214
    def small(x, w, t, fill, stroke, col):
        B.box(x, cy - 26, w, 52, fill=fill, stroke=stroke, r=3); fT8(x + w / 2, cy + 5, t, 13.5, col, "CB", "c")
    small(79, 76, "tokens", B.PALE, LINE, INK); small(180, 116, "Embeddings", LBLUE, BLUE, BLUE)
    for k in (2, 1, 0):
        B.box(332 + 10 * k, cy - 40 - 10 * k + 20, 130, 84, fill=WARM if k == 0 else white, stroke=ORG, r=3)
    fT8(397, cy + 12, "Block", 17, ORG, "CB", "c"); fT8(397, cy + 34, "\u00d7 N", 14, ORG, "CB", "c")
    small(520, 76, "Norm", B.PALE, LINE, GRAY); small(632, 100, "LM head", WARM, ORG, ORG); small(772, 109, "probabilities", B.PALE, LINE, INK)
    for a_, b_ in [(157, 178), (298, 330), (484, 518), (598, 630), (734, 770)]:
        B.arrow(a_, cy, b_, cy, GRAY, 1.8, 7)
    for cx, t in [(117, "T ids"), (238, "T \u00d7 768"), (407, "T \u00d7 768 in, T \u00d7 768 out"), (558, "T \u00d7 768"), (682, "T \u00d7 50,257"), (826, "softmax")]:
        fT8(cx, cy + 76, t, 12, GRAY, "C", "c")
    g = G.D1["cfg"]["gpt2"]
    assert g["n_layer"] == 12 and g["n_embd"] == 768 and g["vocab_size"] == 50257 and g["n_positions"] == 1024
    tot = D3["gpt2_params"]["total"]
    fT8(79, 346, "GPT-2 small in four numbers", 14.5, BLUE, "CB")
    for i, (big, small_t) in enumerate([("12", "blocks, one after another"), ("768", "numbers per word"),
                                         ("50,257", "tokens in the dictionary"), ("1,024", "tokens of context")]):
        x = 79 + i * 205
        F.card(x, 360, 190, 76, BLUE)
        fT8(x + 14, 398, big, 26, BLUE, "CB"); fT8(x + 14, 422, small_t, 12, GRAY)
    F.qa("How many numbers does the whole GPT-2 learn?", "%s: the two tables (words and positions) plus 12 blocks of attention and FFNN." % format(tot, ","), y=458)
    F.page()


def s_qwen8():
    F.title("What Qwen changes: the same blocks, six details"); F.badge("The GPT Block")
    cfg = G.D1["cfg"]; g, q = cfg["gpt2"], cfg["qwen"]
    assert q["num_hidden_layers"] == 24 and q["hidden_size"] == 896 and q["intermediate_size"] == 4864
    assert q["num_attention_heads"] == 14 and q["num_key_value_heads"] == 2 and q["max_position_embeddings"] == 32768
    kv_g, kv_q = 2 * 12 * 64, 2 * 2 * 64
    fT8(79, 118, "", 1)
    for x, t in [(79, "PIECE"), (210, "GPT-2 small"), (440, "Qwen2.5-0.5B"), (690, "WHY IT HELPS")]:
        fT8(x, 124, t.upper() if t != "GPT-2 small" and t != "Qwen2.5-0.5B" else t, 10, GRAY if x != 210 else BLUE, "CB")
    fT8(440, 124, "Qwen2.5-0.5B", 10, ORG, "CB")
    rows = [("Size", "12 blocks, 768 wide, 124M numbers", "24 blocks, 896 wide, 494M numbers", "more blocks and width: more capacity"),
            ("Positions", "learned table, 1,024 rows", "RoPE: rotates q and k by position", "nothing to store: position is a rotation"),
            ("Normalization", "LayerNorm: center and rescale", "RMSNorm: only rescale", "simpler and a bit cheaper"),
            ("FFNN", "GELU: 768 \u2192 3,072 \u2192 768", "SwiGLU gate: 896 \u2192 4,864 \u2192 896", "the gate decides how much passes"),
            ("Attention heads", "12 query heads, 12 key/value heads", "14 query heads, 2 key/value heads (GQA)", "less memory when writing: %s vs %s numbers per token" % (format(kv_g, ","), format(kv_q, ","))),
            ("Vocabulary", "50,257 tokens, 1,024 context", "151,936 tokens, 32,768 context", "Russian sentence: 15 tokens, not 34")]
    for i, (a, b, c_, d) in enumerate(rows):
        y = 132 + i * 50; F.hair(y)
        fT8(79, y + 30, a, 14, INK, "CB")
        B.para(210, y + 22, b, 12.5, "C", INK, mw=215, lead=15)
        B.para(440, y + 22, c_, 12.5, "CB", ORG, mw=235, lead=15)
        B.para(690, y + 22, d, 12, "C", GRAY, mw=190, lead=15)
    F.hair(132 + 6 * 50)
    F.qa("Is Qwen a different idea?", "No. Same recipe: embeddings, N blocks of attention + FFNN, softmax. Only these six details differ.", y=462)
    F.page()


# ---------------------------------------------------------------- station 8: special tokens live here now
def s_template8():
    F.title("A chat is just text with special tokens"); F.badge("Assistant and Limits")
    lines = [l for l in D5["template"].split(chr(10)) if l]
    bands = [(124, 64, FAINT, "system prompt", GRAY, lines[0:2]), (188, 64, LBLUE, "your message", BLUE, lines[2:4]), (252, 34, WARM, "the model continues here", ORG, lines[4:5])]
    for y, h, fl, lb, colr, ls in bands:
        B.c.setFillColor(fl); B.c.rect(79, B.Y(y + h), 640, h, stroke=0, fill=1)
        for k, ln in enumerate(ls): fT8(91, y + 22 + k * 28, ln, 13, INK, "M")
        fT8(735, y + h / 2 + 5, lb, 13, colr, "CB")
    B.bullets(["The model sees one long list of %d tokens, not \u201croles\u201d." % D5["template_n"],
               "Besides pieces of text, the dictionary holds control tokens such as <|endoftext|> (a document ends) and <|im_start|>, <|im_end|> (a message starts, ends). They are never cut into pieces.",
               "<|im_end|> is the stop sign: generation ends when the model writes it."], y=312, size=14, gap=8)
    F.qa("Where does the \u201cchat\u201d live?", "Only in the training data: many examples in this format teach the model to continue it like an assistant.", y=466)
    F.page()


# ---------------------------------------------------------------- the deck
def build():
    G.new_canvas(OUT8)
    H.s_title2("", "From text to a chat bot: the transformer, step by step")
    H.s_agenda2()
    s_journey()
    divider8(1); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); F.s_needs()
    divider8(2); B.s_units(); B.s_bpe(); B.s_langs(); B.s_context()
    divider8(3); F.s_onehot(); F.s_lookup(); s_learned8(); s_analogy(); F.s_order(); F.s_positions()
    divider8(4); S7.s_formula7(); F.s_why(); F.s_step1(); F.s_step2(); F.s_step3(); F.s_step4(); F.s_step5(); F.s_real_attn(); s_heads8(); S7.s_recap7()
    divider8(5); G.s_ffnn_formula(); G.s_ffnn_vs_attn(); G.s_ffnn_toy(); G.s_activations()
    divider8(6); G.s_block_formula(); G.s_residual(); G.s_norm(); s_stack8(); s_qwen8()
    divider8(7); G.s_head(); G.s_train_formula(); H.s_train_step(); G.s_train_loop(); G.s_temperature(); G.s_sampling()
    divider8(8); H.s_chat_base2(); s_template8(); H.s_pipeline2(); H.s_limits2(); S7.s_formulas7()
    F.ST["cur"] = 9
    H.s_picture(); H.s_gpt_only()
    B.c.save(); print("saved", OUT8, F.ST["n"])


if __name__ == "__main__":
    build()

