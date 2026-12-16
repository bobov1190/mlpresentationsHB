import json, torch
from transformers import AutoTokenizer, AutoModelForCausalLM

tok = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2", torch_dtype=torch.float32, attn_implementation="eager")
model.eval()

def run(prompt):
    enc = tok(prompt, return_tensors="pt")
    with torch.no_grad():
        out = model(**enc, output_hidden_states=True, output_attentions=True)
    return enc, out

def top(logits, k=5):
    p = torch.softmax(logits, -1)
    v, i = p.topk(k)
    return [(tok.decode([int(a)]), float(b), int(a)) for a, b in zip(i, v)]

res = {}
for prompt in ["The Eiffel Tower is located in the city of", "Paris is the capital of", "Tashkent is the capital of", "The capital of Japan is", "Michael Jordan plays the sport of", "Once upon a time, there was a"]:
    enc, out = run(prompt)
    ids = enc["input_ids"][0].tolist()
    pieces = [tok.decode([i]) for i in ids]
    final = top(out.logits[0, -1], 8)
    ans_id = final[0][2]
    lens = []
    for l, h in enumerate(out.hidden_states):
        if l == len(out.hidden_states) - 1:
            lg = out.logits[0, -1]
        else:
            lg = model.lm_head(model.transformer.ln_f(h[0, -1]))
        lg = lg.detach()
        p = torch.softmax(lg, -1)
        t = top(lg, 3)
        lens.append({"layer": l, "top": t, "p_ans": float(p[ans_id])})
    # attention of last token, averaged over heads, per layer
    att = []
    for l, a in enumerate(out.attentions):
        att.append(a[0, :, -1, :].mean(0).tolist())
    # best head example: head with max attention on some non-first token in layer 9-11
    heads = {}
    for l in (0, 5, 11):
        a = out.attentions[l][0, :, -1, :]
        heads[l] = a.tolist()
    # generation loop
    gen = []
    cur = enc["input_ids"]
    for step in range(6):
        with torch.no_grad():
            lg = model(cur).logits[0, -1]
        t = top(lg, 5)
        gen.append({"text": tok.decode(cur[0]), "top": t})
        cur = torch.cat([cur, torch.tensor([[t[0][2]]])], dim=1)
    res[prompt] = {"ids": ids, "pieces": pieces, "final": final, "lens": lens, "att": att, "heads": heads, "gen": gen}
    print(prompt, pieces, final[:3])
    print([ (d["layer"], d["top"][0][0], round(d["top"][0][1],3)) for d in lens])
    print([g["top"][0][0] for g in gen])
json.dump(res, open("data7.json", "w", encoding="utf-8"), ensure_ascii=False)
