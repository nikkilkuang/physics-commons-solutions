# Rigidity test for Prop. 2 / Lemma 9: T'-points of a NON-integrable field (terms of weighted degree 4 and 5 added),
# triangles of size eps near p=(-1,0), q=(1,0); check  lam(I)lam(S1)lam(M) -> 1 , lam(I')lam(S2)lam(M') -> 1 and (3.2)
import sys, time, pickle
import numpy as np
import gmpy2
from gmpy2 import mpfr
import ode
# extend the monomial lists of the integrator by the degree 4,5 terms used here
import hp
from hp import *
EXTRA_P=[(5,0),(3,1),(1,2)]; EXTRA_Q=[(6,0),(4,1),(2,2),(0,3)]
def taylor(p,q,x0,y0,order=ORDER,sg=1):
    X=[x0];Y=[y0]; c={k:[] for k in ('x2','y2','xy','x3','x4','x5','x6','x2y','x3y','x4y','xy2','x2y2','y3')}
    g=lambda d,m:d.get(m,mpfr(0))
    pl=[g(p,m) for m in [(1,0),(0,1)]]; ql=[g(q,m) for m in [(1,0),(0,1)]]
    keys=[('x2',(2,0)),('y2',(0,2)),('xy',(1,1)),('x3',(3,0)),('x4',(4,0)),('x5',(5,0)),('x6',(6,0)),('x2y',(2,1)),('x3y',(3,1)),('x4y',(4,1)),('xy2',(1,2)),('x2y2',(2,2)),('y3',(0,3))]
    pc=[(k,p[m]) for k,m in keys if m in p]; qc=[(k,q[m]) for k,m in keys if m in q]
    for n in range(order):
        c['x2'].append(conv(X,X,n));c['y2'].append(conv(Y,Y,n));c['xy'].append(conv(X,Y,n))
        c['x3'].append(conv(c['x2'],X,n));c['x4'].append(conv(c['x2'],c['x2'],n));c['x5'].append(conv(c['x4'],X,n));c['x6'].append(conv(c['x3'],c['x3'],n))
        c['x2y'].append(conv(c['x2'],Y,n));c['x3y'].append(conv(c['x2'],c['xy'],n));c['x4y'].append(conv(c['x4'],Y,n));c['xy2'].append(conv(c['xy'],Y,n));c['x2y2'].append(conv(c['x2'],c['y2'],n));c['y3'].append(conv(c['y2'],Y,n))
        a=pl[0]*X[n]+pl[1]*Y[n]+sum(co*c[k][n] for k,co in pc); b=ql[0]*X[n]+ql[1]*Y[n]+sum(co*c[k][n] for k,co in qc)
        if n==0: a+=g(p,(0,0)); b+=g(q,(0,0))
        X.append(sg*a/(n+1));Y.append(sg*b/(n+1))
    return X,Y
def manifold(p,q,z0,mu,v,order=34):
    """same as in hp.py but for general monomials: work with polynomials shifted to the saddle, Horner-free convolution"""
    from math import comb
    def shift(d):
        r={}
        for (a,b),c in d.items():
            for i in range(a+1):
                for j in range(b+1): r[(i,j)]=r.get((i,j),mpfr(0))+c*comb(a,i)*comb(b,j)*z0[0]**(a-i)*z0[1]**(b-j)
        return r
    P,Q=shift(p),shift(q); X=[mpfr(0),v[0]];Y=[mpfr(0),v[1]]; d=[[P.get((1,0),mpfr(0)),P.get((0,1),mpfr(0))],[Q.get((1,0),mpfr(0)),Q.get((0,1),mpfr(0))]]
    mons=sorted({m for m in list(P)+list(Q) if sum(m)>=2}); pw={}
    def build(n):
        pw.setdefault((1,0),X);pw.setdefault((0,1),Y)
        allm=sorted({(i,j) for m in mons for i in range(m[0]+1) for j in range(m[1]+1) if i+j>=2},key=lambda m:sum(m))
        for m in allm:
            prev=(m[0]-1,m[1]) if m[0]>0 else (m[0],m[1]-1); fac=X if m[0]>0 else Y
            L=pw.setdefault(m,[mpfr(0),mpfr(0)]); val=conv(pw[prev],fac,n)
            if len(L)>n: L[n]=val
            else: L.append(val)
    for n in range(2,order+1):
        X.append(mpfr(0));Y.append(mpfr(0)); build(n)
        r=(sum(P[m]*pw[m][n] for m in P if sum(m)>=2),sum(Q[m]*pw[m][n] for m in Q if sum(m)>=2))
        a,b,c,e=n*mu-d[0][0],-d[0][1],-d[1][0],n*mu-d[1][1]; det=a*e-b*c
        X[n]=(e*r[0]-b*r[1])/det; Y[n]=(a*r[1]-c*r[0])/det; build(n)
    return [z0[0]]+X[1:],[z0[1]]+Y[1:]
