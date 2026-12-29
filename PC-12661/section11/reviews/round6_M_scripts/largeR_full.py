import sys, time, numpy as np
sys.path.insert(0,'/tmp/refM_round6/checks')
import check_b6_direct as W
R0=W.R0; fac=float(sys.argv[1]); mode=sys.argv[2]; R=fac*R0; prof=W.Prof(R0,R,.03*W.AA,R0)
for a in sys.argv[3:]:
    T,n=a.split(':'); T=float(T); n=int(n); t=time.time()
    r=W.solve(prof,T,n,mode,**(dict(nt=8,ref=1) if mode=='full' else dict(nt=400,ref=1)))
    c,mn=W.count(r); w,res=W.newton(r,1.02*W.ZX/abs(W.ZX))
    print(f'{mode} R/R_0 = {fac:g}  T = {T:g} n = {n}: critical points in r > R: {c//2}; position r/R = {abs(w):.4f} (residual {res:.0e}); unknowns {r["N"]}; {time.time()-t:.0f} s',flush=True)
