import os, math, re
import numpy as np
from reportlab.lib.colors import HexColor
import texlib as T
import build6 as H
from build6 import *
import build5 as G
import build4 as F

OUT7 = os.path.join(PARENT, "LLM_GPT_slides_full_v3.pdf")
_ofT = F.fT
MID = HexColor("#8E99A6")


def TX(cx, cy, parts, size=24, al="c"):
    return T.tex(B.c, B.H, cx, cy, parts, size, al)


def t_(s, col=INK, gap=0.1):
    return (s, col, gap)


def frac(num, den, drop=1.08):
    return ("frac", num, den, drop, INK)


def paren(ch, col=INK, sc=2.0):
    return ("paren", ch, col, sc)


# ---------------------------------------------------------------- formulas
def att_inline(active=None, size=14):
    def c(k, base):
        return base if active is None else (ORG if k in active else MID)
    return [t_("\\mathrm{softmax}(", c("sm", INK), 0.02), t_("Q", c("Q", ORG), 0.04), t_("K^{\\mathrm{T}}", c("K", BLUE), 0.06),
            t_("/\\sqrt{d_k}", c("sc", GRAY), 0.08), t_("+\\mathrm{mask}", c("mask", GRAY), 0.02), t_(")", c("sm", INK), 0.04), t_("V", c("V", GRN), 0)]


def att_big():
    return [t_("\\mathrm{Attention}(", INK, 0.02), t_("Q", ORG, 0.1), t_(",", INK, 0.1), t_("K", BLUE, 0.1), t_(",", INK, 0.1), t_("V", GRN, 0.02), t_(")=", INK, 0.2),
            t_("\\mathrm{softmax}", INK, 0.08), paren("(", INK, 2.0),
            frac([t_("Q", ORG, 0.04), t_("K^{\\mathrm{T}}", BLUE)], [t_("\\sqrt{d_k}", GRAY)], 1.3),
            t_("+\\mathrm{mask}", GRAY, 0.15), paren(")", INK, 2.0), t_("V", GRN)]


def mini_formula(active):
    TX(881, 40, att_inline(active), 15, "r")


def big_formula(cx, y, size):
    TX(cx, y - 8, att_big(), size * 0.95)


F.mini_formula, F.big_formula = mini_formula, big_formula


def f_ffnn(cx, y, size):
    TX(cx, y, [t_("\\mathrm{FFNN}(x)=", INK, 0.12), t_("W_2", GRN, 0.06), t_("\\,\\mathrm{act}", ORG, 0.04), t_("(", INK, 0.02),
               t_("W_1x+b_1", BLUE, 0.02), t_(")", INK, 0.1), t_("+b_2", GRN, 0)], size * 1.15)


def f_blk1(cx, y, size):
    TX(cx, y, [t_("x", INK, 0.12), t_("\\leftarrow", INK, 0.12), t_("x+", INK, 0.04), t_("\\mathrm{Attention}", BLUE, 0.02),
               t_("(\\mathrm{Norm}(x))", INK, 0)], size * 1.25)


def f_blk2(cx, y, size):
    TX(cx, y, [t_("x", INK, 0.12), t_("\\leftarrow", INK, 0.12), t_("x+", INK, 0.04), t_("\\mathrm{FFNN}", ORG, 0.02),
               t_("(\\mathrm{Norm}(x))", INK, 0)], size * 1.25)


def f_head(cx, y, size):
    TX(cx, y - 10, [t_("p=", INK, 0.12), t_("\\mathrm{softmax}(", INK, 0.03), t_("h", ORG, 0.06), t_("W", BLUE, 0), t_(")", INK, 0)], size * 1.15)


def f_temp(cx, y, size):
    TX(430, 116, [t_("p_i=", INK, 0.12), frac([t_("e^{z_i/T}", INK)], [t_("\\sum_{j}", INK, 0.12), t_("e^{z_j/T}", INK)], 1.15)], 20)
    _ofT(690, 123, "T = temperature", 13, ORG, "CB")
    _ofT(690, 143, "T = 1 is the plain softmax", 12, GRAY)


