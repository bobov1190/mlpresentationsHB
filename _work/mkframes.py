import subprocess, os, imageio_ffmpeg
from PIL import Image, ImageDraw
ff = imageio_ffmpeg.get_ffmpeg_exe()
os.makedirs('frames_raw', exist_ok=True)
vids = {
 'ch5': (r'..\But_what_is_a_GPT_Visual_intro_to_transformers___Chapter_5,_Deep.mp4',
   [125,205,225,238,255,268,290,305,330,345,355,740,795,830,845,885,900,925,975,1020,1050,1100,1150,1205,1260,1305,1360,1395,1440,1480,1515,1535]),
 'ch6': (r'vid\ch6.mp4',
   [125,160,175,215,260,290,335,375,430,470,520,555,610,640,720,760,830,870,900,930,975,1010,1075,1130,1215,1265,1330,1385,1440,1480,1515,1560]),
 'ch7': (r'vid\ch7.mp4',
   [100,170,240,300,330,375,420,470,540,600,650,700,745,790,870,915,975,1020,1060,1120,1170,1215,1260,1310,1340,1385,1430,1475,1510]),
}
for name,(path,ts) in vids.items():
    for t in ts:
        out = f'frames_raw/{name}_{t:05d}.png'
        if not os.path.exists(out):
            subprocess.run([ff,'-y','-loglevel','error','-ss',str(t),'-i',path,'-frames:v','1','-vf','scale=640:-1',out])
    files = [f'frames_raw/{name}_{t:05d}.png' for t in ts if os.path.exists(f'frames_raw/{name}_{t:05d}.png')]
    for s in range(0,len(files),12):
        chunk = files[s:s+12]
        ims=[Image.open(f) for f in chunk]; w,h = ims[0].size
        sheet = Image.new('RGB',(w*3//2*1, 1),'white')
        W,H = w//2, h//2
        sheet = Image.new('RGB',(W*3,H*4),'white')
        for k,(f,im) in enumerate(zip(chunk,ims)):
            im = im.resize((W,H)); d = ImageDraw.Draw(im)
            tt = int(os.path.basename(f).split('_')[1].split('.')[0])
            d.rectangle([0,0,70,16],fill='black'); d.text((3,2),f'{tt//60}:{tt%60:02d}',fill='yellow')
            sheet.paste(im,((k%3)*W,(k//3)*H))
        sheet.save(f'frames_raw/sheet_{name}_{s//12+1}.png')
print('ok')
