import json, torch, warnings
warnings.filterwarnings("ignore")
from transformers import AutoModelForCausalLM, AutoTokenizer
out = {}
trip = [(" king", " man", " woman", " queen"), (" Paris", " France", " Italy", " Rome"), (" bigger", " big", " small", " smaller")]
for name, hub in [("gpt2", "gpt2"), ("qwen", "Qwen/Qwen2.5-0.5B")]:
    tok = AutoTokenizer.from_pretrained(hub)
    m = AutoModelForCausalLM.from_pretrained(hub, torch_dtype=torch.float32).eval()
    E = m.get_input_embeddings().weight.detach()
    En = E / E.norm(dim=1, keepdim=True)
    res = {}
    for a, b, c, want in trip:
        ids = [tok.encode(w) for w in (a, b, c, want)]
        if any(len(i) != 1 for i in ids):
            res[a] = "multi-token"; continue
        ia, ib, ic, iw = [i[0] for i in ids]
        v = E[ia] - E[ib] + E[ic]
        vn = v / v.norm()
        sims = En @ vn
        for i in (ia, ib, ic): sims[i] = -9
        top = torch.topk(sims, 8)
        rank = int((sims > sims[iw]).sum()) + 1
        res[a] = {"query": "%s - %s + %s" % (a, b, c), "top": [[tok.decode([int(i)]), round(float(s), 3)] for s, i in zip(top.values, top.indices)],
                  "want": want, "want_cos": round(float(sims[iw]), 3), "want_rank": rank,
                  "cos_king_queen": round(float(En[ia] @ En[iw]), 3)}
    out[name] = res
json.dump(out, open("data_analogy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in out.items():
    for a, r in v.items():
        print(k, a, r if isinstance(r, str) else (r["query"], r["top"][:5], r["want"], r["want_cos"], r["want_rank"]))
