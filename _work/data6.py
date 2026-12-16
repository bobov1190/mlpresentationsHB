import json, torch
from transformers import AutoModelForCausalLM
m = AutoModelForCausalLM.from_pretrained("gpt2", torch_dtype=torch.float32).eval()
wpe = m.transformer.wpe.weight.detach()
wte = m.transformer.wte.weight.detach()
n = torch.nn.functional.normalize(wpe, dim=1)
C = (n @ n.T)
out = {}
out["heat"] = [[round(float(C[i, j]), 2) for j in range(1, 11)] for i in range(1, 11)]
avg = {}
for k in (1, 2, 5, 20, 100, 500):
    avg[k] = round(float(torch.diagonal(C, offset=k).mean()), 2)
out["avg"] = avg
g = torch.Generator().manual_seed(0)
r = torch.randn(1024, 768, generator=g) * 0.01
rn = torch.nn.functional.normalize(r, dim=1)
out["rand_adj"] = round(float((rn[1:] * rn[:-1]).sum(1).mean()), 2)
out["rand_far"] = round(float((rn[:-500] * rn[500:]).sum(1).mean()), 2)
out["shape"] = list(wpe.shape)
out["norm_wpe_1_10"] = round(float(wpe[1:11].norm(dim=1).mean()), 2)
out["norm_wte_the_cat"] = [round(float(wte[464].norm()), 2), round(float(wte[3797].norm()), 2)]
json.dump(out, open("data6.json", "w", encoding="utf-8"))
print(out["avg"], out["rand_adj"], out["rand_far"], out["norm_wpe_1_10"], out["norm_wte_the_cat"])
print(out["heat"][0][:6], out["heat"][4][:6])

out['words'] = {str(i): [round(float(v), 3) for v in wte[i][:3]] for i in (3290, 26081, 582)}
json.dump(out, open('data6.json', 'w', encoding='utf-8'))
print(out['words'])
