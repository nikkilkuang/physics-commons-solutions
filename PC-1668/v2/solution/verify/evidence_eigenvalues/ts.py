"""Truncated power series in (x1,x2,x3) up to degree D and a parameter t up to degree T (float64).
Own implementation for the referee checks; not derived from the author's scripts."""
import numpy as np, itertools
class Ring:
    def __init__(s, D=5, T=1):
        s.D, s.T = D, T
        s.mon = [(i,j,k,l) for l in range(T+1) for i in range(D+1) for j in range(D+1-i) for k in range(D+1-i-j)]
        s.idx = {m:n for n,m in enumerate(s.mon)}
        s.n = len(s.mon)
        A,B,C = [],[],[]
        for a,m in enumerate(s.mon):
            for b,q in enumerate(s.mon):
                c = tuple(u+v for u,v in zip(m,q))
                if c in s.idx:
                    A.append(a);B.append(b);C.append(s.idx[c])
        s.A,s.B,s.C = map(np.array,(A,B,C))
        s.dtab=[]
        for ax in range(4):
            src,dst,fac=[],[],[]
            for a,m in enumerate(s.mon):
                if m[ax]>0:
                    q=list(m);q[ax]-=1
                    src.append(a);dst.append(s.idx[tuple(q)]);fac.append(m[ax])
            s.dtab.append((np.array(src),np.array(dst),np.array(fac,float)))
    def const(s,c):
        v=np.zeros(s.n);v[s.idx[(0,0,0,0)]]=c;return TS(s,v)
    def var(s,ax):
        m=[0,0,0,0];m[ax]=1
        v=np.zeros(s.n);v[s.idx[tuple(m)]]=1;return TS(s,v)
    def rand(s,rng,amp=1.0,deg=None):
        """random polynomial in x only"""
        v=np.zeros(s.n)
        for m,a in s.idx.items():
            if m[3]==0 and (deg is None or sum(m[:3])<=deg): v[a]=amp*rng.uniform(-1,1)
        return TS(s,v)
class TS:
    __array_priority__=100
    def __init__(s,R,v): s.R,s.v=R,v
    def _c(s,o): return o if isinstance(o,TS) else s.R.const(float(o))
    def __add__(s,o): return TS(s.R,s.v+s._c(o).v)
    __radd__=__add__
    def __neg__(s): return TS(s.R,-s.v)
    def __sub__(s,o): return TS(s.R,s.v-s._c(o).v)
    def __rsub__(s,o): return TS(s.R,s._c(o).v-s.v)
    def __mul__(s,o):
        if not isinstance(o,TS): return TS(s.R,s.v*float(o))
        R=s.R
        return TS(R,np.bincount(R.C,weights=s.v[R.A]*o.v[R.B],minlength=R.n))
    __rmul__=__mul__
    def inv(s):
        R=s.R;a0=s.v[R.idx[(0,0,0,0)]]
        n=s*(1/a0)-1;r=R.const(1.0);p=R.const(1.0)
        for k in range(R.D+R.T):
            p=p*(-n);r=r+p
        return r*(1/a0)
    def __truediv__(s,o):
        if isinstance(o,TS): return s*o.inv()
        return s*(1.0/float(o))
    def __rtruediv__(s,o): return s._c(o)*s.inv()
    def pw(s,al):
        R=s.R;a0=s.v[R.idx[(0,0,0,0)]]
        n=s*(1/a0)-1;r=R.const(1.0);p=R.const(1.0);c=1.0
        for k in range(1,R.D+R.T+1):
            c=c*(al-k+1)/k;p=p*n;r=r+p*c
        return r*(a0**al)
    def d(s,ax):
        src,dst,f=s.R.dtab[ax];v=np.zeros(s.R.n);v[dst]=s.v[src]*f;return TS(s.R,v)
    def at0(s,l=0): return s.v[s.R.idx[(0,0,0,l)]]
    def tcoef(s,l):
        """coefficient of t^l as series in x (stored at t^0)"""
        v=np.zeros(s.R.n)
        for m,a in s.R.idx.items():
            if m[3]==l: v[s.R.idx[(m[0],m[1],m[2],0)]]=s.v[a]
        return TS(s.R,v)
r3=range(3)
def matinv(g):
    c=lambda i,j:(g[(i+1)%3][(j+1)%3]*g[(i+2)%3][(j+2)%3]-g[(i+1)%3][(j+2)%3]*g[(i+2)%3][(j+1)%3])
    det=g[0][0]*c(0,0)+g[0][1]*c(0,1)+g[0][2]*c(0,2)
    di=det.inv()
    return [[c(j,i)*di for j in r3] for i in r3],det