def f_loss(cx, y, size):
    TX(cx, 126, [t_("L=-", INK, 0.04), t_("\\sum_{i}", INK, 0.14), t_("y_i", ORG, 0.06), t_("\\ln\\,", INK, 0.0), t_("p_i", BLUE, 0.2),
                 t_("=\\;-\\ln\\,", INK, 0), t_("p_{\\mathrm{correct}}", BLUE)], 22)
    _ofT(480, 160, "y\u1d62 is 1 for the correct token and 0 for all others, so only one term is left.", 12, GRAY, "C", "c")


def f_grad(cx, y, size):
    TX(cx, 134, [frac([t_("\\partial L", INK)], [t_("\\partial z_i", INK)]), t_("=", INK, 0.12), t_("p_i", BLUE, 0.08), t_("-", INK, 0.08), t_("y_i", ORG, 0)], 22)


RUNMAP = {(142, 30): f_ffnn, (150, 30): f_blk1, (198, 30): f_blk2, (132, 28): f_head, (140, 28): f_temp, (140, 26): f_loss, (136, 26): f_grad}
_orig_runs = G.runs


def runs7(cx, y, size, parts, al="c"):
    f = RUNMAP.get((y, size))
    if f: f(cx, y, size)
    else: _orig_runs(cx, y, size, parts, al)


G.runs = H.runs = runs7


# ------------------------------------------------ text lines -> math (interceptor)
def fT7(x, y, s, size=13, col=INK, f="C", al="l"):
    if s.startswith("\u201ccat\u201d asks"):
        Q, K = F.TY["Q"][1], F.TY["K"][2]
        TX(79, 388, [t_("q_{\\mathrm{cat}}", ORG, 0.04), t_("\\cdot", INK, 0.04), t_("k_{\\mathrm{sat}}", BLUE, 0.1),
                     t_("=(%d,%d)\\cdot(%d,%d)=%d\\cdot%d+%d\\cdot%d=%d" % (Q[0], Q[1], K[0], K[1], Q[0], K[0], Q[1], K[1], F.TY["S"][1, 2]), INK)], 17, "l")
        return
    if s.startswith("Example, the row of") and y == 346:
        Ss = F.TY["Ss"]; a, b = Ss[1, 0], Ss[1, 1]; e1, e2 = math.exp(a), math.exp(b); sm = e1 + e2
        _ofT(79, 366, "General form", 13.5, INK, "CB"); _ofT(79, 385, "for any list of scores z", 12, GRAY)
        TX(300, 368, [t_("\\mathrm{softmax}(z)_i=", INK, 0.12), frac([t_("e^{z_i}", ORG)], [t_("\\sum_{j}", BLUE, 0.12), t_("e^{z_j}", BLUE)], 1.15)], 19, "l")
        _ofT(79, 428, "Our row for \u201ccat\u201d", 13.5, INK, "CB"); _ofT(79, 446, "z = (%.2f, %.2f)" % (a, b), 12, GRAY)
        TX(300, 432, [frac([t_("e^{%.2f}" % a, ORG)], [t_("e^{%.2f}+e^{%.2f}" % (a, b), BLUE)]), t_("=", INK, 0.1),
                      frac([t_("%.1f" % e1, ORG)], [t_("%.1f" % sm, BLUE)]), t_("=%.2f" % (e1 / sm), INK, 0.5),
                      frac([t_("e^{%.2f}" % b, ORG)], [t_("e^{%.2f}+e^{%.2f}" % (a, b), BLUE)]), t_("=", INK, 0.1),
                      frac([t_("%.1f" % e2, ORG)], [t_("%.1f" % sm, BLUE)]), t_("=%.2f" % (e2 / sm), INK, 0)], 15, "l")
        return
    if s.startswith("exp(") or s.startswith("Same softmax as in the digit"):
        return
    if s.startswith("0.67 \u00d7"):
        W, V, O = F.TY["Wt"][1], F.TY["V"], F.TY["O"][1]
        TX(79, 380, [t_("%.2f" % W[0], BLUE, 0.1), t_("\\cdot(%d,%d)+" % (V[0][0], V[0][1]), GRN, 0.1), t_("%.2f" % W[1], BLUE, 0.1),
                     t_("\\cdot(%d,%d)=(%.2f,\\,%.2f)" % (V[1][0], V[1][1], O[0], O[1]), GRN)], 17, "l")
        return
    if s.startswith("W_down"):
        TX(496, 362, [t_("W_{\\mathrm{down}}\\left(\\mathrm{SiLU}(W_{\\mathrm{gate}}x)\\odot(W_{\\mathrm{up}}x)\\right)", INK)], 15, "l")
        return
    if s == "(x \u2212 mean) / std":
        TX(x, y - 4, [t_("(x-\\mu)/\\sigma", GRAY)], 15, "l"); return
    if s == "x / rms":
        TX(x, y - 4, [t_("x/\\mathrm{RMS}(x)", GRAY)], 15, "l"); return
    _ofT(x, y, s, size, col, f, al)
    if s == "two random tokens":
        _ofT(79, 400, "Cosine similarity, general form (1 = same direction):", 12.5, INK, "CB")
        TX(79, 430, [t_("\\cos(a,b)=", INK, 0.1), frac([t_("a\\cdot b", ORG)], [t_("\\Vert a\\Vert\\,\\Vert b\\Vert", BLUE)])], 14, "l")


