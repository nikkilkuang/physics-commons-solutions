"""The fits of the posing paper (a k^alpha to N(k) on 0 < k <= k_max) continued to longer ranges, sectors A1 and A2, d/R = 6, 8, 10, rescaled strip widths C~ = 1.2, 1.4, 1.6 (A2 at d/R = 10 also 1.55, where the published curves end).
Shows whether the exponents settle when k_max grows ("using larger k-intervals, the exponents seem to approach the correct value for large strip widths", arXiv:1008.0718v1)."""
import numpy as np
from repro_fig6 import fit, D
from analyze import G0, DH
K=(1000,1500,2000,3000,4000,5000,6000,7000,8000,10000); PP={6:1.2354,8:1.2063,10:1.1888}
print("| d/R | sector | C~ | "+' | '.join(f'k <= {k}' for k in K)+" | posing paper's 1+d_H | 1+d_H here |\n"+'|---'*(len(K)+5)+'|')
for d in (6,8,10):
    for irr in ('A1','A2'):
        z=np.load(D+f'd{d}_{irr}_full_1e4.npz')['z']
        for c in (1.2,1.4,1.55,1.6) if (d,irr)==(10,'A2') else (1.2,1.4,1.6): print(f"| {d} | {irr} | {c:g} | "+' | '.join(f'{fit(z,c*G0[d]/2,k):.3f}' for k in K)+f" | {PP[d]} | {1+DH[d]:.4f} |",flush=True)
