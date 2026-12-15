from config import *
s=(root/'chapter11.tex').read_text()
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
 raw=(root/'chapter11.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(272,('R_{ilm}^i','R_{ilm}^k'))
line(63,lambda t:t.replace(r'\partial v \equiv',r'\delta v \equiv').replace(r'v^i \partial',r'v^i \delta'))
line(71,r'\[\frac{D^2v^i}{\dd s^2}\equiv(v^i{}_{;k}u^k)_{;l}u^l=(u^i{}_{;k}v^k)_{;l}u^l=u^i{}_{;k;l}v^ku^l+u^i{}_{;k}v^k{}_{;l}u^l.\]')
line(73,r'\[\frac{D^2v^i}{\dd s^2}=(u^i{}_{;l}u^l)_{;k}v^k+u^mR^i{}_{mkl}u^kv^l.\]')
line(83,r'\[F_{ik}{}^{;k}=A_{k;i}{}^{;k}-A_{i;k}{}^{;k}=A_k{}^{;k}{}_{;i}+A^mR_{im}-A_{i;k}{}^{;k}=0\]')
line(85,r'\[A_{i;k}{}^{;k}-R_{ik}A^k=0.\tag{2}\]')
edit(274,('= =','='),('u^i{}_{;i} u^i','u^i{}_{;l} u^l'),('R_{;k}', 'R_{ik}'),(r'g_{lm}}{\partial x^k \partial x^i}',r'g_{im}}{\partial x^k \partial x^l}'),(r'\Gamma_{lm}^p',r'\Gamma_{im}^p'),(r'\Gamma_{ll}^p',r'\Gamma_{il}^p'),('kllm','kilm'))
line(112,r'\[R_{ik}=\frac{\partial\Gamma^l_{ik}}{\partial x^l}-\frac{\partial\Gamma^l_{il}}{\partial x^k}+\Gamma^l_{ik}\Gamma^m_{lm}-\Gamma^m_{il}\Gamma^l_{km}.\tag{92.7}\]')
line(106,lambda t:t.replace(r"\Gamma'",r'\Gamma^n'))
edit(275,('R^n_{imkl}','R^n_{imk;l}'),(r"\Gamma'_{kl}",r"\Gamma^i_{kl}"),("R'_{ilk}","R^l_{ilk}"),("R'_{m;l}","R^l_{m;l}"))
edit(274,('u^i{}_{;i}u^i','u^i{}_{;l}u^l'))
line(164,r'\[C_{iklm}=R_{iklm}-R_{l[i}g_{k]m}+R_{m[i}g_{k]l}+\tfrac13 Rg_{l[i}g_{k]m},\]')
line(166,r'\[A_{[ik]}=\tfrac12(A_{ik}-A_{ki}).\]')
edit(277,(r'_{x\beta',r'_{\alpha\beta'),(r'_{x\alpha',r'_{\alpha\alpha'))
def note277(t):
 a,b=re.findall(r'\\fn\{.*?\.\}',t,re.S)
 return t.replace(a,'').replace(b,'').replace('$R_{ik} = 0$,','$R_{ik} = 0$'+a+',').replace('construct the tensor','construct the tensor'+b)
page(277,note277)
line(180,lambda t:t.replace("''","'",4))
line(181,lambda t:t.replace("''","'",2))
line(184,lambda t:t.replace('i R_{iklm} R^',r'i R_{iklm} \overset{*}{R}^'))
line(185,lambda t:t.replace('+ i R_{iklm} R^{lmpr} R_',r'+ i R_{iklm} R^{lmpr} \overset{*}{R}_'))
edit(278,('$n_x$',r'$n_\alpha$'),('n^x',r'n^\alpha'),('R_{iklm}^*',r'\overset{*}{R}_{iklm}'),('R^{pr} I_m','R^{pr}{}_{lm}'),(r'\[i_1',r'\[I_1'))
for n,a in [(212,'A'),(216,'P')]:
 line(n,lambda t:t.split(' = ')[0]+' = '+r'Q_{\alpha\gamma}\gamma_{\beta\delta}-Q_{\alpha\delta}\gamma_{\beta\gamma}+Q_{\beta\delta}\gamma_{\alpha\gamma}-Q_{\beta\gamma}\gamma_{\alpha\delta}'.replace('Q',a)+(r' + \frac'+t.split(r' + \frac')[-1] if n==216 else r',\]'))
edit(279,(r'P_{\alpha\beta, \alpha}',r'P_{\alpha\beta\gamma\delta}'),('R_{ikim}','R_{iklm}'))
expr=r'F_{l,k}F_{k,i}+F_{i,k}F_{l,i}-F_{l,i}F_{l,k}-F_{l,i,k}'
line(222,r'\[R_{lilik}'.replace('lilik','lilk')+r'=e_l\e^{2F_l}['+expr+r'],\quad i\ne k\ne l;\]')
line(223,r'''\[\begin{aligned}
R_{lili}={}&e_l\e^{2F_l}(F_{l,i}F_{i,i}-F_{l,i}^2-F_{l,i,i})+e_i\e^{2F_i}(F_{i,l}F_{l,l}-F_{i,l}^2-F_{i,l,l})\\
&-e_l\e^{2F_l}\sum_{m\ne i,l}e_i e_m\e^{2(F_i-F_m)}F_{i,m}F_{l,m},\qquad i\ne l
\end{aligned}\]''')
line(227,r'\[R_{ik}=\sum_{l\ne i,k}('+expr+r'),\quad i\ne k;\]')
line(228,r'''\[\begin{aligned}R_{ii}=\sum_{l\ne i}\biggl[&F_{l,i}F_{i,i}-F_{l,i}^2-F_{l,i,i}\\
&+e_i e_l\e^{2(F_i-F_l)}\Bigl(F_{i,l}F_{l,l}-F_{i,l}^2-F_{i,l,l}-F_{i,l}\sum_{m\ne i,l}F_{m,l}\Bigr)\biggr].\end{aligned}\]''')
line(261,lambda t:t.replace(r'\Gamma_{lm}^m',r'\Gamma_{im}^m',1))
line(263,lambda t:t.replace(r'\Gamma_{lm}^m \Gamma_{kl}^i',r'\Gamma_{im}^m \Gamma_{kl}^i',1))
edit(283,(r'x^i)\psi',r'x^l)\psi'),("(x'^i)","(x'^l)"),(r'\delta_i^l',r'\delta_l^i'),(r'\dot{\xi}',r'\xi'),("g_{il}g'","g'_{il}g'"))
for n in (314,316):line(n,lambda t:t.replace('x^i','x^l'))
edit(285,(r"F_{ii} \dot{F}_k'",r"F_{il} F_k{}^l"),('cu_0^2',r'\varepsilon u_0^2'),('g_{0u} u^a',r'g_{0\alpha} u^\alpha'),(r'g_{0a} \dd x^a',r'g_{0\alpha} \dd x^\alpha'),('T_{00}^0','T_0^0'),(r'\sum \frac{n_i',r'\sum \lambda\frac{n_i'),('n_i n^l','n_l n^l'))
edit(286,('n^*','n_i^*'))
edit(287,('by $w^l$', 'by $w^l{}_{;l}$'))
edit(290,('^b',r'^\beta'),('^0_x',r'^0_\alpha'),(r'R_\alpha^0)',r'R_\alpha^\alpha)'),('^*',r'^\alpha'))
edit(291,(':=','='),(r'g_\alpha;\beta',r'g_{\alpha;\beta}'),(r'g_\beta;\alpha',r'g_{\beta;\alpha}'),(r'h;\alpha',r'h_{;\alpha}'),(r'h;\beta',r'h_{;\beta}'),(r'h^\alpha',r'h^{;\alpha}'),(r'\lambda_\beta^\alpha',r'\lambda_{\beta\gamma}^\alpha'))
line(501,lambda t:t.replace(r')^{\alpha}',r')^{;\alpha}{}_{;\alpha}'))
edit(292,(r'f^{\alpha\beta}; \beta',r'f^{\alpha\beta}{}_{;\beta}'),(r')^{\alpha}',r')_{;\beta}'),(r'f^{\beta\gamma}',r'f^\beta{}_\gamma'),(r')^{\alpha;\beta}',r')^{;\alpha;\beta}'),(r'\dd S_i$',r'\dd S_k$'),('T^k)','T_i^k)'))
page(292,lambda t:re.sub(r'(the expression for \$T_i\^k\$\.)\s+(To determine .*?)(\\fn\{One might.*?\.\})',r'\1\3\n\n\2',t,flags=re.S))
line(551,r'''\[\begin{aligned}(-g)t^{ik}=\frac{c^4}{16\pi k}\Bigl\{&
\mathfrak g^{ik}{}_{,l}\mathfrak g^{lm}{}_{,m}-\mathfrak g^{il}{}_{,l}\mathfrak g^{km}{}_{,m}+\tfrac12 g^{ik}g_{lm}\mathfrak g^{ln}{}_{,p}\mathfrak g^{pm}{}_{,n}\\
&-(g^{il}g_{mn}\mathfrak g^{kn}{}_{,p}\mathfrak g^{mp}{}_{,l}+g^{kl}g_{mn}\mathfrak g^{in}{}_{,p}\mathfrak g^{mp}{}_{,l})
+g_{lm}g^{np}\mathfrak g^{il}{}_{,n}\mathfrak g^{km}{}_{,p}\\
&+\tfrac18(2g^{il}g^{km}-g^{ik}g^{lm})(2g_{np}g_{qr}-g_{pq}g_{nr})\mathfrak g^{nr}{}_{,l}\mathfrak g^{pq}{}_{,m}\Bigr\},\end{aligned}\tag{96.9}\]''')
edit(294,(r'\partial x^i',r'\partial x^l'),('where $g^{ik}',r'where $\mathfrak g^{ik}'),('index $i$',r'index $\,{}_{,i}$'),(r' + \\ & +',r' \\ & +'))
edit(296,(r'\sqrt{-g_{\alpha\beta}}',r'\sqrt{-g_\infty}'),(r'\partial x^i',r'\partial x^l'),(r'h^{ikl} \dd f_k^*',r'h^{ikl} \dd f_{kl}^*'),(r'\dd f_k^*',r'\dd f_{ik}^*'),('e_{ikim}','e_{iklm}'),('f^{im}','f^{lm}'),(r'f_\alpha^*',r'f_\alpha'))
line(597,lambda t:t.replace('f_{lm}','f_{ln}'))
edit(297,('^{llnk}','^{ilnk}'),('^{koa}',r'^{k0\alpha}'),('^{ioa}',r'^{i0\alpha}'),('^{ioak}',r'^{i0\alpha k}'),('f_{a}.',r'f_{\alpha}.'),(r'\Sigma ',r'\sum '),('q^{(i)}','q^{(l)}'),(r'\Gamma_{mi}^i',r'\Gamma_{ml}^l'))
edit(299,(r'\kappa',r'\chi'),(r'g^{\beta\alpha}T_{0\alpha}',r'g^{\beta 0}T_{0\alpha}'),(r'\lambda_{\gamma\gamma}',r'\lambda_{\beta\gamma}'),('fourtensors','four-tensors'))
edit(300,('curl $v = 0$',r'$\nabla\times\mathbf v = 0$'),('velocity $v$',r'velocity $\mathbf v$'))
edit(301,('x_',r'\chi_'),(r'tensor $\chi_\alpha^\alpha',r'tensor $\chi_\alpha^\beta'))
edit(302,(r'\varkappa',r'\chi'),(r'b^{\alpha\beta}b^{\gamma}',r'b^{\alpha\gamma}b_{\gamma}^{\beta}'),(r'b_{\alpha}b^{\beta}',r'b_{\alpha\gamma}b^{\beta\gamma}'),(r'b_{\alpha}^{\beta}b_{\alpha}^{\alpha}',r'b_{\alpha}^{\beta}b_{\beta}^{\alpha}'),(r'b_{\alpha}^{\gamma}b^{\beta}',r'b_{\alpha}^{\gamma}b_{\gamma}^{\beta}'))
line(745,r'\[\gamma_{\alpha\beta}\rightarrow\gamma_{\alpha\beta}-\xi_{\alpha;\beta}-\xi_{\beta;\alpha}-\varphi\chi_{\alpha\beta}\tag{2}\]')
edit(303,('x_{',r'\chi_{'),(r'\gamma}; \beta',r'\gamma;\beta}'),(r'\beta}; \gamma',r'\beta;\gamma}'),(r'\delta_a^c',r'\delta_b^a'))
line(731,lambda t:t)
edit(303,(r'\frac{1}{2}(\chi_{\alpha\delta}',r'\frac{1}{4}(\chi_{\alpha\delta}'))
edit(304,(r'\delta_a^b,\tag',r'\delta_b^a,\tag'),('g_{ii} e^{(a)i}', 'g_{il} e^{(a)l}'),('A_{(a)} = e_i^{(a)} A_i','A_{(a)} = e_{(a)}^i A_i'))
line(788,r'''\[\begin{aligned}\lambda_{abc}&=\gamma_{abc}-\gamma_{acb}\\
&=(e_{(a)i;k}-e_{(a)k;i})e_{(b)}^i e_{(c)}^k=(e_{(a)i,k}-e_{(a)k,i})e_{(b)}^i e_{(c)}^k,\end{aligned}\tag{98.10}\]''')
line(800,r'\[A_{i;k} e_{(a)}^i e_{(b)}^k=A_{(a),(b)}-A^{(d)}\gamma_{dab},\]')
line(801,r'\[A_{ik;l}e_{(a)}^ie_{(b)}^ke_{(c)}^l=A_{(a)(b),(c)}-A^{(d)}{}_{(b)}\gamma_{dac}-A_{(a)}{}^{(d)}\gamma_{dbc},\]etc.} As a result we get')
line(806,r'''\[\begin{aligned}R_{(a)(b)}=-\tfrac12\bigl(&\lambda_{ab}{}^c{}_{,c}+\lambda_{ba}{}^c{}_{,c}+\lambda^c{}_{ca,b}+\lambda^c{}_{cb,a}\\
&+\lambda^{cd}{}_b\lambda_{cda}+\lambda^{cd}{}_b\lambda_{dca}-\tfrac12\lambda_b{}^{cd}\lambda_{acd}+\lambda^c{}_{cd}\lambda_{ab}{}^d+\lambda^c{}_{cd}\lambda_{ba}{}^d\bigr).\end{aligned}\tag{98.14}\]''')
edit(305,(r'\dot{\lambda}',r'\lambda'),(r'\dd c',r'dc'),(r'\dd bc',r'dbc'),(r' + \\ &\quad +',r' \\ &\quad +'))
Path('chapter11.tex').write_text(final(s))
