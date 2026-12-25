"""Exact (rational) 2-variable Taylor arithmetic and the supersymmetry equation E[g]=0 for toric Kaehler metrics.

Convention (as in arXiv:2208.00896): h = G^{ij}dx_i dx_j + G_{ij}dphi^i dphi^j, G^{ij}=d^i d^j g, d^i=d/dx_i,
 P_i=-(1/2)d^j G_ij, R=2 d^i P_i, Ric_ij = G_jk d^k P_i, lambda1=(1/2)d^i(G_ij d^j R)-(8/3)det(d^i P_j),
 E = d^i( G_ij d^j lambda1 + Ric_ij d^j R ).
E is GL(2) covariant, so it can be evaluated in the coordinates X1=rho, X2=rho*eta (linear in x1,x2).
Jets: truncated power series in (u,v)=(X1-p1,X2-p2) with coefficients in any field (Fraction, mpf, float, polynomials in eps mod eps^2)."""
from fractions import Fraction as Fr
class S:
    """truncated bivariate power series, total degree <= N"""
    __slots__=('N','c')
    def __init__(s,N,c): s.N=N; s.c={k:v for k,v in c.items() if k[0]+k[1]<=N}
    def __add__(s,o):
        if not isinstance(o,S): o=S(s.N,{(0,0):o})
        N=min(s.N,o.N); c=dict((k,v) for k,v in s.c.items() if sum(k)<=N)
        for k,v in o.c.items():
            if sum(k)<=N: c[k]=c[k]+v if k in c else v
        return S(N,c)
    __radd__=__add__
    def __neg__(s): return S(s.N,{k:-v for k,v in s.c.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,S) else -1*o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,S): return S(s.N,{k:v*o for k,v in s.c.items()})
        N=min(s.N,o.N); c={}
        for (i,j),x in s.c.items():
            for (k,l),y in o.c.items():
                if i+j+k+l<=N:
                    q=(i+k,j+l); c[q]=c[q]+x*y if q in c else x*y
        return S(N,c)
    __rmul__=__mul__
    def inv(s):
        N=s.N; a0=s.c[0,0]; a0=1/(Fr(a0) if isinstance(a0,int) else a0); r={(0,0):a0}
        for d in range(1,N+1):
            for i in range(d+1):
                k=(i,d-i); t=0*a0
                for (p,q),x in s.c.items():
                    if (p or q) and p<=k[0] and q<=k[1]: t=t+x*r[k[0]-p,k[1]-q]
                r[k]=-1*(a0*t)
        return S(N,r)
    def d(s,i):
        if i==0: return S(s.N-1,{(p-1,q):v*p for (p,q),v in s.c.items() if p>0})
        return S(s.N-1,{(p,q-1):v*q for (p,q),v in s.c.items() if q>0})
    def v(s): return s.c.get((0,0),0)
def curvature(H,full=True):
    """H=[[G^11,G^12],[.,G^22]] as series of order >=6 (for E) ; returns dict"""
    det=H[0][0]*H[1][1]-H[0][1]*H[0][1]; di=det.inv(); g=[[H[1][1]*di,-H[0][1]*di],[-H[0][1]*di,H[0][0]*di]]
    h=Fr(1,2)
    P=[(g[i][0].d(0)+g[i][1].d(1))*(-h) for i in (0,1)]; R=(P[0].d(0)+P[1].d(1))*2
    M=[[P[j].d(i) for j in (0,1)] for i in (0,1)]                # M[i][j]=d^i P_j
    detM=M[0][0]*M[1][1]-M[0][1]*M[1][0]; dR=[R.d(0),R.d(1)]
    fl=[g[i][0]*dR[0]+g[i][1]*dR[1] for i in (0,1)]
    l1=(fl[0].d(0)+fl[1].d(1))*h-detM*Fr(8,3)
    out=dict(G=g,det=det,P=P,R=R,M=M,l1=l1,dR=dR)
    if full:
        Ric=[[g[j][0]*M[0][i]+g[j][1]*M[1][i] for j in (0,1)] for i in (0,1)]
        dl=[l1.d(0),l1.d(1)]
        J=[g[i][0]*dl[0]+g[i][1]*dl[1]+Ric[i][0]*dR[0]+Ric[i][1]*dR[1] for i in (0,1)]
        out['E']=J[0].d(0)+J[1].d(1); out['Ric']=Ric
    return out
def XY(N,p1,p2,one=Fr(1)):
    X1=S(N,{(0,0):p1*one,(1,0):one}); X2=S(N,{(0,0):p2*one,(0,1):one}); return X1,X2
def hess_s(N,a,b,s,rho,eta,one=Fr(1)):
    """Hessian d^i d^j g_s of the CCLP (s>0) or near-horizon (s=0) potential in (X1,X2)=(rho,rho*eta):
       h = (rho/F) drho^2 + (rho/G) deta^2 on the orbit space, F=rho^2+s rho^3, G=(1-eta^2)((1+eta)a+(1-eta)b)/2."""
    X1,X2=XY(N,rho,rho*eta,one); r=X1; e=X2*X1.inv(); F=r*r*(1+r*s); G=(1-e*e)*((1+e)*a+(1-e)*b)*Fr(1,2)
    A=r*F.inv(); B=r*G.inv(); i1=X1.inv()          # deta=(dX2-eta dX1)/rho
    return [[A+B*e*e*i1*i1, -(B*e*i1*i1)],[-(B*e*i1*i1), B*i1*i1]],r,e
class E1:
    """dual numbers x+eps*y over Fractions"""
    __slots__=('x','y')
    def __init__(s,x,y=0): s.x=Fr(x); s.y=Fr(y)
    def __add__(s,o): o=o if isinstance(o,E1) else E1(o); return E1(s.x+o.x,s.y+o.y)
    __radd__=__add__
    def __neg__(s): return E1(-s.x,-s.y)
    def __sub__(s,o): return s+(-o if isinstance(o,E1) else -o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o): o=o if isinstance(o,E1) else E1(o); return E1(s.x*o.x,s.x*o.y+s.y*o.x)
    __rmul__=__mul__
    def __rtruediv__(s,o): return E1(Fr(o)/s.x,-Fr(o)*s.y/s.x**2)
