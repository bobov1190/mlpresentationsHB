p = r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\build7.py"
s = open(p, encoding="utf-8").read()
a = "TX(430, 130, [t_(\"p_i=\", INK, 0.12), frac([t_(\"e^{z_i/T}\", INK)], [t_(\"\\\\sum_{j}\", INK, 0.12), t_(\"e^{z_j/T}\", INK)], 1.15)], 23)"
b = "TX(430, 116, [t_(\"p_i=\", INK, 0.12), frac([t_(\"e^{z_i/T}\", INK)], [t_(\"\\\\sum_{j}\", INK, 0.12), t_(\"e^{z_j/T}\", INK)], 1.15)], 20)"
print(a in s)
s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
