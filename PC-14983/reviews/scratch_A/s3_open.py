# Theorem (i): numerical test of openness. Family V0 = v* + sum alpha_j N_j + (deg>=4), perturb it by eps*(random field depending on alpha)
import numpy as np, itertools, random
from math import comb
rng=np.random.default_rng(3)
def deg(c,a,b): return a+2*b-(1 if c==0 else 2)
A=7;B=5   # polynomial storage: coefficient arrays [comp][a][b], a<=A, b<=B, ordinary Taylor in x,y
def zeros(): return np.zeros((2,A+1,B+1))
mon2=[(c,a,b) for c in (0,1) for a in range(A+1) for b in range(B+1) if deg(c,a,b)<=2]
def vstar(c,l):
    P=np.zeros((A+1,B+1));Q=np.zeros((A+1,B+1))
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        # (y-cj x^2)(y-ck x^2)= y^2-(cj+ck)x^2y+cj ck x^4
        P[0,2]+=l[i];P[2,1]-=l[i]*(c[j]+c[k]);P[4,0]+=l[i]*c[j]*c[k]
        Q[1,2]+=2*c[i]*l[i];Q[3,1]-=2*c[i]*l[i]*(c[j]+c[k]);Q[5,0]+=2*c[i]*l[i]*c[j]*c[k]
    return np.array([P,Q])
def shift(F,a,b,c):
    # push forward by g(x,y)=(x+a,y+bx+c): new field G(x',y')=Dg F(g^{-1}), g^{-1}(x',y')=(x'-a, y'-b(x'-a)-c)
    G=np.zeros_like(F)
    # polynomial substitution, keep all terms up to storage (exact when no overflow for degrees used)
    X=np.zeros((A+1,B+1));X[1,0]=1;X[0,0]=-a
    Y=np.zeros((A+1,B+1));Y[0,1]=1;Y[1,0]=-b;Y[0,0]=b*a-c
    def mul(p,q):
        r=np.zeros((A+1,B+1))
        for i in range(A+1):
            for k in range(B+1):
                if p[i,k]!=0: r[i:,k:]+=p[i,k]*q[:A+1-i,:B+1-k]
        return r
    Xp=[None]*(A+1);Yp=[None]*(B+1)
    one=np.zeros((A+1,B+1));one[0,0]=1
    Xp[0]=one;Yp[0]=one
    for i in range(1,A+1):Xp[i]=mul(Xp[i-1],X)
    for i in range(1,B+1):Yp[i]=mul(Yp[i-1],Y)
    for comp in range(2):
        for i in range(A+1):
            for k in range(B+1):
                if F[comp,i,k]!=0: G[comp]+=F[comp,i,k]*mul(Xp[i],Yp[k])
    G[1]+=b*G[0]
    return G
c=[-1.,0.,1.];l=[3.,1.,4.]
vs=vstar(c,l)
hi=zeros()
for co in range(2):
    for a in range(6):
        for b in range(4):
            if 4<=deg(co,a,b)<=6 and a+b<=5: hi[co,a,b]=rng.normal()
drop=[(0,1,1),(0,3,0),(0,0,1)]
Ns=[m for m in mon2 if m not in drop]
print('N_j:',Ns,len(Ns))
def fam(al,pert,eps):
    F=vs+hi
    F=F.copy()
    for (co,a,b),t in zip(Ns,al): F[co,a,b]+=t
    if eps: 
        F+=eps*pert[0]
        for k in range(12): F+=eps*al[k]*pert[k+1]
    return F
def Psi(z,pert,eps):
    G=shift(fam(z[:12],pert,eps),*z[12:])
    return np.array([G[m] for m in mon2])
for eps in (0,1e-4,1e-3,1e-2):
    pert=[zeros() for _ in range(13)]
    rng2=np.random.default_rng(11)
    for p in pert:
        for co in range(2):
            for a in range(5):
                for b in range(5-a): p[co,a,b]=rng2.normal()
    sols=[]
    for start in range(6):
        z=0.02*np.random.default_rng(start).normal(size=15)
        for it in range(60):
            f=Psi(z,pert,eps)
            Jm=np.array([(Psi(z+1e-6*e,pert,eps)-Psi(z-1e-6*e,pert,eps))/2e-6 for e in np.eye(15)]).T
            dz=np.linalg.solve(Jm,-f); z=z+dz
            if np.linalg.norm(dz)<1e-13: break
        sols.append(z)
    sols=np.array(sols)
    G=shift(fam(sols[0][:12],pert,eps),*sols[0][12:])
    # principal part -> c,l
    p=[G[0,0,2],G[0,2,1],G[0,4,0]];q=[G[1,1,2],G[1,3,1],G[1,5,0]]
    Gc=np.poly1d(p);Hc=np.poly1d(q);Fc=Hc-2*np.poly1d([1,0])*Gc
    r=np.sort(np.roots(Fc.c).real);LL=p[0]
    res=[Gc(ri)/np.prod([ri-rk for rk in r if rk!=ri]) for ri in r]
    A1=np.log(res[2]**2/(res[0]*res[1]));A2=np.log(res[0]**2/(res[1]*res[2]))
    print('eps',eps,'spread of Newton limits from 6 starts %.1e'%np.max(np.abs(sols-sols[0])),'|alpha*|=%.3e'%np.linalg.norm(sols[0][:12]),'c',r,'l',np.array(res),'m=%.6f'%abs(np.log(A1/A2)))
