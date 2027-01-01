"""Effect of the shift between exact and semiclassical poles on the exponents: every zero of the lists is moved by (a + i b)/k, a=-0.18, b=-0.25, 0, +0.25, and the rule of
final_exponents.py is applied again (central values only).  usage: shift_effect.py d [Kmax]"""
import sys, os, glob, tempfile, numpy as np
import analyze, fit_all
from final_exponents import RULE
from fit_harm import solve
from fit_all import CHI
d=int(sys.argv[1]); Kx=float(sys.argv[2]) if len(sys.argv)>2 else 1.2e6; src=fit_all.DATA; P=np.log(3)/analyze.DH[d]
def med(irr):
    v=[]
    for C in RULE[d]:
        for km in (300,1000,3000):
            k,r,n=fit_all.gather(d,irr,C,km,Kx); v+=[solve(k,np.log(r),J,P,CHI[irr]*(d-2)/(4*np.pi))[0][1] for J in (2,3)]
    return 1+np.median(v)
print(f"d/R={d}: central value of the rule, every zero moved by (a+ib)/k\n| sector | as listed | a=-0.18, b=0 | a=-0.18, b=+0.25 | a=-0.18, b=-0.25 |\n|---|---|---|---|---|")
for irr in ('A2','E','T1','T2'):
    row=[]
    for sh in (0,-0.18,-0.18+0.25j,-0.18-0.25j):
        with tempfile.TemporaryDirectory() as t:
            for f in glob.glob(f'{src}d{d}_{irr}_full_*.npz')+glob.glob(f'{src}d{d}_{irr}_log_*.npz'): q=dict(np.load(f)); q['z']=q['z']+sh/q['z'].real; np.savez(os.path.join(t,os.path.basename(f)),**q)
            fit_all.DATA=t+'/'; row.append(med(irr)); fit_all.DATA=src
    print(f"| {irr} | {row[0]:.5f} | "+' | '.join(f"{x:.5f} ({(x-row[0])*1e5:+.0f}e-5)" for x in row[1:])+" |",flush=True)
