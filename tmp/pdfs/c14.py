from config import *
s=(root/'chapter14.tex').read_text()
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
 raw=(root/'chapter14.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(371,(r'P_{\beta\gamma\delta}^z',r'P_{\beta\gamma\delta}^\alpha'),('R_{ilm}^z','R_{ilm}^k'),(r'\gamma_{\alpha\gamma\delta}',r'\gamma_{\alpha\gamma}\gamma_{\beta\delta}'),(r'\gamma_{\beta\gamma\delta}',r'\gamma_{\beta\gamma}'))
edit(376,('For this is','For this it is'),('T_{0,i}','T_{0;i}'))
edit(379,('Ae^n',r'A\e^{\eta}'))
tail='\n'.join(s.split('can be transformed by the substitution ')[1].split('\n')[:3])
part='can be transformed by the substitution '+tail
edit(380,(part,''),(r'\]} We also',r'\]'+'\n'+part+'} We also'),(r'a^\alpha \gamma^{\beta\delta}',r'a^{\alpha\gamma}a^{\beta\delta}'),(r'b_{\alpha;\beta}^b',r'b_{\alpha;\beta}^\beta'),(r'b_\alpha^a',r'b_\alpha^\alpha'))
edit(381,(r'P_{\alpha;\beta}',r'P_{\alpha;\beta}^\beta'))
edit(382,(r'$x, \theta',r'$\chi, \theta'))
edit(385,(')_*^2',')^2'))
edit(386,('1/I^2','1/l^2'))
line(380,r'\[\frac{va}{\sqrt{1-v^2/c^2}}=\text{const.}\tag{114.22}\]')
edit(387,('I_{abs}',r'I_{\mathrm{abs}}'),('e^{at}',r'\e^{\alpha t}'),('e^{a(t',r'\e^{\alpha(t'))
line(428,lambda t:t.replace(r'= h_',r'= \dot h_').replace(r'\gamma}h_',r'\gamma}\dot h_'))
line(433,lambda t:t.replace(r'- h_{\gamma,\alpha}^{\beta,\gamma}',r'- h_{,\alpha}^{,\beta}').replace(r"h'^\alpha - h_\beta^\alpha, \beta",r'h^{,\alpha} - h_\beta^{\alpha,\beta}'))
line(437,lambda t:t.replace(r"+ h_{\alpha''}",r'- h_{\alpha,\gamma}^{\beta,\gamma}\big|_{\text{trace}}) + h_\alpha').replace(r'h_{\alpha,\gamma}^{\beta,\gamma} - h_{\alpha,\gamma}^{\beta,\gamma}\big|_{\text{trace}}',r'h_{,\alpha}^{,\beta} - h_{\alpha,\gamma}^{\beta,\gamma}').replace(r'h_{\gamma,\gamma}^{\gamma,\delta}',r'h_{,\gamma}^{,\gamma}'))
edit(389,(r'h_{\alpha,\alpha}^{\beta,\alpha}',r'h_{,\alpha}^{,\alpha}'),(r'f_0, \beta_\alpha',r'f_{0,\alpha}^{,\beta}'),(r'f_\alpha, \beta + f^\beta, \alpha',r'f_\alpha^{,\beta} + f^\beta{}_{,\alpha}'),(r'e^{m \cdot t}',r'\e^{\ii\mathbf n\cdot\mathbf r}'),('$m$ is a dimensionless',r'$\mathbf n$ is a dimensionless'))
edit(391,(r'\e^{in/\eta\sqrt{3}}',r'\e^{\ii n\eta/\sqrt{3}}'))
edit(392,(r'_a^\beta',r'_\alpha^\beta'),(r'\e^{in',r'\e^{\ii n'))
edit(393,(r'h_a^\theta',r'h_\alpha^\beta'))
edit(394,(r'\gamma_{a\beta}',r'\gamma_{\alpha\beta}'),(r'\delta_{ab}^{, \alpha}',r'\delta_a^b'),(r'e_\alpha^\alpha',r'e_{(a)}^\alpha'))
edit(395,('e_*',r'e_\alpha'),(r'\xi_b^\beta',r'\xi_{(b)}^\beta'),("^{(')}","^{(f)}"),(r'e_{(a)}^\alpha(x) e_{(c)}',r'e_{(d)}^\alpha(x) e_{(c)}'))
line2=s[s.index(r"\[e_\beta^{(f)}"):].splitlines()[0]
s=s.replace(line2,line2.replace('_{(a)}','_{(d)}'))
edit(396,(r'\nabla \mathbf{x}',r'\nabla \times'))
line(625,r'\[\begin{aligned}{}[X_1,X_2]&=-aX_2+n_3X_3,\\{}[X_2,X_3]&=n_1X_1,\\{}[X_3,X_1]&=n_2X_2+aX_3.\end{aligned}\tag{116.22}\]')
table=r'''\begin{center}
\renewcommand{\arraystretch}{1.07}
\setlength{\tabcolsep}{12pt}
\begin{tabular}{@{}lcccc@{}}
\toprule
Type & $a$ & $n^{(1)}$ & $n^{(2)}$ & $n^{(3)}$\\
\midrule
I & 0&0&0&0\\
II & 0&1&0&0\\
VII$_0$ & 0&1&1&0\\
VI$_0$ & 0&1&$-1$&0\\
IX & 0&1&1&1\\
VIII & 0&1&1&$-1$\\
\addlinespace[3pt]
V & 1&0&0&0\\
IV & 1&0&0&1\\
VII$_a$ & $a$&0&1&1\\
III ($a=1$) & 1&0&1&$-1$\\
VI$_a$ ($a\ne 1$) & $a$&0&1&$-1$\\
\bottomrule
\end{tabular}
\end{center}'''
page(397,lambda t:t[:t.index('\nType\n')]+'\n'+table+t[t.index('\n\nType I is'):])
line(714,r'\[P_{\alpha\beta}=P_{(a)(b)}e_\alpha^{(a)}e_\beta^{(b)}=2\lambda\gamma_{\alpha\beta},\]')
edit(396,(r'C^{\dd c}','C^{dc}'))
line(731,r'\[\eta_{ad}\eta_{be}\eta_{cf}e^{def}=\eta e_{abc},\quad e_{abf}e^{cdf}=\delta_a^c\delta_b^d-\delta_a^d\delta_b^c.\]} we get:')
line(732,r'\[P_{(a)}^{(b)}=\frac{1}{2\eta}\{2C^{bd}C_{ad}+C^{db}C_{ad}+C^{bd}C_{da}-C^d_d(C^b{}_a+C_a{}^b)+\delta_a^b[(C^d_d)^2-2C^{df}C_{df}]\}.\tag{116.24}\]')
line(738,r'\[\begin{aligned}R_0^0&=-\tfrac12\dot\kappa_{(a)}^{(a)}-\tfrac14\kappa_{(a)}^{(b)}\kappa_{(b)}^{(a)},\\R_{(a)}^0&=-\tfrac12\kappa_{(b)}^{(c)}(C^b_{ca}-\delta_a^b C^d_{dc}),\\R_{(a)}^{(b)}&=-\frac1{2\sqrt\eta}(\sqrt\eta\,\kappa_{(a)}^{(b)})^{\boldsymbol\cdot}-P_{(a)}^{(b)}.\end{aligned}\tag{116.26}\]')
edit(398,(r'\dot{\lambda}',r'\lambda'),(r'e_{(a)} e_',r'e_{(a)}^\alpha e_'),(r'u^\alpha e_{(a)}^\alpha',r'u^\alpha e_\alpha^{(a)}'),(r'x_{\alpha\beta}',r'\kappa_{\alpha\beta}'),('x_{(a)',r'\kappa_{(a)'),(r'x_{a;',r'\kappa_{\alpha;'),('R_a^0',r'R_\alpha^0'))
for j in (763,764):line(j,lambda t:t.replace(r'\lambda_\alpha^\alpha',r'\lambda_\alpha^\gamma'))
edit(399,(r'\dot{x}',r'\dot{\kappa}'),(')^*',r')^{\boldsymbol\cdot}'))
edit(400,(r'\lambda_{\mu}^{\mu}',r'\lambda_\alpha^\beta'))
line(801,lambda t:t.replace('2x}',r'2\alpha}').replace('3x}',r'3\alpha}').replace('_x ',r'_\alpha '))
line(809,r'\[\begin{aligned}\frac1{\sqrt{-g}}\frac{\partial}{\partial x^i}(\sqrt{-g}\,\sigma u^i)&=0,\\ (p+\varepsilon)u^k\left(\frac{\partial u_i}{\partial x^k}-\tfrac12u^l\frac{\partial g_{kl}}{\partial x^i}\right)&=-\frac{\partial p}{\partial x^i}-u_i u^k\frac{\partial p}{\partial x^k},\end{aligned}\tag{1}\]')
edit(401,(r'\lambda_a^a',r'\lambda_\alpha^\beta'),(r'\pm ip',r'\pm \ii p'),('a_3 :=','a_3 ='),('-1.3','-1/3'),(r'\dd u}',r'\dd u_\alpha}'),('u_x',r'u_\alpha'),("u_i u'",'u_i u^i'),(r'\epsilon',r'\varepsilon'))
edit(402,(r'\gamma_{ab}',r'\gamma_{\alpha\beta}'),(r'\leq', '<'),(r'\epsilon',r'\varepsilon'))
line(843,r'\[(\text{and } C^1_{23}=C^2_{31}=C^3_{12}=1).\]')
line(845,lambda t:t.replace('(abc)',r'(a\dot b c)').replace(r') \cdot',r')^{\boldsymbol\cdot}'))
edit(403,('t^{p_1}','t^{p_l}'),('= e^',r'= \e^'))
edit(404,('p_i','p_l'),('{,t,t}',r'{,\tau,\tau}'),('{,t}',r'{,\tau}'),('}e^',r'}\e^'))
for n in [894,895]:line(n,lambda t:t.replace('e^',r'\e^').replace(' t}',r'\tau}').replace(')t}',r')\tau}'))
edit(405,("p'_1","p'_l"),('$p_1 < 0$','$p_l < 0$'),('p_1 = p_1(u)','p_l = p_1(u)'),('either $p_1$', 'either $p_l$'))
line(918,r'\[u_0=k_0+\cfrac{1}{k_1+\cfrac{1}{k_2+\cfrac{1}{k_3+\dots}}}.\]')
edit(406,('p_1, p_m','p_l, p_m'))
edit(407,(r'R_2^\theta',r'R_\alpha^\beta'),('R_2^0',r'R_\alpha^0'),(r'\gamma_{x\beta}',r'\gamma_{\alpha\beta}'),('$l$, $m$, $n$',r'$\mathbf l$, $\mathbf m$, $\mathbf n$'),('conditions (118.11).','conditions (118.11)).'),(r'1 \cdot \nabla\times  l',r'\mathbf l \cdot(\nabla\times\mathbf l)'),(r'/ l \cdot m \times n',r'/\mathbf l \cdot(\mathbf m \times\mathbf n)'))
edit(408,('$1/r$','$1/t$'))
Path('chapter14.tex').write_text(final(s))
