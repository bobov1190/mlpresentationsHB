import json, torch
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoConfig
out = {}
names = {"gpt2": "gpt2", "qwen": "Qwen/Qwen2.5-0.5B"}
toks, models, cfgs = {}, {}, {}
for k, n in names.items():
    toks[k] = AutoTokenizer.from_pretrained(n)
    models[k] = AutoModelForCausalLM.from_pretrained(n, torch_dtype=torch.float32).eval()
    cfgs[k] = AutoConfig.from_pretrained(n).to_dict()
out["cfg"] = {k: {x: cfgs[k].get(x) for x in ["vocab_size", "n_positions", "max_position_embeddings", "n_layer", "num_hidden_layers", "n_embd", "hidden_size", "n_head", "num_attention_heads", "num_key_value_heads", "intermediate_size", "n_inner", "tie_word_embeddings"]} for k in names}
out["tok_len"] = {k: len(toks[k]) for k in names}
out["params"] = {k: sum(p.numel() for p in models[k].parameters()) for k in names}

def topk(k, text, n=10):
    ids = toks[k](text, return_tensors="pt")
    with torch.no_grad():
        lg = models[k](**ids).logits[0, -1]
    p = torch.softmax(lg, -1)
    v, i = p.topk(n)
    return [(toks[k].decode([int(a)]), round(float(b), 4)) for a, b in zip(i, v)]

def gen(k, text, n=12):
    ids = toks[k](text, return_tensors="pt")
    with torch.no_grad():
        o = models[k].generate(**ids, max_new_tokens=n, do_sample=False, pad_token_id=toks[k].eos_token_id)
    return toks[k].decode(o[0][ids["input_ids"].shape[1]:])

prompts = ["The capital of Uzbekistan is", "The cat sat on the", "Once upon a time"]
out["topk"] = {k: {p: topk(k, p) for p in prompts} for k in names}
out["gen"] = {k: {p: gen(k, p) for p in prompts} for k in names}

def pieces(k, s):
    ids = toks[k](s)["input_ids"]
    return [toks[k].decode([i]) for i in ids], ids

sents = ["Tashkent is the capital of Uzbekistan.", "Toshkent - O'zbekiston poytaxti.", "Ташкент — столица Узбекистана.", "unbelievably", "ChatGPT"]
out["tokenize"] = {k: {s: pieces(k, s) for s in sents} for k in names}

steps = []
text = "The cat sat on the"
for _ in range(4):
    tk = topk("gpt2", text, 3)
    steps.append((text, tk))
    text += tk[0][0]
out["steps"] = steps
out["eos"] = {k: toks[k].eos_token for k in names}
out["special_qwen"] = [t for t in toks["qwen"].get_added_vocab()][:6]
json.dump(out, open(r"C:\Users\bobov\Desktop\mlpresentationsHB\_work\data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
