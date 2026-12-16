import os, json, math
import numpy as np
from build5 import *
import build5 as G

OUT = os.path.join(PARENT, "LLM_GPT_slides_full_v1.pdf")

EMB = (B.PALE, LINE, INK)
ATT = (LBLUE, BLUE, BLUE)
FFC = (WARM, ORG, ORG)
ANC = (FAINT, SOFT, GRAY)


def tbox(cx, y, w, h, t, st, size=11.5, num=None):
    B.box(cx - w / 2, y, w, h, fill=st[0], stroke=st[1], r=3)
    fT(cx, y + h / 2 + size * 0.34, t, size, st[2], "CB", "c")
    if num is not None:
        dot(cx - w / 2, y + h / 2, 9, ORG, str(num))


def region(x, y, w, h, with_n=True):
    B.box(x, y, w, h, fill=None, stroke=SOFT, r=3)
    if with_n:
        fT(x + 8, y + 13, "N\u00d7", 11.5, GRAY, "CB")
        dot(x, y, 9, ORG, "9")


# ----------------------------------------------------------------------
# The big picture
# ----------------------------------------------------------------------
def s_picture():
    title("The famous picture: every box has a job"); badge("The big picture")
    ce, cd, w = 182, 402, 130
    # encoder
    region(ce - 80, 226, 160, 122)
    tbox(ce, 242, w, 16, "Add & Norm", ANC, 10.5, 6)
    tbox(ce, 264, w, 24, "Feed-forward", FFC, 11.5, 7)
    tbox(ce, 294, w, 16, "Add & Norm", ANC, 10.5, 6)
    tbox(ce, 316, w, 24, "Attention", ATT, 11.5, 3)
    # decoder
    region(cd - 80, 170, 160, 178)
    tbox(cd, 190, w, 16, "Add & Norm", ANC, 10.5, 6)
    tbox(cd, 212, w, 24, "Feed-forward", FFC, 11.5, 7)
    tbox(cd, 242, w, 16, "Add & Norm", ANC, 10.5, 6)
    tbox(cd, 264, w, 24, "Cross-attention", ATT, 11.5, 5)
    tbox(cd, 294, w, 16, "Add & Norm", ANC, 10.5, 6)
    tbox(cd, 316, w, 24, "Masked attention", ATT, 11.5, 4)
    # encoder -> decoder
    c = B.c
    c.setStrokeColor(ORG); c.setLineWidth(1.8)
    c.line(ce + 65, B.Y(250), 297, B.Y(250)); c.line(297, B.Y(250), 297, B.Y(276))
    B.arrow(297, 276, cd - 67, 276, ORG, 1.8, 7)
    fT(272, 243, "K, V", 10.5, ORG, "CB", "c")
    # bottom and top
    for cx, lab in [(ce, "Inputs"), (cd, "Outputs so far")]:
        tbox(cx, 362, w, 24, "Embedding + Position", EMB, 11, None)
        dot(cx - w / 2, 374, 9, ORG, "1"); dot(cx + w / 2, 374, 9, ORG, "2")
        B.arrow(cx, 362, cx, 350, GRAY, 1.6, 6)
        fT(cx, 418, lab, 12.5, GRAY, "CB", "c"); B.arrow(cx, 406, cx, 390, GRAY, 1.6, 6)
    tbox(cd, 134, 120, 18, "Linear", EMB, 11, 8)
    tbox(cd, 108, 120, 18, "Softmax", EMB, 11, 8)
    B.arrow(cd, 170, cd, 153, GRAY, 1.6, 6); B.arrow(cd, 134, cd, 127, GRAY, 1.4, 5)
    fT(cd, 100, "next-token probabilities", 11.5, INK, "CB", "c")
    fT(ce, 446, "ENCODER", 11, BLUE, "CB", "c"); fT(ce, 462, "reads the whole input", 11, GRAY, "C", "c")
    fT(cd, 446, "DECODER", 11, ORG, "CB", "c"); fT(cd, 462, "writes, one token at a time", 11, GRAY, "C", "c")
    items = [("Embedding", "token id \u2192 vector (station 3)"), ("Position", "tells the model the word order"),
             ("Attention", "words look at other words (station 4)"), ("Masked attention", "the same, but cannot see the future"),
             ("Cross-attention", "decoder reads the encoder (translation)"), ("Add & Norm", "add the input back, then normalize (6)"),
             ("Feed-forward", "the FFNN you know, per word (station 5)"), ("Linear + Softmax", "scores \u2192 probabilities (station 7)"),
             ("N\u00d7", "the whole block repeats N times")]
    for i, (nm, ds) in enumerate(items):
        y = 98 + i * 38
        dot(534, y + 10, 9, ORG, str(i + 1)); fT(552, y + 14, nm, 13.5, INK, "CB"); fT(552, y + 31, ds, 12, GRAY)
    page()


