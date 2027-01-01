# A(t), A(p): full-plane integral over z1,z2 (O's) with V at 1, in-state at 0, out-state at infinity; factorised (KLT) form.
import mpmath as mp, sys, itertools
mp.mp.dps=70
class Pol(dict):
    """monomials z1^i1 z2^i2 (z1-z2)^k (1-z1)^l1 (1-z2)^l2"""
    def __add__(A,B):
        R=Pol(A)
        for k,v in B.items(): R[k]=R.get(k,0)+v
        return R
    def __mul__(A,B):
        if not isinstance(B,Pol): return Pol({k:v*B for k,v in A.items()})
        R=Pol()
        for k,v in A.items():
            for l,w in B.items():
                key=tuple(p+q for p,q in zip(k,l)); R[key]=R.get(key,0)+v*w
        return R
M=lambda c,*k: Pol({tuple(k):mp.mpf(c)})
def chi_polys(x,ch,m):
    """rational factors (cylinder frame) for insertions {},{1},{2},{1,2}; ch=(n1,n2,n3)"""
    q=mp.sqrt(x); a=mp.mpf(3)/(2*(1+x)); b=2*x+mp.mpf(1)/2-3*a*x; c1=q*(1-a); c2=mp.mpf(1)/2-a*x
    n1,n2,n3=ch; one=M(1,0,0,0,0,0)
    # z1/(z1-1) = - z1/(1-z1)
    J1=one*(q*m)+M(q*n2,1,0,-1,0,0)+M(-q*n3,1,0,0,-1,0)
    J2=one*(q*m)+M(-q*n1,0,1,-1,0,0)+M(-q*n3,0,1,0,0,-1)
    K1=one*(-q*m)+M(-q*n2,2,0,-2,0,0)+M(-q*n3,2,0,0,-2,0)
    K2=one*(-q*m)+M(-q*n1,0,2,-2,0,0)+M(-q*n3,0,2,0,0,-2)
    E1=K1*(c1*n1)+J1*J1*c2+one*(-b/12); E2=K2*(c1*n2)+J2*J2*c2+one*(-b/12)
    C11=M(1,1,1,-2,0,0); C21=M(-2,2,1,-3,0,0); C12=M(2,1,2,-3,0,0); C22=M(-6,2,2,-4,0,0)
    E12=E1*E2+C22*(c1*c1*n1*n2)+C21*J2*(2*n1*c1*c2)+C12*J1*(2*n2*c1*c2)+C11*J1*J2*(4*c2*c2)+C11*C11*(2*c2*c2)
    return {(): one,(1,):E1,(2,):E2,(1,2):E12}
def f32(a1,a2,a3,b1,b2):
    """finite part (=analytic continuation) of 3F2(a1,a2,a3;b1,b2;1): partial sums at N=2^i N0, removal of N^(-s-k)"""
    s=b1+b2-a1-a2-a3; Ns=[24*2**i for i in range(9)]; t=mp.mpf(1); S=mp.mpf(0); vals=[]; n=0
    for N in Ns:
        while n<N:
            S+=t; t*=(a1+n)*(a2+n)*(a3+n)/((b1+n)*(b2+n)*(1+n)); n+=1
        vals.append(S)
    p=-s
    for k in range(len(Ns)-1):
        f=mp.mpf(2)**(p-k); vals=[(vals[i+1]-f*vals[i])/(1-f) for i in range(len(vals)-1)]
    return vals[-1]
memo={}
def L0(A1,A2,C,B1,B2):
    """int_{0<x1<x2<1} x1^A1 x2^A2 (x2-x1)^C (1-x1)^B1 (1-x2)^B2"""
    key=tuple(mp.nstr(v,45) for v in (A1,A2,C,B1,B2))
    if key not in memo:
        memo[key]=mp.beta(A1+1,C+1)*mp.beta(A1+A2+C+2,B2+1)*f32(-B1,A1+1,A1+A2+C+2,A1+C+2,A1+A2+C+B2+3)
    return memo[key]
