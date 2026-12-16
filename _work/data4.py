import json, math, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
out = {}
gt = AutoTokenizer.from_pretrained('gpt2'); g = AutoModelForCausalLM.from_pretrained('gpt2').eval()
qt = AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B'); q = AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-0.5B').eval()

# ---- logits / temperature on "The cat sat on the"
ids = gt("The cat sat on the", return_tensors='pt').input_ids
lg = g(ids).logits[0, -1]
top = torch.topk(lg, 8)
out['vocab'] = int(lg.shape[0])
out['logits'] = [[gt.decode(int(i)), round(float(v), 2)] for v, i in zip(top.values, top.indices)]
out['logit_mean'] = round(float(lg.mean()), 2)
for T in (0.5, 1.0, 2.0):
    p = torch.softmax(lg / T, -1)
    sp, _ = torch.sort(p, descending=True)
    cs = torch.cumsum(sp, 0)
    out['T%s' % T] = {'top': [[gt.decode(int(i)), round(float(p[i]), 4)] for i in top.indices],
                      'n90': int((cs < 0.9).sum()) + 1, 'top1': round(float(sp[0]), 4)}

# ---- per-token loss
def losses(model, tok, text, bos=None):
    t = tok(text, return_tensors='pt').input_ids[0].tolist()
    ids_ = ([bos] if bos is not None else []) + t
    x = torch.tensor([ids_])
    lp = torch.log_softmax(model(x).logits[0], -1)
    res = []
    for i in range(len(ids_) - 1):
        tgt = ids_[i + 1]
        res.append([tok.decode(tgt), round(float(lp[i, tgt].exp()), 4), round(float(-lp[i, tgt]), 3)])
    return res

for name, text in [('good', 'The cat sat on the mat.'), ('shuffled', 'mat the on sat cat The.')]:
    r = losses(g, gt, text, bos=gt.eos_token_id)
    m = sum(x[2] for x in r) / len(r)
    out['loss_gpt2_' + name] = {'rows': r, 'mean': round(m, 3), 'ppl': round(math.exp(m), 1)}
rq = losses(q, qt, 'The cat sat on the mat.')
mq = sum(x[2] for x in rq) / len(rq)
out['loss_qwen_good'] = {'rows': rq, 'mean': round(mq, 3), 'ppl': round(math.exp(mq), 1)}

# ---- tokenization traps
def pieces(tok, s): return [tok.decode(i) for i in tok(s).input_ids]
out['traps'] = {s: {'gpt2': pieces(gt, s), 'qwen': pieces(qt, s)} for s in [' strawberry', ' 9.11', ' 12345678']}

# ---- config facts
out['gpt2_cfg'] = {'act': g.config.activation_function, 'inner': 4 * g.config.n_embd}
out['qwen_cfg'] = {'act': q.config.hidden_act, 'inter': q.config.intermediate_size, 'hidden': q.config.hidden_size, 'ctx': q.config.max_position_embeddings}
json.dump(out, open('data4.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
