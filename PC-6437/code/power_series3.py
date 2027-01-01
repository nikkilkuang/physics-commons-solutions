"""Own truncated power series in 3 variables (x,y,s), total degree <= N. (Independent of the author's jets.py.)"""
import numpy as np
N=8
idx=[(i,j,k) for i in range(N+1) for j in range(N+1-i) for k in range(N+1-i-j)]
pos={a:n for n,a in enumerate(idx)}; M=len(idx)
# multiplication table
_a=[];_b=[];_c=[]
for n,a in enumerate(idx):
    for m,b in enumerate(idx):
        t=(a[0]+b[0],a[1]+b[1],a[2]+b[2])
        if sum(t)<=N: _a.append(n);_b.append(m);_c.append(pos[t])
_a=np.array(_a);_b=np.array(_b);_c=np.array(_c)
D=[]; I=[]
for v in range(3):
    s=[];t=[];w=[]; s2=[];t2=[];w2=[]
    for n,a in enumerate(idx):
        if a[v]>0:
            b=list(a);b[v]-=1; s.append(n);t.append(pos[tuple(b)]);w.append(float(a[v]))
        b=list(a);b[v]+=1
        if sum(b)<=N: s2.append(n);t2.append(pos[tuple(b)]);w2.append(1./b[v])
    D.append((np.array(s),np.array(t),np.array(w))); I.append((np.array(s2),np.array(t2),np.array(w2)))
class P:
    __slots__=("c",)
    def __init__(s,c): s.c=c
    def __add__(s,o): return P(s.c+C(o).c)
    __radd__=__add__
    def __sub__(s,o): return P(s.c-C(o).c)
    def __rsub__(s,o): return P(C(o).c-s.c)
    def __neg__(s): return P(-s.c)
    def __mul__(s,o):
        if not isinstance(o,P): return P(s.c*o)
        return P(np.bincount(_c,weights=s.c[_a]*o.c[_b],minlength=M))
    __rmul__=__mul__
    def fn(s,co):
        d=P(s.c.copy()); d.c[0]=0.; r=C(co[-1])
        for a in co[-2::-1]: r=r*d+a
        return r
    def inv(s): a=s.c[0]; return s.fn([(-1)**k/a**(k+1) for k in range(N+1)])
    def sqrt(s):
        a=s.c[0]; co=[np.sqrt(a)]
        for k in range(1,N+1): co.append(co[-1]*(1.5-k)/k/a)
        return s.fn(co)
    def __truediv__(s,o): return s*o.inv() if isinstance(o,P) else P(s.c/o)
    def __rtruediv__(s,o): return o*s.inv()
    def d(s,v): a,b,w=D[v]; r=np.zeros(M); r[b]=s.c[a]*w; return P(r)
    def integ(s,v): a,b,w=I[v]; r=np.zeros(M); r[b]=s.c[a]*w; return P(r)
    def v(s): return s.c[0]
    def shift_s(s,h):
        """re-expand about s=h; valid if the coefficients decay"""
        from math import comb
        r=np.zeros(M)
        for n,(i,j,k) in enumerate(idx):
            if s.c[n]!=0:
                for l in range(k+1): r[pos[(i,j,l)]]+=s.c[n]*comb(k,l)*h**(k-l)
        return P(r)
def C(o):
    if isinstance(o,P): return o
    c=np.zeros(M); c[0]=o; return P(c)
def var(v): c=np.zeros(M); a=[0,0,0]; a[v]=1; c[pos[tuple(a)]]=1.; return P(c)
def subs(q,X):
    """q(X0,X1,X2)"""
    r=C(0.); pw=[[C(1.)] for _ in range(3)]
    for v in range(3):
        for _ in range(N): pw[v].append(pw[v][-1]*X[v])
    for n,(i,j,k) in enumerate(idx):
        if q.c[n]!=0: r=r+q.c[n]*(pw[0][i]*pw[1][j]*pw[2][k])
    return r
def inv2(g): i=(g[0][0]*g[1][1]-g[0][1]*g[1][0]).inv(); return [[g[1][1]*i,-(g[0][1]*i)],[-(g[1][0]*i),g[0][0]*i]]
def inv3(g):
    def cf(i,j):
        r=[a for a in range(3) if a!=i];c=[b for b in range(3) if b!=j]
        m=g[r[0]][c[0]]*g[r[1]][c[1]]-g[r[0]][c[1]]*g[r[1]][c[0]]; return m if (i+j)%2==0 else -m
    det=g[0][0]*cf(0,0)+g[0][1]*cf(0,1)+g[0][2]*cf(0,2); i=det.inv(); return [[cf(b,a)*i for b in range(3)] for a in range(3)]
def christ(g,gi):
    n=len(g); d=[[[g[a][b].d(c) for c in range(n)] for b in range(n)] for a in range(n)]
    return [[[0.5*sum((gi[i][l]*(d[l][j][k]+d[l][k][j]-d[j][k][l]) for l in range(n)),C(0.)) for k in range(n)] for j in range(n)] for i in range(n)]
def scal(g):
    n=len(g); gi=inv2(g) if n==2 else inv3(g); G=christ(g,gi); R=0.
    for j in range(n):
        for k in range(n):
            r=sum(G[i][j][k].d(i).v()-G[i][j][i].d(k).v() for i in range(n))+sum(G[i][i][l].v()*G[l][j][k].v()-G[i][k][l].v()*G[l][j][i].v() for i in range(n) for l in range(n))
            R+=gi[j][k].v()*r
    return R
def hess(g,f):
    gi=inv3(g); G=christ(g,gi); return np.array([[f.d(i).d(j).v()-sum(G[k][i][j].v()*f.d(k).v() for k in range(3)) for j in range(3)] for i in range(3)])
def val(g): return np.array([[x.v() for x in r] for r in g])
