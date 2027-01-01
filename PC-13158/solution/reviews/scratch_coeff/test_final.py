# direct twisted-sector level sums (tri.so) against the disc representation:
#  (a) plain (1,1,1): sum' - sum'/K^2 = I_lab/6     (b) one chi (left) on one O, V plain (charge 4): labelled sum over all 6 orderings
from trilib import *
import fit, drive, disc, fit_disc, second_order as so
x=mp.mpf('0.14'); n=1300
emin=mp.mpf(3)/(n-1); ne=60; eps=[emin*(mp.mpf('0.08')/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
D=[mp.mpf(i) for i in range(n)]; w=drive.weights(D,eps); w2=[[ (v/d if d!=0 else mp.mpf(0)) for v,d in zip(r,D)] for r in w]
c=consts(x); q=c['q']; e0=3*c['c11']*q/8+c['c2']*(q*q/4+mp.mpf(1)/8)-c['b']/12
def diag(ch,pairs):
    setup(1,n,ch,0,x); m=0
    for a,b in pairs: m|=a|b
    lib.build(m); T=[table(a,b,w,w) for a,b in pairs]; lib.clear()
    return [sum(t[i][i] for t in T) for i in range(ne)]
def pair2(n1,n2,which,starts):
    so.Nmax=n-1; F,FO,FI,FF=so.series(1,n1,n2,0); A={'plain':F,'chiO':FO,'chiI':FI}[which]
    v=[mp.fsum(A[k]*F[k]*w2[i][k] for k in range(1,n)) for i in range(ne)]
    return fit.FP(v,eps,fit.fam([p+1 for p in starts],6),0,30)[0]
# (a)
T=diag((1,1,1),[(0,0)]); s2=pair2(1,1,'plain',[2-2*x,2+2*x])
t=fit.fam([2-2*x,2+2*x,4-2*x,4+6*x],5,1,[4-2*x]); print("(a) direct E3 =",[mp.nstr(fit.FP(T,eps,t,0,k)[0]-s2,12) for k in (24,32,40)],flush=True)
l=[disc.ld(e) for e in eps[8:48]]; N=900
o=disc.labelled('0.14',(1,1,1),[((),())],N,N,l,l); print("(a) disc I/6  =",[mp.nstr(fit_disc.FP(o[0],l,fit_disc.fam([2-2*x,2+2*x],p,False),0,k)/6,12) for p in (4,5) for k in (20,30)],flush=True)
# (b)
tot=[mp.mpf(0)]*ne
for ch,(i,j) in (((4,1,1),(1,2)),((1,4,1),(0,2)),((1,1,4),(0,1))):
    v=diag(ch,[(1<<i,0),(1<<j,0)]); tot=[a+b for a,b in zip(tot,v)]
dis =pair2(1,1,'chiO',[-2*x,2*x])+pair2(1,1,'chiI',[-2*x,2*x])            # <V>=1
dis+=e0*2*pair2(1,4,'plain',[2-8*x,2+8*x])                                   # <chi>
dis+=pair2(1,4,'chiO',[-8*x,8*x])+pair2(4,1,'chiI',[-8*x,8*x])            # <V_1>=1
for pm in (3,4):
    t=fit.fam([-2*x,2*x,-8*x,8*x,2-14*x,2-2*x,2+18*x],pm,1,[2-2*x]); print("(b) direct, terms",len(t),[mp.nstr(fit.FP(tot,eps,t,0,k)[0]-dis,10) if k>len(t) else '-' for k in (26,32,38,44)],flush=True)
o=disc.labelled('0.14',(1,4,1),[((0,),())],N,N,l,l)
for p in (3,4,5): print("(b) disc",[mp.nstr(fit_disc.FP(o[0],l,fit_disc.fam([-8*x,8*x],p,False),0,k),10) for k in (20,26,32)],flush=True)
