import re
from pathlib import Path
for k in [3,6,7,8,9,11,12,14]:
 p=Path(f'chapter{k}.tex')
 t=p.read_text()
 if k==14:
  for n,w in enumerate(('Using the scalar function','Using the transverse vector wave','The transverse tensor wave'),1):
   t=t.replace(r'\problem '+w,r'\par\smallskip\noindent\textbf{'+str(n)+'.} '+w)
 if k==8:t=t.replace('The grad operator',r'The $\nabla$ operator')
 if k==9:t=t.replace(r'\frac{\mathcal{E}}{1 + \sqrt{1-\epsilon^2}}',r'\frac{\epsilon}{1 + \sqrt{1-\epsilon^2}}')
 if k==11:t=t.replace(r'e_i e^{2F_i}',r'e_i \e^{2F_i}')
 if k==12:t=re.sub(r'(?<![\\a-zA-Z])e\^(?=\{?[-\\])',r'\\e^',t)
 if k in [3,6,7,9]:
  z=[]
  for n,l in enumerate(t.splitlines(),1):
   def math(m):
    s=m[0]
    if k==3 and not (255<=n<=376 or n>=545):return s
    if k==6 and n<191:return s
    if k==9 and (n in [65,66] or 900<n<980):return s
    s=re.sub(r'(?<![A-Za-z\\])([abu]?)e\^\{(?!iklm)',r'\1\\e^{',s)
    s=s.replace(r'ie^{\ii',r'i\e^{\ii')
    s=re.sub(r'(?<![a-zA-Z\\_^])(?<!\^\{)(?<!_\{)i(?!klm|nv|nt|m[a-z])',r'\\ii ',s)
    s=re.sub(r'(\\e\^\{|H_\{)i(?!i)',r'\1\\ii ',s)
    return s
   v=re.sub(r'\$[^$]*\$|\\\[.*?\\\]',math,l)
   z.append(v)
  t='\n'.join(z)+'\n'
 p.write_text(t)
