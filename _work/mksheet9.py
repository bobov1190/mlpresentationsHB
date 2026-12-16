import pymupdf, sys
from PIL import Image
d = pymupdf.open(r'..\LLM_GPT_slides_full_v9.pdf')
print(len(d))
ims=[]
for p in d:
    pm = p.get_pixmap(matrix=pymupdf.Matrix(0.45,0.45))
    ims.append(Image.frombytes('RGB',(pm.width,pm.height),pm.samples))
w,h = ims[0].size
for s in range(0,len(ims),12):
    ch = ims[s:s+12]
    sh = Image.new('RGB',(w*3,h*4),'white')
    for k,im in enumerate(ch): sh.paste(im,((k%3)*w,(k//3)*h))
    sh.save(f'v9prev/sheet_{s//12+1}.png')
