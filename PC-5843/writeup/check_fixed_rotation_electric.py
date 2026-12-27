"""Flat-link and axial-endpoint certificates with the electric peak and direction both fixed."""

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic, polynomial_matrix
from check_rotation_electric_inverse import published_horizon


def parameter_identities():
    R,t,v,e = sp.symbols('R t v e', nonzero=True)
    M = (v*v+e)/4
    L = 2*(R-1-R*t)*v/(v*v+e)
    S = L/t
    h = L*S+v
    u = M-L-S
    assert sp.factor(S*(h+2*u*L+2*L**2+L*S)-R*(S-L)*(h-L*S)) == 0
    assert sp.factor(4*(u+L+S)-(h-L*S)**2-e) == 0
    LL,SS = sp.symbols('L S',positive=True)
    data = {h:LL*SS+v,u:M-LL-SS}
    expr = (2*R-1)*v*(SS-LL)-v*(SS+LL)-LL*SS*(e+v*v)
    assert sp.factor(expr.subs({LL:L,SS:S})) == 0
    # Fixed physical volume: s0^2 = S(S-L), y^2=1-t.
    y,s0 = sp.symbols('y s0',positive=True)
    lower = (1-y*y)*s0/y
    outer = s0/y
    signed_amplitude = ((R-1)/(1-y*y)-R)*y
    assert sp.factor((R-1)/lower-R/outer-signed_amplitude/s0) == 0
    assert sp.factor(outer*(outer-lower)-s0**2) == 0
    assert sp.factor(L/v-2*(R-1)/e).subs({t:0,v:0}) == 0

    P,T,k = sp.symbols('P T k',real=True)
    lead = (2*R-1)*(1-P)-1-3*P
    assert sp.factor(lead.subs(P,(R-1)/(R+1))) == 0
    assert lead.diff(P).expand() == -2*(R+1)
    hscaled = 1+k*T**3
    uscaled = k+T**3
    Jscaled = (1-P)**2/4+(e*T**4/4-uscaled*T**3)/hscaled**2
    assert Jscaled.subs(T,0) == (1-P)**2/4
    assert sp.series(uscaled*T**3/hscaled**2,T,0,4).removeO() == k*T**3

    a,x = sp.symbols('a x',positive=True)
    fractions = sp.Matrix([a,1/a,x])/(a+1/a+x)
    concentration = fractions.dot(fractions)
    assert sp.factor(concentration.diff(x)*(a+1/a+x)**3/2
                     -((a+1/a)*x-a*a-1/a**2)) == 0
    # With two surviving positive fractions the determinant on the trace-free
    # plane is positive even though the third diagonal entry of the full matrix is zero.
    aa = sp.Symbol('aa')
    plane = sp.Matrix([[1/sp.sqrt(2),1/sp.sqrt(6)],[-1/sp.sqrt(2),1/sp.sqrt(6)],
                       [0,-2/sp.sqrt(6)]])
    compression = plane.T*sp.diag(aa,1-aa,0)*plane
    assert sp.factor(compression.det()-aa*(1-aa)/3) == 0
    print("Rational coordinates, simple large-scalar root, and limiting two-species "
          "positive compression verified symbolically.")


def endpoint_polynomial(A,N,J,m,M):
    S = 1+2*A
    q = A*m
    ell = A*(J-m*m)
    V = ell+q*q-N
    p = q*q-N
    rc = (1-A)**2/6
    hc = 3/(8*M**3)+(1-A)**3/36
    gravity = gravitational_quartic(V,ell,q,S)-24*rc*(ell*ell-q*q)
    matter = V*V+S*p/3-q*q
    mixed = V*V+(1-4*ell)*V-ell+3*q*q
    return gravity*(matter*matter-8*rc*p*p/3)+8*mixed*mixed*(rc*matter+4*p*hc)/3