ode.taylor=taylor; hp.taylor=taylor; hp.manifold=manifold
def setup(eps):
    hp.R=(mpfr(-1)-eps,mpfr(1)-eps); hp.S=(mpfr(-1)+eps,mpfr(1)+eps); t=gmpy2.sqrt(1-eps*eps)
    hp.sad0.clear(); 
    g1=lambda x:-(x-hp.R[0])*(x-hp.R[1])
    hp.sad0.update({'M':(hp.R[0],mpfr(0)),'I':(hp.S[0],mpfr(0)),"I'":(hp.R[1],mpfr(0)),"M'":(hp.S[1],mpfr(0)),'S1':(-t,g1(-t)),'S2':(t,g1(t))})
    f=lambda a,b:float((a+b)/2)
    s={'S1M':f(hp.R[0],-t),'IS1':f(-t,hp.S[0]),'MI':-1.0,"I'I":0.0,"S1I'":-0.1,'IS2':0.1,"S2I'":f(t,hp.R[1]),"I'M'":1.0,"M'S2":f(t,hp.S[1])}
    for k in s: a=AR[k]; AR[k]=(a[0],a[1],s[k],a[3])
def pert(kap):
    # terms vanishing to second order at (-1,0),(1,0); z=x^2-1 ; weighted degree of the leading terms 4 and 5
    P={};Q={}
    def add(d,poly,c):
        for m,a in poly.items(): d[m]=d.get(m,mpfr(0))+c*a
    z={(2,0):mpfr(1),(0,0):mpfr(-1)}; z2=polymul(z,z); X1={(1,0):mpfr(1)};Y1={(0,1):mpfr(1)}
    add(P,polymul(z2,X1),kap*mpfr('0.7')); add(P,polymul(polymul(z,Y1),X1),kap*mpfr('-1.1')); add(P,polymul(polymul(Y1,Y1),X1),kap*mpfr('0.9'))
    add(Q,polymul(z2,polymul(X1,X1)),kap*mpfr('0.8')); add(Q,polymul(polymul(z,Y1),polymul(X1,X1)),kap*mpfr('1.3')); add(Q,polymul(polymul(Y1,Y1),polymul(X1,X1)),kap*mpfr('-0.6')); add(Q,polymul(Y1,polymul(Y1,Y1)),kap*mpfr('0.5'))
    return P,Q
def fld(l,al,kap):
    p,q=field(l,al); a,b=pert(kap); return polyadd(p,a),polyadd(q,b)
def job3(args):
    l,al,kap,eps,kind,arrow,start=args; setup(eps); p,q=fld(l,al,kap)
    z=newton(p,q,*start); return sep(p,q,z,arrow,kind)
def gapsv(pool,l,al,kap,eps,st):
    J=[(l,al,kap,eps,k,a,st[AR[a][0] if k=='out' else AR[a][1]]) for a in order for k in ('out','in')]
    r=pool.map(job3,J,chunksize=1)
    if any(x is None for x in r): return None
    return [left(a)*(r[2*i]-r[2*i+1]) for i,a in enumerate(order)]
def msolve(A,b):
    n=len(b);M=[[mpfr(A[i][j]) for j in range(n)]+[b[i]] for i in range(n)]
    for c in range(n):
        k=max(range(c,n),key=lambda i:abs(M[i][c])); M[c],M[k]=M[k],M[c]
        for i in range(n):
            if i!=c:
                f=M[i][c]/M[c][c]; M[i]=[u-f*w for u,w in zip(M[i],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
if __name__=='__main__':
    t0=time.time(); eps=mpfr(sys.argv[1]); kmax=float(sys.argv[2]); steps=int(sys.argv[3]); l=[mpfr(s) for s in sys.argv[4:7]]
    setup(eps); al=[mpfr(0)]*15; st={k:(mpfr(v[0]),mpfr(v[1])) for k,v in hp.sad0.items()}
    from scipy.linalg import qr
    with Pool(4) as pool:
        J=None
        for s in range(1,steps+1):
            kap=mpfr(kmax)*s/steps
            if J is None:
                b0=gapsv(pool,l,al,mpfr(0),eps,st); h=mpfr('1e-25'); J=np.zeros((9,15))
                for j in range(15):
                    a2=list(al);a2[j]+=h; b1=gapsv(pool,l,a2,mpfr(0),eps,st)
                    for i in range(9): J[i,j]=float((b1[i]-b0[i])/h)
                sc=1/np.linalg.norm(J,axis=1); _,_,piv=qr(sc[:,None]*J,pivoting=True); sel=sorted(piv[:9])
                print('row-scaled singular values',np.round(np.linalg.svd(sc[:,None]*J)[1],5),'t %.1f'%(time.time()-t0),flush=True)
            for it in range(60):
                p,q=fld(l,al,kap); st={k:newton(p,q,*v) for k,v in st.items()}
                b=gapsv(pool,l,al,kap,eps,st); m=max(abs(x) for x in b)
                if m<mpfr(10)**-(30 if s==steps else 8) or time.time()-t0>52: break
                d=msolve(J[:,sel],[-x for x in b])
                for k,j in enumerate(sel): al[j]+=d[k]
            print('kappa',float(kap),'its',it,'max gap %.1e'%float(m),'t %.1f'%(time.time()-t0),flush=True)
        p,q=fld(l,al,kap); lam={}
        for k,v in st.items(): a,b,_=eig(p,q,v); lam[k]=float(-b/a)
        print('eps',float(eps),'kappa',float(kap),{k:round(v,5) for k,v in lam.items()})
        print('  products: p %.6f  q %.6f'%(lam['I']*lam['S1']*lam['M'],lam["I'"]*lam['S2']*lam["M'"]))
        a=lambda k:np.log(lam[k]); print('  phi=',(a('S1')+a('S2')+a('M'))/abs(a('S1')+a('S2')+a("M'")),' saddles x:',{k:round(float(v[0]),4) for k,v in st.items()})
