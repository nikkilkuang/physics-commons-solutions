"""Connectedness tests from a semifree circle and zero-weight horizon charges."""
from itertools import combinations, product
import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import kappa_squared


def algebra():
    x,y,z,r=sp.symbols('x y z r', nonzero=True)
    v=[x,y,z]
    sigma2=x*y+x*z+y*z
    U=[r+t for t in v]
    w=[u-1 for u in U]
    reduce=lambda f:sp.rem(sp.expand(f),r**2-1-sigma2,r)
    q=[a+(a*(b+c)-b*c)/2 for a,b,c in [(w[i],w[(i+1)%3],w[(i+2)%3]) for i in range(3)]]
    charges=[a*(r+sum(v)-a) for a in v]
    assert all(reduce(qi-t)==0 for qi,t in zip(q,charges))
    D=sp.prod(U)
    C=1+sum(q)
    assert reduce(D-r*C-x*y*z)==0
    poly=lambda t: 2*t*t-2*sum(U)*t+sum(a*b for a,b in combinations(U,2))+1
    assert reduce(poly(r))==0
    # Rational uniform parametrization of the physical equal-species zero-weight line.
    h=sp.symbols('h',positive=True)
    R=(1+3*h*h)/(1-3*h*h)
    v0=2*h/(1-3*h*h)
    a=R+v0-1
    area=a**3*(1+3*a/4)-(R+1/R-2)*(1+a)**3
    pos=9*h**4+18*h**3+18*h**2+6*h+1
    assert sp.factor(area-8*h**3*pos/((1-3*h*h)**4*(1+3*h*h)))==0
    inv_c=3*(1+a)-R-1/R
    assert sp.factor(1-R/inv_c-(pos-(1+3*h*h)**2)/pos)==0
    assert sp.Poly(pos-(1+3*h*h)**2,h).all_coeffs()[0]>0
    assert all(k>=0 for k in sp.Poly(pos-(1+3*h*h)**2,h).all_coeffs())
    t=sp.symbols('t',positive=True)
    ratio=t*t/(3*sp.sqrt(3)*(2*t+sp.sqrt(3)))
    assert sp.factor(sp.diff(ratio,t)).is_positive
    assert sp.simplify(ratio.subs(t,1)-(2*sp.sqrt(3)-3)/9)==0
    a,b,c=sp.symbols('a b c',positive=True)
    pref=(1+a+b)*(1+a+c)*(1+b+c)
    # The derivative bound for J_eq is equivalent to a square.
    assert sp.factor((2+2*a+b+c)**2-4*(1+a+b)*(1+a+c))==(b-c)**2
    assert sp.factor((pref-(1+b+c)**2).subs(a,0)-b*c*(1+b+c))==0


def independent_horizons():
    mp.mp.dps=65
    worst=mp.mpf(0)
    inputs=[['.4','.4','.4'],['.5','.72','.86'],['.65','.75','.6'],['1.2','.9','1.1']]
    charges=[]
    for vals in inputs:
        v=list(map(mp.mpf,vals))
        R=mp.sqrt(1+sum(a*b for a,b in combinations(v,2)))
        U=[R+t for t in v]
        c=1/(sum(U)-R-1/R)
        a,b=c*R,c/R
        k=[3*c*t-1-a-b for t in U]
        assert 0<b<a<1 and abs(sum(k))<mp.mpf('1e-60')
        assert kappa_squared(a,b,k)>0 and min(1-(a+b)/2-3*abs(a-b)/2+t for t in k)>0
        p=intrinsic_angular_charges(a,b,k,40)
        j=-sum(p[:,0])
        expected=mp.fprod(v)/R
        worst=max(worst,abs(j-expected))
        qs=[u*(R+sum(v)-u) for u in v]
        charges.append((qs,j))
    def bound(q):
        S=sum(q)
        root=2*S*S/(4*S+3+mp.sqrt(12*S*S+24*S+9))
        F=(root/3)**mp.mpf('1.5')/mp.sqrt(1+root)
        per_species=min(q[i]*(mp.sqrt(1+q[(i+1)%3]+q[(i+2)%3])-1) for i in range(3))
        eq=mp.sqrt(mp.fprod(1+S-x for x in q))-1-S
        return F,per_species,eq
    cases=0
    for n in (2,3,4):
        for subset in combinations(charges,n):
            q=list(map(sum,zip(*(entry[0] for entry in subset))))
            F,B,eq=bound(q)
            for signs in product((-1,1),repeat=n):
                projected=abs(sum(s*j for s,(_,j) in zip(signs,subset)))
                assert projected<min(F,B) and B<eq
                cases+=1
    assert worst<mp.mpf('2e-29'),worst
    print('Four five-dimensional angular integrals: maximum zero-weight projection discrepancy',
          mp.nstr(worst,9))
    print(cases,'signed sums across multiple cuts satisfy both angular bounds and the equal-spin exclusion.')


def topological_counts():
    # Fixed-point Euler counts for capped homology-ball cobordisms. A ball
    # cap with zero axis lies in a fixed surface; a two-weight cap is isolated.
    survivors=[]
    for nonspherical,inner_caps,isolated,spheres in product(range(8),repeat=4):
        if nonspherical+inner_caps<2:
            continue
        if isolated+2*spheres!=2-nonspherical:
            continue
        ball_caps=1+inner_caps
        if not spheres and isolated<ball_caps:
            continue
        survivors.append((nonspherical,isolated,spheres))
    assert set(survivors)=={(0,0,1)}
    x,y,z=sp.symbols('x y z',real=True)
    I=sp.I
    e=sp.Matrix([[1,0],[0,0]])
    b=sp.Matrix([[x,y+I*z],[y-I*z,1-x]])
    assert sp.factor((e*b-b*e).det())==y*y+z*z
    # Generators are free fiber, two cone loops and the fixed core. The
    # last two rows kill the fiber and identify the boundary section with
    # the core. Check the index independently for different clutchings.
    for a,b,twist in product(range(1,8),range(1,8),[-3,0,4]):
        M=sp.Matrix([[1,a,0,0],[-1,0,b,0],[1,0,0,0],[twist,1,1,1]])
        smith=smith_normal_form(M,domain=sp.ZZ)
        assert abs(sp.prod(smith[i,i] for i in range(4)))==a*b
    print('Capped Euler counts force one fixed two-sphere in all tested multiple-component cases.')


if __name__=='__main__':
    algebra()
    independent_horizons()
    topological_counts()
