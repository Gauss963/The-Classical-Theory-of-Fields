from config import *
import fitz,collections
from PIL import Image,ImageChops
d=fitz.open('main.pdf')
r=json.loads((root/'ranges.json').read_text())
for j in range(1,len(d),56):
 im=Image.open(root/f'new{j}.jpg')
 im.thumbnail((908,1140));im.save(root/f'contact{j}.jpg',quality=93)
for j in [21]:
 p=root/f'plate{j}.png';im=Image.open(p);im.crop((0,0,im.width,572)).save(p)
for i,p in enumerate(d,1):
 if i==1:continue
 im=Image.open(root/'render'/'new'/f'{i:03}.png')
 v=ImageChops.invert(im).getbbox()
 if v and (v[0]<107 or v[2]>883 or v[3]>1364 or v[1]<33):print('ink',i,v)
 if i>14 and i<386 and len(p.get_text().strip())<250:print('short',i,repr(p.get_text()[:73]))
for i in [22,41,74,186,202,203,242,272,299,302,303,337,342,343,397,408]:
 a,b=r[i-1]
 print(i,a,b,repr(d[a-1].get_text()[:85]),repr(d[b-1].get_text()[-70:]))
