"""Exact check (axisymmetric class) of the near-horizon linearisation used in Part II (solution.md (8.10)): for m=r^s q, q gamma-tracefree with
q11+i q12=B^{-s} e^{-2 i theta} y(x), b and f from the linearised (R2),(R3), tau=0, the gamma-tracefree part S of the linearised (R4) obeys
    -2 B^{s+1} e^{+2 i theta} (S11+i S12) = (p0 y')' - V_z y - D s(s+1) y        (all z in (0,3), all s).
Truncated Taylor series in e=x-x0 with coefficients in Q (background) or linear forms in the free 2-jet of y (perturbation)."""
import random
from fractions import Fraction as Fr
N=5; J=6                                   # series order kept, number of jet variables
class S:                                    # c[k]: coefficient of e^k ; each a tuple: (const part) or linear form of length J
    def __init__(o,c,lin=False): o.c=c; o.lin=lin
    def _z(o): return [Fr(0)]*J if o.lin else Fr(0)
    def __add__(o,p):
        p=o._lift(p); L=o.lin or p.lin; f=lambda u,l:(u if l else [Fr(0)]*J) if L else u
        n=min(len(o.c),len(p.c)); return S([[a+b for a,b in zip(f(u,o.lin),f(v,p.lin))] if L else u+v for u,v in zip(o.c[:n],p.c[:n])],L)
    __radd__=__add__
    def _lift(o,p): return p if isinstance(p,S) else S([Fr(p)]+[Fr(0)]*(N-1))
    def __neg__(o): return S([[-a for a in u] if o.lin else -u for u in o.c],o.lin)
    def __sub__(o,p): return o+(-o._lift(p))
    def __rsub__(o,p): return o._lift(p)-o
    def __mul__(o,p):
        p=o._lift(p)
        if p.lin: o,p=p,o
        n=min(len(o.c),len(p.c)); assert not p.lin; r=[]
        for k in range(n):
            if o.lin: r.append([sum((o.c[i][q]*p.c[k-i] for i in range(k+1)),Fr(0)) for q in range(J)])
            else: r.append(sum((o.c[i]*p.c[k-i] for i in range(k+1)),Fr(0)))
        return S(r,o.lin)
    __rmul__=__mul__
    def inv(o):
        r=[1/o.c[0]]
        for k in range(1,len(o.c)): r.append(-r[0]*sum((o.c[i]*r[k-i] for i in range(1,k+1)),Fr(0)))
        return S(r)
    def __truediv__(o,p): p=o._lift(p); return o*p.inv()
    def __rtruediv__(o,p): return o._lift(p)*o.inv()
    def d(o): return S([[a*(k+1) for a in o.c[k+1]] if o.lin else o.c[k+1]*(k+1) for k in range(len(o.c)-1)],o.lin)
    def at0(o): return o.c[0]