def Lint(P,a1,a2,c,b1,b2,order):
    """integral over 0<x_first<x_second<1 of the base |..| times P"""
    r=mp.mpf(0)
    for (i1,i2,k,l1,l2),v in P.items():
        if v==0: continue
        if order==12: r+=v*(-1)**(k%2)*L0(a1+i1,a2+i2,c+k,b1+l1,b2+l2)      # z1<z2: (z1-z2)^k=(-1)^k (z2-z1)^k
        else: r+=v*L0(a2+i2,a1+i1,c+k,b2+l2,b1+l1)
    return r
def Rint(P,a1,a2,c,b1,b2,order):
    """integral over y>1 ; order 12: 1<y1<y2. y=1/u"""
    Q=Pol()
    for (i1,i2,k,l1,l2),v in P.items():
        key=(-i1-k-l1,-i2-k-l2,k,l1,l2); Q[key]=Q.get(key,0)+v*(-1)**((k+l1+l2)%2)   # (1/u1-1/u2)^k = (-1)^k (u1-u2)^k/(u1u2)^k ; (1-1/u)^l=(-1)^l (1-u)^l/u^l
    return Lint(Q,-a1-b1-c-2,-a2-b2-c-2,c,b1,b2,21 if order==12 else 12)   # y1<y2 <-> u2<u1
def full(x,ch,m,insL,insR,eta=(0,0)):
    n1,n2,n3=ch; P=chi_polys(x,ch,m)
    a1=x/2+x*n1*m-1+eta[0]; a2=x/2+x*n2*m-1+eta[1]; b1=x*n1*n3; b2=x*n2*n3; c=x*n1*n2
    s=lambda v: mp.sin(mp.pi*v); PL,PR=P[insL],P[insR]
    L12=Lint(PL,a1,a2,c,b1,b2,12); L21=Lint(PL,a1,a2,c,b1,b2,21)
    R12=Rint(PR,a1,a2,c,b1,b2,12); R21=Rint(PR,a1,a2,c,b1,b2,21)
    I=L12*(s(b1)*s(b2)*R12+s(b1+c)*s(b2)*R21)+L21*(s(b2)*s(b1)*R21+s(b2+c)*s(b1)*R12)
    return I/(2*mp.pi)**2
if __name__=="__main__":
    x=mp.mpf('0.14'); r8=1/mp.sqrt(2)**3
    LL=r8/2*full(x,(1,1,-4),1,(1,2),()); LR=r8/2*full(x,(1,1,-4),1,(1,),(2,)); LR2=r8/2*full(x,(1,1,-4),1,(2,),(1,)); LLb=r8/2*full(x,(1,1,-4),1,(),(1,2))
    print("p: LL",mp.nstr(LL,18),mp.nstr(LLb,18)," LR",mp.nstr(LR,18),mp.nstr(LR2,18)); print("A(p) row",mp.nstr(2*(LL+LR),15),"diag",mp.nstr(2*(LR-LL),15))
    for e in (mp.mpf(10)**-8,mp.mpf(10)**-10):
        r={}
        for sg in (1,-1):
            eta=(sg*e*mp.mpf('0.7'),sg*e*mp.mpf('0.6')); memo.clear()
            for nm,iL,iR in (('LL',(1,2),()),('LLb',(),(1,2)),('LR',(1,),(2,)),('LR2',(2,),(1,))): r[nm,sg]=r8*full(x,(1,-1,-4),2,iL,iR,eta)
        g={k:(r[k,1]+r[k,-1])/2 for k in ('LL','LLb','LR','LR2')}
        print("t eta",mp.nstr(e,3),"LL",mp.nstr(g['LL'],18),mp.nstr(g['LLb'],18)," LR",mp.nstr(g['LR'],18),mp.nstr(g['LR2'],18),"  one-sided:",mp.nstr(r['LL',1],12),mp.nstr(r['LR',1],12))
        print("A(t) row",mp.nstr(2*(g['LL']+g['LR']),15),"diag",mp.nstr(2*(g['LR']-g['LL']),15))
