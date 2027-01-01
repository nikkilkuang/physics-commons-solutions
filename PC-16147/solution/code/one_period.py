"""The simplest estimate: two counts of the complete lists (0<k<=1e4) one period of the modulation apart, ln[N(f K)/N(K)]/ln f with f=3^(1/D_H), fK=1e4,
once with the raw counts and once with the sector correction removed, N - chi(sigma_d) K l0/(4 pi). Last column: corrected value averaged over all K in one period (range).
usage: one_period.py d"""
import sys, os, numpy as np
from analyze import DH
from fit_all import CHI
from final_exponents import RULE
d=int(sys.argv[1]); f=3**(1/DH[d]); c=(d-2)/(4*np.pi); top=1e4; D='../data/'
print(f"d/R={d}: f={f:.3f}, K1={top/f:.1f}, K2={top:g}; 1+D_H={1+DH[d]:.4f}\n| C | sector | N(K1) | N(K2) | exponent, raw counts | exponent, sector correction removed | mean over one period (range) |\n|---|---|---|---|---|---|---|")
for C in RULE[d]:
    for s in ('A2','E','T1','T2','A1'):
        fn=D+f'd{d}_{s}_full_1e4.npz'
        if not os.path.exists(fn): continue
        z=np.load(fn)['z']; x=np.sort(z.real[z.imag>-C]); N=lambda k:np.searchsorted(x,k,side='right').astype(float); M=lambda k:N(k)-CHI[s]*c*k; e=lambda F,k:np.log(F(k*f)/F(k))/np.log(f); g=np.geomspace(top/f**2,top/f,400); a=e(M,g)
        print(f"| {C:g} | {s} | {N(top/f):.0f} | {N(top):.0f} | {e(N,top/f):.4f} | {e(M,top/f):.4f} | {a.mean():.4f} ({a.min():.3f}-{a.max():.3f}) |")