def s_gpt_only():
    title("GPT keeps only the right half: the decoder"); badge("The big picture")
    cx, w = 180, 130
    fT(cx, 100, "next-token probabilities", 11.5, INK, "CB", "c")
    tbox(cx, 108, 120, 18, "Softmax", EMB, 11); tbox(cx, 134, 120, 18, "Linear", EMB, 11)
    B.arrow(cx, 170, cx, 153, GRAY, 1.6, 6)
    region(cx - 80, 170, 160, 128)
    tbox(cx, 190, w, 16, "Add & Norm", ANC, 10.5); tbox(cx, 212, w, 24, "Feed-forward", FFC, 11.5)
    tbox(cx, 242, w, 16, "Add & Norm", ANC, 10.5); tbox(cx, 264, w, 24, "Masked attention", ATT, 11.5)
    tbox(cx, 316, w, 24, "Embedding + Position", EMB, 11)
    B.arrow(cx, 316, cx, 300, GRAY, 1.6, 6)
    fT(cx, 374, "tokens", 12.5, GRAY, "CB", "c"); B.arrow(cx, 362, cx, 342, GRAY, 1.6, 6)
    tags = [(130, 8, "Linear + Softmax: scores to probabilities"), (182, 9, "N\u00d7 blocks stacked"),
            (224, 7, "Feed-forward: each word thinks alone"), (250, 6, "Add & Norm: residual + normalize"), (276, 4, "Masked attention: look at earlier words"),
            (328, 1, "Embedding + Position (1 and 2)"), (374, None, "tokens: text becomes ids")]
    for y, n, t in tags:
        B.c.setStrokeColor(LINE); B.c.setLineWidth(0.9); B.c.line(268 if y > 105 else 250, B.Y(y), 292, B.Y(y))
        if n is not None:
            dot(302, y, 8.5, ORG, str(n))
        fT(318, y + 4.5, t, 12, INK)
    fT(268, 410, "no cross-attention: nothing to translate from", 11.5, GRAY, "C", "l")
    cards = [("Encoder only", "BERT", "Reads the whole text at once. Good for understanding: classification, search.", BLUE, white),
             ("Encoder + decoder", "original Transformer, T5", "Reads one text, writes another. Good for translation.", GRAY, white),
             ("Decoder only", "GPT, Qwen, Llama", "Writes text one token at a time. This is the model of this lecture.", ORG, WARM)]
    for i, (hd, ex, body, colr, fl) in enumerate(cards):
        y = 106 + i * 116
        card(560, y, 321, 104, colr, fill=fl)
        fT(576, y + 32, hd, 15, colr, "CB"); fT(576, y + 50, ex, 12, GRAY)
        B.para(576, y + 72, body, 12.5, "C", INK, mw=292, lead=16)
    page()


def s_agenda2():
    ST["cur"] = 0
    title("Eight stations, one question each"); badge("Agenda")
    for i, (name, q, tag) in enumerate(F.STATIONS):
        y = 110 + i * 40
        fT(79, y + 26, "%02d" % (i + 1), 19, BLUE, "CB"); fT(130, y + 26, name, 17, INK, "CB"); fT(335, y + 26, q, 14, GRAY)
        if tag: fT(881, y + 26, tag, 11.5, GRN, "CB", "r")
        hair(y + 36)
    qa("Where do we use what we already know?", "FFNN is the thinking part of every block, softmax makes probabilities, cross-entropy and gradient descent train the model.", y=452)
    page()