F.fT = G.fT = H.fT = fT7

# ------------------------------------------------ simpler wording
F.TITLES.update({
    "The famous picture: every box has a job": "The famous picture: now every box makes sense",
    "GPT keeps only the right half: the decoder": "GPT keeps only the decoder half",
})
SIMPLE = {"Why did \u201cest\u201d become one piece?": "Because es+t was the most frequent pair, the glue step took it. GPT-2 repeats this about 50,000 times on huge text."}
_oqa = F.qa


def qa7(q, a, *args, **kw):
    _oqa(q, SIMPLE.get(q, a), *args, **kw)


F.qa = G.qa = H.qa = B.qa = qa7


# ------------------------------------------------ rewritten slides
def s_formula7():
    F.title("The whole of attention is one line"); F.badge("Attention")
    TX(480, 142, att_big(), 36)
    _ofT(480, 212, "Q, K, V: one row per word, d_k numbers in each row.   mask: 0 where a word may look, \u2212\u221e where it may not.", 13, GRAY, "C", "c")
    steps = [("Q, K, V", "Every word makes three small vectors.", "a question, a label, a content", ORG),
             ("Q \u00b7 K", "Compare every question with every label.", "who matches whom?", BLUE),
             ("\u00f7 sqrt(d) + mask", "Keep numbers small. Hide the future.", "no peeking ahead", GRAY),
             ("softmax", "Turn the scores into percentages.", "you know this one", INK),
             ("\u00d7 V", "Mix the contents using those percentages.", "take 67% of this, 33% of that", GRN)]
    for i, (h, body, like, col) in enumerate(steps):
        x, y, w, hh = 79 + i * 163, 240, 150, 186
        F.card(x, y, w, hh, col)
        F.dot(x + 24, y + 34, 13, col, str(i + 1))
        _ofT(x + 46, y + 40, h, 15, col, "CB")
        B.para(x + 14, y + 74, body, 13.5, "C", INK, mw=w - 26, lead=17)
        B.para(x + 14, y + 140, "like: " + like, 12, "C", GRAY, mw=w - 26, lead=15)
    F.qa("What can you do after the 5 steps?", "Read this line and say in plain words what each part does, using real numbers.", y=462)
    F.page()


