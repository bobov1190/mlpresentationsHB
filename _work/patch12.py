import json, os
W = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work"

# ---- lighter step 3 wording (build4)
p = W + r"\build4.py"
s = open(p, encoding="utf-8").read()
a = s.index('"Dot products of long vectors grow')
b = s.index("BLUE),", a)
s = s[:a] + '"Long vectors give big scores. Big scores make softmax pick one word, and learning stalls. So we divide by \\u221ad. Here d = 2, so we divide by \\u221a2."' + ", " + s[b:]
s = s.replace('"While training, the model reads the whole text at once. A word may look only at itself and earlier words, so every cell in the future becomes \\u2212\\u221e (it will get 0%)."',
              '"While training, the model reads the whole text at once. So a word may look only at itself and earlier words. Future cells get \\u2212\\u221e, which softmax turns into 0%."')
open(p, "w", encoding="utf-8").write(s)

# ---- king - man + woman slide + new order (build8)
p = W + r"\build8.py"
s = open(p, encoding="utf-8").read()
new = '''
# ---------------------------------------------------------------- station 3: directions carry meaning
AN = json.load(open(os.path.join(S7.PARENT, "_work", "data_analogy2.json"), encoding="utf-8"))


def s_analogy():
    F.title("King \\u2212 man + woman lands next to queen"); F.badge("Vectors")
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
    for (x, y), nm, col in [((kx, ky), "\\u00b7king", BLUE), ((mx, my), "\\u00b7man", BLUE), ((wx, wy), "\\u00b7woman", ORG), ((qx, qy), "\\u00b7queen", ORG)]:
        B.c.setFillColor(col); B.c.circle(x, B.Y(y), 6, stroke=0, fill=1)
    fT8(kx - 6, ky + 26, "\\u00b7king", 14, BLUE, "CB"); fT8(mx - 4, my + 26, "\\u00b7man", 14, BLUE, "CB")
    fT8(wx - 4, wy - 14, "\\u00b7woman", 14, ORG, "CB"); fT8(qx - 6, qy - 14, "\\u00b7queen", 14, ORG, "CB")
    fT8(279, 266, "almost the same arrow", 12, GRAY, "C", "c")
    fT8(79, 414, "Real GPT-2 vectors (768 numbers each), flattened to 2 numbers with PCA. This keeps %d%% of the spread of the four." % round(100 * AN["var2"]), 11.5, GRAY)
    fT8(79, 432, "In all 768 numbers, the cosine between the two arrows is %.2f: similar direction, not identical." % AN["cos_arrows"], 11.5, GRAY)
    g = AN["gpt2"]; k = g[" king"]
    fT8(510, 128, "\\u00b7king \\u2212 \\u00b7man + \\u00b7woman", 16, ORG, "CB")
    B.para(510, 148, "Add and subtract the three vectors, then look for the closest token among all 50,257. The three words themselves are left out.", 12.5, "C", INK, mw=371, lead=16)
    rows = [(B.piece(w), v) for w, v in k["top"][:5]]
    F.hbars(510, 196, rows, 90, 190, 1.0, rowh=28, fs=13, fmt="{:.2f}", hl=ORG)
    fT8(510, 360, "cosine with the result", 11, GRAY)
    b = g[" bigger"]; q = AN["qwen"][" king"]; pr = g[" Paris"]
    fT8(510, 384, "Same trick: bigger \\u2212 big + small \\u2192 %s first (%.2f)." % (B.piece(b["top"][0][0]), b["top"][0][1]), 12, INK)
    fT8(510, 404, "Qwen2.5: king \\u2212 man + woman \\u2192 %s first too (%.2f)." % (B.piece(q["top"][0][0]), q["top"][0][1]), 12, INK)
    fT8(510, 424, "Not always: Paris \\u2212 France + Italy puts %s only %dth." % (B.piece(pr["want"]), pr["want_rank"]), 12, GRAY)
    F.qa("Did anyone teach the model what \\u201cgender\\u201d is?",
         "No. It only learned to predict the next token. The direction man \\u2192 woman appeared in the table because of how these words are used in text.", y=462)
    F.page()

'''
s = s.replace("# ---------------------------------------------------------------- station 4: heads only", new + "\n# ---------------------------------------------------------------- station 4: heads only")
s = s.replace("s_learned8(); F.s_order()", "s_learned8(); s_analogy(); F.s_order()")
s = s.replace("G.s_activations(); G.s_params()", "G.s_activations()")
s = s.replace("LLM_GPT_slides_full_v4.pdf", "LLM_GPT_slides_full_v5.pdf")
open(p, "w", encoding="utf-8").write(s)
print("ok")
