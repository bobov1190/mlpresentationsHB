import os
W = os.path.dirname(os.path.abspath(__file__))

def rd(f):
    with open(os.path.join(W, f), encoding="utf-8", newline="") as h:
        return h.read()

def wr(f, s):
    with open(os.path.join(W, f), "w", encoding="utf-8", newline="") as h:
        h.write(s)

def rep(f, pairs):
    s = rd(f)
    for old, new, *opt in pairs:
        optional = bool(opt and opt[0])
        n = s.count(old)
        if n == 0:
            if optional:
                print("skip (not found):", f, old[:50]); continue
            raise SystemExit("NOT FOUND in %s: %s" % (f, old[:80]))
        s = s.replace(old, new)
        print("ok", f, n, old[:50])
    wr(f, s)

# ---- build4: attention slides. parameters = learned tables, shares = softmax output (data)
rep("build4.py", [
    (r"A one-hot vector times a weight matrix just selects one row.", r"A one-hot vector times a table of parameters just selects one row."),
    (r"is trained like any other weights", r"is trained like any other parameters"),
    (r"It learns weights that make", r"It learns parameters (W_Q and W_K) that make"),
    (r"softmax turns each row into weights", r"softmax turns each row into shares that sum to 1"),
    (r'"attention weights", 13, INK, "CB")', r'"attention shares", 13, INK, "CB")'),
    (r"(weight \u00d7 value)", r"(share \u00d7 value)"),
    (r'fT(125, y0 - 10, "weights", 13, INK, "CB")', r'fT(125, y0 - 10, "shares", 13, INK, "CB")'),
    (r'fT(462, y0 - 28, "weights", 13, INK, "CB")', r'fT(462, y0 - 28, "shares", 13, INK, "CB")'),
    (r'fT(130, y0 - 28, "weights", 13, INK, "CB")', r'fT(130, y0 - 28, "shares", 13, INK, "CB")'),
    (r"mixed by the weights.", r"mixed by the shares."),
    (r"Real attention weights for", r"Real attention shares for"),
    (r"sends the most weight from \u201cit\u201d to \u201ccat\u201d", r"where \u201cit\u201d gives the largest share to \u201ccat\u201d"),
    (r"The weights themselves are computed fresh for every text.", r"The attention shares are not parameters: they are computed fresh for every text."),
    (r"What is one row of the weight matrix?", r"What is one row of the attention table?"),
    (r"each with its own weights", r"each with its own W_Q, W_K, W_V", True),
    (r"each head makes its own attention weights", r"each head makes its own attention shares", True),
])
rep("build5.py", [(r"The weights themselves:", r"The parameters themselves:")])
rep("build6.py", [(r"every weight moves a little", r"every parameter moves a little")])
rep("build8.py", [
    (r"is trained like any other weights", r"is trained like any other parameters"),
    (r"average weight on \u201ccat\u201d over all heads", r"average share on \u201ccat\u201d over all heads"),
])

# ---- build9
NEW_SLIDE = r'''def s_two_kinds():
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


'''
rep("build9.py", [
    (r"def s_ids():", NEW_SLIDE + r"def s_ids():"),
    (r"def s_weights():", r"def s_params_count():"),
    (r'F.title("Two kinds of numbers: what flows and what is learned"); F.badge("The path")',
     r'F.title("Count the parameters of GPT-2 small: 124 million"); F.badge("The GPT Block")'),
    (r'"Data flows through the model: ids, vectors, scores, probabilities. It is new for every text"',
     r'"Parameters are the tables that training changes. By now we have met every one of them"'),
    (r'"Weights are the tables of numbers inside the model. They are the same for every text, and training changes them"',
     r'"They are the same for every text. Data (vectors, attention shares, probabilities) is new each time and is not counted here"'),
    (r'"WEIGHTS IN GPT-2 SMALL"', r'"PARAMETERS IN GPT-2 SMALL"'),
    (r"Every weight starts as a random number.", r"Every parameter starts as a random number."),
    (r"No. It is a weight like all the others: it starts random and training changes it.", r"No. It is a parameter like all the others: it starts random and training changes it."),
    (r"Both are weights: they start as random numbers", r"Both are parameters: they start as random numbers"),
    (r"trained like all weights", r"trained like all parameters"),
    (r'fT(wx + 46, 120, "weights", 11, GRAY, "CB", "c")', r'fT(wx + 46, 120, "parameters", 11, GRAY, "CB", "c")'),
    (r"W_Q, W_K, W_V are weights: tables", r"W_Q, W_K, W_V are parameters: tables"),
    (r"M.s_journey(); s_weights()", r"M.s_journey(); s_two_kinds()"),
    (r"M.s_stack8(); M.s_qwen8();", r"M.s_stack8(); s_params_count(); M.s_qwen8();"),
    (r"LLM_GPT_slides_full_v6.pdf", r"LLM_GPT_slides_full_v7.pdf"),
])
print("PATCH OK")