class Geo:
    """metric geometry from components g[i][j] (series)"""
    def __init__(s,g):
        s.g=g;s.gi,s.det=matinv(g);s.sq=s.det.pw(0.5)
        dg=[[[g[i][j].d(k) for k in r3] for j in r3] for i in r3];s.dg=dg
        s.Gl=[[[ (dg[l][i][j]+dg[l][j][i]-dg[i][j][l])*0.5 for j in r3] for i in r3] for l in r3]
        s.G=[[[sum(s.gi[k][l]*s.Gl[l][i][j] for l in r3) for j in r3] for i in r3] for k in r3]
        G=s.G
        s.Ric=[[ sum(G[k][i][j].d(k)-G[k][i][k].d(j)+sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in r3) for k in r3) for j in r3] for i in r3]
        s.R=sum(s.gi[i][j]*s.Ric[i][j] for i in r3 for j in r3)
    def up(s,T): # raise both indices of a 2-tensor
        return [[sum(s.gi[i][k]*s.gi[j][l]*T[k][l] for k in r3 for l in r3) for j in r3] for i in r3]
    def upv(s,w): return [sum(s.gi[i][k]*w[k] for k in r3) for i in r3]
    def lov(s,w): return [sum(s.g[i][k]*w[k] for k in r3) for i in r3]
    def lo(s,T): return [[sum(s.g[i][k]*s.g[j][l]*T[k][l] for k in r3 for l in r3) for j in r3] for i in r3]
    def tr(s,T): return sum(s.gi[i][j]*T[i][j] for i in r3 for j in r3)
    def cd1(s,w): # nabla_i w_j -> [i][j]
        return [[w[j].d(i)-sum(s.G[k][i][j]*w[k] for k in r3) for j in r3] for i in r3]
    def cd2(s,T): # nabla_k T_ij -> [k][i][j]
        return [[[T[i][j].d(k)-sum(s.G[l][k][i]*T[l][j]+s.G[l][k][j]*T[i][l] for l in r3) for j in r3] for i in r3] for k in r3]
    def cdv(s,V): # nabla_i V^j -> [i][j]
        return [[V[j].d(i)+sum(s.G[j][i][k]*V[k] for k in r3) for j in r3] for i in r3]
    def hess(s,f):
        return s.cd1([f.d(i) for i in r3])
    def div(s,V): return sum((s.sq*V[i]).d(i) for i in r3)/s.sq
    def lie(s,V): # L_V g
        return [[sum(V[k]*s.dg[i][j][k]+s.g[k][j]*V[k].d(i)+s.g[i][k]*V[k].d(j) for k in r3) for j in r3] for i in r3]
def rsym(R,rng,amp=1.0):
    a=[[None]*3 for _ in r3]
    for i in r3:
        for j in range(i,3): a[i][j]=a[j][i]=R.rand(rng,amp)
    return a
def rmetric(R,rng,amp=0.3):
    a=rsym(R,rng,amp)
    for i in r3: a[i][i]=a[i][i]+1.5
    return a
def add(A,B,c=1.0): return [[A[i][j]+B[i][j]*c for j in r3] for i in r3]
def Psi(K,g,G=None):
    G=G or Geo(g)
    trK=G.tr(K);DK=G.cd2(K)
    J=[2*(-sum(G.gi[j][k]*DK[k][i][j] for j in r3 for k in r3)+trK.d(i)) for i in r3]
    Ku=G.up(K)
    rho=G.R-sum(K[i][j]*Ku[i][j] for i in r3 for j in r3)+trK*trK
    return J,rho
def Phi(g,P,G=None):
    G=G or Geo(g)
    Pl=G.lo(P);trP=sum(g[i][j]*P[i][j] for i in r3 for j in r3)
    P2=sum(P[i][j]*Pl[i][j] for i in r3 for j in r3)
    H=G.sq*G.R+(trP*trP*0.5-P2)/G.sq
    M=[sum(sum(P[i][k]*g[k][j] for k in r3).d(i) for i in r3)-0.5*sum(P[i][k]*g[i][k].d(j) for i in r3 for k in r3) for j in r3]
    return H,M
def PfromK(K,G):
    Ku=G.up(K);tr=G.tr(K)
    return [[G.sq*(Ku[i][j]-tr*G.gi[i][j]) for j in r3] for i in r3]
