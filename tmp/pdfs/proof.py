import fitz,sys
from PIL import Image,ImageDraw
def grid(f,a,b,c=4,w=295):
 d=fitz.open(f)
 out=Image.new("RGB",(c*(w+3),((b-a)//c+1)*int(w*1.42+5)),"#ccd0d6")
 for j in range(a,min(len(d),b)+1):
  p=d[j-1]
  q=p.get_pixmap(matrix=fitz.Matrix(w/p.rect.width,w/p.rect.width))
  im=Image.frombytes("RGB",(q.width,q.height),q.samples)
  out.paste(im,((j-a)%c*(w+3),(j-a)//c*int(w*1.42+5)))
 out.save("tmp/pdfs/pr.jpg",quality=94)
if __name__=='__main__':grid(sys.argv[1],*map(int,sys.argv[2:]))