# ----------------------------------------------------------------------
# Training by hand
# ----------------------------------------------------------------------
def s_train_step():
    title("One training step by hand: the gradient is p \u2212 y"); badge("Output and Training")
    runs(480, 136, 26, [("gradient on the scores  =  ", INK, 0), ("p", BLUE, 0), (" \u2212 ", INK, 0), ("y", ORG, 0)])
    toks = [" floor", " mat", " bed"]; z = np.array([2.0, 1.0, 0.1]); yv = np.array([0., 1., 0.])
    sm = lambda v: np.exp(v) / np.exp(v).sum()
    p = sm(z); g = p - yv; z2 = z - 1.0 * g; p2 = sm(z2)
    l1, l2 = -math.log(p[1]), -math.log(p2[1])
    cols = [("TOKEN", 79, "l"), ("SCORE z", 250, "r"), ("p = softmax(z)", 370, "r"), ("y: correct?", 450, "r"),
            ("p \u2212 y", 540, "r"), ("NEW z", 640, "r"), ("NEW p", 740, "r")]
    for t, x, al in cols: fT(x, 176, t, 9.5, GRAY, "CB", al)
    mi = lambda s: s.replace("-", "\u2212")
    for i, t in enumerate(toks):
        y = 184 + i * 36
        if i == 1:
            B.c.setFillColor(WARM); B.c.rect(79, B.Y(y + 32), 802, 32, stroke=0, fill=1)
        else:
            hair(y)
        fT(88, y + 22, B.piece(t), 14.5, INK, "MB")
        for (x, v, fm, colr) in [(250, z[i], "%.2f", INK), (370, p[i], "%.3f", BLUE), (450, yv[i], "%d", ORG),
                                 (540, g[i], "%+.3f", ORG if g[i] < 0 else GRAY), (640, z2[i], "%.2f", INK), (740, p2[i], "%.3f", GRN)]:
            fT(x, y + 22, mi(fm % v), 14.5, colr, "MB", "r")
    fT(79, 322, "loss before:  \u2212ln %.3f = %.2f" % (p[1], l1), 14.5, INK, "MB")
    fT(430, 322, "loss after one step:  \u2212ln %.3f = %.2f" % (p2[1], l2), 14.5, GRN, "MB")
    B.para(79, 350, "Positive p \u2212 y: the score is too high, push it down. Negative: too low, push it up. New z = z \u2212 (p \u2212 y), learning rate 1. (For softmax + cross-entropy the slope of the loss is exactly p \u2212 y; a short calculation shows it.)", 13.5, "C", INK, mw=802, lead=18)
    B.para(79, 396, "In the real model the scores come from W \u00b7 h. The same p \u2212 y is sent back through all layers (backpropagation) and every parameter moves a little.", 13.5, "C", GRAY, mw=802, lead=18)
    qa("Why does real training take tiny steps?", "A small learning rate and a huge number of steps avoid jumping over a good solution. Here it is 1 only so you can see the change.", y=450)
    page()


# ----------------------------------------------------------------------
# Station 8, simpler
# ----------------------------------------------------------------------
def s_chat_base2():
    title("A base model continues text, a chat model answers"); badge("Assistant and Limits")
    fT(79, 128, "Prompt:  " + D5["question"], 15, INK, "CB")
    cols = [("Base model", "plain prompt", BLUE, D5["base_raw"]), ("Base model", "inside the chat template", GRAY, D5["base_on_template"]),
            ("Chat model", "inside the chat template", ORG, D5["instruct_chat"])]
    for i, (hd, sub, colr, out) in enumerate(cols):
        x = 79 + i * 274
        card(x, 146, 254, 170, colr)
        fT(x + 14, 178, hd, 16, colr, "CB"); fT(x + 14, 196, sub, 12, GRAY)
        B.para(x + 14, 226, clean(out).strip(), 13, "M", INK, mw=228, lead=17)
    B.para(79, 352, "This small base model already knows the answer. The chat model adds the format and the habit of stopping, shown by its own stop sign <|im_end|>.", 14.5, "C", INK, mw=802, lead=19)
    qa("Is the chat model a different architecture?", "No. Same blocks. It is the base model trained further on chat-style examples.", y=462)
    page()


