from pathlib import Path
f=Path('../Fluid Mechanics')
s=(f/'cover.tex').read_text()
u=Path('cover/Field-theory.tex').read_text()
s='% Adapted from cover/Field-theory.tex and the series layout.\n'+s[s.index(r'\thispage'):s.index(r'\def\coColors')]+u[u.index(r'\def\coColors'):u.index(r'\input')]+s[s.index(r'\newfontfamily'):]
s=s.replace(r'\slot{69}{116.6}',r'\slot{69}{59.6}{\hbfont}{43.7}{2.5}{\coTitleTop}'+'\n  '+r'\slot{69}{116.6}').replace(r'\fill[cRule]',r'\fill[cLine]',2)
Path('cover.tex').write_text(s)
m=(f/'main.tex').read_text().replace('Vol. 6','Vol. 2').replace('FLUID MECHANICS','THE CLASSICAL THEORY OF FIELDS').replace('Second English edition','Fourth revised English edition').replace('Fluid Mechanics, Second Edition','The Classical Theory of Fields, Fourth Revised English Edition')
m=m.replace('\\input{biography}\n','').replace('\\input{chapter15}\n\\input{chapter16}\n','').replace(r'\input{index}',r'\input{index}'+'\n'+r'\input{backcover}')
m=m.replace(r'\usepackage{array,booktabs}',r'\usepackage{array,booktabs,slashed}').replace('booktabs,slashed','booktabs').replace(r'\newcommand{\dd}',r'\newcommand{\dd}').replace(r'\usepackage{caption,float}',r'\usepackage{caption,float}'+'\n'+r'\setcounter{tocdepth}{1}')
Path('main.tex').write_text(m)
Path('tmp/pdfs/cov.tex').write_text(m.split(r'\input{publication}')[0]+r'\end{document}')
