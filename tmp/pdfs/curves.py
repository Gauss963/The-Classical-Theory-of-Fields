from math import *
from pathlib import Path
import numpy as np
def coord(x,y):return f'({x:.5f},{y:.5f})'
def plot(style,points,opts='',suffix=';'):
 return '\\draw['+style+'] plot['+opts+'] coordinates {\n'+'\n'.join(' '.join(coord(*p) for p in points[i:i+6]) for i in range(0,len(points),6))+'}'+suffix+'\n'
def save(i,s):Path(f'figures/fig{i:03}.tex').write_text('\\begin{tikzpicture}[mechanics]\n'+s+'\\end{tikzpicture}\n')
s=r'''% Null rays from (102.4), using q^3 = 3(R-c tau)/(2r_g) and equal axis scales.
\draw[axisline] (-.9,0)--(5.52,0) node[below] {$R$};
\draw[axisline] (0,-1.8)--(0,4.65) node[left] {$\tau$};
\draw[track] (-.68,-.68)--(4.15,4.15) node[midway,above,sloped,pos=.76] {$r=0$};
\draw[FieldTeal,thick] (-.46,-1.71)--(5.1,3.85) node[pos=.88,below,sloped] {$r=r_g$};
\draw[guide] (-.43,-1.07)--(4.6,3.96) (.9,-1.75)--(5.3,2.65);
\draw[Guide,densely dotted] (3.4,-.55)--(3.4,3.4);
'''
for x,y,label in [(1.39,.75,"a'"),(3.4,.75,'a')]:
 q0=((x-y)/1.25)**(1/3)
 for sign in [-1,1]:
  def f(q):return 3*sign*1.25*(q*q/2+sign*q+log(abs(q-sign)))
  def p(q):
   t=y+f(q)-f(q0)
   return (t+1.25*q**3,t)
  qs=np.linspace(0 if x<2 else 1.08,.98 if x<2 else 1.7,900)
  pts=[p(q) for q in qs if hypot(*(np.subtract(p(q),(x,y))))<(.86 if x<2 else .72) or (x<2 and q<q0)]
  pts.append((x,y));pts.sort(key=lambda a:a[0])
  s+=plot('ForceRed,thick,dashed',pts[::2]+[pts[-1]])
 s+=r'\node[pt,label='+('left' if x<2 else 'right')+':{$'+label+'$}] at '+coord(x,y)+' {};\n'
save(20,s)
s=r'''% Effective potential, with x=r/r_g and L=M/(m c r_g).
\draw[axisline] (0,-.1)--(0,5.02) node[above] {$U(r)/mc^2$};
\draw[axisline] (0,2.38)--(8.35,2.38) node[above] {$r/r_g$};
\draw[guide] (.58,0)--(.58,4.76);
\node[left] at (0,2.38) {$1$};
\draw[guide] (0,1.5793) node[left,black] {$0.943$} -| (1.74,2.38);
\foreach \k in {2,3} \draw[guide] (.58*\k,2.31)--(.58*\k,3.72) node[above,black] {$\k$};
'''
for L,sty,lab in [(2.25,'ForceRed',''),(2,'BodyBlue',''),(sqrt(3),'FieldTeal',''),(0,'AngleInk','')]:
 pts=[(.58*x,14*(sqrt((1-1/x)*(1+L**2/x**2))-.83)) for x in np.geomspace(1.001,13.6,310)]
 s+=plot(sty+',thick',[p for p in pts if 0<p[1]<4.97])
s+=r'''\fill[BodyBlue] (1.16,2.38) circle (1.5pt);
\fill[FieldTeal] (1.74,1.5793) circle (1.5pt);
\foreach \colorname/\height/\val in {ForceRed/4.62/2.25,BodyBlue/4.12/2,FieldTeal/3.62/\sqrt{3},AngleInk/3.12/0}
  \draw[\colorname,thick] (3.28,\height)--(3.97,\height) node[right] {$M/(mcr_g)=\val$};
'''
save(21,s)
s=r'''% Parametrise by radius, so both branches have the same vertical tangent at sqrt(3).
\draw[axisline] (0,0)--(6.85,0) node[below] {$M/mcr_g$};
\draw[axisline] (0,0)--(0,4.9) node[left] {$r/r_g$};
\foreach \k in {0,5,10,15,20} \draw (.065,.22*\k)--(0,.22*\k) node[left] {$\k$};
\foreach \k in {2,3} \draw ({2*(\k-1)},.1)--++(0,-.1) node[below] {$\k$};
\draw[guide] (1.4641,.66)--(1.4641,0) node[below,black] {$\sqrt3$};
'''
for a,b,sty,lab in [(3,20,'BodyBlue','stable'),(3,1.59,'FieldTeal','unstable')]:
 s+=plot(sty+',thick',[(2*(r/sqrt(2*r-3)-1),.22*r) for r in np.linspace(a,b,170)])
