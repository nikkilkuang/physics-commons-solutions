"""Analytic continuation of the axisymmetric angular equations on a fixed electric level."""
from itertools import permutations, combinations

import mpmath as mp
import numpy as np
import sympy as sp

from check_fixed_moduli_strength import spectral_polynomial, triples
from check_hopf_stu import polynomial_matrix
from check_toric_separation import minimal_variation, cone_coefficients


def coefficient_checks():
    X = sp.symbols("x")
    u = sp.symbols("u_1:4")
    g, c, M, tau = sp.symbols("g c M tau", positive=True)
    H = sp.prod(X+q for q in u)
    Z = 3*X+sum(u)
    Q = H.diff(X)**2+4*c
    assert sp.expand(sp.diff(Q-4*H*Z,X)+12*H)==0
    assert sp.factor(sp.diff(Q/(4*H),X)+H.diff(X)*(Q-4*H*Z)/(4*H**2))==0
    D,E,q=sp.symbols("D E q",positive=True)
    roots=[-D,-E,sp.S.Zero]
    derivatives=[sp.prod(x-y for y in roots if y!=x) for x in roots]
    # Translate the largest root to zero only at the evaluation point.
    slopes=[2*M*(r+q)/v for r,v in zip(roots,derivatives)]
    area_slope=(slopes[2]-slopes[0])*E+(slopes[2]-slopes[1])*D
    assert sp.factor(area_slope-2*M*(2*(D+E)*q/(D*E)-1))==0
    assert sp.factor((D-E)**2/(derivatives[0]*derivatives[1])+1/(D*E))==0
    values=[X+q for q in u]
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        a,b,d=[values[z] for z in (i,j,k)]
        assert sp.expand(Q-4*H*(b+d)-(a*(b+d)-b*d)**2-4*c)==0
    products=[a*b for a,b in combinations(values,2)]
    assert sp.expand(H.diff(X)**2-3*H*Z-sum((a-b)**2 for a,b in combinations(products,2))/2)==0
    # The q=k_ang=0 curvature operator has no pole in the coefficient G.
    # Subtract the principal angular term L^4 on an exp(h*eta) test.
    from check_toric_separation import angular_L, one, n, RING
    cone=cone_coefficients(minimal_variation())
    full=sum(f*n**degree for degree,f in cone.items())
    principal=one
    for _ in range(4):
        principal=angular_L(principal)
    def neutral(expr):
        return {powers:coef for powers,coef in expr.items() if powers[6]==powers[7]==0}
    body=neutral(full)
    assert all(powers[2]>=0 for powers in body)
    lower=neutral(full-principal)
    assert max(powers[-1] for powers in body)==8 and max(powers[-1] for powers in lower)<=7
    print("Cubic tangencies, strict negative-spin edge squares, and the smooth eighth-order angular principal term verified.")


def turning_points(shares,c,M):
    s=sp.Symbol("s")
    H=sp.prod(s+x for x in shares)
    eq=sp.Poly(4*M*H-4*c-H.diff(s)**2,s)
    brackets=eq.intervals(eps=sp.Rational(1,10**50))
    selected=[]
    for (l,h),mult in brackets:
        if l>-min(shares):
            assert mult==1
            selected.append(mp.mpf(str(sp.N((h+l)/2,60))))
    assert len(selected)==2
    Hp=sp.lambdify(s,H.diff(s),"mpmath")
    Mf=mp.mpf(str(sp.N(M,65)))
    lo,hi=selected
    return (lo,Hp(lo)/(2*Mf)-lo),(hi,Hp(hi)/(2*Mf)-hi)


