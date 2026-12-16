s = open('build3.py', encoding='utf-8').read()
marker = 'if __name__ == "__main__":'
head = s.split(marker)[0].replace('part1_v3.pdf', 'part1_v4.pdf')
p1 = open('new_part1.py', encoding='utf-8').read()
p2 = open('new_part2.py', encoding='utf-8').read()
p2 = p2.replace('        clabels(mx, 258, 60, 10.5) if False else None\n', '')
open('build4.py', 'w', encoding='utf-8').write(head + p1 + p2)
print('merged', len(head), len(p1), len(p2))
