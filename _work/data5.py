import json, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
out = {}
base_t = AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B'); base = AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-0.5B').eval()
ins_t = AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct'); ins = AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct').eval()

def gen(model, tok, text, n=40):
    x = tok(text, return_tensors='pt')
    y = model.generate(**x, max_new_tokens=n, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(y[0][x.input_ids.shape[1]:], skip_special_tokens=False)

Q = 'What is the capital of Uzbekistan?'
out['question'] = Q
out['base_raw'] = gen(base, base_t, Q)
msgs = [{'role': 'user', 'content': Q}]
tmpl = ins_t.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
out['template'] = tmpl
ids = ins_t(tmpl).input_ids
out['template_pieces'] = [ins_t.decode(i) for i in ids]
out['template_n'] = len(ids)
out['instruct_chat'] = gen(ins, ins_t, tmpl, 40)
out['base_on_template'] = gen(base, base_t, tmpl, 40)
out['instruct_raw'] = gen(ins, ins_t, Q, 40)

Q2 = 'Write one sentence about a cat.'
tmpl2 = ins_t.apply_chat_template([{'role': 'user', 'content': Q2}], tokenize=False, add_generation_prompt=True)
out['q2'] = Q2
out['base_q2'] = gen(base, base_t, Q2, 30)
out['instruct_q2'] = gen(ins, ins_t, tmpl2, 30)
json.dump(out, open('data5.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
