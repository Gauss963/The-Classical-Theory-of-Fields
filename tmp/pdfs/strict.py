from config import *
import fitz,collections,unicodedata
from bs4 import BeautifulSoup
d=fitz.open('main.pdf')
names=d.resolve_names()
pages=json.loads((root/'ranges.json').read_text())
orig=json.loads((root/'lines.json').read_text())
new=[p.get_text() for p in d]
def tokens(s):
 s=unicodedata.normalize('NFKC',s.lower())
 return set(re.findall('[a-z]{4,}',re.sub(r'[-\xad]\s*\n','',s)))
def sumset(seq):return set().union(*seq)
ws=list(map(tokens,new))
print('toc',[(n,t) for l,t,n in d.get_toc() if l==1])
print('anchors',sum(k.startswith('original.') for k in names),'sections',sum(l==2 for l,t,n in d.get_toc()))
print('blank',[i for i,v in enumerate(new,1) if not v.strip() and not d[i-1].get_images()])
index=Path('index.tex').read_text()
links=[l for p in d if p.number+1>=d.get_toc()[-1][2] for l in p.get_links() if l.get('nameddest','').startswith('original.')]
print('index entries',index.count(r'\entry{'),'links',len(links),'expected',index.count(r'\iref{'),'wrong',sum(k.get('page')!=names[k['nameddest']]['page'] for k in links))
print('targets missing',collections.Counter('original.'+s for s in re.findall(r'\\iref\{(.*?)\}',index))-collections.Counter(k['nameddest'] for k in links))
alltext='\n'.join(Path('chapter%d.tex'%i).read_text() for i in range(1,15))
chunks={int(i):s for i,s in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',alltext,re.S)}
print(len(chunks),alltext.count(r'\tag{'),alltext.count(r'\fn{'))
print('sections per scan',[(i,a,b) for i,(a,b) in enumerate(pages,1) if i>1 and a<pages[i-2][0]])
ct=ms=0
out=['scan\tnew_first\tnew_last\tcommon_words\tabsent_nearby\tequation_tags']
for i,(a,b) in enumerate(pages,1):
 text='\n'.join(t for x,y,r,q,t in orig[i-1] if y>17 or i<13)
 z=tokens(text)
 if i in chunks:
  h=BeautifulSoup((root/f'pages/{i:03}.html').read_text(),'html.parser')
  for m in h.find_all('math'):m.decompose()
  z&=tokens(' '.join(t.get_text() for t in h.find_all('div') if t.get('data-label') not in ('Page-Header','Page-Footer','Equation-Block','Caption')))
 w=z-sumset(ws[max(0,a-1):b])
 if w:print(i,' '.join(sorted(w))[:132])
 ct+=len(z);ms+=len(w)
 tags=re.findall(r'\\tag\{([^}]+)\}',re.sub(r'\\textsc\{([IV]+)\}',r'\1',chunks.get(i,'')))
 out.append('%s\t%s\t%s\t%s\t%s\t%s'%(i,a,b,len(z),','.join(sorted(w)),len(tags)))
 for t in tags:
  if '('+t+')' not in ''.join(new[a-1:b]).replace(' ','').replace('\n',''):print('tag',i,t)
print(ct,ms)
(root/'strict.tsv').write_text('\n'.join(out)+'\n')
