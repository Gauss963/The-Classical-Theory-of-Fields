from pathlib import Path
p=Path('tmp/pdfs/curves.py')
s=p.read_text().replace('else 1.08,1.7,700','else 1.08,.98 if x<2 else 1.7,900').replace(r"label=right:{$'+label",r"label='+('left' if x<2 else 'right')+':{$'+label").replace('2.31)--(.58*\\k,2.46)','2.31)--(.58*\\k,2.46)').replace(r'\foreach \k in {2,3} \draw (.58*\k,2.31)--(.58*\k,2.46) node[above] {$\k$};',r'\foreach \k in {2,3} \draw[guide] (.58*\k,2.31)--(.58*\k,3.72) node[above,black] {$\k$};')
i=s.index(r'\draw[BodyBlue,thin] (2.32')
j=s.index("'''",i)
s=s[:i]+r'''\foreach \colorname/\height/\val in {ForceRed/4.62/2.25,BodyBlue/4.12/2,FieldTeal/3.62/\sqrt{3},AngleInk/3.12/0}
  \draw[\colorname,thick] (3.28,\height)--(3.97,\height) node[right] {$M/(mcr_g)=\val$};
'''+s[j:]
s=s.replace('(.065,.22','(.065,.22').replace(r'\node[BodyBlue,above left] at (4.1,3.65)',r'\node[BodyBlue,above left] at (3.81,3.48)').replace(r'{2*(\k-1)}',r'{2*(\k-1)}').replace('x,.07','x,.07').replace('5,0) node[below,black]', '5,0) node[below,black]').replace('7.25,0) node[below]', '7.62,0) node[right]').replace(r'{1,2,3,4,5,6}',r'{1,2,4,5,6}').replace(r'node[below,black] {$\tfrac32$}',r'node[below,black] {$\tfrac32$}')
s=s.replace('below left] at (0,0)','below=5pt] at (0,0)').replace('rotate=48,BodyBlue] at (-.95,1.97)','rotate=-45,BodyBlue] at (-.77,2.10)').replace('rotate=-45,BodyBlue] at (-.95,-1.97)','rotate=45,BodyBlue] at (-.77,-2.10)').replace('rotate=55,FieldTeal] at (1.79,1.5)','rotate=60,FieldTeal] at (2.12,1.45)').replace('rotate=48,FieldTeal] at (-1.8,-1.49)','rotate=60,FieldTeal] at (-2.12,-1.45)').replace("label=right:{$'+lab","label='+('left' if h==0 else 'right')+':{$'+lab").replace("label=left:{$","label=left:{$").replace('else 1.08,.98','else 1.08,.98')
p.write_text(s)
