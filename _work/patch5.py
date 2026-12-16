p = "build5.py"
s = open(p, encoding="utf-8").read()

a = ('Keep the smallest set of tokens whose probabilities add up to p, for example 0.9. The set is %s tokens at T = 1 here, '
     'but only %s at T = 0.5." % (num(D4["T1.0"]["n90"]), num(D4["T0.5"]["n90"])), None)]')
b = 'Keep the smallest set of tokens whose probabilities add up to p. Common choice: p = 0.9.", None)]'
assert a in s; s = s.replace(a, b)

a2 = 'Like guessing among about %d equally likely tokens at every step." % round(d["ppl"])'
b2 = 'Like guessing among about %.1f equally likely tokens at every step." % d["ppl"]'
assert a2 in s; s = s.replace(a2, b2)

a3 = '    qa("Where does the \\u201cchat\\u201d live?"'
b3 = ('    by = ly + 34 + 98\n'
      '    B.box(79, by, 802, 104, fill=HexColor("#F4F8FB"), stroke=LINE, r=3)\n'
      '    fT(93, by + 20, "WHAT THE MODEL READS, LINE BREAKS INCLUDED", 9, ORG, "CB")\n'
      '    for k, ln in enumerate([l for l in D5["template"].split(chr(10)) if l]):\n'
      '        fT(93, by + 40 + k * 15, ln, 11.5, INK, "M")\n'
      + a3)
assert a3 in s; s = s.replace(a3, b3, 1)
open(p, "w", encoding="utf-8").write(s)
print("patched")
