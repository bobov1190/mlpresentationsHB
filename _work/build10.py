import os, json, subprocess, imageio_ffmpeg
import build9 as N

B, F, M, G = N.B, N.F, N.M, N.G
HERE = F.HERE if hasattr(F, "HERE") else os.path.dirname(os.path.abspath(__file__))
P = "The Eiffel Tower is located in the city of"
D = json.load(open(os.path.join(HERE, "data7.json"), encoding="utf-8"))[P]
VIDEO = os.path.join(HERE, "..", "But_what_is_a_GPT_Visual_intro_to_transformers___Chapter_5,_Deep.mp4")
INK, BLUE, ORG, GRAY = B.TXT, B.BLUE, B.ORG, B.GRAY
PIECES = D["pieces"]


def head(title):
    F.title(title)
    F.badge("From prompt to answer")


def bars(x, y, rows, lw, bw, rowh=26, top=None):
    top = top or max(v for _, v in rows)
    for i, (name, v) in enumerate(rows):
        yy = y + i * rowh
        col = ORG if i == 0 else BLUE
        B.T(x + lw - 8, yy + 13, name, 12, "CB", INK, "r")
        B.c.setFillColor(col)
        B.c.rect(x + lw, B.Y(yy + 16), max(1, bw * v / top), 14, stroke=0, fill=1)
        B.T(x + lw + bw * v / top + 6, yy + 13, "%.1f%%" % (100 * v), 11, "C", GRAY)


def shot(sec, title, note):
    path = os.path.join(HERE, "frames_raw", "hd_%d.png" % sec)
    if not os.path.exists(path):
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-ss", str(sec),
                        "-i", VIDEO, "-frames:v", "1", path], check=True)
    head(title)
    B.c.drawImage(path, 173, B.Y(448), 614, 345)
    B.T(480, 472, note, 13, "C", INK, "c")
    B.T(480, 500, "Screenshot: 3Blue1Brown, Deep Learning, Chapter 5 (%d:%02d)" % divmod(sec, 60), 10, "C", GRAY, "c")
    F.page()


def s_tokens():
    head("Step 1. The prompt is cut into %d tokens" % len(PIECES))
    B.T(79, 130, "\u201c%s\u201d" % P, 18, "CB", INK)
    w = 802 / len(PIECES)
    for i, (p, t) in enumerate(zip(PIECES, D["ids"])):
        x = 79 + i * w
        B.box(x, 190, w - 6, 40, fill=F.WARM, stroke=ORG, r=4)
        B.T(x + (w - 6) / 2, 215, p.strip(), 13, "CB", INK, "c")
        B.arrow(x + (w - 6) / 2, 236, x + (w - 6) / 2, 270, GRAY, 1, 5)
        B.T(x + (w - 6) / 2, 292, str(t), 12, "C", BLUE, "c")
    B.bullets_y = None
    B.T(79, 350, "Each id picks one row of the word table, and the position row is added.", 15, "C", INK)
    B.T(79, 378, "Result: a table of %d \u00d7 768 numbers. This is what enters block 1 of GPT-2." % len(PIECES), 15, "C", INK)
    F.qa("Why is \u201cEiffel\u201d three tokens?", "The tokenizer works with frequent pieces, and \u201c E\u201d, \u201ciff\u201d, \u201cel\u201d are such pieces.")
    F.page()


def s_attention():
    head("Step 2. The last word looks back at the prompt")
    B.T(79, 125, "Attention of the last token \u201cof\u201d, averaged over all heads of one layer (real GPT-2)", 13, "C", GRAY)
    for k, layer in enumerate((5, 11)):
        x = 79 + k * 420
        B.T(x, 156, "Layer %d" % (layer + 1), 14, "CB", BLUE)
        bars(x, 166, [(p.strip(), v) for p, v in zip(PIECES, D["att"][layer])], 80, 240, rowh=25)
    B.T(79, 448, "GPT-2 often puts a large share on the very first token. It carries little meaning here; compare the other words.", 12, "C", GRAY)
    F.qa("Why does the last token matter most here?", "Only its final vector is used to predict the next token.")
    F.page()


