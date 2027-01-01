# second-order check: S_j by level sums with time splitting eps and removal of the known powers (mpmath)
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp
mp.mp.dps=50
x=mp.mpf('0.14'); q=mp.sqrt(x); a=mp.mpf(3)/(2*(1+x)); b=2*x+mp.mpf(1)/2-3*a*x
c11=q*(1-a); c2=mp.mpf(1)/2-a*x
assert abs(b-(1-2*x)**2/(2*(1+x)))<mp.mpf(10)**(-40)
assert abs(b-(2*c11**2+2*c2**2))<mp.mpf(10)**(-40)
u1=mp.sqrt(2)*mp.mpf(4)**(-x)*(3*c11*q/8+c2*(q*q/4+mp.mpf(1)/8)-b/12)
print("u1",mp.nstr(u1,12))
Nmax=700
def mul(F,num,k,step):
    n=len(F); G=[mp.mpf(0)]*n
    for d,c in enumerate(num):
        if c!=0:
            for i in range(d,n): G[i]+=c*F[i-d]
    for _ in range(k):
        for i in range(step,n): G[i]+=G[i-step]
    return G
def add(*terms):
    n=len(terms[0][1]); G=[mp.mpf(0)]*n
    for c,F in terms:
        if c!=0:
            for i in range(n): G[i]+=c*F[i]
    return G
h=mp.mpf(1)/2
def series(mode,nO,nI,min_):
    """chiral two-point series, O outer (charge nO), I inner (charge nI); returns base, chiO, chiI, chiOchiI"""
    al=x*nO*nI; n=Nmax+1
    F=[mp.mpf(0)]*n; F[0]=mp.mpf(1)
    if mode==0:
        for i in range(n-1): F[i+1]=F[i]*(i-al)/(i+1)
        step=1
        Jo=([1],1); Ji=([0,-1],1); Ko=([-1],2); Ki=([0,0,-1],2)
        C11=([0,1],2); C21=([0,-2],3); C12=([0,0,2],3); C22=([0,0,-6],4)
        bJ=[q*min_]*2; bK=[-q*min_]*2; P=mp.mpf(0)
    else:
        # ((1-r)/(1+r))^al : (1-r^2) F' = -2 al F
        for i in range(n-1): F[i+1]=(-2*al*F[i]+((i-1)*F[i-1] if i>=1 else 0))/(i+1)
        step=2
        Jo=([0,1],1); Ji=([0,-1],1); Ko=([0,-3*h,0,h],2); Ki=([0,h,0,-3*h],2)
        C11=([0,h,0,h],2); C21=([0,-3*h*h,0,-6*h*h,0,h*h],3); C12=([0,-h*h,0,6*h*h,0,3*h*h],3)
        e=h*h*h; C22=([0,3*e,0,-27*e,0,-27*e,0,3*e],4)
        bJ=[-q*nO/2,-q*nI/2]; bK=[3*q*nO/8,3*q*nI/8]; P=mp.mpf(1)/8
    m=lambda F,t: mul(F,t[0],t[1],step)
    JO=lambda F: add((bJ[0],F),(q*nI,m(F,Jo)));  JI=lambda F: add((bJ[1],F),(q*nO,m(F,Ji)))
    KO=lambda F: add((bK[0],F),(q*nI,m(F,Ko)));  KI=lambda F: add((bK[1],F),(q*nO,m(F,Ki)))
    EO=lambda F: add((nO*c11,KO(F)),(c2,JO(JO(F))),(c2*P-b/12,F))
    EI=lambda F: add((nI*c11,KI(F)),(c2,JI(JI(F))),(c2*P-b/12,F))
    FO=EO(F); FI=EI(F)
    FF=add((1,EO(FI)),(nO*nI*c11**2,m(F,C22)),(2*nO*c11*c2,m(JI(F),C21)),(2*nI*c11*c2,m(JO(F),C12)),
           (4*c2**2,m(JO(JI(F)),C11)),(2*c2**2,m(m(F,C11),C11)))
    return F,FO,FI,FF
def finite(prod,D,power,exps):
    """finite part of sum prod/D^power exp(-eps D)"""
    ne=len(exps)+1
    lo=mp.mpf('0.11'); hi=mp.mpf('1.2')
    eps=[lo*(hi/lo)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
    A=mp.matrix(ne,ne); B=mp.matrix(ne,1)
    for i,e in enumerate(eps):
        s=mp.mpf(0)
        for p_,d in zip(prod,D):
            if d!=0: s+=p_/d**power*mp.exp(-e*d)
        A[i,0]=1; B[i]=s
        for k,p in enumerate(exps): A[i,k+1]=e**p
    return mp.lu_solve(A,B)[0]
def fam(starts,pmax):
    L=[]
    for s in starts:
        p=s
        while p<pmax:
            if all(abs(p-r)>mp.mpf(10)**(-20) for r in L) and abs(p)>mp.mpf(10)**(-20): L.append(p)
            p+=1
    return sorted(L)
def S(j,power=1,pmax=7):
    LL=LR=mp.mpf(0)
    neut=[-2-2*x,mp.mpf(1)]; same=[-2+2*x,mp.mpf(1)]
    if j=='sigma':
        F,FO,FI,FF=series(1,1,1,0)
        pref=2*mp.mpf(4)**(-2*x)
        D=[mp.mpf(i) for i in range(Nmax+1)]
        ex=fam([-2-2*x-power+1,-2+2*x-power+1,mp.mpf(1)],pmax)
        return (pref*finite([u*v for u,v in zip(FF,F)],D,power,ex), pref*finite([u*v for u,v in zip(FO,FI)],D,power,ex))
    if j=='0': seqs=[(0,+1,-1)]; w=[mp.mpf(1)]   # both charges: 2*(1/2)
    if j=='p': seqs=[(1,1,-1),(1,-1,1),(1,-1,-1)]; w=[h,h,h]
    if j=='t': seqs=[(2,1,-1),(2,-1,1)]; w=[h,h]
    for (m0,nI,nO),ww in zip(seqs,w):
        F,FO,FI,FF=series(0,nO,nI,m0)
        off=x*((m0+nI)**2-m0**2)
        D=[off+2*i for i in range(Nmax+1)]
        st=(-2-2*x) if nO*nI<0 else (-2+2*x)
        ex=fam([st-power+1,mp.mpf(1)],pmax)
        LL+=ww*finite([u*v for u,v in zip(FF,F)],D,power,ex)
        LR+=ww*finite([u*v for u,v in zip(FO,FI)],D,power,ex)
    return LL,LR
if __name__=="__main__":
    res={}
    for pm in (6,8):
        for j in ('0','sigma','p','t'):
            LL,LR=S(j,1,pm); res[j]=(2*(LL+LR),2*(LR-LL))
        print("pmax",pm)
        for g in (0,1):
            print("row " if g==0 else "diag", mp.nstr(res['0'][g],10), *[mp.nstr(res[j][g]-res['0'][g],10) for j in ('sigma','p','t')])
