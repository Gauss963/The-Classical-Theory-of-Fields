from pathlib import Path
import base64, fitz,requests,time,sys,threading
from concurrent.futures import ThreadPoolExecutor
out=Path('tmp/pdfs/pages')
from queue import Queue
from collections import Counter
def read(n):
 f=out/f'{n:03}.html'
 if f.exists():return
 start=time.time()
 for rep in range(3):
  try:
   with fitz.open("The-Classical-Theory-of-Fields.pdf") as d:
    p=d[n-1];z=1180/p.rect.width
    pix=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY)
   data=base64.b64encode(pix.tobytes()).decode()
   content=[dict(type='image_url',image_url=dict(url='data:image/png;base64,'+data)),dict(type='text',text='OCR this image to HTML. Each block is a div with data-label and data-bbox (x0 y0 x1 y1, normalized 0-1000).')]
   res=requests.post('http://127.0.0.1:58694/v1/chat/completions',json=dict(messages=[dict(role='user',content=content)],temperature=0,max_tokens=5800),timeout=540)
   res.raise_for_status()
   item=res.json()['choices'][0];s=item['message']['content']
   if '<div' not in s:raise RuntimeError('bad html')
   print(n,len(s),item['finish_reason'],round(time.time()-start,1),flush=True)
   f.with_suffix('.part').write_text(s);f.with_suffix('.part').replace(f)
   return
  except Exception as e:print('Error',n,rep,str(e)[:180],flush=True);time.sleep(6)
with ThreadPoolExecutor(6) as pool: list(pool.map(read,[*range(13,415),*range(2,13)]))
