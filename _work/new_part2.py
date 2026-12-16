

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
        clabels(mx, 258, 60, 10.5) if False else None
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
    op(518, y0 + 68, "=")
    fT(546, y0 - 28, "scores", 13, INK, "CB"); clabels(546, y0 - 8, cw); rlabels(538, y0, ch, 13)
    mat(546, y0, TY["S"], cw=cw, ch=ch, fs=15, fill=lambda i, j: WARM if (i, j) == (1, 2) else None, bold=lambda i, j: (i, j) == (1, 2))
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
                             "Dot products of long vectors grow (typical size: d=2 \u2192 %.1f, d=64 \u2192 %.0f, d=768 \u2192 %.0f). Huge scores make softmax pick one word and learning stalls. Here d = 2, so we divide by \u221a2." % (st[2], st[64], st[768]), BLUE),
                            (489, "mask: no peeking",
                             "While training, the model reads the whole text at once. A word may look only at itself and earlier words, so every cell in the future becomes \u2212\u221e (it will get 0%).", ORG)]:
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
    fT(462, y0 - 28, "weights", 13, INK, "CB"); clabels(462, y0 - 8, 64)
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
    fT(130, y0 - 28, "weights", 13, INK, "CB"); clabels(130, y0 - 8, 60); rlabels(122, y0, ch, 13)
    mat(130, y0, W, cw=60, ch=ch, fs=14, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None)
    op(336, y0 + 66, "\u00d7")
    fT(362, y0 - 28, "V  (contents)", 13, GRN, "CB"); rlabels(354, y0, ch, 13)
    mat(362, y0, V, cw=60, ch=ch, fs=14)
    op(508, y0 + 66, "=")
    fT(534, y0 - 28, "new vectors", 13, INK, "CB")
    mat(534, y0, O, cw=72, ch=ch, fs=14, fmt="{:.2f}", fill=lambda i, j: WARM if i == 1 else None, bold=lambda i, j: i == 1)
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
        B.para(250, y + 22, b, 14, "C", INK, mw=320, lead=16.5); B.para(590, y + 22, c_, 13, "M", INK, mw=290, lead=16)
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
