from pathlib import Path
import re
q=Path('tmp/pdfs')
def read(i):return (q/f'txt/{i:03}.txt').read_text().strip()
def join(s):
 s=re.sub('(?<=[a-z])-\n(?=[a-z])','',s)
 return re.sub(r'(?<!\n)\n(?!\n)',' ',s).replace('—','---').replace('’',"'").replace('‘‘',chr(96)*2).replace('”',"''")
s=read(5).split('©')[1].split('British Library')[0]
s=join(s.lstrip().split('\n',1)[1].strip()).replace('WIP','W1P')
u=Path('publication.tex')
u.write_text(r"""\thispagestyle{empty}
\vspace*{.18\textheight}
\begin{center}
{\large\scshape Course of Theoretical Physics\par}
\medskip
Volume 2

\bigskip
{\Large\scshape The Classical Theory of Fields}
\end{center}
\clearpage
\thispagestyle{empty}
\vspace*{.15\textheight}
\noindent Other titles in the \textsc{Course of Theoretical Physics} by\\
L. D. Landau and E. M. Lifshitz
\bigskip

{\renewcommand{\arraystretch}{1.4}
\noindent\begin{tabular}{@{}ll@{}}
Volume 1 & Mechanics, 3rd Edition\\
Volume 3 & Quantum Mechanics (Non-relativistic Theory), 3rd Edition\\
Volume 4 & Quantum Electrodynamics, 2nd Edition\\
Volume 5 & Statistical Physics, Part 1, 3rd Edition\\
Volume 6 & Fluid Mechanics, 2nd Edition\\
Volume 7 & Theory of Elasticity, 3rd Edition\\
Volume 8 & Electrodynamics of Continuous Media, 2nd Edition\\
Volume 9 & Statistical Physics, Part 2\\
Volume 10 & Physical Kinetics
\end{tabular}}
\clearpage
\thispagestyle{empty}
\begin{center}
\vspace*{.05\textheight}
{\Huge\bfseries THE CLASSICAL THEORY\\[.2em] OF\\[.2em] FIELDS\par}
\vspace{2em}
{\large Fourth Revised English Edition\par}
\vspace{1.5em}
{\LARGE L. D. LANDAU \textsc{and} E. M. LIFSHITZ\par}
\smallskip
Institute for Physical Problems, Academy of Sciences of the U.S.S.R.

\vspace{2.5em}
Translated from the Russian\\ by\\[.5em]
{\large MORTON HAMERMESH}\\
University of Minnesota
\vfill
\input{figures/imprint}
\end{center}
\clearpage
\thispagestyle{empty}
\begingroup\footnotesize\raggedright
\setlength{\parskip}{.8em}
\textbf{Butterworth-Heinemann}\\
Linacre House, Jordan Hill, Oxford OX2 8DP\\
A division of Reed International Educational and Professional Publishing Ltd

\input{figures/reed}\enspace A member of the Reed Elsevier plc group

OXFORD\quad BOSTON\quad JOHANNESBURG\\
MELBOURNE\quad NEW DELHI\quad SINGAPORE

Translated from the Sixth Revised Edition of \emph{Teoriya Pola},\\
Nauka, Moscow 1973

First published by Pergamon Press Ltd 1951\\
Second edition 1962\\
Third edition 1971\\
Fourth edition 1975\\
Reprinted with corrections 1979\\
Reprinted 1979, 1980, 1983, 1985\\
Reprinted with corrections 1987, 1989, 1994, 1995, 1996

\textcopyright\ Reed Educational and Professional Publishing Ltd 1975

"""+s+r"""

\textbf{British Library Cataloguing in Publication Data}\\
A catalogue record for this book is available from the British Library

\textbf{Library of Congress Cataloguing in Publication Data}\\
Landau, Lev Davidovich, 1908--1968\\
\quad The classical theory of fields (course of theoretical physics, v.2)\\
\quad Includes bibliographical references\\
\quad 1. Electromagnetic fields\quad 2. Field theory (physics)\\
\quad I. Lifshitz, Evgenii Mikhailovich, joint author\quad II. Title\\
\quad QXC665.E4L3713\quad 1975\quad 530.1'4\quad 75--4737

ISBN 0 7506 2768 9
\vfill
Printed and bound in Great Britain by Athenaeum Press Ltd, Gateshead, Tyne \& Wear
\par\endgroup
\clearpage
""")
a=join(read(9).split('EDITIONS\n')[1].split('\nMoscow')[0]).replace('connecied','connected').replace('fields. i.e.','fields, i.e.').replace('vectoi','vector').replace('THIS book',r'\lead{This} book').replace('in vacuo',r'\emph{in vacuo}')
b=join(read(10).split('EDITION\n')[1].split('E. M. LIFSHITZ')[0].strip()).replace('THE first',r'\lead{The} first').replace('rearrange It.','rearrange it.').replace('thank: Prof.','thank Prof.')
c=join(read(10).split('NOTE\n')[1].split('\nx')[0])
d=join(read(11).split('EDITION\n')[1].split('\nJune')[0]).replace('Teoria Polia',r'\emph{Teoria Polia}')
Path('preface.tex').write_text(r"""\frontchapter{Excerpts from the prefaces to the first and second editions}
"""+a+r"""

\bigskip
\noindent\emph{Moscow, December 1939}\\
\emph{Moscow, June 1947}\hfill\textsc{L. Landau, E. Lifshitz}

\frontchapter{Preface to the fourth English edition}
"""+b+r"""

\begin{flushright}\textsc{E. M. Lifshitz}\end{flushright}
\medskip
\begin{center}\textsc{Publisher's note}\end{center}
"""+c+r"""

\frontchapter{Editor's preface to the seventh Russian edition}
"""+d+r"""

\bigskip
\noindent\emph{June 1987}\hfill\textsc{L. P. Pitaevskii}
""")
