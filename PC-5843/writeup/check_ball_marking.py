"""Exact base and conformal-end identities for the recovered complex ball."""

from itertools import combinations, permutations

import mpmath as mp
import sympy as sp


def model():
    a,x,u = sp.symbols("a x u", positive=True)
    rho=a/(4*u)
    S=1+4*rho
    radial=sp.diff(rho,u)**2/(rho*S)
    vertical=rho*S*(2/a)**2
    horizontal=4*rho/a
    assert sp.simplify(radial-1/(4*u**2*(1+u/a)))==0
    assert sp.simplify(vertical-(1+u/a)/u**2)==0
    assert sp.simplify(horizontal-1/u)==0
    r=(4*x/(1+4*x))**(a/2)
    assert sp.simplify(2/a*x*(1+4*x)*sp.diff(sp.log(r),x)-1)==0
    assert sp.simplify(sp.diff(a/(4*x),x)*2/a*x*(1+4*x)
                       +2*(1+(a/(4*x))/a))==0
    # On an orbit cut parameterized by s=|z1|², alpha=s/r1 dphi1
    # +(1-s)/r2 dphi2. Compare its helicity to the inner Hopf action.
    s,r1,r2=sp.symbols("s r1 r2", nonzero=True)
    p,q=s/r1,(1-s)/r2
    assert sp.simplify(q*sp.diff(p,s)-p*sp.diff(q,s)-1/(r1*r2))==0
    print("Model ball radius, three real metric coefficients, outward speed and"
          " the circle-boundary factor 1/(r1*r2) are exact.")


def test_end():
    u=sp.symbols("u", positive=True)
    f=1+u/7
    q=sp.diag(1-u/2,1-u/2,1-u/2)+u*u*sp.Matrix([[1,2,1],[2,4,3],[1,3,-2]])
    k=sp.Matrix([u*u/3,-u*u/8,1-u/2+u*u/5])
    Q=q.inv()
    k2=(k.T*Q*k)[0]
    invA=(u/f)*(Q-Q*k*k.T*Q/(f*f*u+k2))
    # Check the rational matrix identity at three unrelated interior points.
    for site in [sp.Rational(1,19),sp.Rational(3,29),sp.Rational(7,50)]:
        angular=(f*q/u+k*k.T/(f*u*u)).subs(u,site)
        assert angular.inv()==invA.subs(u,site)
    Jnormal=(-k+u*k.diff(u))/(2*u*u*(1+u/3))+sp.Matrix([3,-2,5])
    Jangular=sp.Matrix([[0,1/u+2,3],[-1/u-2,0,-4],[-3,4,0]])
    # Components of I=(h^-1)J^T on K and on the two contact vectors.
    J=sp.zeros(4)
    J[0,1:]=Jnormal.T
    J[1:,0]=-Jnormal
    J[1:,1:]=Jangular
    # Testing the unbounded entries directly would hide loss of powers of u.
    mp.mp.dps=60
    test_u=mp.mpf('1e-20')
    ang=sp.lambdify(u,invA,'mpmath')(test_u)
    Jin=sp.lambdify(u,J,'mpmath')(test_u)
    inv=mp.matrix(4,4)
    inv[0,0]=4*test_u*test_u/(1+test_u/7)
    for i in range(3):
        for j in range(3):
            inv[1+i,1+j]=ang[i,j]
    I=inv*Jin.T
    # This sample tests the leading and subleading expansions only: the
    # arbitrary higher coefficients have not been required to solve field equations.
    target=mp.matrix([[0,0,0,2],[0,0,-1,0],[0,1,0,0],[-mp.mpf('.5'),0,0,0]])
    err=max(abs(I[i,j]-target[i,j]) for i in range(4) for j in range(4))
    assert err<12*test_u
    print("Full inverse angular block at three rational points and independent"
          " conformal complex-structure limit: max error",mp.nstr(err,6))


def exterior_hodge():
    # Gaussian-normal conformal coordinates (z,time,y1,y2,y3).
    # Directly assemble the 5D star(F wedge Vflat), restricted to a section.
    # V=partial_time+partial_y3 is null in the boundary metric.
    z=sp.Symbol("z",positive=True)
    diag=(1,-1,1,1,1)
    V=(0,-1/z**2,0,0,1/z**2)
    F=sp.zeros(5)
    for i,j in combinations(range(5),2):
        F[i,j]=(1+i+2*j)*(z if i==0 else z**2)
        F[j,i]=-F[i,j]
    section=(0,2,3,4)
    for i,j in combinations(section,2):
        rest=sorted(set(range(5))-{i,j})
        value=0
        for a,b,c in permutations(rest):
            sign=sp.LeviCivita(i,j,a,b,c)
            value+=sign*diag[a]*diag[b]*diag[c]*F[a,b]*V[c]
        value=sp.simplify(z*value/2)
        # Convert a radial dz to du/(2z).
        if i==0:
            value=sp.simplify(value/(2*z))
        assert value.is_rational
    print("Five-dimensional Hodge-star contribution: every spatial component"
          " in du and dy is bounded for the prescribed Maxwell parity.")


