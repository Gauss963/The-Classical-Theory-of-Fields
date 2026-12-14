from config import *
import sys,subprocess
c=int(sys.argv[1])
p=Path('main.tex').read_text().split(r'\begin{document}')[0]
s=p+r'''\begin{document}
\mainmatter
\setcounter{chapter}{%d}
\setcounter{section}{%d}
\setcounter{figure}{%d}
\input{chapter%d}
\end{document}
'''%(c-1,sp.index(starts[c-1]),sum(n<starts[c-1] for n in figpages),c)
dest=root/'chapters'/f'ch{c}.tex'
dest.write_text(s)
p=subprocess.run(['tectonic','-Z','search-path='+str(Path.cwd()),'--keep-logs',str(dest)],capture_output=True,text=True)
log=p.stdout+p.stderr
dest.with_suffix('.stdout').write_text(log)
if p.returncode:
 print(log[-940:]);sys.exit(p.returncode)
import fitz
d=fitz.open(dest.with_suffix('.pdf'))
print(c,len(d),'pages',len(d.get_toc())-1,'sections',len([n for n in d.resolve_names() if n.startswith('original.')]),'anchors')
for l in dest.with_suffix('.log').read_text().splitlines():
 if re.search('Overfull|Underfull|Missing character|Warning:',l):print(l)
