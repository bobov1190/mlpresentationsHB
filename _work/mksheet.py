import pymupdf
from PIL import Image
d = pymupdf.open(r'..\LLM_GPT_slides_full_v7.pdf')
print(len(d), d[0].rect)
ims=[]
for i,p in enumerate(d):
    pm = p.get_pixmap(matrix=pymupdf.Matrix(0.5,0.5))
    im = Image.frombytes('RGB',(pm.width,pm.height),pm.samples); ims.append(im)
w,h = ims[0].size
for s in range(0,len(ims),12):
    chunk = ims[s:s+12]
    sheet = Image.new('RGB',(w*3,h*4),'white')
    for k,im in enumerate(chunk):
        sheet.paste(im,((k%3)*w,(k//3)*h))
    sheet.save(f'v7prev/sheet_{s//12+1}.png')
print(w,h)
