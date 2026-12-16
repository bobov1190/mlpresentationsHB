import re
p = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\build7.py"
s = open(p, encoding="utf-8").read()

# 1 mini formula contrast + K^T as K^T roman
s = s.replace('return base if active is None else (ORG if k in active else SOFT)', 'return base if active is None else (ORG if k in active else MID)')
s = s.replace('K^{\\\\top}', 'K^{\\\\mathrm{T}}')
s = s.replace('TX(881, 40, att_inline(active), 13, "r")', 'TX(881, 40, att_inline(active), 15, "r")')
s = s.replace('_ofT = F.fT\n', '_ofT = F.fT\nMID = HexColor("#8E99A6")\n', 1)
s = s.replace('import numpy as np\nimport texlib as T', 'import numpy as np\nfrom reportlab.lib.colors import HexColor\nimport texlib as T', 1)

# 2 step4 block layout
a = s.index('    if s.startswith("Example, the row of") and y == 346:')
b = s.index('    if s.startswith("exp(")')
new = '''    if s.startswith("Example, the row of") and y == 346:
        Ss = F.TY["Ss"]; a, b = Ss[1, 0], Ss[1, 1]; e1, e2 = math.exp(a), math.exp(b); sm = e1 + e2
        _ofT(79, 366, "General form", 13.5, INK, "CB"); _ofT(79, 385, "for any list of scores z", 12, GRAY)
        TX(300, 368, [t_("\\\\mathrm{softmax}(z)_i=", INK, 0.12), frac([t_("e^{z_i}", ORG)], [t_("\\\\sum_{j}", BLUE, 0.12), t_("e^{z_j}", BLUE)], 1.15)], 19, "l")
        _ofT(79, 428, "Our row for \\u201ccat\\u201d", 13.5, INK, "CB"); _ofT(79, 446, "z = (%.2f, %.2f)" % (a, b), 12, GRAY)
        TX(300, 432, [frac([t_("e^{%.2f}" % a, ORG)], [t_("e^{%.2f}+e^{%.2f}" % (a, b), BLUE)]), t_("=", INK, 0.1),
                      frac([t_("%.1f" % e1, ORG)], [t_("%.1f" % sm, BLUE)]), t_("=%.2f" % (e1 / sm), INK, 0.5),
                      frac([t_("e^{%.2f}" % b, ORG)], [t_("e^{%.2f}+e^{%.2f}" % (a, b), BLUE)]), t_("=", INK, 0.1),
                      frac([t_("%.1f" % e2, ORG)], [t_("%.1f" % sm, BLUE)]), t_("=%.2f" % (e2 / sm), INK, 0)], 15, "l")
        return
'''
s = s[:a] + new + s[b:]

# 4 head formula up
s = s.replace('def f_head(cx, y, size):\n    TX(cx, y,', 'def f_head(cx, y, size):\n    TX(cx, y - 10,')
# 5 title
s = s.replace('"The famous picture: every box is a station you finished"', '"The famous picture: now every box makes sense"')
# 6 remove closing
s = s.replace('H.s_picture(); H.s_gpt_only(); s_closing()', 'H.s_picture(); H.s_gpt_only()')
# block sizes
s = s.replace('(\\\\mathrm{Norm}(x))", INK, 0)], size * 1.1)', '(\\\\mathrm{Norm}(x))", INK, 0)], size * 1.25)')
open(p, "w", encoding="utf-8").write(s)
print("K^T count", s.count("mathrm{T}"), s.count("size * 1.25"))
