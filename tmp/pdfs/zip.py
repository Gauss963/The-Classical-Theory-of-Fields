from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from tempfile import mkdtemp
import subprocess,fitz,hashlib
q=Path('tmp/pdfs')
t=Path(mkdtemp(prefix='fields-unpack-',dir=q))
files=sorted(Path('.').glob('*.tex'))+sorted(Path('figures').glob('*.tex'))+sorted(Path('figures').glob('*.png'))
files=[p for p in files if p.stat().st_size]+[Path(x) for x in ("tools/chapter.py","README.md","PROOFREADING.md")]
print(len(files),t,flush=True)
(q/'extracted').write_text(str(t))
with ZipFile('classical-theory-of-fields-latex.zip','w',ZIP_DEFLATED) as z:
 for p in files:z.write(p)
with ZipFile('classical-theory-of-fields-latex.zip') as z:
 assert z.testzip() is None
 z.extractall(t)
subprocess.run(['tectonic','--keep-logs','main.tex'],cwd=t,check=True)
a=fitz.open('main.pdf');b=fitz.open(t/'main.pdf')
assert len(a)==len(b)
for p,v in zip(a,b):
 assert p.get_text()==v.get_text()
 assert p.get_pixmap().digest==v.get_pixmap().digest,p.number
print('rebuild',len(a),'pages identical at 72 dpi',flush=True)
subprocess.run([__import__('sys').executable,'tools/chapter.py','12'],cwd=t,check=True)
c=fitz.open(t/'build/part-12.pdf')
print(len(c),c.get_toc()[:2],flush=True)
assert len(c)==46 and len(c.get_toc())==9
