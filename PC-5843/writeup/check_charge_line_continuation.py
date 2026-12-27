"""Off-diagonal fixed-spin charge lines, conjugation at infinity and toric jets."""
from itertools import combinations

import mpmath as mp
import numpy as np
from numpy.polynomial import Legendre
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import direct_quadrature


def leading_weight_equations():
    m,n,e,d,T=sp.symbols("m n epsilon d T",nonzero=True)
    r=sp.Symbol("r",positive=True)
    z=sp.Symbol("z")
    assert sp.factor(r*r*((m*r+n/r)**2-T)-((m*r*r+n)**2-T*r*r))==0
    m1,m2,n1,n2=sp.symbols("m1 m2 n1 n2")
    b1,b2=m1*r+n1/r,m2*r+n2/r
    condition=sp.Poly(sp.expand(r*r*(b1*b2-e*d)),r)
    assert [condition.nth(k) for k in (4,2,0)]==[m1*m2,m1*n2+m2*n1-d*e,n1*n2]
    second=sp.expand(r*((e-m1)*n2/r+(e-n2)*m1*r))
    assert sp.Poly(second,r).all_coeffs()==[e*m1-m1*n2,0,e*n2-m1*n2]
    E,B=sp.symbols("E B")
    axis=lambda s: 2*s*s-2*E*s+B+1
    assert sp.factor(r**2*axis(1/r)-r**2*axis(r)-2*(r**2-1)*(E*r-1-r*r))==0
    print("The square-rational central condition, the two independent phase weights, "
          "and the fixed-ratio intrinsic fibration identities passed.")


def coercivity_constants():
    y=sp.Symbol("y",nonnegative=True)
    N=sp.Symbol("N",positive=True)
    small=sp.Rational(1,16)
    # Coefficients after subtracting the claimed lower bounds at M*|t|<=1/16.
    gradient=sp.Rational(2,3)*N*(9*N-5)-N*(N-1)/3-sp.Rational(8,3)*N*small-24*small**2-2*N**2
    mass=N*(N-1)**2*(3*N-4)/3-sp.Rational(4,3)*N*(N-1)**2*small-sp.Rational(4,3)*N*(N-1)*small**2-N*(N-1)**2
    maxwell=N*(N-sp.Rational(1,3))-N*sp.Rational(13,3)*small-N**2/3
    for polynomial,lower in ((gradient,1),(mass,4),(maxwell,1)):
        assert all(c>0 for c in sp.Poly(polynomial.subs(N,y+lower),y).all_coeffs())
    # At n=1 we remove the constant, whose uncompressed diagonal is zero.
    assert sp.Rational(8,3)*(1-small)-24*small**2>2


def data(X,ratio,offsets,delta,c,sheet=1):
    def pair_factors(values):
        # Order by the missing species; products and areas do not need sorting.
        return [X+sum(values)-v for v in values]
    inner=[a+b for a,b in zip(offsets,delta)]
    first,second=pair_factors(offsets),pair_factors(inner)
    wo=sheet*mp.sqrt(mp.fprod(first))
    wh=sheet*mp.sqrt(mp.fprod(second))
    s=ratio*(wo+c)/wh
    U=[wh/t for t in second]
    return wo,wh,s,U


def monodromy():
    offsets=[mp.mpf(5)/3,mp.mpf(4)/3,mp.mpf(0)]
    inside=[offsets[0]-1,offsets[1]-1,mp.mpf(2)]
    c=mp.mpf(2)/3
    worst=mp.mpf(0)
    for r in (mp.mpf(1),mp.root(2,3),mp.mpf(4)):
        for radius,steps in ((200,96),(2000,135)):
            initial=[];previous=[]
            for k in range(steps+1):
                theta=2*mp.pi*k/steps
                X=radius*mp.exp(1j*theta)
                results=[]
                for i,ws in enumerate((offsets,inside)):
                    intercept=[t+u for t,u in combinations(ws,2)]
                    w=mp.sqrt(mp.fprod(X+b for b in intercept))
                    if k and abs(w+previous[i])<abs(w-previous[i]):
                        w=-w
                    if not k:
                        initial.append(w)
                    value=mp.mpf(radius)**mp.mpf("1.5")*mp.exp(1.5j*theta)*mp.fprod(mp.sqrt(1+b/X) for b in intercept)
                    worst=max(worst,abs(w/value-1))
                    results.append(w)
                previous=results
                wo,wh=results
                s=r*(wo+c)/wh
                assert min(s.real,(1/s).real)>0
                assert abs((wo**2-wh**2)/c**2-1)<mp.mpf("1e-54")
            assert max(abs(a/b+1) for a,b in zip(initial,previous))<mp.mpf("1e-60")
    assert worst<mp.mpf("1e-58")
    return worst


