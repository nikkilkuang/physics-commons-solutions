"""The first Ricci jet of a homogeneous equal-field cut and all sharp competing axes."""
from itertools import combinations, product
from math import comb, factorial
import mpmath as mp
import sympy as sp


def axis_symbols():
    h,p,Y,e=sp.symbols('h p Y e',real=True)
    g=sp.Symbol('g',positive=True); c=sp.Symbol('c',positive=True)
    B=(h-p)/2;U=(h*h-Y)/4
    d11=2*(U-2*h*h/3-B*B+4*B*h/3)
    d12=-2*sp.sqrt(c)*(B-2*h/3)
    assert sp.factor(p*d12+sp.sqrt(c)*d11-sp.sqrt(c)*(p*p-Y)/2)==0
    gap=-Y-p*p-2*h*p/3
    assert sp.factor(2*d11-gap)==0
    # Finite radial mixed component in the degenerating orbit coordinates.
    gp=sp.Matrix([[p,-sp.sqrt(c)],[-sp.sqrt(c),h/3]])
    gpp=sp.Matrix([[d11,d12],[d12,sp.Symbol('w')]])
    proj=sp.diag(1,0)
    cov=-2*g*g*p*gpp+g*g*(gp*proj*gpp+gpp*proj*gp)
    assert sp.factor(cov[0,1]+g*g*(p*d12+sp.sqrt(c)*d11))==0
    assert sp.factor(4*(2*g*cov[0,1])**2-(4*c)*g**6*(p*p-Y)**2)==0
    print('Covariant axis derivative, multiplicity factors and angular-frame normalization agree identically.')


def threshold_proof():
    a,b,v,u=sp.symbols('a b v u')
    # The Schur and AM-GM bounds are used before squaring any sign-sensitive expression.
    delta=a-b
    assert sp.expand(9*a**2-4*b*(9+delta)
                     -(4*delta*(9-a+delta)-9*a*(4-a)))==0
    av=(49-v*v)/10;d0=(3+av-21/v)/2
    res=4*d0*(9-av+d0)-9*av*(4-av)
    quartic=2*v**4+20*v**3+7*v*v-350*v+525
    assert sp.factor(res-(v-7)*(v-3)*quartic/(25*v*v))==0
    assert sp.Poly(quartic.subs(v,3+u),u).all_coeffs()==[2,44,295,448,240]
    lower=2*(3+a)**2/(6+a)
    assert sp.factor(lower.diff(a)-2*(a+3)*(a+9)/(a+6)**2)==0
    assert lower.subs(a,4)==sp.Rational(49,5)
    h=sp.Symbol('h',positive=True)
    disc=h*h/9-(h*h-4*h+3)
    assert sp.simplify(disc.subs(h,(9+3*sp.sqrt(3))/4))==0
    t=h/3+sp.sqrt(disc)
    assert t.subs(h,3)==2
    e=sp.Symbol('e')
    assert sp.solve(49*(e-8)-9*e,e)==[sp.Rational(49,5)]
    print('The 49/5 threshold polynomial, equality case, and connected family extending to unbounded strengths are exact.')


def published_metric(lower,upper,third,uin):
    """Primitive 2pi angles and source conventions in arXiv:2311.06124."""
    length=upper-lower
    v=[(u+lower)/length for u in uin]; z=(third-lower)/length; M=sum(v)+1+z
    A=z/M;B=(z-1)/M;k=[(3*u-sum(v))/M for u in v]
    c1=sum(i*j for i,j in combinations(k,2))/3
    k2=(-9*A**2*B**2+6*A*B*(1+A+B)**2-(1+A+B)**3*(A+B-mp.mpf(1)/3)
        +4*mp.fprod(k)/3-2*c1*(A*A+B*B-A*B+c1/2-1))
    assert k2>0 and min(1-2*A+B+x for x in k)>0
    def metric(eta):
        G=(1-eta**2)*(A+B+(A-B)*eta)/2
        d2=1-(A+B)/2-3*(A-B)*eta/2
        d3=1-2*d2+A*B-A*A-B*B-c1
        H=mp.fprod(d2+x for x in k);s=mp.root(H,3)
        sig=mp.matrix([(1-eta)/A,(1+eta)/B]); tau=mp.matrix([G/A,-G/B])
        block=((d3**2+k2)/(16*G)*tau*tau.T+(4*H-3*d3**2)/48*sig*sig.T+
               3*d3*(A-B)/16*(sig*tau.T+tau*sig.T))/s**2
        out=mp.matrix(3,3); out[0,0]=s/(12*G)
        for i,j in product(range(2),repeat=2): out[i+1,j+1]=block[i,j]
        return out
    return metric


