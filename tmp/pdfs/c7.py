from config import *
s=(root/'chapter7.tex').read_text()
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
 raw=(root/'chapter7.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(11,r'\[f = a\e^{\ii(\mathbf k\cdot\mathbf r-\omega t+\alpha)} = a\e^{\ii(-k_i x^i+\alpha)}\tag{53.1}\]')
edit(144,(r'\mathbf{cn}',r'c\mathbf{n}'))
edit(145,(r'\delta\psi =',r'\delta\psi_0 ='))
edit(148,(r'\quad (\nabla_{\mathbf{r}}',r"\quad (\nabla_{\mathbf{r}'}"))
edit(150,("n'_y^2 + n_z^2","n'_y^2 + n'_z^2"))
edit(153,('S_0(r)',r'S_0(\mathbf r)'))
edit(154,(r'x \sim l','x = l'))
edit(156,(r'1.\]'+'\n'+r'\[\tag{58.1}',r'1.\tag{58.1}'))
edit(157,(r'\Delta\tau',r'\Delta t'))
edit(158,(r'd \cdots',r'd +'))
edit(159,('direction $n$',r'direction $\mathbf n$'))
edit(160,("substitution $y'","substitution $y"))
line(415,r'''\[\begin{aligned}
u_p &\sim \frac{1}{\ii}\int\e^{\ii kR}\dd f_n\\
&\simeq \frac{\e^{\ii kx}}{\ii}
\int_{-\infty}^{+\infty}\dd y\,\e^{\ii k\frac{y^2}{2}(\frac1x-\frac1{R_1})}
\int_{-\infty}^{+\infty}\dd z\,\e^{\ii k\frac{z^2}{2}(\frac1x-\frac1{R_2})}.
\end{aligned}\tag{59.3}\]''')
edit(162,(r'e^{-\frac{1}{6}x\theta - \frac{1}{6}',r'\e^{-\ii kx\theta - \ii '),(r'- \xi t',r'+ \xi t'),('K_{1,3}','K_{1/3}'),('K_v',r'K_\nu'))
a=re.search(r'\\fn\{b\).*?\\\]\}',s,re.S)[0]
s=s.replace(a,'').replace('Mathematical Appendices, }',r'Mathematical Appendices, \S{}'+a[4:])
edit(163,(r'{\rho} + \frac{\pi}{4}}',r'{\rho}} + \frac{\pi}{4}'),('Ak^{-1/3}','Ak^{1/3}'))
edit(164,(r'\dd ^2','d^2'))
edit(166,(r'\pi} \frac{\sin',r'\pi}} \frac{\sin'),(r'{w}} \right)',r'{w} \right)'))
edit(167,(r'\nabla\cdot \frac{1}{D_0}',r'+ \frac{1}{D_q}'),(r'iq \cdot r',r'\ii \mathbf{q} \cdot \mathbf{r}'),('$q$',r'$\mathbf{q}$'),('$k$ is',r'$\mathbf{k}$ is'),("k' = k + q",r"\mathbf{k}' = \mathbf{k} + \mathbf{q}"),("q = k' - k",r"\mathbf{q} = \mathbf{k}' - \mathbf{k}"))
edit(168,('e^{-iqv}',r'\e^{-\ii qy}'))
edit(170,(r'\nabla\cdot \varepsilon',r'+ \varepsilon'),(r'\sin^2 N\varepsilon}{\pi N\varepsilon^2} = \delta(x)',r'\sin^2 Nx}{\pi Nx^2} = \delta(x)'))

Path('chapter7.tex').write_text(final(s))
