import fitz,re
from PIL import Image,ImageDraw,ImageChops
from pathlib import Path
d=fitz.open('main.pdf')
z=fitz.open('tmp/pdfs/test.pdf')
w=400;h=286
items={}
for p in d:
 for b in p.get_text('dict',flags=0)['blocks']:
  for ln in b['lines']:
   t=''.join(s['text'] for s in ln['spans']).strip()
   if (m:=re.fullmatch(r'Fig\. (\d+)',t)):
    i=int(m[1]);box=ln['bbox'];x=(box[0]+box[2])*.5;y=box[1]
    pix=z[i-1].get_pixmap()
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    left,top,right,bottom=ImageChops.invert(im).getbbox()
    width=max(right-pix.width/2,pix.width/2-left)*2+9;height=bottom-top+19
    q=p.get_pixmap(matrix=fitz.Matrix(2.25,2.25),clip=(x-width/2,y-height,x+width/2,y))
    items[i]=(p.number+1,Image.frombytes('RGB',(q.width,q.height),q.samples))
assert sorted(items)==list(range(1,len(items)+1))
for n in range(1,len(items)+1,20):
 out=Image.new('RGB',(w*4,h*5),'#ddd')
 for i in range(n,min(n+20,len(items)+1)):
  pg,im=items[i]
  x=(i-n)%4*w;y=(i-n)//4*h
  im.thumbnail((w-10,h-12))
  out.paste('white',(x,y,x+w-2,y+h-2))
  out.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
  ImageDraw.Draw(out).text((x+3,y+3),str(i),fill='#832202')
 out.save('tmp/pdfs/plate%d.png'%n)
print([i[0] for i in items.values()])
