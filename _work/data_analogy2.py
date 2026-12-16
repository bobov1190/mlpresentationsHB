import json, torch, warnings
warnings.filterwarnings("ignore")
from transformers import AutoModelForCausalLM, AutoTokenizer
tok = AutoTokenizer.from_pretrained("gpt2")
m = AutoModelForCausalLM.from_pretrained("gpt2", torch_dtype=torch.float32).eval()
E = m.get_input_embeddings().weight.detach()
ws = [" king", " man", " woman", " queen"]
ids = [tok.encode(w)[0] for w in ws]
X = torch.stack([E[i] for i in ids])
Xc = X - X.mean(0)
U, S, Vt = torch.linalg.svd(Xc, full_matrices=False)
P = (Xc @ Vt[:2].T)
k, mn, wm, q = X
cos = lambda a, b: float(a @ b / (a.norm() * b.norm()))
res = {"words": ws, "xy": [[round(float(a), 3), round(float(b), 3)] for a, b in P],
       "var2": round(float((S[:2] ** 2).sum() / (S ** 2).sum()), 3),
       "cos_arrows": round(cos(q - k, wm - mn), 3), "cos_arrows2": round(cos(k - mn, q - wm), 3),
       "cos_wm_q_vs_rand": None}
a = json.load(open("data_analogy.json", encoding="utf-8"))
res["gpt2"] = a["gpt2"]; res["qwen"] = a["qwen"]
json.dump(res, open("data_analogy2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(res["xy"], res["var2"], res["cos_arrows"], res["cos_arrows2"])
