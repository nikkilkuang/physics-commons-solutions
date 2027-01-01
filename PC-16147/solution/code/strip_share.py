"""Share of the resonances with Im k > -C among those with Im k > -Cmax (the widest strip of the rule), for narrow strips: number of zeros used in the fits (K > 300) and
densities in three ranges of K. If the share still falls with K, the exponent of the narrow strip has not converged.   usage: strip_share.py d C1,C2,.. [Kmax]"""
import sys, numpy as np
from fit_all import gather
from final_exponents import RULE
d=int(sys.argv[1]); Cs=[float(c) for c in sys.argv[2].split(',')]; Kx=float(sys.argv[3]) if len(sys.argv)>3 else 1.2e6; ref=RULE[d][-1]; R=((300,3e3),(3e3,3e4),(3e4,3e5),(3e5,Kx))
print(f"d/R={d}: share in per cent of the zeros with Im k > -{ref:g}\n| sector | C | zeros used in the fits | density, K = "+' | '.join(f"{a:g} - {b:g}" for a,b in R)+" |\n|"+'---|'*(3+len(R)))
for s in ('A2','E','T1','T2'):
    k,r0,n0=gather(d,s,ref,300,Kx)
    for C in Cs: k1,r,n=gather(d,s,C,300,Kx); f=np.interp(np.log(k),np.log(k1),r)/r0; print(f"| {s} | {C:g} | {100*n.sum()/n0.sum():.0f} | "+' | '.join(f"{100*f[(k>a)&(k<=b)].mean():.0f}" for a,b in R)+" |")