def s_recap7():
    F.title("Now you can read the whole formula"); F.badge("Attention")
    TX(480, 142, att_big(), 30)
    TY = F.TY
    Q1, K1, V1, K2 = TY["Q"][1], TY["K"][1], TY["V"][1], TY["K"][2]
    W1, O1 = TY["Wt"][1], TY["O"][1]
    rows = [("Q, K, V", "each word makes a question, a label and a content",
             [t_("q=(%d,%d),\\;k=(%d,%d),\\;v=(%d,%d)" % (Q1[0], Q1[1], K1[0], K1[1], V1[0], V1[1]), INK)], ORG),
            ("Q \u00b7 K", "compare every question with every label",
             [t_("q\\cdot k=%d\\cdot%d+%d\\cdot%d=%d" % (Q1[0], K2[0], Q1[1], K2[1], TY["S"][1, 2]), INK)], BLUE),
            ("\u00f7 sqrt(d) + mask", "keep numbers small, hide the future",
             [t_("%d/\\sqrt{2}=%.2f,\\;\\mathrm{future}\\to-\\infty" % (TY["S"][1, 2], TY["Ss"][1, 2]), INK)], GRAY),
            ("softmax", "scores become percentages",
             [t_("\\mathrm{softmax}(%.2f,\\,%.2f)=(%.2f,\\,%.2f)" % (TY["Ss"][1, 0], TY["Ss"][1, 1], W1[0], W1[1]), INK)], INK),
            ("\u00d7 V", "mix the contents with those percentages",
             [t_("%.2f\\,(1,0)+%.2f\\,(0,2)=(%.2f,\\,%.2f)" % (W1[0], W1[1], O1[0], O1[1]), INK)], GRN)]
    _ofT(79, 218, "PART", 9.5, GRAY, "CB"); _ofT(250, 218, "WHAT IT DOES", 9.5, GRAY, "CB"); _ofT(590, 218, "OUR TOY EXAMPLE, THE WORD \u201cCAT\u201d", 9.5, GRAY, "CB")
    for i, (a, b, c_, col) in enumerate(rows):
        y = 226 + i * 44
        F.hair(y)
        F.dot(92, y + 23, 11, col, str(i + 1)); _ofT(114, y + 28, a, 15, col, "CB")
        B.para(250, y + 28, b, 14, "C", INK, mw=320, lead=16.5)
        TX(590, y + 22, c_, 14, "l")
    F.hair(226 + 5 * 44)
    F.qa("What stays the same between input and output of attention?",
         "The shape, T \u00d7 768. Only the content of each row changes. One GPT-2 attention layer has %s numbers to learn." % format(F.D3["gpt2_params"]["attn"], ","), y=466)
    F.page()


def s_formulas7():
    F.title("Formula sheet: the whole model in seven lines"); F.badge("Assistant and Limits")
    for x, t, al in [(79, "STEP", "l"), (230, "FORMULA", "l"), (620, "WHAT IT DOES", "l"), (881, "YOU KNEW", "r")]:
        _ofT(x, 120, t, 9.5, GRAY, "CB", al)
    rows = [("Embedding", [t_("x_t=E[\\mathrm{id}_t]+P[t]", INK)], "id picks a row, position is added", "linear layer"),
            ("Attention", att_inline(None), "each word mixes in context", "softmax"),
            ("FFNN", [t_("W_2", GRN, 0.06), t_("\\,\\mathrm{act}(", ORG, 0.02), t_("W_1x+b_1", BLUE, 0.02), t_(")", ORG, 0.06), t_("+b_2", GRN, 0)], "each word thinks alone", "FFNN"),
            ("Block", [t_("x\\leftarrow x+\\mathrm{Attn}(\\mathrm{Norm}(x))", INK, 0.2), t_(";", GRAY, 0.2), t_("x\\leftarrow x+\\mathrm{FFNN}(\\mathrm{Norm}(x))", INK)], "add a change, keep the original", "FFNN"),
            ("Output", [t_("p_i=e^{z_i}/\\sum_j e^{z_j}", INK, 0.1), t_(",\\;z=hW", GRAY)], "probability of every next token", "softmax"),
            ("Loss", [t_("L=-\\sum_i y_i\\ln p_i=-\\ln p_{\\mathrm{correct}}", INK)], "punish surprise", "cross-entropy"),
            ("Update", [t_("w\\leftarrow w-\\eta\\,\\nabla_w L", INK)], "AdamW refines this step", "gradient descent")]
    for i, (st_, fm, mean, kn) in enumerate(rows):
        y = 126 + i * 44; F.hair(y)
        F.dot(92, y + 24, 10, ORG, str(i + 1)); _ofT(112, y + 29, st_, 14.5, INK, "CB")
        TX(230, y + 23, fm, 13, "l")
        _ofT(620, y + 28, mean, 12.5, GRAY); _ofT(881, y + 28, kn, 12.5, GRN, "CB", "r")
    F.hair(126 + 7 * 44)
    F.qa("What do you take home?", "A GPT is a stack of pieces you already know, trained to guess the next token.", y=462)
    F.page()


