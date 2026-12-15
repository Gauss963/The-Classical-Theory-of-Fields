#!/usr/bin/env python3
"""Rebuild a single chapter with its full-book section and figure numbers."""
import argparse
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('chapter', type=int, choices=range(1, 15))
n = parser.parse_args().chapter
root = Path(__file__).resolve().parents[1]
out = root / 'build'
out.mkdir(exist_ok=True)
preamble = (root / 'main.tex').read_text(encoding='utf-8').split(r'\begin{document}')[0]
before = '\n'.join((root / f'chapter{k}.tex').read_text(encoding='utf-8') for k in range(1, n))
driver = out / f'part-{n}.tex'
driver.write_text(preamble + r'''\begin{document}
\mainmatter
\setcounter{chapter}{%d}
\setcounter{section}{%d}
\setcounter{figure}{%d}
\input{chapter%d}
\end{document}
''' % (n-1, before.count(r'\section{'), before.count(r'\begin{figure}'), n), encoding='utf-8')
subprocess.run(['tectonic', '-Z', f'search-path={root}', '--keep-logs', str(driver)],
               cwd=root, check=True)
print(driver.with_suffix('.pdf'))
