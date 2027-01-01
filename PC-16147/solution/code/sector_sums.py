"""Exponents that need no knowledge of the sector constant: in the sums T1+T2 and A2+T2 the constants b = chi(sigma_d) x (anything) cancel, whatever their size.
The 18 fits of the rule (same strips, lower ends, harmonics; bootstrap error) with b = 0.   usage: sector_sums.py d [Kmax] [--ext]"""
import sys, numpy as np
import fit_all
from fit_all import gather
from fit_harm import fit_harm
from final_exponents import RULE
from analyze import DH
def sums(d,Kmax=1.2e6,ext=False,nb=200):
    fit_all.EXT=ext; out={}
    for S in (('T1','T2'),('A2','T2')):
        v=[];sb=[];rng=None
        for C in RULE[d]:
            for km in (300,1000,3000):
                g=[gather(d,s,C,km,Kmax) for s in S]; k=g[0][0]; r=g[0][1]+np.interp(np.log(k),np.log(g[1][0]),g[1][1])
                assert len(g[0][0])==len(g[1][0]) and np.allclose(np.log(g[0][0]),np.log(g[1][0]),atol=3e-3); rng=rng or (k[0],k[-1])
                for J in (2,3): f=fit_harm(k,r,J,d,'E',nb); v.append(f['s']); sb.append(f['sb'])          # 'E': b = 0
        v=np.array(v); out['+'.join(S)]=(1+np.median(v),np.median(sb),v.std(),np.hypot(np.median(sb),v.std()),1+v.min(),1+v.max(),rng)
    return out
if __name__=='__main__':
    d=int(sys.argv[1]); a=[x for x in sys.argv[2:] if x[0]!='-']; Kx=float(a[0]) if a else 1.2e6
    print(f"d/R={d}: prediction {1+DH[d]:.4f}; sums of two sectors, no additive constant\n| sum | 1+s | stat | syst | total | range of the 18 fits | K range |\n|---|---|---|---|---|---|---|")
    for n,(s,a,b,t,lo,hi,r) in sums(d,Kx,'--ext' in sys.argv).items(): print(f"| {n} | {s:.4f} | {a:.4f} | {b:.4f} | {t:.4f} | {lo:.4f}-{hi:.4f} | {r[0]:.3g}-{r[1]:.3g} |",flush=True)
