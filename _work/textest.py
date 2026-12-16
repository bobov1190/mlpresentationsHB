import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import texlib as T
INK, BLUE, ORG, GRAY, GRN = "#1f2937", "#1F5F8B", "#F26B1D", "#6B7280", "#2E7D5B"
tests = {
 "att": [("\\mathrm{Attention}(", INK, 0.02), ("Q", ORG, 0.1), (",", INK, 0.1), ("K", BLUE, 0.1), (",", INK, 0.1), ("V", GRN, 0.02), (")=", INK, 0.2),
         ("\\mathrm{softmax}", INK, 0.08), ("paren", "(", INK, 2.3), ("frac", [("Q", ORG, 0.04), ("K^{\\top}", BLUE)], [("\\sqrt{d_k}", GRAY)]),
         ("+\\mathrm{mask}", GRAY, 0.15), ("paren", ")", INK, 2.3), ("V", GRN)],
 "swi": [("W_{\\mathrm{down}}\\left(\\mathrm{SiLU}(W_{\\mathrm{gate}}x)\\odot(W_{\\mathrm{up}}x)\\right)", INK)],
 "cos": [("\\cos(a,b)=", INK, 0.1), ("frac", [("a\\cdot b", INK)], [("\\Vert a\\Vert\\,\\Vert b\\Vert", INK)])],
 "ce": [("L=-", INK, 0.04), ("\\sum_{i}", INK, 0.06), ("y_i", ORG, 0.06), ("\\ln\\,", INK, 0.0), ("p_i", BLUE, 0.2), ("=\\;-\\ln\\,", INK, 0), ("p_{\\mathrm{correct}}", BLUE)],
 "arrow": [("x\\leftarrow x+\\mathrm{Attn}(\\mathrm{Norm}(x));\\quad w\\leftarrow w-\\eta\\,\\nabla_w L", INK)],
 "tmp": [("p_i=", INK, 0.1), ("frac", [("e^{z_i/T}", INK)], [("\\sum_{j}e^{z_j/T}", INK)])],
}
for k, v in tests.items():
    p, w, h = T.render(v, 30)
    print(k, p, round(w), round(h))
