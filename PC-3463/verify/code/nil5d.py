"""5D Einstein-Maxwell residual for metrics g = sum_S e_S g_S with nilpotent parameters e_i^2=0 (S subset of {0..k-1} as bitmask); all entries rational in (x,z)"""
import sympy as sp
rat=lambda e: sp.cancel(sp.together(e))
class N:                                         # truncated multilinear algebra element: dict mask->expr
    __slots__=('d',)
    def __init__(s,d): s.d={k:v for k,v in d.items() if v!=0}
    def __add__(s,o):
        if not isinstance(o,N): o=N({0:sp.sympify(o)})
        d=dict(s.d)
        for k,v in o.d.items(): d[k]=d.get(k,0)+v
        return N(d)
    __radd__=__add__
    def __neg__(s): return N({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,N) else N({0:-sp.sympify(o)}))
    def __mul__(s,o):
        if not isinstance(o,N): return N({k:v*o for k,v in s.d.items()})
        d={}
        for k,v in s.d.items():
            for l,w in o.d.items():
                if k&l==0: d[k|l]=d.get(k|l,0)+v*w
        return N(d)
    __rmul__=__mul__
    def diff(s,X): return N({k:sp.diff(v,X) for k,v in s.d.items()})
    def simp(s): return N({k:rat(v) for k,v in s.d.items()})
    def get(s,k): return s.d.get(k,sp.S(0))
ZERO=N({})
def inverse(g0,g,full):
    """inverse of g (matrix of N) with body g0 : gi = gi0 - gi0 h gi0 + ..."""
    n=g0.shape[0]; gi0=g0.inv().applyfunc(rat); H=[[g[i][j]-N({0:g0[i,j]}) for j in range(n)] for i in range(n)]
    I=[[N({0:gi0[i,j]}) for j in range(n)] for i in range(n)]
    def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(n)),ZERO).simp() for j in range(n)] for i in range(n)]
    out=I; term=I; k=0
    while (1<<k)<=full:
        term=mm(mm(term,H),I); term=[[-e for e in r] for r in term]; out=[[out[i][j]+term[i][j] for j in range(n)] for i in range(n)]; k+=1
    return [[e.simp() for e in r] for r in out]
def EM(X,g0,g,A,rootdet_body,full,comps=None,want=None):
    """returns function residuals E_{mn}=R_mn-2(F_ma F_n^a-g F^2/6) and Maxwell M^k*sqrt(-g) ; only masks in `want` are simplified"""
    n=len(X); R=range(n); gi=inverse(g0,g,full)
    dg=[[[g[a][b].diff(X[c]) for c in R] for b in R] for a in R]
    G=[[[None]*n for _ in R] for _ in R]
    for a in R:
        for b in R:
            for c in range(b,n):
                G[a][b][c]=G[a][c][b]=(sum((gi[a][d]*(dg[d][b][c]+dg[d][c][b]-dg[b][c][d]) for d in R),ZERO)*sp.Rational(1,2)).simp()
    tr=[sum((G[a][a][b] for a in R),ZERO).simp() for b in R]
    F=[[A[j].diff(X[i])-A[i].diff(X[j]) for j in R] for i in R]
    Fud=[[sum((gi[a][b]*F[m][b] for b in R),ZERO).simp() for a in R] for m in R]                      # F_m^a
    T=[[sum((F[m][a]*Fud[k][a] for a in R),ZERO).simp() for k in R] for m in R]
    sq=sum((gi[m][k]*T[m][k] for m in R for k in R),ZERO).simp()
    E={}
    for b in R:
        for c in range(b,n):
            if comps is not None and (b,c) not in comps: continue
            r=sum((G[a][b][c].diff(X[a]) for a in R),ZERO)-tr[b].diff(X[c])+sum((tr[d]*G[d][b][c] for d in R),ZERO)-sum((G[a][c][d]*G[d][b][a] for a in R for d in R),ZERO)
            r=r-2*(T[b][c]-g[b][c]*sq*sp.Rational(1,6)); E[b,c]=N({k:rat(v) for k,v in r.d.items() if want is None or k in want})
    # det expansion: ln sqrt(-g) -> sqrt(-g) = body * exp(1/2 tr ln(1+gi0 h))
    gi0=g0.inv(); H=[[sum((N({0:gi0[i,k]})*(g[k][j]-N({0:g0[k,j]})) for k in R),ZERO).simp() for j in R] for i in R]
    P=[[N({0:sp.S(1)}) if i==j else ZERO for j in R] for i in R]; L=ZERO; k=1
    while (1<<(k-1))<=full:
        P=[[sum((P[i][m]*H[m][j] for m in R),ZERO).simp() for j in R] for i in R]; L=L+sum((P[i][i] for i in R),ZERO)*sp.Rational((-1)**(k+1),2*k); k+=1
    sd=N({0:sp.S(1)}); t=N({0:sp.S(1)}); j=1
    while (1<<(j-1))<=full: t=(t*L*sp.Rational(1,j)).simp(); sd=sd+t; j+=1
    M={}
    for k in R:
        r=ZERO
        for m in R:
            Fu=sum((gi[m][a]*gi[k][b]*F[a][b] for a in R for b in R),ZERO)
            r=r+(sd*Fu*rootdet_body).diff(X[m])
        M[k]=N({q:rat(v) for q,v in r.d.items() if want is None or q in want})
    return E,M
