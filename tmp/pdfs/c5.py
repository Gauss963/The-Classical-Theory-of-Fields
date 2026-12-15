from config import *
s=(root/'chapter5.tex').read_text()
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
 raw=(root/'chapter5.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(57,lambda t:t.replace(r'\sum ',r'\sum_b '))
edit(106,('F_z','F_x'),(r'm^2 c^2 + \frac{\alpha}{r}}',r'm^2 c^2} + \frac{\alpha}{r}'))
edit(108,(r'\partial \theta =',r'\partial \mathcal{E} ='))
edit(110,('x_a',r'x_\alpha'),('X_a',r'X_\alpha'))
line(283,lambda t:t.replace('D_{xz}','D_{zz}',1))
line(289,lambda t:t.replace('D_{xz}','D_{xx}'))
edit(112,('D_{ab}',r'D_{\alpha\beta}'),('(-1)^{ml}',r'(-1)^m\ii^l'),(r'\left| \frac{1}{\mathbf{R}_0 - \mathbf{r}} \right|',r'\frac{1}{|\mathbf{R}_0 - \mathbf{r}|}'))
edit(113,('abcq',r'abc\rho'))
def bar(k):
 return lambda t:t.replace(r'\mathbf{'+k+'}',r'\bar{\mathbf{'+k+'}}')
for i in [355,357,360,363,366]:line(i,bar('H'))
for i in [368,372,373,374,386,387,389,390,392]:line(i,bar('j'))
line(362,lambda t:bar('H')(bar('j')(t)))
line(380,lambda t:t.replace(r'\sum ',r'\sum \overline{').replace('{R_a},','{R_a}},'))
edit(116,(r'\sum e\mathbf{v} \left( \mathbf{r} \cdot \nabla \frac{1}{R_0} \right)',r'\sum \overline{e\mathbf{v} \left( \mathbf{r} \cdot \nabla \frac{1}{R_0} \right)}'),(r'\sum e\mathbf{v}(\mathbf{r} \cdot \mathbf{R}_0)',r'\sum \overline{e\mathbf{v}(\mathbf{r} \cdot \mathbf{R}_0)}'),('$. $1/R$',r'$ times $1/R$'))
for i in (117,118,119):page(i,lambda t:t.replace(r'\bar{m}',r'\bar{\mathbf{m}}').replace(r'\[m =',r'\[\mathbf{m} =').replace('L_H = m ',r'L_H = \mathbf{m} '))
edit(118,(r'\frac{\dd }{\dd t} \sum \frac{e}{c} \mathbf{r} \times \mathbf{H}',r'\overline{\frac{\dd }{\dd t} \sum \frac{e}{c} \mathbf{r} \times \mathbf{H}}'))
for i in (469,470,473,475,480):line(i,lambda t:t.replace(r'\Omega',r'\bm{\Omega}').replace('= eH/',r'= e\mathbf H/'))
line(484,lambda t:bar('K')(bar('M')(t)))
page(119,lambda t:t.replace(r'\dd \mathbf{M}',r'\dd \bar{\mathbf{M}}').replace(r'= \mathbf{K} =',r'= \bar{\mathbf K} ='))
edit(120,(r'd\vec',r'\dd \vec'),(r'\vec{M}',r'\bar{\mathbf{M}}'),(r'\vec{m}',r'\bar{\mathbf m}'),(r'-\Omega',r'-\bm{\Omega}'))
s=s.replace('(in the grad,',r'(in $\nabla$,')
Path('chapter5.tex').write_text(final(s))