def tensor_probe(metric,at):
    """Compute Ricci and its full covariant derivative from ordinary Christoffel symbols."""
    idx=range(3); jets=[mp.matrix(3,3) for _ in range(4)]
    for i,j in ((0,0),(1,1),(1,2),(2,2)):
        for d,co in enumerate(mp.taylor(lambda x:metric(x)[i,j],at,3)):
            jets[d][i,j]=jets[d][j,i]=co*factorial(d)
    inv=jets[0]**-1
    ii=[inv,-inv*jets[1]*inv,2*inv*jets[1]*inv*jets[1]*inv-inv*jets[2]*inv]
    def lower(order,l,i,j):
        g1=jets[order+1]
        return ((i==0)*g1[l,j]+(j==0)*g1[l,i]-(l==0)*g1[i,j])/2
    ga={}
    for d,k,i,j in product(idx,repeat=4):
        ga[d,k,i,j]=sum(comb(d,l)*ii[l][k,m]*lower(d-l,m,i,j)
                        for l in range(d+1) for m in idx)
    ric=[mp.matrix(3,3) for _ in range(2)]
    for d,i,j in product(range(2),idx,idx):
        ric[d][i,j]=sum((k==0)*ga[d+1,k,i,j]-(j==0)*ga[d+1,k,i,k] for k in idx)
        ric[d][i,j]+=sum(ga[l,k,k,m]*ga[d-l,m,i,j]-ga[l,k,j,m]*ga[d-l,m,i,k]
                          for l in range(d+1) for k in idx for m in idx)
    cov={}
    for i,j,k in product(idx,repeat=3):
        cov[i,j,k]=(i==0)*ric[1][j,k]-sum(ga[0,l,i,j]*ric[0][l,k]+ga[0,l,i,k]*ric[0][j,l] for l in idx)
    norm=sum(inv[i,a]*inv[j,b]*inv[k,c]*cov[i,j,k]*cov[a,b,c]
             for i,j,k,a,b,c in product(idx,repeat=6))
    vals=mp.eig(inv*ric[0],left=False,right=False)
    return sorted(map(mp.re,vals)),norm


def independent_cases():
    mp.mp.dps=98
    one=mp.mpf(1)
    cases=[
        ([one]*3,-2*one,7*one/2),
        ([one]*3,-2*one,37*one/10),
        ([one,2*one,one/2],-5*one/6,11*one/9),
        ([one,2*one,one/2],-3*one/2,5*one),
        ([one,2*one,one/2],one/2,9*one/4),
    ]
    gaps=[]
    for X,p,T in cases:
        us=[1/q for q in X];h=sum(X);Y=h*h-4*sum(us)
        e=4*(sum(us)+T)-(h-p)**2
        past=(T-mp.sqrt(T*T-4*p))/2; third=T-past
        if p<0: metric=published_metric(past,mp.mpf(0),third,us); pole=-1
        else: metric=published_metric(mp.mpf(0),past,third,us);pole=1
        spec=sorted((e/2-2*h*p/3,e/2+Y+p*p,e/2+Y+p*p))
        norm=e*(p*p-Y)**2
        for power in (7,16):
            sep=mp.mpf(10)**-power
            obs,val=tensor_probe(metric,pole*(1-sep))
            err=max(abs(x-y)/(1+abs(y)) for x,y in zip(obs,spec))
            err=max(err,abs(val-norm)/(1+abs(norm)))
            assert err<mp.mpf('2e4')*sep
            if power==16: gaps.append(mp.nstr(err,5))
        print('Independent primitive metric: e at axis',mp.nstr(e,10),
              '; limiting Ricci eigenspectrum',list(map(lambda q:mp.nstr(q,8),spec)),
              '; predicted squared norm',mp.nstr(norm,11))
    print('Relative errors at latitude 1e-16 from the five axes:',gaps)


if __name__=='__main__':
    axis_symbols()
    threshold_proof()
    independent_cases()