def s_layers():
    head("Step 3. The guess changes layer by layer")
    B.T(79, 125, "We read the last token\u2019s vector after each block as if it were final (\u201clogit lens\u201d, an approximation)", 13, "C", GRAY)
    for i, row in enumerate(D["lens"][1:]):
        col, r = divmod(i, 6)
        x, y = 79 + col * 420, 150 + r * 48
        name, p = row["top"][0][0].strip(), row["top"][0][1]
        B.T(x, y + 22, "after block %d" % row["layer"], 12, "C", GRAY)
        B.box(x + 100, y, 270, 34, fill=F.WARM if name == "Paris" else F.FAINT, stroke=F.FAINT, r=4)
        B.T(x + 112, y + 22, name, 15, "CB", INK)
        B.T(x + 358, y + 22, "%.1f%%" % (100 * p), 12, "C", GRAY, "r")
    F.qa("What happens between block 1 and block 12?", "The guess moves from common words to places, then to cities, and ends at Paris.")
    F.page()


def s_probs():
    head("Step 3. The last vector becomes probabilities")
    B.T(79, 125, "768 numbers \u2192 50,257 scores \u2192 softmax. The eight most likely tokens:", 14, "C", INK)
    bars(150, 150, [(t.strip(), p) for t, p, _ in D["final"]], 110, 520, rowh=36)
    F.qa("Is GPT-2 sure that the answer is Paris?", "No. Paris is first with only %.1f%%. The rest is spread over many tokens." % (100 * D["final"][0][1]))
    F.page()


def s_loop():
    head("Step 4. Append the token and run everything again")
    for i, g in enumerate(D["gen"][:5]):
        y = 120 + i * 62
        tok, p = g["top"][0][0], g["top"][0][1]
        text = g["text"]
        B.T(79, y + 24, text, 14, "C", INK)
        B.arrow(560, y + 19, 610, y + 19, GRAY, 1.4, 6)
        B.box(620, y, 261, 38, fill=F.WARM, stroke=ORG, r=4)
        B.T(634, y + 24, tok.strip() or "(new line)", 14, "CB", INK)
        B.T(868, y + 24, "%.1f%%" % (100 * p), 12, "C", GRAY, "r")
    F.qa("Does the model write the whole answer at once?", "No. One token per full pass. Here we always take the most likely one (greedy).")
    F.page()


def section():
    F.ST["cur"] = 7
    s_tokens()
    shot(225, "Picture it: every token becomes a vector", "The video uses its own sentence, the steps are the same.")
    s_attention()
    shot(330, "Only the last vector predicts what comes next", "It is turned into a probability for every possible token.")
    s_probs()
    shot(345, "Pick one token, add it, repeat", "One token is chosen from the probabilities and appended to the text.")
    s_loop()


_divider = M.divider8
journey, two, params = M.s_journey, N.s_two_kinds, N.s_params_count
qwen, rope, gqa, last = M.s_qwen8, N.s_rope, N.s_gqa, N.H.s_gpt_only
nothing = lambda: None
M.s_journey = N.s_two_kinds = M.s_qwen8 = N.s_rope = N.s_gqa = nothing


def divider(n):
    if n == 2:
        journey()
    if n == 8:
        section()
    _divider(n)


def params_after_kinds():
    two()
    params()


def appendix():
    last()
    F.ST["cur"] = 0
    qwen(); rope(); gqa()


M.divider8 = divider
N.s_params_count = params_after_kinds
N.H.s_gpt_only = appendix
N.OUT9 = os.path.join(os.path.dirname(HERE), "LLM_GPT_slides_full_v8.pdf")

if __name__ == "__main__":
    N.build()