s+=r'''\node[BodyBlue,above left] at (3.81,3.48) {stable};
\node[FieldTeal,above] at (5,.44) {unstable};
\fill[BodyBlue] (1.4641,.66) circle (1.45pt);
'''
save(22,s)
s=r'''\draw[axisline] (0,0)--(7.62,0) node[right] {$r/r_g$};
\draw[axisline] (0,0)--(0,5.48) node[left] {$\rho/r_g$};
\draw[Guide,thin] (1,0)--(1,5.06);
\foreach \x in {1,2,3,4,5,6,7} \draw (\x,.07)--(\x,0) node[below] {$\x$};
\foreach \y in {1,2,4,5,6} \draw (.07,.8*\y)--(0,.8*\y) node[left] {$\y$};
\draw[guide] (0,2.07846) node[left,black] {$3\sqrt{3}/2$} -| (1.5,0) node[below,black] {$\tfrac32$};
'''
a,b,c=sorted(np.roots([1,0,-6.2**2,6.2**2]))
s+=plot('BodyBlue,thick,fill=BodyBlue!13',[(x,.8*sqrt(x**3/(x-1))) for x in np.geomspace(b-1,c-1,350)+1])
s+=r'''\fill[BodyBlue] (1.5,2.07846) circle (1.6pt);
'''
save(23,s)
s=r'''% Parametric solution (103.16) for r=0 and r=r_g.
\draw[axisline] (-2.6,0)--(2.6,0) node[right] {$R$};
\draw[axisline] (0,-3.68)--(0,3.7) node[left] {$\tau$};
\node[below=5pt] at (0,0) {$O$};
'''
def tau(x,h):
 eta=2*atan2(1,x) if h else 0
 return .36*(1+x*x)**1.5*(pi-eta+sin(eta))
for a in (1,-1):
 for b in (1,-1):
  for h in [0,1]:
   pts=[(a*x*1.77,b*tau(x,h)) for x in np.linspace(0,1.35,151) if tau(x,h)<3.53]
   s+=plot('FieldTeal,thick' if h else 'track',pts)
   if not h:
    s+=r'\node['+('above' if b>0 else 'below')+'] at '+coord(*pts[-1])+' {$'+('A' if a*b<0 else 'B')+("'" if b<0 else "")+'$};\n'
s+=r'''\node[above left] at (0,1.13) {$C$};
\node[below left] at (0,-1.13) {$C'$};
\node[rotate=-45,BodyBlue] at (-.77,2.10) {$r=0$};
\node[rotate=60,FieldTeal] at (-2.12,-1.45) {$r=r_g$};
\node[rotate=60,FieldTeal] at (2.12,1.45) {$r=r_g$};
\node[rotate=45,BodyBlue] at (-.77,-2.10) {$r=0$};
'''
x=.56
s+=r'\draw[ForceRed,dashed,thick,motion=.57] '+coord(1.77*x,-tau(x,0))+'--'+coord(1.77*x,tau(x,0))+';\n'
for b,h,lab in [(-1,0,'a'),(-1,1,'b'),(1,1,'c'),(1,0,'d')]:
 s+=r'\node[pt,fill=ForceRed,label='+('left' if h==0 else 'right')+':{$'+lab+'$}] at '+coord(x*1.77,b*tau(x,h))+' {};\n'
save(24,s)
s=r'''% Kasner exponents (118.12), with x = 1/u.
\draw[Guide!45,very thin,step=1] (0,-2) grid (5,5);
\draw[axisline] (0,-2.2)--(0,5.5);
\draw[axisline] (-.16,0)--(5.83,0) node[below] {$1/u$};
\foreach \v in {-0.4,-0.2,0,0.2,0.4,0.6,0.8,1} \node[left] at (0,5*\v) {$\v$};
\foreach \v in {0.2,0.4,0.6,0.8,1} \node[below] at (5*\v,0) {$\v$};
\node[right] at (5,3.33333) {$\tfrac23$};
\node[right] at (5,-1.66667) {$-\tfrac13$};
'''
for i,(color,func) in enumerate([('ForceRed',lambda x:-x),('FieldTeal',lambda x:x+x*x),('BodyBlue',lambda x:1+x)],1):
 s+=plot(color+',thick',[(5*x,5*func(x)/(1+x+x*x)) for x in np.linspace(0,1,110)])
 s+=r'\node['+color+','+('below' if i==1 else 'above')+'] at '+coord(2.37,5*func(.474)/(1+.474+.474**2))+' {$p_'+str(i)+'$};\n'
save(25,s)
