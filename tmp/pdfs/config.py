from pathlib import Path
import json,re
root=Path('tmp/pdfs')
starts=[n+12 for n in (1,24,43,66,89,109,130,159,171,226,259,295,345,358,398)]
titles='The Principle of Relativity|Relativistic Mechanics|Charges in Electromagnetic Fields|The Electromagnetic Field Equations|Constant Electromagnetic Fields|Electromagnetic Waves|The Propagation of Light|The Field of Moving Charges|Radiation of Electromagnetic Waves|Particle in a Gravitational Field|The Gravitational Field Equations|The Field of Gravitating Bodies|Gravitational Waves|Relativistic Cosmology'.split('|')
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+)\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[15,18,44,51,52,69,145,153,159,161,163,166,169,169,210,212,216,247,271,322,326,327,327,332,404]
def collect():
 lines=[]
 for i in range(1,416):
  p=root/'txt'/f'{i:03}.tsv'
  out=[];line=None
  if p.exists():
   for l in p.read_text().splitlines()[1:]:
    v=l.split('\t')
    if len(v)!=12 or v[0]!='5':continue
    x,y,w,h=[int(k)*414.72/1520 for k in v[6:10]]
    if v[2:5]!=line:out.append([x,y,x+w,y+h,v[11]])
    else:
     m=out[-1];m[0]=min(x,m[0]);m[1]=min(y,m[1]);m[2]=max(m[2],x+w);m[3]=max(m[3],y+h);m[4]+=' '+v[11]
    line=v[2:5]
  lines.append(out)
 (root/'lines.json').write_text(json.dumps(lines))
if __name__=='__main__':collect()
lines=json.loads((root/'lines.json').read_text())
figs={}
for j,p in enumerate(figpages,1):
 for x,y,r,b,s in lines[p-1]:
  if re.search(r'Fic\. '+str(j)+r'\b',s):figs[j]=(p,round(y));break
if __name__=='__main__':print(figs)
def plate(a,b,w=390,c=3):
 import pics
 cells=[]
 for j in range(a,b+1):
  p,y=figs[j]
  top=max([u for x,t,r,u,s in lines[p-1] if u<y-26 and (len(s)>32 or 'Fic.' in s)]+[20])
  cells.append([p,y+3,y+4-top,10,405])
 pics.sheet(cells,w,c)

def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
