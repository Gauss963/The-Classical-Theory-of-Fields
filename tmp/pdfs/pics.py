from pathlib import Path
import fitz,re
from PIL import Image,ImageDraw
d=fitz.open('The-Classical-Theory-of-Fields.pdf')
def cut(n,x,y,r,b,k):
 q=d[n-1].get_pixmap(matrix=fitz.Matrix(k,k),clip=(x,y,r,b),colorspace=fitz.csGRAY)
 return Image.frombytes('L',(q.width,q.height),q.samples)
def sheet(items,w=345,cols=3):
 cells=[]
 for n,y,h,*a in items:
  x,r=a or (9,409)
  q=cut(n,x,y-h,r,y+12,w/(r-x))
  cells.append(q)
 rows=[cells[i:i+cols] for i in range(0,len(cells),cols)]
 heights=[max(q.height for q in row) for row in rows]
 out=Image.new('L',((w+3)*cols,sum(heights)+len(rows)*3),235)
 y=0
 for row,h in zip(rows,heights):
  for j,q in enumerate(row):out.paste(q,((w+3)*j,y+h-q.height))
  y+=h+3
 out.save('tmp/pdfs/s.png')
