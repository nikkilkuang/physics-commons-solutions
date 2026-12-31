# numerical derivative test: apply the linear mode equations to the nonlinear shapes and report the relative defect
import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from match_solver import Problem; from linear_pair import driving; from firstorder import Ball, cm, cp
from mpmath import mp, mpf; mp.dps=30
d=int(sys.argv[1]); radii=[float(t) for t in sys.argv[2].split(',')]; lam=float(sys.argv[3]); N=int(sys.argv[4])
for eps in [float(t) for t in sys.argv[5:]]:
    P=Problem(d,radii,lam,eps,N); P.solve(it=7); B=[Ball(d,r,lam) for r in radii]; P0,P1=driving(d,eps,B[0].A())
    h=[[mpf(float(v))*(mpf(1)/2 if (d==2 and n>0) else 1) for n,v in enumerate(P.shape(j))] for j in range(2)]
    for j in range(2): h[j][0]-=mpf(radii[j])
    print('d=%d eps=%g residual %.1e'%(d,eps,P.hist[-1]))
    for n in range(2,8):
        t=[P0.get(n,0)*B[j].D(n)+B[j].G(n)*h[j][n] for j in range(2)]; sc=max(abs(P0.get(n,0)*B[j].D(n))+abs(B[j].G(n)*h[j][n]) for j in range(2))
        s=[P1.get(n,0)*B[j].D(n)+cm(d,n)*B[j].Km(n)*h[j][n-1]+cp(d,n)*B[j].Kp(n)*h[j][n+1] for j in range(2)]; sc1=max(abs(P1.get(n,0)*B[j].D(n))+abs(cm(d,n)*B[j].Km(n)*h[j][n-1])+abs(cp(d,n)*B[j].Kp(n)*h[j][n+1]) for j in range(2))
        print('   n=%d  E0 defect/size %.2e   E1 defect/size %.2e'%(n,float((t[0]-t[1])/sc),float((s[0]-s[1])/sc1)),flush=True)