def s_closing():
    F.title("One last look: every box is something you can now explain"); F.badge("The big picture")
    items = [("Embedding + position", "station 3", ORG), ("Attention (masked)", "station 4", BLUE), ("Feed-forward", "station 5", ORG),
             ("Add & Norm, N\u00d7", "station 6", GRAY), ("Linear + softmax", "station 7", INK), ("Training and chat", "stations 7 and 8", GRN)]
    for i, (a, b, col) in enumerate(items):
        x, y = 79 + (i % 3) * 274, 130 + (i // 3) * 120
        F.card(x, y, 254, 100, col)
        F.dot(x + 24, y + 34, 13, col, str(i + 1)); _ofT(x + 46, y + 40, a, 15, col, "CB")
        _ofT(x + 18, y + 78, b, 13, GRAY)
    B.para(79, 392, "The encoder half exists too (BERT, T5). GPT and Qwen use only the decoder half, and you have now seen every part of it.", 14.5, "C", INK, mw=802, lead=19)
    F.qa("Can you now explain the picture to someone else?", "Start from the token, follow it up through the blocks, and end at the probabilities.", y=462)
    F.page()


_obadge = F.badge


def badge7(t, col=None):
    if t == "The big picture":
        B.T(79, 44, "THE BIG PICTURE", 10.5, "CB", ORG)
    else:
        _obadge(t, col)


H.badge = F.badge = G.badge = badge7


def build():
    new_canvas(OUT7)
    H.s_title2("", "From text to a chat bot: the transformer, step by step")
    H.s_agenda2()
    divider(1); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); F.s_needs()
    divider(2); B.s_units(); B.s_bpe(); B.s_langs(); B.s_special(); B.s_context()
    divider(3); F.s_onehot(); F.s_lookup(); F.s_learned(); F.s_order(); F.s_positions()
    divider(4); s_formula7(); F.s_why(); F.s_step1(); F.s_step2(); F.s_step3(); F.s_step4(); F.s_step5(); F.s_real_attn(); F.s_heads_gqa(); s_recap7()
    divider(5); G.s_ffnn_formula(); G.s_ffnn_vs_attn(); G.s_ffnn_toy(); G.s_activations(); G.s_params()
    divider(6); G.s_block_formula(); G.s_residual(); G.s_norm(); G.s_stack()
    divider(7); G.s_head(); G.s_temperature(); G.s_sampling(); G.s_train_formula(); H.s_train_step(); G.s_train_loop()
    divider(8); H.s_chat_base2(); H.s_template2(); H.s_pipeline2(); H.s_limits2(); s_formulas7()
    ST["cur"] = 9
    H.s_picture(); H.s_gpt_only()
    B.c.save(); print("saved", OUT7, ST["n"])


if __name__ == "__main__":
    build()