def axial_endpoint():
    A,N,J,m,M = sp.symbols('A N J m M')
    value = endpoint_polynomial(A,N,J,m,M)
    target = N**3*(N-1)**2*(N*(N-1)**2-4/M**3)
    assert sp.factor(value.subs(A,0)-target) == 0
    tuned = sp.expand(value.diff(A).subs(A,0)).subs(M**-3,N*(N-1)**2/4)
    assert sp.factor(tuned-4*N**4*(N-1)**3*(-3*J+3*m*m-1)) == 0
    p1 = sp.Poly(value.subs(N,1),A)
    assert p1.nth(0) == 0 and p1.nth(1) == 0
    assert sp.factor(p1.nth(2)+16*(J-m*m)**2/M**3) == 0
    U = sp.symbols('U:3')
    u = sum(U)
    h = U[0]*U[1]+U[0]*U[2]+U[1]*U[2]
    c = [(x-u/3)/(2*M) for x in U]
    assert sp.factor(sum(x*x for x in c)-u*u/(6*M*M)+h/(2*M*M)) == 0
    assert sp.factor(sum(x**3 for x in c)
                     -(2*u**3/9-u*h+3*sp.prod(U))/(8*M**3)) == 0
    plane = sp.Matrix([[1/sp.sqrt(2),1/sp.sqrt(6)],[-1/sp.sqrt(2),1/sp.sqrt(6)],
                       [0,-2/sp.sqrt(6)]])
    L,S = sp.symbols('L S')
    avg = (2/M)*(plane.T*sp.diag(*U)*plane+sp.eye(2)*L/2)
    assert sp.factor(avg.det()-4*(h/3+L*u/3+L*L/4)/M**2) == 0
    reduced = 4*(L*S/3+L*(M-L-S)/3+L*L/4)/M**2
    assert sp.factor(reduced-4*L/(3*M)+L**2/(3*M**2)) == 0
    R = sp.symbols('R')
    finite_slope = reduced + 4*(2*M*L/(R-1))/(3*M*M)
    assert sp.factor(finite_slope.diff(L).subs(L,0)-4*(R+1)/(3*M*(R-1))) == 0
    print("Exact axial determinants for arbitrary harmonics and integer order, including "
          "the tuned small electric peak and both finite and infinite slope monopole derivatives.")


def independent_matrix_checks():
    mp.mp.dps = 90
    delta = mp.mpf('1e-12')
    worst = mp.mpf(0)
    count = 0
    for M in map(mp.mpf,('6.75','10','73')):
        for n,j,m in ((1,1,0),(1,1,1),(1,mp.mpf('1.5'),mp.mpf('-1.5')),
                      (2,0,0),(2,3,2),(5,4,-3)):
            def determinant(A):
                u = M*(1-A)
                roots = mp.polyroots([1,-u,0,-1],maxsteps=500)
                g = [(1+2*A+(3*x-u)/M)/3 for x in roots]
                q = A*m
                ell = A*(j*(j+1)-m*m)
                V = ell+q*q-n*n
                matrix = mp.matrix(polynomial_matrix(g,ell,q,1+2*A))
                return mp.det(V*mp.eye(8)-matrix)
            if n == 1:
                # Centered second coefficient of an independent 8 by 8 determinant.
                measured = (determinant(delta)+determinant(-delta))/(2*delta**2)
                exact = -16*(j*(j+1)-m*m)**2/M**3
            else:
                measured = determinant(mp.mpf(0))
                N = n*n
                exact = N**3*(N-1)**2*(N*(N-1)**2-4/M**3)
            worst = max(worst,abs(measured-exact)/(1+abs(exact)))
            count += 1
        for S in (M/5,3*M/4):
            L = mp.mpf('1e-9')
            u = M-L-S
            roots = mp.polyroots([1,-u,L*S,-1],maxsteps=500)
            a,b = S/M,(S-L)/M
            c = [(x-u/3)/(2*M) for x in roots]
            plane = mp.matrix([[1/mp.sqrt(2),1/mp.sqrt(6)],[-1/mp.sqrt(2),1/mp.sqrt(6)],
                               [0,-2/mp.sqrt(6)]])
            magnetic = mp.matrix(2)
            for eta in (-1/mp.sqrt(3),1/mp.sqrt(3)):
                curvature = (1+a+b+3*(a-b)*eta)/3
                magnetic += ((1-curvature)*mp.eye(2)+4*plane.T*mp.diag(c)*plane)/2
            err = abs(mp.det(magnetic)-(4*L/(3*M)-L*L/(3*M*M)))/L
            worst = max(worst,err)
            count += 1
    assert worst < mp.mpf('1e-18')
    print("Independent characteristic matrices and magnetic angular averages:",count,
          "controls, maximum scaled error",mp.nstr(worst,7))

    for n,j,m in ((2,1,0),(3,2,2),(5,mp.mpf('2.5'),mp.mpf('-1.5'))):
        N=n*n
        M=mp.cbrt(mp.mpf(4)/(N*(N-1)**2))
        def direct(A):
            u=M*(1-A)
            roots=mp.polyroots([1,-u,0,-1],maxsteps=500)
            g=[(1+2*A+(3*x-u)/M)/3 for x in roots]
            q=A*m
            ell=A*(j*(j+1)-m*m)
            V=ell+q*q-N
            return mp.det(V*mp.eye(8)-mp.matrix(polynomial_matrix(g,ell,q,1+2*A)))
        derivative=(direct(delta)-direct(-delta))/(2*delta)
        expected=4*N**4*(N-1)**3*(-3*j*(j+1)+3*m*m-1)
        assert abs(derivative/expected-1)<mp.mpf('1e-19')
    print("All three tuned electric peaks independently lift at first order in the 8 by 8 matrices.")


