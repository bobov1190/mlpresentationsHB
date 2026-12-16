p = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\build8.py"
s = open(p, encoding="utf-8").read()
# slide 19: bars a bit tighter so the formula below does not collide
s = s.replace("x, y, lw, bw = 79, 218, 90, 290\n    F.hbars(x, y, rows, lw, bw, 1.0, rowh=30,", "x, y, lw, bw = 79, 214, 110, 270\n    F.hbars(x, y, rows, lw, bw, 1.0, rowh=28,")
s = s.replace("ry = y + 5 * 30 + 8", "ry = y + 5 * 28 + 6")
s = s.replace("F.card(560, 206, 321, 176, BLUE)", "F.card(560, 206, 321, 150, BLUE)")
# journey: show the sentence itself
s = s.replace('"ids: " + "  ".join(str(i) for i in ids)', '"\\u201cThe cat sat on the\\u201d \\u2192 " + "  ".join(str(i) for i in ids)')
# heads: add a check question
s = s.replace("        B.para(x + 14, 422, small, 11, \"C\", GRAY, mw=165, lead=13)\n    F.page()",
              "        B.para(x + 14, 422, small, 11, \"C\", GRAY, mw=165, lead=13)\n    F.qa(\"Why many heads and not one big one?\", \"Each head can learn its own pattern. Most heads do other jobs, so we need many to catch things like \\u201cit \\u2192 cat\\u201d.\", y=466)\n    F.page()")
s = s.replace("F.card(x, 362, 190, 84, ORG if i else BLUE)", "F.card(x, 360, 190, 84, ORG if i else BLUE)")
# qwen slide wording
s = s.replace('("Dictionary and window",', '("Vocabulary",')
s = s.replace('"no table; works on much longer texts"', '"nothing to store: position is a rotation"')
s = s.replace('"Russian costs 15 tokens, not 34; much longer text fits"', '"Russian sentence: 15 tokens, not 34"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
