import json, torch
from transformers import AutoTokenizer, AutoModelForCausalLM

NAMES = {"gpt2": "gpt2", "qwen": "Qwen/Qwen2.5-0.5B"}
PROMPTS = ["The capital of Uzbekistan is", "The cat sat on the"]
SENTS = [
    "The cat sat on the mat.",
    "Unbelievably, tokenization works.",
    "Tashkent is a beautiful city",
    "Toshkent chiroyli shahar",
    "Ташкент — красивый город",
]
out = {"models": {}}
for key, name in NAMES.items():
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.float32)
    model.eval()
    cfg = model.config
    info = {
        "name": name,
        "vocab_tokenizer": len(tok),
        "vocab_config": cfg.vocab_size,
        "n_layers": getattr(cfg, "n_layer", None) or cfg.num_hidden_layers,
        "hidden": getattr(cfg, "n_embd", None) or cfg.hidden_size,
        "heads": getattr(cfg, "n_head", None) or cfg.num_attention_heads,
        "kv_heads": getattr(cfg, "num_key_value_heads", None),
        "ctx": getattr(cfg, "n_positions", None) or cfg.max_position_embeddings,
        "ffn": getattr(cfg, "n_inner", None) or getattr(cfg, "intermediate_size", None),
        "params": sum(p.numel() for p in model.parameters()),
        "tie": bool(getattr(cfg, "tie_word_embeddings", False)),
        "act": getattr(cfg, "activation_function", None) or getattr(cfg, "hidden_act", None),
    }
    toks = {}
    for s in SENTS:
        ids = tok(s)["input_ids"]
        toks[s] = {"ids": ids, "pieces": [tok.decode([i]) for i in ids]}
    nxt = {}
    gen = {}
    for p in PROMPTS:
        enc = tok(p, return_tensors="pt")
        with torch.no_grad():
            logits = model(**enc).logits[0, -1]
        probs = torch.softmax(logits, -1)
        top = torch.topk(probs, 10)
        nxt[p] = [[tok.decode([int(i)]), float(v)] for v, i in zip(top.values, top.indices)]
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=12, do_sample=False,
                               pad_token_id=tok.eos_token_id)
        gen[p] = tok.decode(g[0][enc["input_ids"].shape[1]:])
    out["models"][key] = {"info": info, "tokens": toks, "next": nxt, "greedy": gen}
    print(key, "done", info["params"])
json.dump(out, open("data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
