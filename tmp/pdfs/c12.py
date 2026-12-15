from config import *
s=(root/'chapter12.tex').read_text()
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
 raw=(root/'chapter12.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(308,(r'\int \mu r',r'\int \mu \mathbf r'))
edit(309,(' sd ',r' s\dd '),(r' = \\ &=',r' \\ &='))
for k in (72,87):line(k,lambda t:t.replace(r'\cosh',r'\cos').replace(r'\frac{c}{c}',r'\frac{c}{a}'))
edit(310,(r'M = \frac{3}{2}',r'M = \frac{2}{5}'))
page(312,lambda t:re.sub(r'\bv\b',r'\\nu',t).replace(r'velocity $\nu$', 'velocity $v$'))
edit(312,(r'\frac{\nu}{2}',r'\frac{\dot\nu}{2}'),(r'\frac{\lambda}{2}',r'\frac{\dot\lambda}{2}'),(r'\frac{\lambda}{r} + \frac{\lambda^2}{2} - \frac{\lambda \nu}{2}',r'\ddot{\lambda} + \frac{\dot{\lambda}^2}{2} - \frac{\dot{\lambda} \dot{\nu}}{2}'),(r'\frac{\lambda}{r}.',r'\frac{\dot\lambda}{r}.'),(r'\[\lambda = 0',r'\[\dot\lambda = 0'))
edit(313,('make $f(r)$','make $f(t)$'))
edit(314,("v'",r"\nu'"),(r'$v \rightarrow',r'$\nu \rightarrow'),(r'\[v +',r'\[\nu +'),(r'$v \leq',r'$\nu \leq'),(r'\dot{\lambda}',r'\lambda'))
line(205,r'\[P_\theta^\theta=P_\phi^\phi=\frac{r_g}{2r^3},\quad P_r^r=-\frac{r_g}{r^3},\]')
line(209,r'''\[\begin{aligned}
P_{r\theta r\theta}&=(P_r^r+P_\theta^\theta)\gamma_{rr}\gamma_{\theta\theta}=-P_\phi^\phi\gamma_{rr}\gamma_{\theta\theta},\\
P_{r\phi r\phi}&=-P_\theta^\theta\gamma_{rr}\gamma_{\phi\phi},\\
P_{\theta\phi\theta\phi}&=-P_r^r\gamma_{\theta\theta}\gamma_{\phi\phi}.
\end{aligned}\]''')
line(211,r'\[K=\frac{P_{\theta\phi\theta\phi}}{\gamma_{\theta\theta}\gamma_{\phi\phi}}=-P_r^r>0,\]')
edit(315,('r_y','r_g'),('R_{2333}','R_{2323}'),('&:=','&='),(r'\dot{R}',r'\overset{*}{R}'),(r'P_{\alpha\beta\gamma}',r'P_{\alpha\beta\gamma\delta}'),(r'P_{\theta}^{\alpha}',r'P_\theta^\theta'),(r'P_{\theta}^{\beta}',r'P_\phi^\phi'),(r'P_{r}^{\alpha}','P_r^r'))
edit(316,(r'\left(1 - \frac{r_g}{4\rho}\right)^2',r'\left(\frac{1-r_g/(4\rho)}{1+r_g/(4\rho)}\right)^2'),(r'{r_g}{p}',r'{r_g}{\rho}'))
line(251,lambda t:t.replace("T_1'","T_1^1").replace(r'(\dot{\mu}',r'(\ddot{\mu}'))
line(252,r'''\[\begin{aligned}
-\frac{8\pi k}{c^4}T_2^2=\frac{8\pi k}{c^4}p
&=\tfrac14\e^{-\lambda}(2\nu''+\nu'^2+2\mu''+\mu'^2-\mu'\lambda'-\nu'\lambda'+\mu'\nu')\\
&\quad+\tfrac14\e^{-\nu}(\dot\lambda\dot\nu+\dot\mu\dot\nu-\dot\lambda\dot\mu-2\ddot\lambda-\dot\lambda^2-2\ddot\mu-\dot\mu^2),
\end{aligned}\tag{3}\]''')
line(253,lambda t:t.replace("T_0'","T_0^0").replace(r"\mu'^2}{2}",r"\dot{\mu}^2}{2}"))
line(254,lambda t:t.replace("T_1'","T_0^1").replace(r" \dot{\mu}'",r" \mu'"))
edit(317,('R_{1,k}','R_{ik}'),('T_{1,k}','T_{i;k}'),("R_0'","R_0^0"),("R_1'","R_1^1"),(r'\frac{1}{2} e^{-\mu} [',r'\frac{1}{4} e^{-\mu} ['))
edit(318,(r'\partial S}{\partial t}',r'\partial S}{c\,\partial t}'),(r'\right)^2 \right]}\tag{101.4}',r'\right) \right]^{1/2}}\tag{101.4}'))
edit(319,(r'\frac{c \Delta S_r',r'\frac{\partial \Delta S_r'))
edit(320,('43.0'+chr(96)*2+" and 3.8''",r'$43.0^{\prime\prime}$ and $3.8^{\prime\prime}$'))
edit(321,(r'1.75^\circ',r'1.75^{\prime\prime}'),('g_{tt}',r'g_{\tau\tau}'))
line(406,r'\[c(t-t_0)=\sqrt{1-\frac{r_g}{r_0}}\int_r^{r_0}\frac{\dd r}{(1-r_g/r)\sqrt{r_g/r-r_g/r_0}}.\tag{102.5}\]')
Path('chapter12.tex').write_text(final(s))
