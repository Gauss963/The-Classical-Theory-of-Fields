from config import *
import collections,sys,unicodedata,fitz,difflib
raw=json.loads((root/'lines.json').read_text())
def words(s):
 s=unicodedata.normalize('NFKC',s).lower()
 s=re.sub(r'[-\xad]\s*\n','',s)
 return re.findall('[a-z]{4,}',s)
def review(c):
 text=Path(f'chapter{c}.tex').read_text()
 pages={int(i):s for i,s in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',text,re.S)}
 labels=re.findall(r'\\tag\{(\d+\.\d+[a-z]?)\}',text)
 assert list(pages)==list(range(starts[c-1],max(pages)+1))
 for sec in dict.fromkeys(a.split('.')[0] for a in labels):
  b=[int(a.split('.')[1]) for a in labels if a.startswith(sec+'.') and a[-1].isdigit()]
  if b and b!=list(range(1,max(b)+1)):print('numbering',sec,b)
 for n,s in pages.items():
  ls=raw[n-1]
  a=words('\n'.join(t for x,y,r,b,t in ls if y>17))
  z=re.sub(r'\\(solution|problem)\b',r' \1 ',s)
  z=re.sub(r'\\[a-zA-Z]+',' ',z)
  b=words(z)
  miss=list(dict.fromkeys(v for v in a if v not in b and v not in ('grad','curl','const','constant','chapter')))
  add=list(dict.fromkeys(v for v in b if v not in a and v not in ('source','figure','htbp','figures','constant','ideal','fluids','scshape')))
  if miss or add:print(n,' '.join(miss)[:220],'|',' '.join(add)[:140])
  for x,y,r,u,t in ls:
   if x>357 and re.fullmatch(r'\(\d+\.\d+[a-z]?\)',t) and t[1:-1] not in labels:print('missing tag?',n,t)
  if s.count('$')%2:print('math?',n)
  for j in re.findall(r'\\\[(.*?)\\\]|\$([^$]*)\$',s,re.S):
   t=''.join(j)
   if re.search(r'(?<![a-zA-Z\\])([A-Za-z]?d[a-zA-Z]{1,2}|grad|curl|div|[a-zA-Z]*e\^)(?![a-zA-Z])|\\mathbf\{d\}|\\triangle\b|\\nabla\\times\s*[^\\ (]',t):
    print('math',n,t[:85])
 print(c,max(pages),len(labels),'tags',text.count(r'\section{'),'sections',text.count(r'\problem '),'problems',text.count(r'\solution '),'solutions')
for c in map(int,sys.argv[1:]):review(c)
