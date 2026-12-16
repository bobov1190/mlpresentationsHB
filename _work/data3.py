import json, os
os.environ["HF_HUB_OFFLINE"] = "1"
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

torch.manual_seed(0)
tok = AutoTokenizer.from_pretrained("gpt2")
m = AutoModelForCausalLM.from_pretrained("gpt2", attn_implementation="eager").eval()
wte = m.transformer.wte.weight.detach()
wpe = m.transformer.wpe.weight.detach()
out = {}


def ids_of(s):
    return tok.encode(s)


def r(v, n=2):
    return [round(float(x), n) for x in v]


rows = [" the", " cat", " sat", " on", " dog", " car"]
out["lookup"] = {w: [ids_of(w), r(wte[ids_of(w)[0]][:4])] for w in rows}

cos = torch.nn.functional.cosine_similarity
cat = wte[ids_of(" cat")[0]]
picked = []
for w in [" dog", " kitten", " puppy", " car", " table", " capital"]:
    i = ids_of(w)
    if len(i) == 1:
        picked.append([w, round(float(cos(cat, wte[i[0]], dim=0)), 3), i[0]])
out["cos_picked"] = picked
sims = cos(cat.unsqueeze(0), wte, dim=1)
top = torch.topk(sims, 12)
out["nearest"] = [[tok.decode([int(i)]), round(float(s), 3)] for s, i in zip(top.values, top.indices)]
g = torch.Generator().manual_seed(1)
a = torch.randint(0, wte.shape[0], (20000,), generator=g)
b = torch.randint(0, wte.shape[0], (20000,), generator=g)
rc = cos(wte[a], wte[b], dim=1)
out["cos_random_mean"] = round(float(rc.mean()), 3)
out["cos_random_std"] = round(float(rc.std()), 3)

pair = {}
for s in [" dog bites man", " man bites dog"]:
    ids = ids_of(s)
    vecs = wte[ids]
    pair[s] = {"ids": ids, "pieces": [tok.decode([i]) for i in ids], "sum": r(vecs.sum(0)[:3], 3)}
out["order"] = pair

sent = "The cat sat on the"
ids = ids_of(sent)
tokv = wte[ids][:3, :3]
posv = wpe[:3, :3]
out["posdemo"] = {"pieces": [tok.decode([i]) for i in ids], "ids": ids, "tok": [r(v, 2) for v in tokv], "pos": [r(v, 2) for v in posv], "sum": [r(v, 2) for v in (tokv + posv)]}
out["wpe_shape"] = list(wpe.shape)
out["wte_shape"] = list(wte.shape)

q = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")
out["len_sent"] = {"gpt2": len(ids_of(sent)), "qwen": len(q.encode(sent))}

text = "The cat sat on the mat because it was tired."
ids = ids_of(text)
pcs = [tok.decode([i]) for i in ids]
with torch.no_grad():
    o = m(torch.tensor([ids]), output_attentions=True)
att = torch.stack([a_[0] for a_ in o.attentions])
it_i = pcs.index(" it")
cat_i = pcs.index(" cat")
sc = att[:, :, it_i, cat_i]
best = int(sc.argmax())
bl, bh = best // 12, best % 12
out["attn"] = {
    "pieces": pcs, "layer": bl, "head": bh, "it": it_i, "cat": cat_i,
    "matrix": [[round(float(x), 3) for x in row] for row in att[bl, bh]],
    "it_to_cat": round(float(sc[bl, bh]), 3),
    "heads_above_10pct": int((sc > 0.10).sum()),
    "heads_above_30pct": int((sc > 0.30).sum()),
    "mean_it_to_cat": round(float(sc.mean()), 3),
    "mean_it_to_first": round(float(att[:, :, it_i, 0].mean()), 3),
}

blk = m.transformer.h[0]
n = lambda mod: sum(p.numel() for p in mod.parameters())
out["gpt2_params"] = {"attn": n(blk.attn), "mlp": n(blk.mlp), "block": n(blk), "wte": wte.numel(), "wpe": wpe.numel(), "total": n(m)}

qm = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B", torch_dtype=torch.float32).eval()
qb = qm.model.layers[0]
out["qwen_params"] = {"attn": n(qb.self_attn), "mlp": n(qb.mlp), "block": n(qb)}
cf = qm.config
out["qwen_cfg"] = {"hidden": cf.hidden_size, "heads": cf.num_attention_heads, "kv": cf.num_key_value_heads, "layers": cf.num_hidden_layers}

json.dump(out, open("data3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
