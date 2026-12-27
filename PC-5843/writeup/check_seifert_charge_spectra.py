"""Charge lines and the actual transverse spectrum of Nil and hyperbolic cuts."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd
import mpmath as mp
import sympy as sp

from check_hopf_stu import coupled_determinant, polynomial_matrix
from check_nonspherical_inverse import invert, surface_flux


def angular_limits():
    L, a, c1, c2, N = sp.symbols("L a c1 c2 N")
    det = coupled_determinant(L-N, L, 0, 1+2*a, [c1, c2, -c1-c2])
    poly = sp.Poly(det, L, a, c1, c2)
    assert poly.total_degree() == 8
    radial = N**3*(N-1)**2*(3*N-4)*(3*N-1)**2/27
    assert sp.factor(det.subs({L:0, a:0, c1:0, c2:0}) - radial) == 0
    quotient, residue = sp.div(det.subs(N, 1), L**2, L)
    assert residue == 0
    assert quotient.subs({L:0, a:0, c1:0, c2:0}) == sp.Rational(32, 27)
    # Weight X by two and w by three.  Two independent substitutions also
    # compare the ordinary field norm with a separate polynomial resultant.
    x, w = sp.symbols("x w")
    fac = [x-1, x+1, x+3]
    Z = sp.prod(fac)
    G = [sp.cancel(Z/f) for f in fac]
    B = sum(G)
    results = []
    for kappa, mode in ((0,1),(2,3)):
        den = B+kappa*w
        num = [5*w,-kappa*w/2,(3*G[0]-B)/6,(3*G[1]-B)/6]
        terms = sp.Poly(poly.as_expr().subs(N, mode**2),L,a,c1,c2).terms()
        # Interpolate the two sheets at independent regular values of x by
        # evaluating in Q[w]/(w²-Z).  The norm has degree at most 32.
        def norm_at(point):
            dp = den.subs(x,point)
            zp = Z.subs(x,point)
            inputs = [z.subs(x,point) for z in num]
            rem = sp.Poly(0,w)
            mod = sp.Poly(w*w-zp,w)
            for exponents, coeff in terms:
                term = sp.Poly(coeff,w)
                factors = list(zip(inputs,exponents))+[(dp,8-sum(exponents))]
                for value,power in factors:
                    term = (term*sp.Poly(value,w)**power).rem(mod)
                rem += term
            sign_product = rem.nth(0)**2-zp*rem.nth(1)**2
            if point in (3,39):
                assert sign_product == sp.resultant(mod.as_expr(),rem.as_expr(),w)
            return sign_product
        # 33 values determine every polynomial within the proven degree.
        values = [norm_at(i) for i in range(3,36)]
        first = []
        while values:
            first.append(values[0])
            values = [b-a for a,b in zip(values,values[1:])]
        def evaluate(p):
            return sum(t*sp.binomial(p-3,j) for j,t in enumerate(first))
        assert evaluate(39) == norm_at(39)
        degree = max(j for j,t in enumerate(first) if t)
        results.append(degree)
    return results


def cone_tests():
    triples = [(2,3,6),(2,4,4),(3,3,3)]
    residues = []
    for orders in triples+[(2,2,2,2)]:
        got = set()
        for weights in product(*[[b for b in range(1,a) if gcd(a,b)==1] for a in orders]):
            e = (-sum(Fraction(b,a) for b,a in zip(weights,orders))) % 1
            link = sum(Fraction(pow(b,-1,a),a) for a,b in zip(orders,weights)) % 1
            assert (e+link) % 1 == 0
            got.add(e)
        residues.append(sorted(got))
    assert residues[-1]==[0]
    # Gluing four order-two resolution disks to the line-orbibundle cap.
    # Extend the transverse line by a degree-one line on each -2 sphere.
    for e in (1,2,5,19):
        mat = sp.diag(-2-e,-2,-2,-2,-2)
        for j in range(1,5): mat[0,j]=mat[j,0]=1
        ch = sp.Matrix([-2,1,1,1,1])
        assert (ch.T*mat.inv()*ch)[0] == -2
    return residues


def spin_arithmetic():
    allowed_traces = [T for T in range(3,401) if 4%(T-2)==0]
    assert allowed_traces == [3,4,6]
    checks=0
    for q in range(1,70):
        for p in range(q+1,2*q+13):
            if gcd(p,q) != 1: continue
            e=Fraction(4*p*q,(p-q)**2)
            assert (e.denominator == 1)==(p-q in (1,2))
            checks+=1
    U = (sp.Integer(5)+sp.sqrt(21))/2
    assert sp.simplify(U+1/U)==5
    p,N=sp.symbols("p N",positive=True)
    e=sp.symbols("e",positive=True)
    r=(1/sp.sqrt(e)+sp.sqrt(1/e+p*(p+N)))/p
    assert sp.simplify((-p*r+(p+N)/r).expand()+2/sp.sqrt(e))==0
    return checks


def flux_and_spectrum():
    mp.mp.dps=72
    worst=mp.mpf(0)
    for chi,e,r,weights,shift in [
        (-1,mp.mpf(1),1+mp.sqrt(3),(-1,2),mp.mpf(3)/8),
        (0,mp.mpf(2),(1+mp.sqrt(3))/mp.sqrt(2),(-1,1),mp.mpf(1)/2)
    ]:
        for X in (mp.mpf(4),mp.mpf(12)):
            q=[(X-1)/2+v for v in (mp.mpf(0),mp.mpf(1)/5,mp.mpf(3)/7)]
            Q=[z+shift for z in q]
            fields,K,delta,area,length=invert(Q,e,chi)
            flux,jh=surface_flux(fields,delta,K,area,length)
            delta2=delta**2
            A=delta2+sum(fields)**2
            a=K/A
            c=[2*(1/(A*z)-(1-a)/12) for z in fields]
            m,n=weights
            wo=mp.sqrt(mp.fprod(1+q[i]+q[j] for i,j in combinations(range(3),2)))
            C=1+sum(q)
            jm=m*(r*wo-C)+n*(wo/r-C)
            diagnostic=[abs(u-v)/(1+abs(v)) for u,v in zip(flux,Q)]
            diagnostic.append(abs(jm-(m+n)*shift-jh)/(1+abs(jh)))
            if chi:
                factors=[1+(4*e/chi**2)*(sum(Q)-v) for v in Q]
            else:
                factors=[sum(Q)-v for v in Q]
            w=mp.sqrt(mp.fprod(factors))
            G=[w*w/u for u in factors]
            B=sum(G)
            den=B+(2*w if chi else 0)
            expected_a=-w/den if chi else 0
            coeff=[(v-B/3)/(2*den) for v in G]
            diagnostic.append(abs(expected_a-a))
            diagnostic.extend(abs(u-v) for u,v in zip(c,coeff))
            if chi:
                # Unit-curvature eigenvalue scaled to the physical cone.
                L=mp.mpf(11)*w/den
                diagnostic.append(abs(L+11*K/A))
            else:
                # Plane wave on the half-turn translation cover (twice area).
                tx,ty=mp.mpf(1)/5,mp.mpf(7)/6
                p,l=2,-1
                torus_area=2*A*area
                v1=mp.sqrt(torus_area/ty)
                direct=(2*mp.pi/v1)**2*(p*p+(l-p*tx)**2/ty**2)
                nu=2*mp.pi**2*((p*tx-l)**2+(p*ty)**2)/ty
                L=nu*w/(4*mp.pi*mp.sqrt(e)*den)
                diagnostic.append(abs(L-direct)/(1+L))
            S=1+2*a
            g=[S/3+2*s for s in coeff]
            for order in (1,2,5):
                v=L-order*order
                det=mp.det(mp.matrix(polynomial_matrix(g,L,0,S))-v*mp.eye(8))
                calc=coupled_determinant(v,L,0,S,c)
                diagnostic.append(abs(det-calc)/(1+abs(det)))
            worst=max(worst,*diagnostic)
    assert worst<mp.mpf('1e-57'), worst
    return worst


if __name__=='__main__':
    print('Homogeneous determinants at the large-charge limit; norm degrees',angular_limits())
    print('Euclidean Euler residues by signature:',cone_tests())
    print('Coprime rational square-ratio tests:',spin_arithmetic())
    print('Four physical inverse and five-dimensional flux fixtures; angular and spectral discrepancy',
          mp.nstr(flux_and_spectrum(),11))
