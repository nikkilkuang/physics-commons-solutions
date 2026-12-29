# Prop. B.6(a), "for every sufficiently large R": averaged coefficients (limit of fast oscillation), wormhole data, several R/R_0
import sys, time, numpy as np
sys.path.insert(0,'/tmp/refM_round6/checks')
import check_b6_direct as W
R0=W.R0; lim=abs(W.ZX)/R0
print('R_0 =',R0,' |Z(x_1)|/R_0 =',lim)
for fac in [float(a) for a in sys.argv[1].split(',')]:
    R=fac*R0; prof=W.Prof(R0,R,.03*W.AA,R0)
    for T,n in [(0.,1)]+[(1.,int(float(a))) for a in sys.argv[2].split(',')]:
        t=time.time(); r=W.solve(prof,T,n,'hom',nt=400,ref=1); c,mn=W.count(r); 
        w,res=W.newton(r,1.02*W.ZX/abs(W.ZX)) if T else (np.nan,0)
        print(f'R/R_0 = {fac:6g}  T = {T:g}  n = {n:>12d}: critical points in r > R: {c//2};  position r/R = {abs(w):.4f}  (residual {res:.0e});  {time.time()-t:.0f} s',flush=True)
