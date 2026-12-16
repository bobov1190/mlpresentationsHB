import re
W = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work"

# 1) slide 58: numbers must match the legend on slide 57
p = W + r"\build6.py"
s = open(p, encoding="utf-8").read()
old_start = s.index("    tags = [(100, 1,")
old_end = s.index("    fT(268, 410,")
new = '''    tags = [(130, 8, "Linear + Softmax: scores to probabilities"), (182, 9, "N\\u00d7 blocks stacked"),
            (224, 7, "Feed-forward: each word thinks alone"), (250, 6, "Add & Norm: residual + normalize"), (276, 4, "Masked attention: look at earlier words"),
            (328, 1, "Embedding + Position (1 and 2)"), (374, None, "tokens: text becomes ids")]
    for y, n, t in tags:
        B.c.setStrokeColor(LINE); B.c.setLineWidth(0.9); B.c.line(268 if y > 105 else 250, B.Y(y), 292, B.Y(y))
        if n is not None:
            dot(302, y, 8.5, ORG, str(n))
        fT(318, y + 4.5, t, 12, INK)
'''
s = s[:old_start] + new + s[old_end:]
open(p, "w", encoding="utf-8").write(s)

# 2) the square-root sign is missing from the text font: write sqrt(d)
p = W + r"\build7.py"
s = open(p, encoding="utf-8").read()
s = s.replace("\\u00f7 \\u221ad + mask", "\\u00f7 sqrt(d) + mask")
open(p, "w", encoding="utf-8").write(s)
print("patched")
