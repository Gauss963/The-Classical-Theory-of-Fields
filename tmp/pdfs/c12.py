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
line(452,r'\[\frac{1}{1-r_g/r}\frac{\dd r}{c\,\dd t}=\frac{1}{\mathcal{E}_0}[\mathcal{E}_0^2-U^2(r)]^{1/2},\tag{1}\]')
edit(326,('r_q','r_g'),(r"2\text{km}'","2km'"))
line(478,lambda t:t.replace(r'{r} \frac',r'{r}} \frac').replace(r'\dd t}}',r'\dd t}'))
edit(328,(r'\[q =',r'\[\rho ='),('r_u','r_g'),(r"\dot{r}'^2","r'^2"),(r'2\dot{r}}',r'2\ddot{r}}'))
for i in [517,518]:line(i,lambda t:t.replace(r'^{\frac{1}{2}}','^{3/2}'))
def powr(t):return t.replace(r'^{\frac{1}{2}}','^{1/3}',1).replace(r'^{\frac{1}{2}}','^{2/3}',1).replace(r'^{\frac{1}{2}}','^{1/3}').replace(r'^{-\frac{1}{2}}','^{-1/3}')
for i in (520,539):line(i,powr)
edit(329,('r = r(r)',r'r = r(\tau)'))
edit(330,(r'\int_r^{R_0}',r'\int_0^{R_0}'),('1+J','1+f'),('103.114','103.14'))
line(547,r"\[r\approx\left(\frac{9F}{3}\right)^{1/3}(\tau_0-\tau)^{2/3},\quad \e^{\lambda/2}\approx\left(\frac23\right)^{1/3}\frac{F'}{2F^{2/3}\sqrt{1+f}}(\tau_0-\tau)^{2/3}\]")
line(549,lambda t:t.replace(r'^{\frac{3}{2}}','^{2/3}'))
for i in [556,559,571]:line(i,lambda t:t.replace(r'\frac{1}{2}}','3/2}'))
edit(333,('r_q r','r_g/r'),('r_q','r_g'),('is $r_0 = r_0','is $r_g = r_0'),(r'\tan \eta',r'\tan(\eta/2)'))
edit(335,(r'r \rightarrow r_0',r'r \rightarrow r_g'))
edit(336,(r' - \\ -',r' \\ -'))
edit(337,(r'S_{\text{ho}}',r'S_{\text{hor}}'))
edit(338,(r'n^i = \partial f',r'n_i = \partial f'))
edit(339,(r'\sin^2 \theta \rho^2',r'\sin^2 \theta/\rho^2'),(r'mg_0 \dd x^i',r'mg_{0i}\dd x^i'))
edit(340,(r'\sin \theta \frac{L}',r'\sin \theta - \frac{L}'),(r"\[p' = m \frac{\dd x'}",r'\[p^i = m \frac{\dd x^i}'),(r'\partial x_k',r'\partial x^k'))
edit(341,('r_g r_a','r_g r a'),('r_a','r_g'),(r'md/\dd s',r'm\dd/\dd s'),(r'\dd d^\lambda',r'\dd/\dd\lambda'),(r'(4\delta)^{1/2}',r'(4\delta)^{1/3}'),('_{hor}',r'_{\mathrm{hor}}'),('_{min}',r'_{\min}'))
edit(342,('$r_{min}$ $r_{nor}$',r'$r_{\min}/r_{\mathrm{hor}}$'),('g_{0x}',r'g_{0\alpha}'),(r'_{x\beta}',r'_{\alpha\beta}'),('g^{(0)k}h_{ii}','g^{(0)kl}h_{il}'),('g_{ii}','g_{il}'),('h_{ii}','h_{il}'),('g^{ik} = (g_{il}','g^{lk} = (g_{il}'),(')g^{ik}',')g^{lk}'),('h_i^i h^{ik}','h_l^i h^{lk}'),('h_i^i h_i^k','h_k^i h_i^k'),(r'\hat{c}X',r'\partial x'),(r'\hat{c}\xi',r'\partial\xi'),(r'where $\xi^i = g',r'where $\xi_i = g'),('transformation $x^i =',"transformation $x'^i ="))
def fn343(t):
 a,b=t.split(r'\fn{If, however,')
 return a.replace('2km/c^2$.','2km/c^2$.'+r'\fn{If, however,'+b.strip())+'\n'
