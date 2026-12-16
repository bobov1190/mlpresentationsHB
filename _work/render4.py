import pymupdf
d = pymupdf.open(r'..\LLM_GPT_slides_part1_v4.pdf')
print(len(d))
for i, p in enumerate(d):
    p.get_pixmap(dpi=64).save(f'v4_{i+1:02d}.png')
