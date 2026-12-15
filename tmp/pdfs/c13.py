from config import *
s=(root/'chapter13.tex').read_text()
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
 raw=(root/'chapter13.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(357,(r'= \square -',r'= \Delta -'))
edit(358,(r'\psi_i^1 - \psi_i^0',r'\dot\psi_i^1 - \dot\psi_i^0'),(r'\psi_1^0 = \psi_0^0',r'\psi_0^1 = \psi_0^0'),('*}', '}'),(r'\psi = \psi_i^1',r'\psi = \psi_i^i'),(r'g^{ik, j} \approx g^{ik, j} \approx -h^{ik, j}',r'\mathfrak g^{ik}{}_{,l} \approx g^{ik}{}_{,l} \approx -h^{ik}{}_{,l}'),('g^{nr, j}g^{pq, m}', 'g^{nr}{}_{,l}g^{pq}{}_{,m}'),('h_q^{n, j}', 'h_q^{n, i}'))
line(53,lambda t:t.replace('h_{',r'\dot h_{'))
edit(359,('R_{3111}','R_{3131}'))
line(76,r'\[\Gamma_{kl}^{i(1)}=\tfrac12(h_{k;l}^i+h_{l;k}^i-h_{kl}{}^{;i}),\tag{108.1}\]')
line(78,r'\[R^{i(1)}_{klm}=\tfrac12(h_{k;m;l}^i+h_{m;k;l}^i-h_{km}{}^{;i}{}_{;l}-h_{k;l;m}^i-h_{l;k;m}^i+h_{kl}{}^{;i}{}_{;m}).\tag{108.2}\]')
line(80,r'\[R^{(1)}_{ik}=R^{l(1)}_{ilk}=\tfrac12(h_{i;k;l}^l+h_{k;i;l}^l-h_{ik}{}^{;l}{}_{;l}-h_{;i;k}).\tag{108.3}\]')
edit(360,('R^{k(0)}_{;i}','R^{k(0)}_i'),('g^{kl(0)}_{;il}','g^{kl(0)}'),('h_{i;k;l}^i','h_{i;k;l}^l'),('h_{k;i;l}^i','h_{k;i;l}^l'),('h_{ik}^{ii}_{;l}','h_{ik}{}^{;l}{}_{;l}'),('h_{;i;k}^{ii}','h_{;i;k}'),('h_{l;i;k}^i','h_{i;l;k}^l'),('h_{i;l;k}^i','h_{i;l;k}^l'),('h_m^i R','h_m^l R'),(r'\xi^{i;i}_i',r'\xi^i{}_{;i}'),(r'\xi^{i;k}_{;k}',r'\xi^i{}^{;k}{}_{;k}'))
edit(361,('h^{kn}{}_l','h^{k,n}{}_l'),('t^{i(2)}','t_i^{i(2)}'))
edit(362,(r'\beta} \phi^\beta$',r'\beta} \dot\phi^\beta$'))
edit(365,(r'\tau_{is}',r'\tau_i'),(r'\Delta \psi_\alpha^\alpha',r'\Delta \psi_0^\alpha'),(r'\psi_\alpha^\alpha',r'\psi_\alpha^\beta'),(r'4\phi/c$',r'4\phi/c^2$'),(r'\psi_i^0 h_i^k',r'\psi\delta_i^k'),(r')_t - \frac{R}{c}',r')_{t-R/c}'),(r')_t - \frac{R_0}{c}',r')_{t-R_0/c}'))
edit(366,('x_0^2','(x^0)^2'))
edit(367,(r'\ddot{D}',r'\dddot{D}'),(r' - \\ & -',r' \\ & -'),(r'\dot{\delta}',r'\delta'),(r'\frac{1}{4} (n_',r'\frac{1}{4} \bigl\{n_'),(r') \end{aligned}\tag{110.14}',r')\bigr\} \end{aligned}\tag{110.14}'))
line(275,lambda t:t.replace('aligned','gathered').replace('&','').replace(r'\dd I',r'\overline{\dd I}').replace(r'}_1',r'_1}').replace(r'}_2',r'_2}'))
line(277,lambda t:t.replace(r'\dd \mathcal{E}',r'\overline{\dd \mathcal{E}}'))
edit(368,(r'D_{e\phi}',r'D_{\alpha\beta}'),(r'r^{-\frac{1}{2}}',r'r^{-3/2}'))
line(292,lambda t:t.replace('(1-e^2)^2','(1-e^2)^{7/2}'))
line(310,r'\[-\frac{\overline{\dd M_z}}{\dd t} = \frac{32k^{7/2}m_1^2m_2^2\sqrt{m_1+m_2}}{5c^5a^{7/2}}\frac{1}{(1-e^2)^2}\left(1+\frac78 e^2\right).\]')
line(311,lambda t:t.replace(r'\mathcal{E}',r'\dot{\mathcal{E}}'))
line(303,lambda t:t.replace('x_a',r'x_\alpha').replace('v_a',r'v_\alpha').replace(r'2r \cdot \mathbf{v})_{z_{\beta}}',r'2\mathbf r\cdot \mathbf v\,\delta_{\alpha\beta})'))
edit(369,(r'\dd \mathcal{E}',r'\overline{\dd \mathcal{E}}'),(r'd\overline{M}_z',r'\overline{\dd M_\alpha}'),(r'd\overline{M}_a',r'\overline{\dd M_\alpha}'),(r')_a',r')_\alpha'),(r'e_{z_{\beta}, \gamma}',r'e_{\alpha\beta\gamma}'),(r'\ddot{D}',r'\dddot{D}'),('f_a',r'f_\alpha'),(r'D_{\beta\alpha}',r'D_{\beta\delta}'),(r'\dddot{D}_{\delta\gamma}',r'\ddot{D}_{\delta\gamma}'),('^{(v)}',r'^{(\mathrm V)}'))
Path('chapter13.tex').write_text(final(s))
