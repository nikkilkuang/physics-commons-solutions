# Written by an independent reviewing agent during this run; pass criteria and file names adapted.
"""second-order forward AD in 4 variables, mpmath scalars. (own code, independent of author's finite differences)"""
import mpmath as mp
N=4
class J:
    __slots__=('v','g','h')
    def __init__(s,v,g=None,h=None):
        s.v=v; s.g=g if g is not None else [mp.mpf(0)]*N; s.h=h if h is not None else [[mp.mpf(0)]*N for _ in range(N)]
    @staticmethod
    def var(v,i):
        g=[mp.mpf(0)]*N; g[i]=mp.mpf(1); return J(mp.mpf(v),g)
    def __add__(a,b):
        if not isinstance(b,J): return J(a.v+b,a.g,a.h)
        return J(a.v+b.v,[x+y for x,y in zip(a.g,b.g)],[[x+y for x,y in zip(p,q)] for p,q in zip(a.h,b.h)])
    __radd__=__add__
    def __neg__(a): return a*(-1)
    def __sub__(a,b): return a+(-b if isinstance(b,J) else -b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,J): return J(a.v*b,[x*b for x in a.g],[[x*b for x in p] for p in a.h])
        return J(a.v*b.v,[a.v*y+x*b.v for x,y in zip(a.g,b.g)],
                 [[a.v*b.h[i][j]+a.g[i]*b.g[j]+a.g[j]*b.g[i]+a.h[i][j]*b.v for j in range(N)] for i in range(N)])
    __rmul__=__mul__
    def fn(a,f0,f1,f2):
        return J(f0,[f1*x for x in a.g],[[f1*a.h[i][j]+f2*a.g[i]*a.g[j] for j in range(N)] for i in range(N)])
    def inv(a): return a.fn(1/a.v,-1/a.v**2,2/a.v**3)
    def __truediv__(a,b): return a*b.inv() if isinstance(b,J) else a*(mp.mpf(1)/b)
    def __rtruediv__(a,b): return a.inv()*b
    def __pow__(a,p):
        p=mp.mpf(p) if not isinstance(p,int) else p
        return a.fn(a.v**p,p*a.v**(p-1),p*(p-1)*a.v**(p-2))
    def conj(a): return J(mp.conj(a.v),[mp.conj(x) for x in a.g],[[mp.conj(x) for x in p] for p in a.h])
def sin(a): return a.fn(mp.sin(a.v),mp.cos(a.v),-mp.sin(a.v)) if isinstance(a,J) else mp.sin(a)
def cos(a): return a.fn(mp.cos(a.v),-mp.sin(a.v),-mp.cos(a.v)) if isinstance(a,J) else mp.cos(a)
def log(a): return a.fn(mp.log(a.v),1/a.v,-1/a.v**2) if isinstance(a,J) else mp.log(a)
def sqrt(a):
    if not isinstance(a,J): return mp.sqrt(a)
    q=mp.sqrt(a.v); return a.fn(q,1/(2*q),-1/(4*q**3))
def cx(a): return a if isinstance(a,J) else J(a)
def inv4(G):
    """inverse of matrix values only"""
    return mp.matrix([[G[i][j].v for j in range(4)] for i in range(4)])**-1
def riemann(G):
    """lower-index Riemann (MTW sign, R_abcd=1/2(d_b d_c g_ad+...)) from 2-jets of g"""
    gi=inv4(G)
    dg=lambda a,b,c: G[a][b].g[c]
    dd=lambda a,b,c,d: G[a][b].h[c][d]
    Gl=[[[ (dg(e,b,c)+dg(e,c,b)-dg(b,c,e))/2 for c in range(4)] for b in range(4)] for e in range(4)]
    Gu=[[[ mp.fsum([gi[e,f]*Gl[f][b][c] for f in range(4)]) for c in range(4)] for b in range(4)] for e in range(4)]
    R=[[[[mp.mpf(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    if a==b or c==d: continue
                    v=(dd(a,d,b,c)+dd(b,c,a,d)-dd(b,d,a,c)-dd(a,c,b,d))/2
                    v+=mp.fsum([Gl[e][b][c]*Gu[e][a][d]-Gl[e][b][d]*Gu[e][a][c] for e in range(4)])
                    R[a][b][c][d]=v
    return R,Gu,gi
def contract(R,a,b,c,d):
    s=mp.mpf(0)
    for i in range(4):
        for j in range(4):
            if i==j: continue
            for k in range(4):
                for l in range(4):
                    if k==l: continue
                    s+=R[i][j][k][l]*a[i]*b[j]*c[k]*d[l]
    return s
def adapted(K):
    """adapted tetrad of Section 5.1 in components w.r.t. the flat frame (e0,e1,e2,e3); K = 4x4 jets k(e_mu,e_nu)"""
    eta=[[0,-mp.mpf(1)/2,0,0],[-mp.mpf(1)/2,0,0,0],[0,0,1,0],[0,0,0,1]]
    G=[[cx(K[i][j])+eta[i][j] for j in range(4)] for i in range(4)]
    ip=lambda a,b: sum((G[i][j]*(cx(a[i])*cx(b[j])) for i in range(4) for j in range(4)),J(mp.mpf(0)))
    A,B,D=G[1][1],G[0][1]*2,G[0][0]              # l'=e0+al e1: D + B al + A al^2=0
    al=(D*(-2))/(B-sqrt(B*B-A*D*4)) if True else None
    be=(A*(-2))/(B-sqrt(B*B-A*D*4))              # n'=e1+be e0: A + B be + D be^2 = 0
    one=J(mp.mpf(1)); z=J(mp.mpf(0))
    lp=[one,al,z,z]; np_=[be,one,z,z]
    c=sqrt((-1)/(ip(lp,np_)*2))
    l=[2*c*x for x in lp]; n=[c*x for x in np_]
    F=[]
    for i in (2,3):
        e=[z,z,z,z]; e[i]=one
        # projection: subtract Pi-component (l,n null, l.n=-1): e + (e.n) l + (e.l) n
        a=ip(e,n); b=ip(e,l); F.append([e[q]+a*l[q]+b*n[q] for q in range(4)])
    h22,h23,h33=ip(F[0],F[0]),ip(F[0],F[1]),ip(F[1],F[1])
    s=sqrt(h22*h33-h23*h23); t=sqrt(h22+h33+s*2)
    S=[[(h33+s)/(t*s),(-h23)/(t*s)],[(-h23)/(t*s),(h22+s)/(t*s)]]
    e2=[S[0][0]*F[0][q]+S[0][1]*F[1][q] for q in range(4)]; e3=[S[1][0]*F[0][q]+S[1][1]*F[1][q] for q in range(4)]
    m=[(e2[q]+e3[q]*mp.mpc(0,1))/mp.sqrt(2) for q in range(4)]
    return l,n,m
