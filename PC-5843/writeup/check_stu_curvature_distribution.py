"""A cut scalar-curvature distribution determines an inhomogeneous STU horizon."""
from itertools import combinations, permutations
from math import comb
import sympy as sp
from sympy.polys.rings import ring

from check_berger_metric_fiber import ricci_at_point

t, a, b, c, z = sp.symbols('t a b c z')
H = t**3 + b*t**2 + a*t + c
P = t*(t-1)*(t-z)
D = sp.expand(H-P)
C = sp.expand(D*D.diff(t,2)/2-D.diff(t)**2/4)
N = sp.expand((18*D.diff(t,2)-12*H.diff(t,2))*H**2 +
              (5*H.diff(t)**2-15*D.diff(t)*H.diff(t)-6*D*H.diff(t,2)-9*C)*H +
              10*D*H.diff(t)**2)
Q = sp.expand(3*H*N.diff(t)-7*H.diff(t)*N)


def curvature_identity():
    s, s1, s2, d, d1, d2, det = sp.symbols('s s1 s2 d d1 d2 det',nonzero=True)
    # Scalar and D=|w|^2 jets. det is det(w,w')^2.
    sig = s+s1*t+s2*t*t/2
    di = d+d1*t+d2*t*t/2
    expr = -(sig**2-di/sig).diff(t,2)+(sig.diff(t)**2
           -sig.diff(t)*(di/sig**2).diff(t)-det/sig**4)/2
    h, h1, h2 = sp.symbols('h h1 h2',positive=True)
    jets={s:h**sp.Rational(1,3),s1:h1/(3*h**sp.Rational(2,3)),
          s2:h2/(3*h**sp.Rational(2,3))-2*h1**2/(9*h**sp.Rational(5,3))}
    independent = sp.expand(18*h**sp.Rational(7,3)*expr.subs(t,0).subs(jets))
    assert sp.expand(independent.subs({h:H,h1:H.diff(t),h2:H.diff(t,2),
                       d:D,d1:D.diff(t),d2:D.diff(t,2),det:C})-N)==0
    assert sp.expand(4*C+(z-a-2*c)**2-4*c*H.subs(t,1))==0
    assert sp.degree(N,t)==7 and sp.degree(Q,t)==7 and sp.Poly(N,t).LC()==-27
    for val in (0,1):
        ht=H.subs(t,val)
        derived=sp.expand(N.diff(z).subs(t,val))
        if val==0:
            expected=18*ht**2*(sp.Rational(3,2)+(7*a+3*z)/(12*c))
        else:
            expected=18*ht**2*(sp.Rational(3,2)-7*H.diff(t).subs(t,1)/(12*ht)+(z-1)/(4*ht))
        assert sp.factor(derived-expected)==0
    print('Gram curvature trace, endpoint sensitivities, root inequality, and both degree-seven identities are exact.')


def monotonicity_certificate():
    # Compute all coefficients with integer ring arithmetic after sorting the three offsets.
    RR, u, v, w, e = ring('u,v,w,e', sp.ZZ)
    roots=(u,u+v,u+v+w)
    ao=sum(x*y for x,y in combinations(roots,2))
    bo=sum(roots)
    co=roots[0]*roots[1]*roots[2]
    raw=[RR.zero for _ in range(8)]
    for (i,ia,ib,ic,iz),coefficient in sp.Poly(-4*Q,t,a,b,c,z).terms():
        raw[i]+=int(coefficient)*ao**ia*bo**ib*co**ic*(1+e)**iz
        assert coefficient==int(coefficient)
    check=[]
    for k in range(8):
        piece=sum((comb(7-i,k-i)*raw[i] for i in range(k+1)),RR.zero)
        if k==7:
            piece-=108*(bo**2-1)
        assert piece and min(piece.values())>0
        if k==0:
            assert any(iv==iw==0 for (iu,iv,iw,ie) in piece)
        check.append((len(piece),min(piece.values())))
    print('Bernstein coefficients after removing 108(b^2-1) from the last:',check)


