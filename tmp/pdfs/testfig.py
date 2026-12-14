import fitz,sys
from pathlib import Path
p=Path('main.tex').read_text().split(r'\begin{document}')[0]
nums=list(map(int,sys.argv[1:]))
s=p+r'\begin{document}\pagestyle{empty}'+''.join(r'\centering\input{figures/fig%03d}\newpage'%n for n in range(*nums))+r'\end{document}'
Path('tmp/pdfs/test.tex').write_text(s)
