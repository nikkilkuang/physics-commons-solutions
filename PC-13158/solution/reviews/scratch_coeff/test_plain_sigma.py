# sigma sector, plain vertex operators and one-chi insertions: direct level sums (tri.so) against disc representation
import sys
from trilib import *
import fit, drive, disc
x=mp.mpf('0.14'); n=700
emin=mp.mpf(3)/(n-1); ne=36; eps=[emin*(mp.mpf('0.07')/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
D=[mp.mpf(i) for i in range(n)]; w=drive.weights(D,eps); w2=[[ (v/d if d!=0 else mp.mpf(0)) for v,d in zip(r,D)] for r in w]
def e3(chs,mask_of,exps1,pm):
    """sum over the listed orderings of sum' GG/(KM); mask_of(ch)-> (maskL,maskR)"""
    tot=[mp.mpf(0)]*ne
    for ch in chs:
        setup(1,n,ch,0,x); mL,mR=mask_of(ch); lib.build(mL|mR); T=table(mL,mR,w,w); lib.clear()
        tot=[a+T[i][i] for i,a in enumerate(tot)]
    return tot
import second_order as so
def pair2(n1,n2,which,exps,pm):
    """finite part of sum'_K G G/K^2 for the two-point function of charges n1 (outer), n2; which in 'plain','chiO','chiI' on the left"""
    so.Nmax=n-1; F,FO,FI,FF=so.series(1,n1,n2,0); A={'plain':F,'chiO':FO,'chiI':FI}[which]
    v=[mp.fsum(A[k]*F[k]*w2[i][k] for k in range(1,n)) for i in range(ne)]
    t=fit.fam([p+1 for p in exps],pm); return fit.FP(v,eps,t,0,24)[0]
# exponents for plain operators: 2-(D1+D2-D12)
ex=lambda n1,n2: 2-x*(n1*n1+n2*n2-(n1+n2)**2)
P=[ex(1,1),ex(1,-1),ex(1,4),ex(1,-4)]
P3=[4-x*(1+1+16-k*k) for k in (6,4,2)]
tot=e3([(4,1,1),(1,4,1),(1,1,4)],lambda c:(0,0),None,None)
s11=pair2(1,1,'plain',P[:2],5); s14=pair2(1,4,'plain',P[2:],5)
for pm in (3,4,5):
    t=fit.fam(P+P3,pm,1,[4-2*x])
    print("plain (1,1,4): sums",[mp.nstr(fit.FP(tot,eps,t,0,k)[0]-s11-2*s14,12) if k>=len(t)+1 else '-' for k in (22,28,36)],flush=True)
def dsc(ch,assign,st,n_=500,pms=(3,4,5)):
    import fit_disc
    emi=mp.mpf(3)/(n_-12); e=[emi*(mp.mpf('0.07')/emi)**(mp.mpf(i)/35) for i in range(36)]; l=[disc.ld(v) for v in e]
    o=disc.labelled('0.14',ch,assign,n_,n_,l,l)
    for ia in range(len(assign)):
        for pm in pms:
            t=fit_disc.fam(st,pm,False); print("   disc",ch,assign[ia],"pmax",pm,[mp.nstr(fit_disc.FP(o[ia],l,t,0,k)/2,12) if k>len(t) else '-' for k in (16,22,28,36)],flush=True)
dsc((1,1,4),[((),())],[ex(1,1),ex(1,-1)])
dsc((1,4,1),[((),())],[ex(1,4),ex(1,-4)])