def s_template2():
    title("A chat is just text with special tokens"); badge("Assistant and Limits")
    lines = [l for l in D5["template"].split(chr(10)) if l]
    bands = [(130, 64, FAINT, "system prompt", GRAY, lines[0:2]), (194, 64, LBLUE, "your message", BLUE, lines[2:4]), (258, 34, WARM, "the model continues here", ORG, lines[4:5])]
    for y, h, fl, lb, colr, ls in bands:
        B.c.setFillColor(fl); B.c.rect(79, B.Y(y + h), 640, h, stroke=0, fill=1)
        for k, ln in enumerate(ls): fT(91, y + 22 + k * 28, ln, 13, INK, "M")
        fT(735, y + h / 2 + 5, lb, 13, colr, "CB")
    B.bullets(["The model sees one long list of %d tokens, not \u201croles\u201d." % D5["template_n"],
               "<|im_start|> and <|im_end|> are ordinary tokens. <|im_end|> is the stop sign: generation ends when the model writes it."], y=336, size=15, gap=8)
    qa("Where does the \u201cchat\u201d live?", "Only in the training data: many examples in this format teach the model to continue it like an assistant.", y=462)
    page()


def s_pipeline2():
    title("From GPT to chat bot: three training stages"); badge("Assistant and Limits")
    items = [("Pre-training", BLUE, "Huge amounts of plain text.", "Predicts the next token. Knows language and many facts, but only continues text."),
             ("Fine-tuning on examples", ORG, "Example conversations: question \u2192 good answer, written by people. Same loss as before.", "Follows the chat format, answers and stops."),
             ("Preference tuning", GRN, "People say which of two answers is better.", "Answers become more helpful, polite and safe.")]
    for i, (hd, colr, learns, res) in enumerate(items):
        x = 79 + i * 279
        card(x, 124, 244, 240, colr)
        dot(x + 22, 160, 12, colr, str(i + 1)); fT(x + 42, 166, hd, 15, colr, "CB")
        fT(x + 16, 212, "LEARNS FROM", 9.5, GRAY, "CB"); B.para(x + 16, 230, learns, 13.5, "C", INK, mw=214, lead=17)
        fT(x + 16, 296, "RESULT", 9.5, GRAY, "CB"); B.para(x + 16, 314, res, 13.5, "C", INK, mw=214, lead=17)
        if i < 2: B.arrow(x + 246, 244, x + 277, 244, GRAY, 2, 8)
    fT(79, 396, "Qwen2.5-0.5B-Instruct, the model we used, is the base model after stages 2 and 3.", 13.5, INK)
    qa("Which stage uses the most data?", "Pre-training, by far. The later stages use much smaller, carefully chosen data.", y=440)
    page()


def s_limits2():
    title("Where it breaks: the model predicts text, not truth"); badge("Assistant and Limits")
    gen = D1["gen"]["gpt2"]["The capital of Uzbekistan is"].replace("\n", " ").strip()
    tr = D4["traps"][" strawberry"]
    cards = [("Hallucination", ORG, "Training rewards likely text, not true text. GPT-2 continued \u201cThe capital of Uzbekistan is\u201d with \u201c%s\u201d." % gen),
             ("Frozen knowledge", BLUE, "The model knows only its training text, with its gaps and biases. Newer events are missing."),
             ("Letters are invisible", GRN, "\u201cstrawberry\u201d is one token in both models, so counting its letters is guessing.")]
    for i, (hd, colr, body) in enumerate(cards):
        x = 79 + i * 274
        card(x, 128, 254, 220, colr)
        fT(x + 14, 160, hd, 16, colr, "CB"); B.para(x + 14, 186, body, 13.5, "C", INK, mw=228, lead=18)
        if i == 2:
            B.chip(x + 14, 300, B.piece(tr["gpt2"][0]), 13, fill=LBLUE, h=26, pad=9); B.chip(x + 130, 300, B.piece(tr["qwen"][0]), 13, fill=WARM, h=26, pad=9)
            fT(x + 14, 296, "GPT-2", 10.5, GRAY, "CB"); fT(x + 130, 296, "Qwen", 10.5, GRAY, "CB")
    B.para(79, 384, "Also: text outside the context window is not seen (1,024 tokens for GPT-2), and numbers are chopped into pieces (\u201c9.11\u201d is 3 tokens for GPT-2).", 13.5, "C", GRAY, mw=802, lead=18)
    qa("Why can a model fail at counting letters yet write a poem?", "It sees tokens, not letters, and it is trained to continue text plausibly, not to compute.", y=452)
    page()


