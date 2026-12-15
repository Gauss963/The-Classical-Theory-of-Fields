from config import *
s=(root/'chapter3.tex').read_text()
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
 raw=(root/'chapter3.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(58,(r'\partial r$',r'\partial \mathbf{r}$'))
edit(59,(r'\nabla  \mathbf{A} \cdot \mathbf{v}',r'\nabla (\mathbf{A} \cdot \mathbf{v})'))
a=re.search(r'\\fn\{By .*includes the rest energy\.\}',s)[0]
s=s.replace(a,'').replace('of the particle with time,','of the particle'+a+' with time,').replace('* The equations of mechanics','The equations of mechanics')
edit(61,(r'd\bm{\epsilon}',r'\dd \mathcal{E}'),(r'\bm{\epsilon}',r'\mathcal{E}'),('kln','kin'))
edit(63,(r'{e - e\phi',r'{\mathcal{E} - e\phi'),(r'c^2 \dd l}',r'c^2} \dd l'))
edit(65,(r'e\mathbf{v}',r'\mathcal{E}\mathbf{v}'),('where $e$ is the energy',r'where $\mathcal{E}$ is the energy'),('{e}{c^2}',r'{\mathcal{E}}{c^2}'),('{ecH}{e}',r'{ecH}{\mathcal{E}}'),('{0t}e}',r'{0t}\mathcal{E}}'))
a=re.search(r'\\fn\{See \\emph\{Mechanics\}, \\S\{\}49.*\n\*By inspecting.*',s)[0]
b,c=a.split('\n*')
s=s.replace(a,'')
edit(66,(r'\delta = mc^2',r'\mathcal{E} = mc^2'),(r'\mathbf{H} \dagger$',r'\mathbf{H}$'+b+'}'),(r'\mathbf{H} \cdot \mathbf{H}$:',r'\mathbf{H}$\fn{'+c+':'))
edit(67,('p_i =','p_t ='),('p_i/H','p_t/H'),('- p_i^2','- p_t^2'),('p_i','p_l'),(r"\zeta' +",r'\ddot\zeta +'),(r'{mc} \zeta,',r'{mc} \dot\zeta,'))
for k in 'xyz':page(68,lambda t:t.replace(r'\bar{\mathbf{'+k+'}}',r'\overline{\dot '+k+'}').replace(r'\mathbf{'+k+'}',k))
edit(69,(r'\sigma',r'\mathcal{E}'),('kln','kin'),('p}_z','p}_x'),('Hv_z','Hv_x'))
edit(70,(r'\epsilon_{\text{kln}}',r'\mathcal{E}_{\text{kin}}'),(r'\epsilon_0',r'\mathcal{E}_0'),(r'p_z}{\dd t} = 0',r'p_x}{\dd t} = 0'),(r'p_z = \text',r'p_x = \text'),('c^2 p_z^2 = \\text','c^2 p_x^2 = \\text'))
edit(71,('kln','kin'),('p_z^3','p_y^3'),('{e^2}',r'{\epsilon^2}'),(r'(e/c)\mathbf{r}',r'(e/c)\dot{\mathbf{r}}'),(r'\mathbf{v}',r'\bm{\nu}'))
page(71,lambda t:re.sub(r'\\zeta(?!_| = \\frac)',r'\\bm{\\zeta}',t))
edit(72,('along $n$',r'along $\mathbf n$'),(r'\mathbf{v} \frac',r'\bm{\nu} \frac'),(r'\mathbf{v} \times',r'\bm{\nu} \times'),(r'\omega_{\rho}',r'\omega\rho'))
for j in (70,71):
 def flip(t):
  pre,_,post=t.partition('Choosing the') if j==70 else ('','',t)
  return pre+_+post.replace('p_z','p_Q').replace('p_x','p_z').replace('p_Q','p_x').replace('v_z','v_x')
 page(j,flip)
edit(73,(r'\partial x^i$, it',r'\delta x^i$, it'),(r'\mathbf{S}','S'),('_{kin}',r'_{\mathrm{kin}}'))
edit(74,("\\frac{\\frac{V}{c} A'_x",r"\frac{\phi' + \frac{V}{c} A'_x"),(r"\frac{\frac{V}{c} H'_z",r"\frac{E'_y + \frac{V}{c} H'_z"),(r"\frac{\frac{V}{c} H'_y",r"\frac{E'_z - \frac{V}{c} H'_y"),(r"\frac{\frac{V}{c} E'_z",r"\frac{H'_y - \frac{V}{c} E'_z"),(r"\frac{\frac{V}{c} E'_y",r"\frac{H'_z + \frac{V}{c} E'_y"))
line(522,lambda t:t.replace('x^l','x^i',1))
edit(76,('EH = E_0',r'EH = \mathbf{E}_0'),('($E_0',r'($\mathbf{E}_0'))
edit(77,("E'_y H'_x - E'_x","E'_y H'_z - E'_z"))
line(564,r'\[\frac{\mathbf V/c}{1 + V^2/c^2} = \frac{\mathbf E\times\mathbf H}{E^2+H^2}\]')
edit(70,('cp_z','cp_x'),('along H',r'along $\mathbf H$'),('along E',r'along $\mathbf E$'))
edit(71,('p_x c^2','p_z c^2'))
line(0,lambda t:t) if False else None
page(74,lambda t:t.replace(r"H'_y}{\sqrt{1 - \frac{V^2}{c^2}}}",r"H'_y}{\sqrt{1 - \frac{V^2}{c}}}"))
Path('chapter3.tex').write_text(final(s))
