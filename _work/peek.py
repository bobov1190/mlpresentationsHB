import pymupdf
d = pymupdf.open(r'..\LLM_GPT_slides_full_v7.pdf')
for i in [1,2,3,len(d)-3,len(d)-2,len(d)-1]:
    print('=== page', i+1); print(d[i].get_text()[:1100])
