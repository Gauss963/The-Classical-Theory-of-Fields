from config import *
s=(root/'chapter6.tex').read_text()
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
 raw=(root/'chapter6.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(48,lambda t:t.replace('g^{ki}','g^{kl}').replace('x^i}','x^l}'))
edit(124,('$S/c^2',r'$\mathbf{S}/c^2'))
edit(126,(r'\mathbf{k}',r'\bm{\kappa}'),(r'\partial \kappa',r'\partial \bm{\kappa}'),('p_z = -','p_x = -'),('+ p_z)c','+ p_x)c'),('} A^2.',r'} \overline{A^2}.'))
edit(127,(r'\bar{\mathbf{A}}^2',r'\overline{\mathbf{A}^2}'),(r'\[p_z',r'\[p_x'),(r'\frac{z}{c}',r'\frac{x}{c}'))
edit(130,(r'\omega_0 - \frac',r'\omega_0 \frac'),(r'\mathbf{b}_2)_z',r'\mathbf{b}_2)_x'),(r'\right)^2 - \left(',r'\right) - \left('))
edit(131,(r'4\gamma \omega^3',r'4\gamma \omega^2'),('E_x','E_z'),('A_x','A_z'),(r'\ii \omega_{\text{nont}}t',r'\ii n\omega_0 t'))
line(309,lambda t:t.replace(r'\ii \omega t',r'\ii n\omega_0 t'))
edit(132,(r'\bar{f}^2',r'\overline{f^2}'))
line(339,lambda t:t.replace('E_x',r'E_\alpha'))
for i in (363,365):line(i,lambda t:t.replace('{1}{2}','{1}{4}'))
line(384,r'\[\left| \sum_{a,b} x_a y_b \right|^2 \leq \sum_a |x_a|^2 \sum_b |y_b|^2.\]}')
edit(136,(r'\xi_2, \xi_2',r'\xi_1, \xi_2'),(r"\rho_{\alpha\beta} \rho'_{\alpha\beta}",r'\rho_{\alpha\beta} \rho^*_{\alpha\beta}'),(r'J_{\rho\alpha\beta}',r'J\rho_{\alpha\beta}'),(r'|\overline{E_{0\alpha} n_\alpha^*}|^2',r'\overline{|E_{0\alpha} n_\alpha^*|^2}'))
edit(137,('n_a',r'n_\alpha'),(r'_{a\beta}',r'_{\alpha\beta}'))
for j in (137,138):page(j,lambda t:t.replace(r'\pi\epsilon',r'\pi e'))
line(501,lambda t:re.sub(r'\\mathbf\{([ABC])\}',r'\1',t))
edit(140,(r'\delta',r'\mathcal{E}'),(r'\omega kt',r'\omega_k t'),(' e^{',' \\e^{'),(r'\ii kr',r'\ii \mathbf k\cdot\mathbf r'))
line(561,lambda t:t.replace(r'\dot',r'\ddot'))
for j in (139,140,141):page(j,lambda t:t.replace('_{-k}',r'_{-\mathbf{k}}').replace('_{kj}',r'_{\mathbf{k}j}').replace('_k',r'_{\mathbf{k}}').replace(r'\omega_{\mathbf{k}}',r'\omega_k'))

Path('chapter6.tex').write_text(final(s))
