"""Spell check of the running text (words of >=4 plain letters, formulas and code removed). Prints unknown words with one context each."""
import re,sys
from spellchecker import SpellChecker
sp=SpellChecker(); known=set("""antisaddle antisaddles separatrix separatrices polycycle polycycles saddle saddles codimension homeomorphism homeomorphisms diffeomorphism diffeomorphisms transversality transversal nondegenerate
nondegeneracy semilocal quasi homogeneous equivariant topologically eigenvalue eigenvalues eigenvector dulac brouwer malgrange nakayama hadamard poincaré bendixson ilyashenko kudryashov goncharuk schurov dukov andreev euler sard hermite
nilpotent submanifold jacobian barycentric affine linearisation parametrised parametrise realised realise coloured colour neighbourhood neighbourhoods centre centred normalise normalisation normalised monodromic coordinates coordinate hyperbolic
sympy numpy matplotlib arxiv smooth unfoldings unfolding bijection injective continuity bijective neighbour neighbours subfamily subsequence collinear counterclockwise clockwise nonempty nonconstant analytic polynomials polynomial monomial monomials
perturbation perturbed rescaled rescaling rescale localised localisation invariance""".split())
import glob
for f in ['part0.md','part1.md','part2.md','part3.md','part3b.md','part4.md','part6.md','OVERVIEW.md','../README.md']:
    t=open('solution/'+f,encoding='utf-8').read()
    t=re.sub(r'`[^`]*`',' ',t); t=re.sub(r'https?://\S+',' ',t)
    words={}
    for m in re.finditer(r"(?<![\w_^{}*'’\\|./-])([A-Za-zé]{4,})(?![\w_^{}*\\|/])",t):
        w=m.group(1); words.setdefault(w.lower(),(w,t[max(0,m.start()-25):m.end()+25].replace('\n',' ')))
    unk=sp.unknown([w for w in words if w not in known and w.rstrip('s') not in known])
    print('==',f,len(words),'words'); [print('  ',words[w][0],'|',words[w][1]) for w in sorted(unk)]
