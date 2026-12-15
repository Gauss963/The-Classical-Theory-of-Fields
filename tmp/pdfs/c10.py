from config import *
s=(root/'chapter10.tex').read_text()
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
 raw=(root/'chapter10.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(239,(r'\dot{v}',r'\dot{\mathbf v}'))
line(110,r"\[A^i B_i = \frac{\partial x^i}{\partial x'^l} \frac{\partial x'^m}{\partial x^i} A'^l B'_m = \frac{\partial x'^m}{\partial x'^l} A'^l B'_m = A'^l B'_l.\]")
edit(243,("x'^i","x'^l"),("A'_m^i","A'_m^l"))
edit(244,('Let the $x^i$',"Let the $x'^i$"))
edit(245,('coordinate system $x^i$',"coordinate system $x'^i$"),(r'\dd x_1 \dd x_2 \dd x_3',r'\dd x^1 \dd x^2 \dd x^3'),(r'but by $\sqrt{-g} \dd V$, where $g$',r'but by $\sqrt{\gamma} \dd V$, where $\gamma$'))
line(188,lambda t:t.replace('x^2',r'x^\alpha').replace('x^3',r'x^\alpha'))
line(191,r'\[\dd s^2 = g_{\alpha\beta}\dd x^\alpha\dd x^\beta + 2g_{0\alpha} \dd x^0 \dd x^\alpha + g_{00} (\dd x^0)^2\tag{84.4}\]')
edit(247,(r')} \dd x^\alpha \dd x^\beta',r') \dd x^\alpha \dd x^\beta}'),(r'x_0^{(',r'x^{0('),(r'\sqrt{g_{00}/c}',r'\sqrt{g_{00}}/c'))
edit(248,(r'\gamma_{22} & \gamma_{33}',r'\gamma_{22} & \gamma_{23}'))
line(332,lambda t:t.replace(r"\Gamma_{np}''_m",r"\Gamma'{}^m_{np}").replace("x''","x'"))
edit(250,(r'\partial x^i \partial x^i',r'\partial x^i \partial x^l'),(r'} \dd x^i.',r'} \dd x^l.'),(r"_k d \frac",r"_k \dd \frac"))
edit(251,(r'\Gamma_{m,kl}^m',r'\Gamma_{m,kl}'),(r'A_k B^l',r'A_k B^i'),('A_{;i}^l','A_{;l}^i'),('A_{i;i}','A_{i;l}'))
line(306,lambda t:t.replace('A_{;i}','A_{;l}').replace('x^i','x^l'))
edit(252,('$A_i^k$','$A_k^i$'),('i(A_{;;;;}^i)',r'i(A^{\dots}_{\dots i\dots})'),('A_{;;;;}^i',r'A^{\dots}_{\dots}'),('A_{;k;}^i',r'A^{\dots}_{\dots k\dots}'),('A_{;;;;}^{-i}',r'A^{\dots i\dots}_{\dots}'),('A_{;;;}^k',r'A^{\dots k\dots}_{\dots}'),('A_{;;k}^{;k}',r'A^{i;k}'),('A_{;;l}^i','A_{;l}^i'))
edit(253,("S_{np}''_m","S'{}^m_{np}"),("x'' = x^l","x'^i = x^i"),("x''^","x'^"),(r"\Gamma_{np}''_m",r"\Gamma'{}^m_{np}"),('daid','said'),('},,','},'))
line(380,lambda t:t.replace('x^i','x^m'))
edit(255,('g^{ik}_{,i}','g^{ik}_{;l}'),('A^i_{,i}','A^i_{;i}'),('A^{ik}_{,k}','A^{ik}_{;k}'),(r'A^l \partial \ln \sqrt{-g} \frac{\partial A^l}{\partial x^i}',r'A^l \frac{\partial \ln \sqrt{-g}}{\partial x^l}'))
edit(256,('A_{i;k}^{ik}','A_{;k}^{ik}'),(r'\Gamma_{ik}^k A_i^l',r'\Gamma_{lk}^k A_i^l'),(r'\Gamma_{ki}^l A_i^k',r'\Gamma_{ki}^l A_l^k'),(r'\phi_{;i}^i',r'\phi_{;i}^{;i}'))
edit(257,(r'\Gamma_{k,ll}',r'\Gamma_{k,il}'))
edit(259,(r'\partial x^i} \delta x^i',r'\partial x^l} \delta x^l'),(r'u^l u^k',r'u^i u^k'),(r'g_{lk}}{\partial x^i',r'g_{ik}}{\partial x^l'),(r'g_{ll}',r'g_{il}'),(r'\Gamma_{l,lk}',r'\Gamma_{l,ik}'))
page(260,lambda t: re.sub(r'\} (In addition, of course,.*?\{88\.2\}\\\])\n(with an arbitrary function .*?\(84\.7\)\.)',r'\n\2} \1',t,flags=re.S))
edit(262,(r'\sqrt{g_{00} \dd x^0}',r'\sqrt{g_{00}} \dd x^0'))
edit(263,(r'\sqrt{h(\dd x^0 - g_\alpha \dd x^\alpha)}',r'\sqrt{h}(\dd x^0 - g_\alpha \dd x^\alpha)'),(r'\mathbf{u}^i',r'u^i'))
page(263,lambda t:re.sub(r' \$\\mathbf\{t\}\$(.*?)(\\fn\{In our further.*?quantities\.\})',r'\2\1',t,flags=re.S))
edit(264,('g_x v^x',r'g_\alpha v^\alpha'),('g_a u^a',r'g_\alpha u^\alpha'),(r'\beta;}^\alpha',r'\beta\gamma}^\alpha'),(r'g_{;}^\alpha - g_{;;}^\alpha',r'g_{\gamma}^{;\alpha} - g_{;\gamma}^\alpha'),(r'g_{;}',r'g_{\gamma}'),(r'g_{;\beta}^{;\alpha}',r'g_{;\beta}^{\alpha}'),(r'u^{;\alpha}',r'u^\gamma'),(r'v^{;\alpha}',r'v^\gamma'),(r'\frac{\dd }{\dd s} c \sqrt{1 - \frac{v^2}{c^2}}',r'\frac{\dd }{\dd s} \frac{v^\alpha}{c \sqrt{1 - \frac{v^2}{c^2}}}'),(r'\right)} \frac{\sqrt{h}',r'\right)} - \frac{\sqrt{h}'),(r'\right)} \frac{\lambda',r'\right)} - \frac{\lambda'))
edit(265,(r'\hat{c}',r'\partial '),(r'ab\gamma',r'\alpha\beta\gamma'),(r'c_{a\gamma}',r'c_{\beta\gamma}'),(r'a\beta',r'\alpha\beta'),(r'c_a =',r'c_\alpha ='),(r'c^a =',r'c^\alpha ='),(r'a_\beta; a - a_\alpha; \beta',r'a_{\beta;\alpha} - a_{\alpha;\beta}'),(r'a_\gamma}{\partial x^\alpha}',r'a_\gamma}{\partial x^\beta}'),(r'\sqrt{h}v \times',r'\sqrt{h}\mathbf v \times'),(r'\[\Omega =',r'\[\bm{\Omega} ='),(r'g_{0a}',r'g_{0\alpha}'),('k^a',r'k^\alpha'),('k^b',r'k^\beta'),('g_a ',r'g_\alpha '),(r'\gamma_{ab}',r'\gamma_{\alpha\beta}'))
edit(265,(r'\alph\alpha',r'\alpha'),('[sec (86.9)','[see (86.9)'))
edit(268,('F_{ik;i} -','F_{ik;l} +'),(r'F_{ik}}{\partial x^i}',r'F_{ik}}{\partial x^l}'))
edit(269,('g_{01}', 'g_{0l}'),('F^{1m}', 'F^{lm}'),('F_{1m}', 'F_{lm}'),(r'\mathbf{h}', 'h'),('and 84.12)','and (84.12)'),(r'g^\alpha H_{\alpha\beta}',r'g^\beta H_{\alpha\beta}'))
Path('chapter10.tex').write_text(final(s))
