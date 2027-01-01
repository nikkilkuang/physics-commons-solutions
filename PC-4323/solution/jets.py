"""Exact truncated Taylor series ("jets") in several variables with rational coefficients, and Riemannian geometry on them.
Everything is exact arithmetic (fractions.Fraction), so an equality test on random jets is an identity test."""
from fractions import Fraction as Fr
from itertools import product, permutations
import random
class J:
    __slots__=('n','d','c')
    def __init__(s,n,d,c=None): s.n=n; s.d=d; s.c=c or {}
    @staticmethod
    def const(n,d,a): return J(n,d,{(0,)*n:Fr(a)} if a!=0 else {})
    @staticmethod
    def var(n,d,i,x0=0):
        e=[0]*n; e[i]=1; c={tuple(e):Fr(1)}
        if x0!=0: c[(0,)*n]=Fr(x0)
        return J(n,d,c)
    def _w(s,o): return o if isinstance(o,J) else J.const(s.n,s.d,o)
    def __add__(s,o):
        o=s._w(o); d=min(s.d,o.d); c={k:v for k,v in s.c.items() if sum(k)<=d}
        for k,v in o.c.items():
            if sum(k)<=d:
                t=c.get(k,0)+v
                if t==0: c.pop(k,None)
                else: c[k]=t
        return J(s.n,d,c)
    __radd__=__add__
    def __neg__(s): return J(s.n,s.d,{k:-v for k,v in s.c.items()})
    def __sub__(s,o): return s+(-s._w(o))
    def __rsub__(s,o): return s._w(o)-s
    def __mul__(s,o):
        if not isinstance(o,J):
            return J(s.n,s.d,{k:v*o for k,v in s.c.items()} if o!=0 else {})
        d=min(s.d,o.d); c={}
        for k,v in s.c.items():
            sk=sum(k)
            if sk>d: continue
            for l,w in o.c.items():
                if sk+sum(l)<=d:
                    m=tuple(a+b for a,b in zip(k,l)); c[m]=c.get(m,0)+v*w
        return J(s.n,d,{k:v for k,v in c.items() if v!=0})
    __rmul__=__mul__
    def inv(s):
        a=s.v(); y=J.const(s.n,s.d,Fr(1)/a); e=(s*(-Fr(1)/a))+1   # 1/(a(1-e))
        t=J.const(s.n,s.d,1); r=J.const(s.n,s.d,1)
        for _ in range(s.d): t=t*e; r=r+t
        return r*(Fr(1)/a)
    def __truediv__(s,o): return s*o.inv() if isinstance(o,J) else s*(Fr(1)/Fr(o))
    def __rtruediv__(s,o): return s.inv()*o
    def D(s,i):
        c={}
        for k,v in s.c.items():
            if k[i]>0:
                m=list(k); m[i]-=1; c[tuple(m)]=v*k[i]
        return J(s.n,s.d-1,c)
    def v(s): return s.c.get((0,)*s.n,Fr(0))
def monos(n,d): return [k for k in product(range(d+1),repeat=n) if sum(k)<=d]
def rnd_jet(rng,n,d,c0=None,den=6,size=5,vars_=None):
    c={}
    for k in monos(n,d):
        if vars_ is not None and any(k[i] for i in range(n) if i not in vars_): continue
        c[k]=Fr(rng.randint(-size,size),rng.randint(1,den))
    if c0 is not None: c[(0,)*n]=Fr(c0)
    return J(n,d,{k:v for k,v in c.items() if v!=0})
def matinv(g):
    """inverse of a matrix of jets by Gauss-Jordan"""
    n=len(g); A=[[g[i][j] for j in range(n)]+[J.const(g[0][0].n,g[0][0].d,1 if i==j else 0) for j in range(n)] for i in range(n)]
    for i in range(n):
        p=next(k for k in range(i,n) if A[k][i].v()!=0); A[i],A[p]=A[p],A[i]
        q=A[i][i].inv(); A[i]=[a*q for a in A[i]]
        for k in range(n):
            if k!=i:
                f=A[k][i]; A[k]=[a-f*b for a,b in zip(A[k],A[i])]
    return [r[n:] for r in A]
def det(g):
    n=len(g); s=None
    for p in permutations(range(n)):
        t=J.const(g[0][0].n,g[0][0].d,sgn(p))
        for i in range(n): t=t*g[i][p[i]]
        s=t if s is None else s+t
    return s
def sgn(p):
    s=1; p=list(p)
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
class Geo:
    """metric g (matrix of jets, all n coordinates)"""
    def __init__(s,g):
        s.g=g; s.n=n=len(g); s.gi=matinv(g); R=range(n)
        dg=[[[g[a][b].D(c) for c in R] for b in R] for a in R]
        s.Gl=[[[ (dg[a][b][c]+dg[a][c][b]-dg[b][c][a])/2 for c in R] for b in R] for a in R]
        s.G=[[[ sum((s.gi[a][m]*s.Gl[m][b][c] for m in R),J.const(g[0][0].n,g[0][0].d-1,0)) for c in R] for b in R] for a in R]
    def ricci(s):
        R=range(s.n); G=s.G; out=[[None]*s.n for _ in R]
        for b in R:
            for c in range(b,s.n):
                t=J.const(s.g[0][0].n,s.g[0][0].d-2,0)
                for a in R:
                    t=t+G[a][b][c].D(a)-G[a][b][a].D(c)
                    for d in R: t=t+G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a]
                out[b][c]=out[c][b]=t
        return out
    def cov1(s,w):
        """nabla_a w_b"""
        R=range(s.n); return [[w[b].D(a)-sum((s.G[c][a][b]*w[c] for c in R),w[b].D(a)*0) for b in R] for a in R]
    def hess(s,f): return s.cov1([f.D(a) for a in range(s.n)])
    def tr(s,T):
        R=range(s.n); return sum((s.gi[a][b]*T[a][b] for a in R for b in R),T[0][0]*0)
    def dot(s,u,w):
        R=range(s.n); return sum((s.gi[a][b]*u[a]*w[b] for a in R for b in R),u[0]*0)
    def up(s,w): return [sum((s.gi[a][b]*w[b] for b in range(s.n)),w[0]*0) for a in range(s.n)]
    def div(s,w): return s.tr(s.cov1(w))
