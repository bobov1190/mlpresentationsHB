p = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\build8.py"
s = open(p, encoding="utf-8").read()
s = s.replace('"Real GPT-2 vectors (768 numbers each), flattened to 2 numbers with PCA. This keeps %d%% of the spread of the four." % round(100 * AN["var2"])',
              '"Real GPT-2 vectors, flattened from 768 numbers to 2 (PCA, keeps %d%%)." % round(100 * AN["var2"])')
s = s.replace('"In all 768 numbers, the cosine between the two arrows is %.2f: similar direction, not identical." % AN["cos_arrows"]',
              '"In all 768 numbers the two arrows have cosine %.2f: similar, not equal." % AN["cos_arrows"]')
s = s.replace("No. It only learned to predict the next token. The direction man \\u2192 woman appeared in the table because of how these words are used in text.",
              "No. It only learned to predict the next token. The man \\u2192 woman direction came from how the words are used in text.")
s = s.replace('fT8(510, 384, "Same trick', 'fT8(510, 380, "Same trick').replace('fT8(510, 404, "Qwen2.5', 'fT8(510, 402, "Qwen2.5').replace('fT8(510, 424, "Not always', 'fT8(510, 424, "Not always')
open(p, "w", encoding="utf-8").write(s)
print(s.count("PCA, keeps"))
