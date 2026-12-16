import re, glob
s = open('build10.py', encoding='utf-8').read()
a = s.index('def section():'); b = s.index('N.OUT9 =')
new = '''def section():
    F.ST["cur"] = 7
    s_tokens()
    shot(225, "Picture it: every token becomes a vector", "The video uses its own sentence, the steps are the same.")
    s_attention()
    shot(330, "Only the last vector predicts what comes next", "It is turned into a probability for every possible token.")
    s_probs()
    shot(345, "Pick one token, add it, repeat", "One token is chosen from the probabilities and appended to the text.")
    s_loop()


_divider = M.divider8
journey, two, params = M.s_journey, N.s_two_kinds, N.s_params_count
qwen, rope, gqa, last = M.s_qwen8, N.s_rope, N.s_gqa, N.H.s_gpt_only
nothing = lambda: None
M.s_journey = N.s_two_kinds = M.s_qwen8 = N.s_rope = N.s_gqa = nothing


def divider(n):
    if n == 2:
        journey()
    if n == 8:
        section()
    _divider(n)


def params_after_kinds():
    two()
    params()


def appendix():
    last()
    F.ST["cur"] = 0
    qwen(); rope(); gqa()


M.divider8 = divider
N.s_params_count = params_after_kinds
N.H.s_gpt_only = appendix
'''
s = s[:a] + new + s[b:]
s = s.replace('head("Step %d' , 'head("Step %d')
s = s.replace('Step 5. Append', 'Step 4. Append').replace('Step 4. The last vector', 'Step 3. The last vector')
s = s.replace('B.T(634, y + 24, repr(tok)', 'B.T(634, y + 24, tok.strip() or "(new line)"')
s = s.replace('    F.qa("Why does the last token matter most here?"', '    B.T(79, 448, "GPT-2 often puts a large share on the very first token. It carries little meaning here; compare the other words.", 12, "C", GRAY)\n    F.qa("Why does the last token matter most here?"')
open('build10.py','w',encoding='utf-8').write(s)
for f in glob.glob('*.py'):
    t = open(f, encoding='utf-8', errors='surrogateescape').read()
    if 'extra slide in station 6' in t and f != 'fix.py':
        open(f,'w',encoding='utf-8',errors='surrogateescape').write(t.replace('extra slide in station 6','see the appendix')); print('fixed', f)
