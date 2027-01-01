"""How strongly do the counts depend on the edge of the strip? d ln N/dC at the strips of the rule for the complete lists (K <= 1e4) and for the sum over the windows above, and the largest value in a single
bin (24 per decade, 300 < K <= 1e4) or a single window: the zeros form bands that enter the strip once per period, so the density at the edge is zero at some K and high at others.
Multiplied by the largest truncation shift of section 6.4 it bounds the relative change of a count if all zeros moved in the same direction.   usage: strip_derivative.py d [Kmax]"""
import sys, glob, numpy as np
from fit_all import DATA
from final_exponents import RULE
d=int(sys.argv[1]); Kx=float(sys.argv[2]) if len(sys.argv)>2 else 1.2e6; Cmax={6:.7,8:.56,10:.47}[d]; h=0.02
def dl(z,C,h): a=min(C+h,Cmax); n1=(z.imag>-a).sum(); n0=(z.imag>-(C-h)).sum(); return (np.log(n1)-np.log(n0))/(a-C+h) if n0 else np.nan
print(f"d/R={d}: d ln N/dC at C = {', '.join('%g'%c for c in RULE[d])}, K <= {Kx:.3g}\n| sector | complete list, K <= 1e4 | all windows above 1e4 | single bins, 300 < K <= 1e4: smallest and largest | single windows: smallest and largest (K) |\n|---|---|---|---|---|")
for s in ('A2','E','T1','T2','A1'):
    try: a=np.load(f'{DATA}d{d}_{s}_full_1e4.npz')['z']
    except FileNotFoundError: continue
    L=[]
    for f in sorted(glob.glob(f'{DATA}d{d}_{s}_log_*.npz')+glob.glob(f'{DATA}d{d}_{s}_ext_*.npz')): q=np.load(f); L+=[(r.mean(),q['z'][q['run']==i]) for i,r in enumerate(q['runs'])]
    L=[x for x in L if x[0]<Kx*1.02]; b=np.concatenate([x[1] for x in L]); e=np.append(1e4*10**(-np.arange(36,0,-1)/24.),1e4); B=[a[(a.real>u)&(a.real<=v)] for u,v in zip(e[:-1],e[1:])]
    g=[dl(z,C,0.01) for z in B for C in RULE[d]]; w=[(dl(z,C,0.01),k) for k,z in L for C in RULE[d]]; m=max(w)
    print(f"| {s} | "+' / '.join(f"{dl(a,C,h):.1f}" for C in RULE[d])+" | "+' / '.join(f"{dl(b,C,h):.1f}" for C in RULE[d])+f" | {np.nanmin(g):.1f}, {np.nanmax(g):.1f} | {min(w)[0]:.1f}, {m[0]:.1f} ({m[1]:.2g}) |".replace('e+0','e'))
