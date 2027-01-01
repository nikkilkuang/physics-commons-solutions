"""Exponent against the width C of the strip: for every C the median of the six fits of the rule with this C (constant at the prediction, K_min = 300, 1000, 3000, J = 2, 3), its range, and the median bootstrap
error of the single fits. For the strips up to 0.70 (d/R=6) the main lists are used, for wider ones the lists with C = 0.95.
usage: strip_scan.py d C1,C2,.. Kmax [--irr A2,E,..] [--ext] [--wide C]     --wide: take strips wider than C from ../data/wide/"""
import argparse, numpy as np, fit_all
from analyze import DH
from fit_harm import fit_harm
ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('Kmax',type=float); ap.add_argument('--irr',default='A2,E,T1,T2'); ap.add_argument('--ext',action='store_true'); ap.add_argument('--wide',type=float,default=9.); a=ap.parse_args()
fit_all.EXT=a.ext; d=a.d; main=fit_all.DATA; I=a.irr.split(','); print(f"d/R={d}: 1+d_H={1+DH[d]:.4f}; exponent for a single strip: median (range) of the six fits, [median bootstrap error]; K <= {a.Kmax:.3g}\n| C | "+' | '.join(I)+" |\n|"+'---|'*(len(I)+1))
for C in [float(x) for x in a.C.split(',')]:
    fit_all.DATA='../data/wide/' if C>a.wide else main; row=[]
    for irr in I:
        v=[]; e=[]; kx=0
        for km in (300,1000,3000):
            try: k,r,_=fit_all.gather(d,irr,C,km,a.Kmax)
            except (ValueError,IndexError,FileNotFoundError): continue
            if len(k)<16: continue
            kx=k[-1]
            for J in (2,3): f=fit_harm(k,r,J,d,irr,60); v.append(1+f['s']); e.append(f['sb'])
        row.append(f"{np.median(v):.4f} ({min(v):.4f}-{max(v):.4f}) [{np.median(e):.4f}], to {kx:.3g}".replace('e+0','e') if v else '.')
    print(f"| {C:g} | "+' | '.join(row)+' |',flush=True)