def s_formulas():
    title("Formula sheet: the whole model in seven lines"); badge("Assistant and Limits")
    fT(79, 120, "STEP", 9.5, GRAY, "CB"); fT(200, 120, "FORMULA", 9.5, GRAY, "CB"); fT(590, 120, "WHAT IT DOES", 9.5, GRAY, "CB"); fT(881, 120, "YOU KNEW", 9.5, GRAY, "CB", "r")
    rows = [("Embedding", "x = E[id] + P[position]", "id picks a row, position is added", "linear layer"),
            ("Attention", "softmax( Q K^T / \u221ad + mask ) V", "each word mixes in context", "softmax"),
            ("FFNN", "W2 \u00b7 act( W1 \u00b7 x + b1 ) + b2", "each word thinks alone", "FFNN"),
            ("Block", "x = x + Attn(Norm x);  x = x + FFNN(Norm x)", "add a change, keep the original", "FFNN"),
            ("Output", "p = softmax( h \u00b7 W )", "probability of every next token", "softmax"),
            ("Loss", "loss = \u2212ln p(correct token)", "punish surprise", "cross-entropy"),
            ("Update", "w = w \u2212 lr \u00b7 gradient", "AdamW refines this step", "gradient descent")]
    for i, (st_, fm, mean, kn) in enumerate(rows):
        y = 126 + i * 44; hair(y)
        dot(92, y + 24, 10, ORG, str(i + 1)); fT(112, y + 29, st_, 14.5, INK, "CB")
        fT(215, y + 28, fm, 13, INK, "MB"); fT(590, y + 28, mean, 12.5, GRAY); fT(881, y + 28, kn, 12.5, GRN, "CB", "r")
    hair(126 + 7 * 44)
    qa("What do you take home?", "A GPT is a stack of pieces you already know, trained to guess the next token.", y=462)
    page()


def build():
    new_canvas(OUT)
    s_title2("", "From text to a chat bot: the transformer, step by step")
    s_picture(); s_gpt_only(); s_agenda2()
    divider(1); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); F.s_needs()
    divider(2); B.s_units(); B.s_bpe(); B.s_langs(); B.s_special(); B.s_context()
    divider(3); F.s_onehot(); F.s_lookup(); F.s_learned(); F.s_order(); F.s_positions()
    divider(4); F.s_formula(); F.s_why(); F.s_step1(); F.s_step2(); F.s_step3(); F.s_step4(); F.s_step5(); F.s_real_attn(); F.s_heads_gqa(); F.s_recap()
    divider(5); G.s_ffnn_formula(); G.s_ffnn_vs_attn(); G.s_ffnn_toy(); G.s_activations(); G.s_params()
    divider(6); G.s_block_formula(); G.s_residual(); G.s_norm(); G.s_stack()
    divider(7); G.s_head(); G.s_temperature(); G.s_sampling(); G.s_train_formula(); s_train_step(); G.s_train_loop()
    divider(8); s_chat_base2(); s_template2(); s_pipeline2(); s_limits2(); s_formulas()
    B.c.save(); print("saved", OUT, ST["n"])


if __name__ == "__main__":
    build()
