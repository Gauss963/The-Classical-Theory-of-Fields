from config import *
s=(root/'chapter2.tex').read_text()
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
 raw=(root/'chapter2.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(41,("p_i p'","p_i p^i"),("p' p_i","p^i p_i"))
line(203,lambda t:t.replace('= p_x','= p_0'))
line(251,lambda t:t.replace(r'\dd o',r'\dd o.'))
line(262,lambda t:t.replace('$v_',r'$\mathbf{v}_'))
for j in (46,47,48):page(j,lambda t:t.replace(r'\dd v ',r'\dd \nu ').replace(r'\dd v$',r'\dd \nu$').replace('_{rel}',r'_{\mathrm{rel}}'))
for j in (303,):line(j,lambda t:t.replace('v_',r'\mathbf{v}_'))
edit(48,(r'$\dd \nu$ is the relative',r'$\dd v$ is the relative') if False else (r'$v$ and $v + \dd \nu$',r'$\mathbf v$ and $\mathbf v + \dd \mathbf v$'),(r'(\dd v)^2 - (v \times \dd v)',r'(\dd \mathbf v)^2 - (\mathbf v \times \dd \mathbf v)'),('direction of $v$',r'direction of $\mathbf v$'),(r'\sin^2 \chi',r'\sinh^2 \chi'),('p_{11}','p_{1i}'),('p_{21}','p_{2i}'),("p_2^i p_2'^i","p_{2i} p_2'^i"),('$p_1,',r'$\mathbf p_1,'),('$p_2,',r'$\mathbf p_2,'))
edit(49,(r'\theta_1 \max',r'\theta_{1\max}'))
edit(50,("p_{1'}'","p_1'^i"),('p_{2i}^j','p_2^i'))
edit(51,(r'\theta_{\min}',r'\Theta_{\min}'))
edit(52,(r'\epsilon',r'\mathcal{E}'),('new values $x^i','new values $x\'^i'))
a,b=re.findall(r'\\fn\{We (?:note that whereas|remind).*',s)
s=s.replace(a,b).replace(r'\dagger',r'\footnotemark').replace(r'\footnotemark\]',r'\footnotemark\]'+a.replace(r'\fn',r'\footnotetext'))
s=s[:s.rfind(b)]
edit(54,('M_z = M_z','M_x = M_x'),(r'\mathbf{M}^{(k)}','M^{ik}'),('M^{(k)}','M^{ik}'))
s+='\n'
page(48,lambda t:re.sub(r'(?<!\})v_',r'\\mathbf{v}_',t))
Path('chapter2.tex').write_text(final(s))