def branch_path(shares,c,M):
    """Continue unordered numerical cubic roots, never relabelling by their real parts on a detour."""
    roots=turning_points(shares,c,M)
    (left,high),(right,low)=roots
    H=np.poly([-float(x) for x in shares])
    mf,cf=float(M),float(c)
    low,high=float(low),float(high)
    gap=high-low
    assert gap>0
    def poly(t):
        return np.array([1,H[1]-mf,H[2]-2*mf*t,H[3]-mf*t*t-cf/mf])
    def axis_at(t):
        return np.sort(np.roots(poly(t)).real)
    eps=gap/18
    angle=np.pi/7
    mid=(low+high)/2
    path=list(np.linspace(mid,low+eps,30))
    path.extend(low+eps*np.exp(1j*np.linspace(0,2*np.pi-angle,130)[1:]))
    path.extend(np.linspace(path[-1],high-eps*np.exp(1j*angle),125)[1:])
    path.extend(high-eps*np.exp(1j*np.linspace(angle,2*np.pi,130)[1:]))
    stop=low+gap*1e-5
    path.extend(np.linspace(high-eps,stop,150)[1:])
    labelled=axis_at(mid).astype(complex)
    margin=1.0
    max_res=0
    for t in path:
        current=np.roots(poly(t))
        labelled=np.array(min(permutations(current),
                              key=lambda p:sum(abs(np.array(p)-labelled)**2)))
        r1,r2,r3=labelled
        a,b=(r3-r1)/mf,(r3-r2)/mf
        dv=b-a
        z=np.clip(-np.real(a.conjugate()*dv)/abs(dv)**2,0,1) if dv else 0
        margin=min(margin,abs(a+z*dv)/max(abs(a),abs(b)))
        max_res=max(max_res,max(abs(np.polyval(poly(t),r)) for r in labelled)
                    /(1+np.max(abs(poly(t))))/(1+np.max(abs(labelled)))**3)
    actual=axis_at(stop)
    assert np.max(abs(labelled-actual[[1,2,0]]))<1e-8
    assert margin>1e-4 and max_res<2e-14
    # The real shape coordinate is univalent along the *whole extended*
    # interval, whether or not the input event lies in the compact portion.
    shapes=[]
    for t in np.linspace(low+gap/10000,high-gap/10000,101):
        r1,r2,r3=axis_at(t)
        shapes.append((r2-r1)/(r3-r1))
        assert r2+t>0 and r3+t>0 and abs(r1+t)<r2+t
    assert max(np.diff(shapes))<0
    negative=1-(3*right+sum(map(float,shares)))/mf
    assert -mp.mpf(1)/3<negative<0
    return negative,margin,max_res


def formal_angular_check(shares,c,M,negative):
    (_, _),(s, _)=turning_points(shares,c,M)
    s=float(s)
    Z=3*s+sum(float(q) for q in shares)
    t=np.array([(s+float(q))/Z for q in shares])
    a=float(negative)
    g=a+(1-a)*t
    shape=1+2*a
    assert min(g)>0 and shape<1
    count=0
    for j in range(0,11):
        ell=a*j*(j+1)
        # The degree-zero, order-one block is projected off its known radial slope.
        for n in range(1,7):
            if j==0 and n==1:
                centered=(1-a)*(t-1/3)/2
                eig=1-shape/3-4*np.linalg.norm(centered)/np.sqrt(6)
                assert eig>0
                continue
            mat=np.array(polynomial_matrix(g,ell,0,shape),dtype=float)
            op=(ell-n*n)*np.eye(8)-mat
            sing=np.linalg.svd(op,compute_uv=False)
            assert sing[-1]>1e-7
            count+=1
    return count


def independent_controls():
    mp.mp.dps=70
    q=sp.Rational
    cases=[([q(1,2),sp.S.One,q(2)],q(3),q(6)),
           ([sp.S.One]*3,q(27,20),q(18,5)),
           ([q(2,3),q(2,3),q(9,4)],q(5,2),q(7))]
    # A resonant *positive* comparison in the second row must not be used.
    assert spectral_polynomial(triples[0],2,1).eval(q(1,6))==0
    worst=0
    smallest=1
    counts=0
    for u,c,M in cases:
        neg,margin,res=branch_path(u,c,M)
        counts+=formal_angular_check(u,c,M,neg)
        smallest=min(smallest,margin)
        worst=max(worst,res)
        print("Formal common spin",mp.nstr(neg,15),"; path margin",f"{margin:.8g}")
    print("Tracked three cubic-root permutations, including the A=1/6 physical resonance;",
          counts,"nonprojected neutral matrix tests, plus three order-one projections.")
    print("Smallest sampled relative ellipticity margin",f"{smallest:.8g}",
          "maximum normalized root residual",f"{worst:.5g}")


if __name__=="__main__":
    coefficient_checks()
    independent_controls()
