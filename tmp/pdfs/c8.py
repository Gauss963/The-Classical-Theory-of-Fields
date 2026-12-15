from config import *
s=(root/'chapter8.tex').read_text()
def page(n,fn):
 global s
 m=re.search(r'% Source PDF '+str(n)+r'\n.*?(?=% Source PDF |\Z)',s,re.S)
 if m:s=s[:m.start()]+fn(m[0])+s[m.end():]
 else:print('NO PAGE',n)
def edit(i,*pairs):
 def replace(t):
  for x,y in pairs:
   if x not in t:print(i,'missing',x[:55])
   t=t.replace(x,y)
  return t
 page(i,replace)
def line(n,v):
 global s
 raw=(root/'chapter8.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(172,('(1/c^2)/','(1/c^2)'))
edit(174,(r'\mathbf{A}^i','A^i'))
line(106,lambda t:t.replace("R_t ","R_{t'} "))
edit(176,(r'\theta_i',r'\theta_t'),('R}_i','R}_t'))
edit(178,(r'\hat{c}',r'\partial'),(r'\phi_k \frac{1}',r'\phi_k - \frac{1}'),(': k^2','+ k^2'),('frequency $v',r'frequency $\omega'),(r'4\pi e - \frac{v',r'4\pi e \frac{\mathbf{v}'),(r'(k \cdot v) v',r'\frac{(k \cdot v)}{c^2}\mathbf{v}'),(r'k \cdot v',r'\mathbf k \cdot \mathbf v'),(r'ik \cdot r',r'\ii \mathbf k \cdot \mathbf r'),(r'k \times v',r'\mathbf k \times \mathbf v'),('ik ',r'\ii \mathbf k '),('{-k','{-\\mathbf k'),('vector $k$',r'vector $\mathbf k$'))
page(178,lambda t:re.sub('([AEH])_k',r'\\mathbf{\1}_k',t).replace('_k',r'_{\mathbf{k}}'))
edit(180,(r'\mathbf{R}\dot{\mathbf{R}}',r'\mathbf{R}\dot R'),(r'the derivative $\dot{\mathbf{R}}',r'the derivative $\dot R'),(r'R\dot{\mathbf{R}}',r'R\dot R'))
edit(181,(r' - \\ & -',r' \\ & -'),(r'\bm{\sigma}',r'\mathcal{E}'))
for j in [264,266]:line(j,lambda t:t.replace(r'\rho',r'\mathcal E'))
line(273,lambda t:t.replace(r'\epsilon',r'\partial'))

Path('chapter8.tex').write_text(final(s))
