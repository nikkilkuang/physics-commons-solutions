p='reviews/review1.md'; t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep('For R→∞, 1412.5680 (pp. 2-3) finds thin rings only for κ>2, i.e. leading-order r₀ = 1/(2√3 κ) < 0.144, and (Sec. 4) "no evidence that long rings which are both\nthin and large exist".',
    'For R→∞, 1412.5680 (pp. 2-3) finds thin rings only for κ>2, i.e. leading-order r₀ = 1/(2√3 κ) < 0.144, and says (Sec. 4) "we have not found any evidence that long rings\nwhich are both thin and large exist".')
rep('0806.1954, below (2.18); the whole flat family: 1503.00721, abstract)','0806.1954, below (2.18); 1503.00721, abstract, gives numerical evidence that the whole flat family is unstable)')
rep('This covers every ring hotter than the hole, in particular r₀→0. (iv)','(χ=0; for χ>0 the J_{2r} terms are O(r₀²).) This covers every ring hotter than the hole, in particular r₀→0. If some |Ω_{c,i}|>1, apply (c) to the hole: the Kerr family has no folds (I11). (iv)')
rep('lies in [1/2, 2/3] and changes by O(ε) relative, uniformly in R.','lies in [1/2, 2/3], and by the argument of 4.3 it changes only by a relative O(ε), uniformly in R.')
rep('at ε = 0.03, 0.1, 0.2, 0.3, the same as for planar rings.','at ε = 0.03, 0.1, 0.2, 0.3 (ε = r₀/min(1, curvature radius, distance between strands)), the same as for planar rings.')
rep('Every Kerr-AdS₅ hole with |J₂|=5 has δ ≥ 1.89, and |J_{2r}| ≤ 0.63 εχ δ_r is far too small to help, so **no** single-ring thin Saturn has these charges.',
    'Every Kerr-AdS₅ hole with |J₂|=5 has δ ≥ 1.89 (the minimum is the extremal hole with J₁=0, since |Ω₁|>1 along the extremal family), so in the stated limit **no** single-ring thin Saturn has these charges.')
rep('(−0.986, −0.592, −0.577 at x = 10⁻⁴, 1, 10⁴)','(−0.986, −0.592, −0.577 at R² = 10⁻⁴, 1, 10⁴)')
rep('for rank 2 in AdS₅ cite 2412.06904 (Secs. 1.1, 1.3) or derive it.','for rank 2 in AdS₅ cite 2412.06904 (Secs. 1.1, 1.3, footnote 40) or derive it.')
rep('My comparison supports it for R ≤ 1.9 (no growth like εR²), with a coefficient that rises from 1 (flat) to about 1.6-1.9 at R ≈ 1.7-1.9. Call it "expected", not shown.',
    'My comparison supports it for R ≤ 1.9: at equal ε the correction is 0.85-1.2 times that of the exact flat ring, with no growth like εR². Call it "expected", not shown.')
rep('*Process note.* I used at most 3 threads. Five runs exceeded the requested minute: two early ones (about 2 and 3 min, one stopped by its timeout), one stopped at 100 s, one of 77 s, and one of about 90 s.',
    '*Process note.* Four of my runs exceeded the requested minute: one stopped by its timeout at 120 s, one that ran for more than 170 s in the background, one stopped at 100 s, one of 77 s.')
open(p,'w',encoding='utf-8').write(t)