def run(w,x0,s,corrupt=False):
    z=w*w; lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); D=lam-z; j=(3+z)/(3-z); x=S([x0,Fr(1)]+[Fr(0)]*(N-2))
    B=1+z*x*x; o_=1-x*x; p0=o_*(1+d*x*x); p=p0/B
    def jet(off):                            # y=sum u_i e^i/i!, i=0,1,2 (higher jets set to 0; they do not enter)
        r=[]
        for k in range(N):
            v=[Fr(0)]*J
            if k<3: v[off+k]=Fr(1,[1,1,2][k])
            r.append(v)
        return S(r,True)
    yr,yi=jet(0),jet(3); co=(1-z*x*x)/B; si=2*w*x/B
    q11=co*yr+si*yi; q12=co*yi-si*yr; lb=2*z*x/B; dx=lambda f: f.d()-s*lb*f
    g11,g22=p.inv(),j*j*p; m11,m12,m22=q11/p,j*q12,-1*(j*j*p*q11); gi22=g22.inv()
    h1=-2*z*x/B; h2=-2*w*j*(p/B); F=D/B+4*z*p/(B*B); hu1=h1*p; hu2=h2*gi22; w0=F-hu1*h1-hu2*h2
    G111=g11.d()*g11.inv()*Fr(1,2); G122=-1*(g22.d()*g11.inv())*Fr(1,2); G212=g22.d()*gi22*Fr(1,2)
    Mm={(1,1):m11,(1,2):m12,(2,1):m12,(2,2):m22}; tr=G111+G212
    up11,up12,up21,up22=p*m11,p*m12,m12*gi22,m22*gi22
    div1=dx(up11)-(G111*up11+G212*up22)+tr*up11; div2=dx(up12)-(G212*up12+G122*up21)+tr*up12
    b1=(-div1+s*(m11*hu1+m12*hu2))*(1/(s+1)); b2=(-div2+s*(m12*hu1+m22*hu2))*(1/(s+1))
    Db={(1,1):dx(b1)-G111*b1,(1,2):dx(b2)-G212*b2,(2,1):-1*(G212*b2),(2,2):-1*(G122*b1)}; hu={1:hu1,2:hu2}; Gm={(1,1,1):G111,(1,2,2):G122,(2,1,2):G212,(2,2,1):G212}
    def cov(c,a,b_):
        t=dx(Mm[(a,b_)]) if c==1 else 0*Mm[(a,b_)]
        for k in (1,2):
            if (k,c,a) in Gm: t=t-Gm[(k,c,a)]*Mm[(k,b_)]
            if (k,c,b_) in Gm: t=t-Gm[(k,c,b_)]*Mm[(a,k)]
        return t
    Dh={(1,1):h1.d()-G111*h1,(1,2):h2.d()-G212*h2,(2,1):-1*(G212*h2),(2,2):-1*(G122*h1)}; divh=hu1.d()+tr*hu1
    Jp={1:-div1,2:-div2}; hd={1:h1,2:h2}; mu={(1,1):up11,(1,2):up12,(2,1):up21,(2,2):up22}; K=p.d().d()*Fr(-1,2); half=Fr(1,2)
    def T(a,b_):
        Ch=sum((hu[c]*(cov(a,b_,c)+cov(b_,a,c)-cov(c,a,b_))*half for c in (1,2)),0*m11)
        t=(s+1)*((Db[(a,b_)]+Db[(b_,a)])*half-Ch)+s*(s+1)*half*(w0*Mm[(a,b_)])+s*half*(divh*Mm[(a,b_)]+hu1*cov(1,a,b_)+hu2*cov(2,a,b_))
        t=t-half*(hd[a]*Jp[b_]+hd[b_]*Jp[a])-s*half*sum((mu[(c,a)]*Dh[(c,b_)]+mu[(c,b_)]*Dh[(c,a)] for c in (1,2)),0*m11)
        return t+(K-lam)*Mm[(a,b_)]
    f11=(T(1,1)*p-T(2,2)*gi22)*half; f12=T(1,2)*(1/j)
    L1=-2*(B*(co*f11-si*f12)); L2=-2*(B*(si*f11+co*f12)); V=4-4*d-2*lam+2*d*x*x+4*(1+d)**2*(x*x/p0)
    if corrupt: V=V+Fr(1,1000)
    H=lambda y: (p0*y.d()).d()-V*y-D*s*(s+1)*y
    return (L1-H(yr)).at0(),(L2-H(yi)).at0()
if __name__=='__main__':
    random.seed(11); ok=True
    for _ in range(12):
        w,x0,s=Fr(random.randint(2,16),10),Fr(random.randint(1,9),11),Fr(random.randint(1,20),3); r=run(w,x0,s); ok&=all(v==0 for v in r[0]+r[1])
    print('near-horizon linearisation identity exact at 12 random rational (sqrt z,x,s):',ok)
    print('negative control (V_z shifted by 1/1000) detected:',any(v!=0 for v in run(Fr(9,10),Fr(1,3),Fr(5,3),True)[0]))
