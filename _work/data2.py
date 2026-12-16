import json, re, collections
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
tk = AutoTokenizer.from_pretrained("gpt2")
m = AutoModelForCausalLM.from_pretrained("gpt2").eval()
out = {}
s = "Tashkent is the capital of Uzbekistan."
out["sent"] = s
out["chars"] = len(s)
out["words"] = len(s.split())
ids = tk(s)["input_ids"]
out["ids"] = ids
out["pieces"] = [tk.decode([i]) for i in ids]
out["the"] = [tk.encode("the"), tk.encode(" the"), tk.encode("The")]
out["unb"] = [(tk.decode([i]), i) for i in tk("unbelievably")["input_ids"]]
x = tk("I am going to", return_tensors="pt")
with torch.no_grad():
    p = torch.softmax(m(**x).logits[0, -1], -1)
v, i = p.topk(3)
out["phone"] = [(tk.decode([int(a)]), round(float(b), 4)) for a, b in zip(i, v)]
x = tk("The cat sat on the", return_tensors="pt")
with torch.no_grad():
    p = torch.softmax(m(**x).logits[0, -1], -1)
v, i = p.topk(5)
out["top5"] = [(tk.decode([int(a)]), float(b)) for a, b in zip(i, v)]
out["top5_sum"] = float(v.sum())
out["p_sum"] = float(p.sum())

words = {"low": 5, "lower": 2, "newest": 6, "widest": 3}
vocab = {tuple(w): c for w, c in words.items()}
merges = []
for step in range(6):
    pairs = collections.Counter()
    for w, c in vocab.items():
        for a, b in zip(w, w[1:]):
            pairs[(a, b)] += c
    best = max(pairs.items(), key=lambda kv: (kv[1], -ord(kv[0][0][0]), -ord(kv[0][1][0])))
    (a, b), c = best
    nv = {}
    for w, cnt in vocab.items():
        w2, j = [], 0
        while j < len(w):
            if j < len(w) - 1 and w[j] == a and w[j + 1] == b:
                w2.append(a + b); j += 2
            else:
                w2.append(w[j]); j += 1
        nv[tuple(w2)] = cnt
    vocab = nv
    merges.append((a, b, c, [" ".join(w) + f"  x{cnt}" for w, cnt in vocab.items()]))
out["bpe"] = merges
out["sizes"] = {"gpt2_emb": 768 * 50257, "qwen_emb": 896 * 151936}
json.dump(out, open("data2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
