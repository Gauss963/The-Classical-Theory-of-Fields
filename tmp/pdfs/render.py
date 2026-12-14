import fitz,sys,re
from pathlib import Path
from PIL import Image,ImageDraw
q=Path('tmp/pdfs');root=q/'render'
def renders(label,path):
 d=fitz.open(path)
 (root/label).mkdir(parents=True,exist_ok=True)
 for i,p in enumerate(d,1):
  f=root/label/f'{i:03}.png'
  if label=='old' and f.exists():continue
  z=1400/p.rect.height
  pix=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY if label=='old' else fitz.csRGB)
  pix.save(str(f))
  if i>1 and label=='new':
   w=[a for a in p.get_text('words') if a[0]<62 or a[2]>533 or a[1]<21 or a[3]>822]
   if w:print('edge',i,[(round(a[0]),round(a[2]),a[4][:11]) for a in w][:4])
 print(label,len(d),flush=True)
 return d
def grid(d,label):
 for n in range(1,len(d)+1,56):
  sheet=Image.new('RGB',(8*151,7*220),'#ccd0d6')
  for j in range(n,min(n+56,len(d)+1)):
   im=Image.open(root/label/f'{j:03}.png')
   im.thumbnail((147,215))
   x=(j-n)%8*151;y=(j-n)//8*220
   sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x+2,y+1),str(j),fill='#b01e15')
  sheet.save(q/f'{label}{n}.jpg',quality=91)
if __name__=='__main__':
 a=renders('new','main.pdf')
 grid(a,'new')
 b=renders('old','The-Classical-Theory-of-Fields.pdf')
 grid(b,'old')
