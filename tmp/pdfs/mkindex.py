from config import *
out=[r'''\thispagestyle{empty}\null\clearpage
\titlespacing*{\chapter}{0pt}{8pt}{16pt}
\frontchapter{Index}
\begingroup
\setlength{\parindent}{0pt}
\setlength{\columnsep}{8mm}
\newcommand{\entry}[2]{\par\hangindent=\dimexpr#1em+1em\relax\noindent\hspace*{#1em}#2\par}
\newcommand{\iref}[1]{\hyperlink{original.#1}{#1}}
\centerline{\small\itshape Page numbers refer to the original edition. Select a number to open the corresponding text.}
\smallskip
\fontsize{10}{12.25}\selectfont\raggedright
\begin{multicols}{2}''']
prev=''
for n in range(411,415):
 h=(root/'pages'/f'{n}.html').read_text()
 target=r'\hypertarget{indexpage.'+str(n)+'}{}%'
 lines=[x.strip().strip('\\').strip() for x in re.sub('<[^>]*>','\n',h).splitlines() if x.strip() and x.strip()!='INDEX' and not x.strip().isdigit()]
 for s in lines:
  sub=s[0].islower() or s in ['Kerr 323','Lorentz transformation of 62','Poynting 76'] and (n==414 or s!='Poynting 76')
  if not sub and s[0]!=prev:
   if prev:out.append(r'\smallskip\needspace{3\baselineskip}')
   prev=s[0]
  if target:out.append(target);target=''
  s=re.sub(r'\d+',lambda m:r'\iref{'+m[0]+'}',s).replace('Hamilton-Jacobi','Hamilton--Jacobi').replace('Lienard-Wiechert','Liénard--Wiechert').replace('Biot-Savart','Biot--Savart')
  out.append(r'\entry{'+str(int(sub))+'}{'+s+'}')
 print(n,len(lines),lines[-1])
out+=['\\end{multicols}','\\endgroup']
Path('index.tex').write_text('\n'.join(out)+'\n')