def signed_galerkin(s,U,n,order):
    # Direct differential operator on polynomials. Projection is exact in
    # the Legendre basis up to floating arithmetic; high coefficients created
    # by a differential product are retained until projection at the end.
    t=1/(sum(U)-s-1/s)
    alpha,beta=(s+1/s)/2,(s-1/s)/2
    h=(np.array(U)-np.mean(U))/2
    rr=np.dot(h,h)
    y=Legendre([0,1])
    g=(1-y*y)*(alpha+beta*y)
    g1,g2,g3=[g.deriv(i) for i in (1,2,3)]
    M=max(1,np.sqrt(rr),2*alpha+6*abs(beta),(2*alpha+4*abs(beta))*6*abs(beta))
    assert t<0 and M*abs(t)<1/16
    if s>2:
        assert max(g2(-1),g2(1))>0  # stress the term of indefinite sign.
    L=lambda f:-(g*f.deriv()).deriv()
    A=lambda f:(g*g*f.deriv(2)).deriv(2)
    G=np.zeros((order,order))
    mixed=np.zeros_like(G);mag=np.zeros_like(G);lap2=np.zeros_like(G)
    norm=np.sqrt((2*np.arange(order)+1)/2)
    N=n*n
    def project(poly):
        ans=np.zeros(order)
        count=min(order,len(poly.coef))
        ans[:count]=poly.coef[:count]/norm[:count]
        return ans
    for j in range(order):
        u=norm[j]*Legendre.basis(j)
        l=L(u);ll=L(l)
        rows=[
            N*(N-1)**2*(3*N-4)*u/3,
            4*N*(N-1)*(-(3*N-2)*l+(N-1)*g2*u)/3,
            (2*N*(9*N-5)*ll-N*(N-1)*(g2*l+L(g2*u)))/3+N*(N-1)*g1*g3*u,
            -4*N*L(ll)-8*N*L(g2*l)/3,
            A(A(u))]
        G[:,j]=project(sum(t**i*row for i,row in enumerate(rows))-24*t**4*rr*ll)
        mixed[:,j]=project(-3*t**3*ll+2*N*t**2*l+N*(N-1)*t*u)
        mag[:,j]=project(t**2*ll+t*N*(g2*u/3-2*l)+N*(N-1/3)*u)
        lap2[:,j]=project(ll)
    for matrix in (G,mixed,mag,lap2):
        assert np.linalg.norm(matrix-matrix.T)<2e-11*(1+np.linalg.norm(matrix))
    keep=slice(1 if n==1 else 0,order)
    GG=G[keep,keep]
    if n==1:
        assert np.max(np.abs(G[:,0]))==0 and np.max(np.abs(mixed[:,0]))==0
    direct=GG-2*N**2*t*t*lap2[keep,keep]-(N*(N-1)**2)*np.eye(len(GG))
    assert np.linalg.eigvalsh(direct).min()>0
    basis=np.array([[1,-1,0],[1,1,-2]])/np.sqrt([[2],[6]])
    hc=basis@h;sh=(basis*h)@basis.T
    identity=np.eye(order)
    mm=np.kron(np.eye(2),mag)+4*N*t*np.kron(sh,identity)
    assert np.linalg.eigvalsh(mm).min()>N*N/3
    off=np.hstack([-hc[k]*mixed[keep,:]/6 for k in range(2)])
    block=np.block([[GG/48,off],[off.T,-mm/2]])
    eigen=np.linalg.eigvalsh(block)
    assert sum(eigen<0)==2*order and sum(eigen>0)==len(GG)
    return len(eigen),min(np.linalg.eigvalsh(GG/48))


def fixtures():
    off=[mp.mpf(5)/3,mp.mpf(4)/3,mp.mpf(0)]
    delta=[-1,-1,2];c=mp.mpf(2)/3
    modes=0;min_gap=mp.inf;worst=mp.mpf(0)
    for r in (mp.mpf(1),mp.root(2,3),mp.mpf(4)):
        _,_,s,U=data(mp.mpf(10)**7,r,off,delta,c,-1)
        for n,order in ((1,9),(2,11),(4,8)):
            nmode,gap=signed_galerkin(float(s),list(map(float,U)),n,order)
            modes+=nmode
            min_gap=min(gap,min_gap)
        x=mp.mpf(40)
        wo,wh,s,U=data(x,r,off,delta,c)
        q=[(x-1)/2+t for t in off];S=sum(q)
        hq=[u+v for u,v in zip(q,delta)]
        spin=[r*(wo+c)-1-S,(wo-c)/r-1-S]
        area2=sum(u*v for u,v in combinations(q,2))-sum(spin)
        sumref=(r+1/r)*wo-2*(1+S)
        assert abs(sum(spin)-sumref-c*(r-1/r))<mp.mpf('1e-58')
        t=1/(sum(U)-s-1/s)
        a,b=t/s,t*s
        k=[3*t*v-1-a-b for v in U]
        vol,flux,_,_=direct_quadrature(a,b,k,48)
        angles=intrinsic_angular_charges(a,b,k,55)
        assert abs(mp.fprod(U)-wh)<mp.mpf('1e-58') and area2>0
        worst=max(worst,abs(vol**2-area2)/area2,
                  *(abs(x-y)/(1+abs(y)) for x,y in zip(flux,hq)),
                  *(abs(sum(angles[:,i])+spin[i])/(1+abs(spin[i])) for i in range(2)))
    assert worst<mp.mpf("1e-39")
    print(modes,"Galerkin eigenvalues across nine negative-sheet pencils, smallest "
          "positive gravitational eigenvalue",mp.nstr(min_gap,8))
    print("Three shifted physical horizon integrals, largest normalized discrepancy",
          mp.nstr(worst,9))


if __name__=="__main__":
    mp.mp.dps=72
    leading_weight_equations()
    coercivity_constants()
    print("Six root continuations compared with analytic lifts, largest relative discrepancy",
          mp.nstr(monodromy(),9))
    fixtures()