def angular_noether():
    # Homogeneous STU black hole in (21). K satisfies sigma_3(K)=1 and
    # d(sigma_3)=-sigma_1 wedge sigma_2. Use density per invariant cut volume.
    x=sp.Symbol("x",positive=True)
    hs=[sp.Rational(1,4),sp.Rational(1,3),sp.Rational(1,2)]
    S=sum(hs)
    pair=(S*S-sum(h*h for h in hs))/2
    v=1+4*S+4*x
    W=pair/x+2*S+2*x
    p=[-2*(S-h)-2*x for h in hs]
    e=[x/(h+x) for h in hs]
    M=[sp.factor(z*W+r) for z,r in zip(e,p)]
    f3=sp.prod(e)
    komar=(x*W*sp.diff(x*v,x)-x*x*v*W*sum(sp.diff(z,x)/z for z in e)
           -sp.diff(W,x)*(x*x*v+x*f3*W*W))
    electric=[x*x*v*sp.diff(z,x)/z**2+x*f3*W/z**2*(z*sp.diff(W,x)+sp.diff(r,x))
              for z,r in zip(e,p)]
    charge=komar+sum(m*q for m,q in zip(M,electric))-2*sp.prod(M)
    assert sp.factor(charge)==sp.limit(komar,x,sp.oo)==-sp.Rational(17,12)

    # Directly invert the time, radial and fiber block, then take the star
    # in five dimensions by its determinant at independent radii.
    f=f3**sp.Rational(1,3)
    gtt,gtk,gkk=-f*f,-f*f*W,x*v/f-f*f*W*W
    block=sp.Matrix([[gtt,0,gtk],[0,1/(f*x*v),0],[gtk,0,gkk]])
    for site in [sp.Rational(1,16),sp.Rational(3,2),sp.Rational(11,4)]:
        g=sp.N(block.subs(x,site),60)
        inv=g.inv()
        vol=sp.sqrt(-g.det())*(x/f).subs(x,site)
        def star(tpart,kpart):
            return -vol*inv[1,1]*(inv[0,0]*sp.diff(tpart,x).subs(x,site)
                                   +inv[0,2]*sp.diff(kpart,x).subs(x,site))
        actual=star(gtk,gkk)
        for z,m in zip(e,M):
            actual+=(m*f*f/z**2).subs(x,site)*star(z,m)
        actual-=2*sp.prod(M).subs(x,site)
        assert abs(complex(sp.N(actual+sp.Rational(17,12),55)))<1e-51
    print("Rotational Noether density -17/12 at every radius by rational"
          " identity, and by direct 5D Hodge contraction at three radii.")


def charges_of_quadrupole_data():
    x=sp.Symbol("x",positive=True)
    a,w=sp.Rational(1,20),-sp.Rational(37,200)
    hs=[(1-a+k)/(12*a) for k in (w,w,-2*w)]
    S=sum(hs)
    pair=(S*S-sum(h*h for h in hs))/2
    v=1+4*S+4*x
    W=pair/x+2*S+2*x
    e=[x/(h+x) for h in hs]
    f3=sp.prod(e)
    eflux=[x*x*v*sp.diff(z,x)/z**2+x*f3*W/z**2*(z*sp.diff(W,x)-2) for z in e]
    charges=[sp.limit(sp.factor(flux),x,sp.oo) for flux in eflux]
    spin_density=(x*W*sp.diff(x*v,x)-x*x*v*W*sum(sp.diff(z,x)/z for z in e)
                  -sp.diff(W,x)*(x*x*v+x*f3*W*W))
    spin=abs(sp.limit(sp.factor(spin_density),x,sp.oo))
    assert charges==[sp.Rational(3621,800),sp.Rational(3621,800),sp.Rational(1627,160)]
    assert charges==[h+2*(h*(S-h)-hs[(i+1)%3]*hs[(i+2)%3]) for i,h in enumerate(hs)]
    assert spin==2*(pair+8*sp.prod(hs))==sp.Rational(286773,4000)
    print("For (259), G Q_i/pi =",*charges,"and G |J_i|/pi =",spin)


if __name__ == "__main__":
    model()
    test_end()
    exterior_hodge()
    angular_noether()
    charges_of_quadrupole_data()
