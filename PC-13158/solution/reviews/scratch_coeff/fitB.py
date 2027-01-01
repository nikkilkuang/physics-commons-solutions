# B(sigma) from the direct twisted-sector level sums (quad data raw_B_*.pkl)
import sys, fit, so4, second_order as so
from trilib import *
x=mp.mpf('0.14'); n=int(sys.argv[1]) if len(sys.argv)>1 else 1200
so.Nmax=1200
c=consts(x); q=c['q']; e0=3*c['c11']*q/8+c['c2']*(q*q/4+mp.mpf(1)/8)-c['b']/12
def S2(pm,em):
    L,R=so4.S('sigma',2,pm,em); f=2*mp.mpf(4)**(-2*x); return L/f,R/f
for a in ((4,'0.05'),(5,'0.05'),(5,'0.03')):
    LL2,LR2=S2(*a); print("sum' /K^2 : LL",mp.nstr(LL2,12)," LR",mp.nstr(LR2,12))
pref=8/mp.sqrt(2)**3*mp.mpf(4)**(-3*x)
eps,LL,LR=fit.load('B',n); ne=len(eps); st,lg=fit.starts('B')
for nm,T,corr in (('LLL',LL,e0*LL2),('LLR+LRL+RLL',LR,e0*LL2+2*e0*LR2)):
    for off in (0,4):
        v=[(T[i][i+off]+T[i+off][i])/2/pref for i in range(ne-off)]; ee=eps[:ne-off]
        for lgs in ([-2*x],[-1-2*x]):
            for pmax in (3,4,5):
                t=fit.fam(st,pmax,1,lgs); row=[]
                for i1 in (ne-off-26,ne-off-22,ne-off-18,ne-off-14):
                    s=fit.FP(v,ee,t,0,i1); row.append(mp.nstr(s[0]-corr,9) if s is not None else '-')
                print(nm,"off",off,"log from",mp.nstr(lgs[0],3),"pmax",pmax,"n",len(t),"eps<",mp.nstr(ee[ne-off-26-1],2),row,flush=True)
