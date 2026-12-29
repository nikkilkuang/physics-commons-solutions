import sys,time,numpy as np; from mass3 import *
R,n,L,N,Mc=1.187,100,int(sys.argv[1]),int(sys.argv[2]),90
def F(t):
    H,rg,K,par,U_=solve(R,n,t,L,N,Mc,.5); z,rh,er,_=crit_ext(R,K,par,U_[-1],R*np.exp(.9317j)); return abs(z)/R-1
t0=time.time(); ta,tb=map(float,sys.argv[3:5]); fa,fb=F(ta),F(tb); print(ta,fa,tb,fb,flush=True)
for it in range(int(sys.argv[5])):
    tc=tb-fb*(tb-ta)/(fb-fa); ta,fa=tb,fb; tb=tc; fb=F(tb); print("%.9f %.2e  %.0fs"%(tb,fb,time.time()-t0),flush=True)
    if abs(fb)<1e-9: break
