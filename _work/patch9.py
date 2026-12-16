p = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\build8.py"
s = open(p, encoding="utf-8").read()
s = s.replace('    fT8(79, 398, "two random tokens", 1, white)   # triggers the cosine formula drawn by the formula layer\n', '')
s = s.replace('    top = D3["topk"]["gpt2"]["The cat sat on the"][:2] if "topk" in D3 else None\n', '')
s = s.replace('"The cat sat on the\\n" + "  ".join(str(i) for i in ids)', '"ids: " + "  ".join(str(i) for i in ids)')
open(p, "w", encoding="utf-8").write(s)
print("ok")