page(343,fn343)
line(838,lambda t:t.replace(r'\dd f_\gamma &= \\ &=',r'\dd f_\gamma &\\ &\quad=').replace(r'\dd o = -\frac{1}{4}',r'\dd o \\ &\quad= -\frac{1}{3}'))
edit(345,(r'\hat{c}',r'\partial'),(r'\alpha c}',r'\alpha 0}'),('h_i^{(1)} h^{ik(1)}','h_l^{i(1)} h^{lk(1)}'),('by a term of second order:', 'by a term of second order):'))
line(865,r'\[R_0^0=g^{0i}R_{i0}=g^{0i}\left(\frac{\partial\Gamma^l_{i0}}{\partial x^l}+\Gamma^l_{i0}\Gamma^m_{lm}-\Gamma^m_{il}\Gamma^l_{0m}\right).\]')
line(868,r'\[R_0^0=\frac{1}{\sqrt{-g}}\frac{\partial}{\partial x^l}(\sqrt{-g}\,g^{0i}\Gamma^l_{i0})-g^{lm}\Gamma^0_{mi}\Gamma^i_{l0};\]')
edit(346,('g_{0x}',r'g_{0\alpha}'),(r'\[\Omega',r'\[\bm{\Omega}'),('h^{x0',r'h^{\alpha 0'),('h^{00x}',r'h^{00\alpha}'),(r'^{x\beta}',r'^{\alpha\beta}'),('x^x ',r'x^\alpha '),('_{,im}','_{im}'),('g^{,m}', 'g^{lm}'),('get (105.22).','get (105.22).}'))
edit(347,(r'\Gamma_{0i}^z',r'\Gamma_{0i}^\alpha'),('r_s','r_g'),('r_y','r_g'))
edit(348,('h_{0a}',r'h_{0\alpha}'),("kmm'r}","kmm'"+r'\mathbf r}'),(r'\Omega',r'\bm{\Omega}'))
edit(349,("(n and n'",r"($\mathbf n$ and $\mathbf n'$"),(r'\Omega',r'\bm{\Omega}'),('} n.',r'} \mathbf n.'))
edit(350,('v^a = ',r'v^\alpha = '),('x^a/',r'x^\alpha/'),(r'v_{\alpha',r'v_{a'))
edit(351,(r'h_\beta^\alpha',r'h_\beta^\beta'))
edit(352,('h_{0a}',r'h_{0\alpha}'),('v_{aa}',r'v_{a\alpha}'),('x^a}',r'x^\alpha}'),('n_{az}',r'n_{a\alpha}'),(')_a',r')_\alpha'))
edit(353,('h_{0a}',r'h_{0\alpha}'),('h_{ab}',r'h_{\alpha\beta}'),('v_a^a',r'v_a^\alpha'),('v_a^b',r'v_a^\beta'),(r'$\mathbf{a}$ given','a given'),('the differentiation is','(the differentiation is'),(r'\sum_b ',r"\sum_b' "),(r'\sum_c ',r"\sum_c' "),(r' - \\ -',r' \\ -'))
for j in range(349,355):page(j,lambda t:t.replace(r'\varphi',r'\phi'))
def split(t,sym):
 return t.replace(r'\[',r'\[\begin{aligned}').replace(' = ',' &= ').replace(sym,r' \\ &\quad{}'+sym).replace(r'.\]',r'.\end{aligned}\]').replace(r'\tag',r'\end{aligned}\tag')
line(1062,lambda t:split(t,r'+ \frac{km_1 m_2}{2c^2 r}').replace(r'v_1 \cdot v_2',r'\mathbf v_1 \cdot \mathbf v_2').replace('(v_',r'(\mathbf v_').replace(r'\cdot n',r'\cdot \mathbf n'))
line(1064,lambda t:split(t,r'- \frac{k}{2c^2 r}').replace(r'\dot{x}',r'\mathcal H').replace(r'p \cdot n',r'\mathbf p \cdot \mathbf n'))
fn=s[s.index(r'\fn{To avoid any misunderstanding'):].splitlines()[0]
edit(354,(fn,''),(r'$\phi$ in $\Delta$',r'$\phi$ in $\Lambda$'),(r'\phi)^2$.',r'\phi)^2$.'+fn),(r'\[R =',r'\[\mathbf R ='),(r'\sum_a r_a',r'\sum_a \mathbf r_a'),(r'\epsilon',r'\mathcal E'),('where $p$ is','where $\\mathbf p$ is'),(r'\mathcal{R}',r'\mathcal H'))
edit(355,(r'\bm{\varepsilon}',r'\mathcal E'),(r')^2 - \\',r')^2 \\'),('determined $p$,','determined $p_r$'),('x_a x_b',r'x_\alpha x_\beta'),(r'\delta_{ab}',r'\delta_{\alpha\beta}'))
edit(356,(r'$\Omega$',r'$\bm{\Omega}$'))
Path('chapter12.tex').write_text(final(s))