def primitive_check():
    eta, phi, psi = sp.symbols('eta phi psi')
    R=sp.Rational
    ntests=0
    for offsets,third in [((1,2,3),4),((1,1,2),3),((1,1,1),2)]:
        us=list(map(sp.Integer,offsets))
        aa=sum(x*y for x,y in combinations(us,2)); bb=sum(us); cc=sp.prod(us)
        at={a:aa,b:bb,c:cc,z:third}
        M=bb+1+third
        k=[(3*x-bb)/M for x in us]
        A=third/M; B=(third-1)/M
        c1=-sum(x*x for x in k)/6
        k2=(-9*A*A*B*B+6*A*B*(1+A+B)**2-(1+A+B)**3*(A+B-R(1,3))
            +4*sp.prod(k)/3-2*c1*(A*A+B*B-A*B+c1/2-1))
        assert sp.factor(k2-36*C.subs(at)/M**4)==0 and k2>0
        gangular=(1-eta**2)*(A+B+(A-B)*eta)/2
        d2=1-(A+B)/2-3*(A-B)*eta/2
        d3=1-2*d2+A*B-A*A-B*B-c1
        hhat=sp.factor(sp.prod(d2+ki for ki in k))
        sig=sp.Matrix([(1-eta)/A,(1+eta)/B])
        tau=gangular*sp.Matrix([1/A,-1/B])
        orbit=((d3**2+k2)/(16*gangular)*tau*tau.T+
                (4*hhat-3*d3**2)/48*sig*sig.T+
                3*d3*(A-B)/16*(sig*tau.T+tau*sig.T))
        metric=sp.diag(hhat**R(1,3)/(12*gangular),1,1)
        metric[1:,1:]=orbit.applyfunc(sp.factor)/hhat**R(2,3)
        for x in [R(1,4),R(99,100)]:
            inv,ric=ricci_at_point(metric,[eta,phi,psi],{eta:1-2*x})
            curvature=sp.factor((inv*ric).trace())
            prediction=4*N.subs(at).subs(t,x)/(18*H.subs(at).subs(t,x)**R(7,3))
            assert sp.simplify(curvature-prediction)==0
            ntests+=1
    print('Independent Christoffel contraction in published primitive angles:',ntests,'exact latitude tests.')


def calibrated_inverse():
    # The highest derivative data have logarithmic derivative Q'/Q-(10/3)H'/H.
    # Read the marked H poles from its nonintegral residues, including a double pole of H.
    for us,third in [((1,2,3),4),((1,1,2),3),((1,1,1),2)]:
        at={a:sum(u*v for u,v in combinations(us,2)),b:sum(us),c:sp.prod(us),z:third}
        hp=sp.Poly(H.subs(at),t)
        qp=sp.Poly(Q.subs(at),t)
        def order(poly,x):
            n=0
            while poly.eval(x)==0:
                poly=poly.exquo(sp.Poly(t-x,t)); n+=1
            return n
        for u in set(us):
            residue=order(qp,-u)-sp.Rational(10,3)*order(hp,-u)
            assert (-3*residue)%3==us.count(u)%3
        if len(set(us))>1:
            root=next(-u for u in us if us.count(u)==1)
            value=N.subs(at).subs(t,root)/(10*hp.diff().eval(root)**2)
            assert root+value/(root*(root-1))==third
        else:
            assert order(qp,-1)-sp.Rational(10,3)*order(hp,-1)==-5
    print('Recovered simple and repeated scalar offsets by residues and checked the triple-root pole order.')


def six_quantile_jacobian():
    # Rational enclosures by integer cube roots, followed by exact interval determinant.
    vals=sp.symbols('v1 v2 v3')
    subs={a:sum(x*y for x,y in combinations(vals,2)),b:sum(vals),c:sp.prod(vals)}
    pars=(*vals,z)
    at=dict(zip(pars,(1,2,3,4)))
    nodes=[sp.Rational(i,7) for i in range(1,7)]
    rows=[]
    def interval(x):
        return (x,x)
    def times(A,B):
        products=[x*y for x in A for y in B]
        return min(products),max(products)
    for x in nodes:
        hx=sp.prod(x+v for v in vals)
        nx=N.subs(t,x).subs(subs)
        h0,n0=hx.subs(at),nx.subs(at)
        denomin=18*h0**2
        # Scale each row by 18 H^(7/3); only the column for an additive offset is irrational.
        cols=[n0]+[(nx.diff(p)-sp.Rational(7,3)*nx*hx.diff(p)/hx).subs(at) for p in pars]
        digits=10**35
        n,den=sp.fraction(h0)
        floor=int(sp.integer_nthroot(int(n)*digits**3//int(den),3)[0])
        assert floor**3<=h0*digits**3<(floor+1)**3
        rows.append([(denomin*sp.Rational(floor,digits),denomin*sp.Rational(floor+1,digits))]
                    +[interval(q) for q in cols])
    lo=sp.Integer(0); hi=sp.Integer(0)
    for perm in permutations(range(6)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(6) for j in range(i+1,6))
        term=interval(sign)
        for i,j in enumerate(perm):
            term=times(term,rows[i][j])
        lo+=term[0]; hi+=term[1]
    assert lo*hi>0
    bound=sp.floor(lo)
    assert bound<=lo<=hi<bound+1
    print('Six-percentile row-scaled Jacobian at v=(1,2,3), z=4 lies strictly between',bound,'and',bound+1)


if __name__=='__main__':
    curvature_identity()
    monotonicity_certificate()
    primitive_check()
    calibrated_inverse()
    six_quantile_jacobian()
