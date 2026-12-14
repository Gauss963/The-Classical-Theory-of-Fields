from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from tempfile import mkdtemp
import subprocess,fitz,hashlib
q=Path('tmp/pdfs')
t=Path(mkdtemp(prefix='fluid-unpack-',dir=q))
files=sorted(Path('.').glob('*.tex'))+sorted(Path('figures').glob('*.tex'))+sorted(Path('figures').glob('*.png'))
print(len(files),t,flush=True)
(q/'extracted').write_text(str(t))
with ZipFile('fluid-mechanics-latex.zip','w',ZIP_DEFLATED) as z:
 for p in files:z.write(p)
with ZipFile('fluid-mechanics-latex.zip') as z:
 assert z.testzip() is None
 z.extractall(t)
subprocess.run(['tectonic','--keep-logs','main.tex'],cwd=t,check=True)
