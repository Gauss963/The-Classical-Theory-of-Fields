from config import *
s=(root/'chapter4.tex').read_text()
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
 raw=(root/'chapter4.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(28,lambda t:t.replace(r'\dd l',r'\dd \mathbf l').replace(r'\dd f',r'\dd \mathbf f'))
line(34,lambda t:t.replace('x^i','x^l',1))
edit(80,('e^{iktm} F_{ik} F_{im}','e^{iklm} F_{ik} F_{lm}'),(r'\partial A /',r'\partial \mathbf{A} /'),('field $E$',r'field $\mathbf{E}$'))
line(75,lambda t:t.replace('{1}{2}','{1}{4}'))
page(82,lambda t:re.sub(r'\\quad \(([IV]+)\)',r'\\tag{\\textsc{\1}}',t))
for n in [83,84]:page(n,lambda t:t.replace(r'\rho v',r'\rho \mathbf v').replace('where $v$ is',r'where $\mathbf v$ is'))
edit(85,(r'\quad (2S.5)',r'\tag{29.5}'))
line(199,lambda t:t.replace(r'\int F^{ik}',r'\left.\int F^{ik}').replace(r'S_k.',r'S_k\right|.'))
edit(87,(r'\dd l',r'\dd \mathbf l'))
edit(88,(r'\mathbf{e} v',r'e\mathbf{v}'),('_{kin}',r'_{\mathrm{kin}}'))
edit(90,('q^{(i)}','q^{(l)}'),(r'\sum_i q_{i,i}^{(i)}',r'\sum_l q_{,i}^{(l)}'),('q_{i,k}^{(i)}','q_{,k}^{(l)}'),('x^i}','x^l}'),(r'\dd S_i',r'\dd S_l'))
edit(91,('x^i} (x^i','x^l} (x^i'),(r'\delta_i^l',r'\delta_l^i'))
edit(92,('T_d^{ik}','T^{ik}'),('A_i','A_l'))
line(373,lambda t:t.replace('A^i','A^l'))
for n in (375,376,377):line(n,lambda t:t.replace('x_i','x_l').replace('x^i','x^l'))
line(378,lambda t:t.replace('A^i','A^l',1).replace('x_i =','x_l ='))
edit(93,('F_i^k','F^k{}_l'),('T^{02}',r'T^{0\alpha}'),('T^{ab}',r'T^{\alpha\beta}'))
edit(94,('T^{0x}',r'T^{0\alpha}'),('u^2 (',r'u^\alpha ('),('T^{(j)k}_i','T^{(f)k}{}_i'),('T^{(p)k}_i','T^{(p)k}{}_i'))
edit(95,('T^{(J)k}','T^{(f)k}{}_i'),('T^{(p)k}','T^{(p)k}{}_i'))

edit(96,('tensor $T^k','tensor $T^{ik}'),('} S_x -',"} S'_x -"),('T^{(p)i} =','T^{(p)i}{}_i ='))
line(474,lambda t:t.replace(r'\frac{\dd f}{\dd t}',r'\overline{\frac{\dd f}{\dd t}}',1))
edit(97,('}_a^',r'}_\alpha^'))
edit(98,('T_a^a',r'T_\alpha^\alpha'))
for n in (486,526):line(n,lambda t:t.replace(r'\sqrt',r'\overline{\sqrt').replace('c^2}}','c^2}}}'))
line(534,lambda t:t.replace('nmc ',r'nmc\,\overline{').replace('},','}},'))
line(536,lambda t:t.replace(r'\left(',r'\overline{\left(').replace(r'\right)',r'\right)}'))
line(537,lambda t:t.replace('nmv^2',r'nm\overline{v^2}'))
Path('chapter4.tex').write_text(final(s))
