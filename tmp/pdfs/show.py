from PIL import Image,ImageChops
import fitz,sys
d=fitz.open('tmp/pdfs/test.pdf')
for i in map(int,sys.argv[1:]):
 a=d[i-1].get_pixmap(matrix=fitz.Matrix(1.9,1.9))
 b=Image.frombytes('RGB',(a.width,a.height),a.samples)
 b.crop(ImageChops.invert(b).getbbox()).save('tmp/pdfs/test%d.png'%i)
