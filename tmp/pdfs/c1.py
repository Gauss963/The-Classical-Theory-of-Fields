from config import *
s=(root/'chapter1.tex').read_text()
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
 raw=(root/'chapter1.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(94,lambda t:t.replace('s^2','s_1^2'))
for i in [97,254]:line(i,lambda t:t.replace('V_',r'\mathbf{V}_'))
edit(19,(r'\dd O','dO'))
line(131,lambda t:t.replace('is_',r'\ii s_'))
line(157,lambda t:re.sub("([xyz])'",r'\1',t))
line(263,lambda t:re.sub('((?<!f)[rv])',r'\\mathbf{\1}',t))
line(289,lambda t:t.replace('= -','= '))
line(324,lambda t:t.replace('{V}',r"{A'_0 - \frac{V}{c} A'_1}",1))
edit(27,(', A)',r', \mathbf{A})'),('-A)',r'-\mathbf{A})'),('- A^2',r'- \mathbf{A}^2'),(', r)',r', \mathbf{r})'),('-r)',r'-\mathbf{r})'),('- r^2',r'- \mathbf{r}^2'),(r'A \cdot B',r'\mathbf{A} \cdot \mathbf{B}'),('A_x',r'A_\alpha'),('B_x',r'B_\alpha'))
edit(28,('A_i^i$ and $A_k^i','A^i{}_k$ and $A_k{}^i'),('A_k^i$ and $A_k^i','A^i{}_k$ and $A_k{}^i'),('A_i^i = A_i^i','A_i{}^i = A^i{}_i'),('A_{kli}^i','A^i{}_{kli}'),('rank $A_k^i','rank $A^i{}_k'),('A_{ik}^{ik}','A^{ik}{}_{ik}'))
line(339,r'\[\begin{aligned} A_{00} &= A^{00}, & A_{01} &= -A^{01}, & A_{11} &= A^{11}, \ldots, \\ A_{0}{}^0 &= A^{00}, & A_{0}{}^1 &= A^{01}, & A^0{}_1 &= -A^{01}, & A^1{}_1 &= -A^{11}, \ldots. \end{aligned}\]')
line(373,r'''\[\begin{aligned}
 e^{iklm} e_{prst} &=-\begin{vmatrix}
 \delta_p^i & \delta_r^i & \delta_s^i & \delta_t^i \\
 \delta_p^k & \delta_r^k & \delta_s^k & \delta_t^k \\
 \delta_p^l & \delta_r^l & \delta_s^l & \delta_t^l \\
 \delta_p^m & \delta_r^m & \delta_s^m & \delta_t^m \end{vmatrix}, &
 e^{iklm} e_{prsm} &=-\begin{vmatrix}
 \delta_p^i & \delta_r^i & \delta_s^i \\
 \delta_p^k & \delta_r^k & \delta_s^k \\
 \delta_p^l & \delta_r^l & \delta_s^l \end{vmatrix},\\
 e^{iklm} e_{prlm} &=-2(\delta_p^i \delta_r^k - \delta_r^i \delta_p^k), &
 e^{iklm} e_{pklm} &=-6\delta_p^i.
\end{aligned}\]''')
edit(29,('A_{lp}','A_{ip}'))
edit(31,(r'\phi_{,i} -',r'\phi_{,i} ='),(r'\dd f_{ik} = 0',r'\dd f^*_{ik} = 0'))
edit(32,('{1}{8}','{1}{6}'),(r'\alpha_i^k',r'\alpha^i{}_k'))
line(466,lambda t:t.replace('= -','= ').replace(r', \quad A^{11}',r',\]'+'\n'+r'\[A^{11}'))
line(492,lambda t:t.replace('{v}',r'{\mathbf{v}}'))
edit(35,('w^t w_t','w^i w_i'))
Path('chapter1.tex').write_text(final(s))
