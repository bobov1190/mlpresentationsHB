s = open('build4.py', encoding='utf-8').read()
i = s.index('    for t in ["This is 1 head of 144')
j = s.index('        y = B.para(rx, y, t, 12.5, mw=410, lead=15.5) + 6', i)
new = '''    for t in ["This is 1 head out of 144 (12 layers \\u00d7 12 heads). We picked the one that sends the most weight from \\u201cit\\u201d to \\u201ccat\\u201d: %d%%." % round(a["it_to_cat"] * 100),
              "A typical head does not do this: on average \\u201cit\\u201d gives \\u201ccat\\u201d only %.1f%%. That is why GPT-2 has many heads." % (a["mean_it_to_cat"] * 100)]:
'''
s = s[:i] + new + s[j:]
s = s.replace('"No. We searched 144 heads for this one. Most heads do other jobs, and each token needs many such patterns, which is why there are many heads."',
              '"No. Most heads do other jobs. We searched all 144 heads to find this one."')
open('build4.py', 'w', encoding='utf-8').write(s)
print('patched')