def physical_tail():
    mp.mp.dps = 145
    worst = mp.mpf(0)
    count = 0
    for R,e in ((mp.mpf(2),mp.mpf('0.25')),(-mp.mpf(13)/2,mp.mpf(27)),
                (-mp.mpf(128),mp.mpf(27)),(mp.mpf(82)/35,mp.mpf(120))):
        previous_ratio = None
        for size in map(mp.mpf,('1000','5000','25000')):
            U = [2*size,size/2,1/size**2]
            h,u = sum(1/x for x in U),sum(U)
            def relation(P):
                J = e/4-u+h*h*(1-P)**2/4
                return (2*R-1)*(1-P)*mp.sqrt(1-4*h*P/J**2)-(1+3*P+4*u*P/J)
            P0 = (R-1)/(R+1)
            P = mp.findroot(relation,(P0*(1-mp.mpf('1e-6')),P0*(1+mp.mpf('1e-6'))))
            J = e/4-u+h*h*(1-P)**2/4
            M = u+J
            S = (J+mp.sqrt(J*J-4*h*P))/2
            L = h*P/S
            a,b = S/M,(S-L)/M
            k = [(3*x-u)/M for x in U]
            eps = u/M
            assert min(1-2*a+b+x for x in k)>0 and 0<b<a<1
            d,X,_ = published_horizon(a,b,k,mp.mpf(1))
            _,_,angular = published_horizon(a,b,k,mp.mpf('-0.4'))
            error = max(abs(d*d/e-1),abs(angular[0]-R*angular[1])/mp.norm(angular),
                        *(abs(x*y-1) for x,y in zip(U,X,strict=True)))
            worst = max(worst,error)
            ratio = (a-b)/eps**2
            assert abs(ratio-P0/(mp.mpf('2.5')**2)) < 0.02
            if previous_ratio is not None:
                assert abs(ratio-P0/(mp.mpf('2.5')**2)) < abs(previous_ratio-P0/(mp.mpf('2.5')**2))
            previous_ratio = ratio
            count += 1
    assert worst < mp.mpf('1e-44')
    print("Independent physical lower scalars, peak and primitive angular field at",count,
          "large-scalar tail points; maximum scaled discrepancy",mp.nstr(worst,7))


def area_curves():
    mp.mp.dps=85
    worst=mp.mpf(0)
    count=0
    plane=mp.matrix([[1/mp.sqrt(2),1/mp.sqrt(6)],[-1/mp.sqrt(2),1/mp.sqrt(6)],
                     [0,-2/mp.sqrt(6)]])
    for R in (mp.mpf(2),-mp.mpf(13)/2,-mp.mpf(128)):
        bound=1-1/R if R>0 else mp.mpf(1)
        for e in (mp.mpf('0.25'),mp.mpf(27)):
            M0=e/4
            s0=M0*mp.mpf('0.37')
            for scale in (mp.mpf('1e-6'),mp.mpf('1e-16'),mp.mpf('0.2')):
                v=mp.sign(R)*scale*M0
                M=(v*v+e)/4
                target=abs(s0*(v*v+e)/(2*v))
                lo,hi=mp.mpf(0),bound
                for _ in range(270):
                    t=(lo+hi)/2
                    if abs(((R-1)/t-R)*mp.sqrt(1-t))>target:
                        lo=t
                    else:
                        hi=t
                t=(lo+hi)/2
                S=s0/mp.sqrt(1-t)
                L=t*S
                h,u=L*S+v,M-L-S
                actual=S*(h+2*u*L+2*L*L+L*S)/((S-L)*(h-L*S))
                assert abs(actual/R-1)<mp.mpf('1e-58')
                roots=mp.polyroots([1,-u,h,-1],maxsteps=500)
                a,b=S/M,(S-L)/M
                c=[(x-u/3)/(2*M) for x in roots]
                avg=mp.matrix(2)
                for eta in (-1/mp.sqrt(3),1/mp.sqrt(3)):
                    C0=(1+a+b+3*(a-b)*eta)/3
                    avg+=((1-C0)*mp.eye(2)+4*plane.T*mp.diag(c)*plane)/2
                expected=4*(v+L*M-L*L/4)/(3*M*M)
                worst=max(worst,abs(mp.det(avg)-expected)/(1+abs(expected)))
                if scale==mp.mpf('1e-16'):
                    derivative=4*(R+1)/(3*M0*(R-1))
                    assert abs(mp.det(avg)/L/derivative-1)<mp.mpf('1e-11')
                count+=1
    assert worst<mp.mpf('1e-65')
    print("Direct averaged magnetic blocks on",count,"finite-direction constant-area curves;",
          "maximum scaled error",mp.nstr(worst,7))


if __name__=='__main__':
    parameter_identities()
    axial_endpoint()
    independent_matrix_checks()
    physical_tail()
    area_curves()
