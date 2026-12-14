from pathlib import Path
import re,sys
p=Path('tmp/pdfs/chapter'+sys.argv[1]+'.tex')
for i,s in enumerate(p.read_text().splitlines(),1):
 if i<int(sys.argv[2]) or i>int(sys.argv[3]):continue
 if '% Source PDF' in s: print('@',s.split()[-1]);continue
 a=' '.join(re.findall(r'\$(.+?)\$|(?!)',s)) if not s.startswith(r'\[') else s[2:-2]
 if not a or len(a)<7:continue
 for k,v in zip('alpha beta gamma delta epsilon zeta eta theta kappa lambda mu nu xi pi rho sigma tau phi chi psi omega Delta Theta Lambda Pi Phi Omega sum partial nabla int infty approx times pm cdot sqrt frac right left quad tag mathbf dot ddot overline dd ii'.split(),'α β γ δ ε ζ η θ κ λ μ ν ξ π ρ σ τ φ χ ψ ω Δ Θ Λ Π Φ Ω Σ ∂ ∇ ∫ ∞ ≈ × ± · √ / R L , # @ ! !! ~ d i'.split()):
  a=re.sub(r'\\'+k+r'(?![a-zA-Z])',v,a)
 a=re.sub(r'\\(?:begin|end){(?:aligned|gathered|array)}|[ &]|\\[,;!]|\\(?=[a-z])','',a)
 a=re.sub(r'{([a-zα-ωΑ-Ω0-9])}',r'\1',a)
 print(i,a)
