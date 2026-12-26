"""Stationary indicial gauges, drift bounds and sharp-end examples for spherical horizons."""
import mpmath as mp
import sympy as sp


def parameter_tests():
    a, b, d, prod = sp.symbols('a b d prod', real=True)
    S = 1+a+b
    P = 1-a-b-a*b+a*a+b*b-d
    U, V = a*(P+3*(a-b)), b*(P-3*(a-b))
    K = -9*a*a*b*b+6*a*b*S*S-S**3*(a+b-sp.Rational(1, 3))
    K += 4*prod/3-2*(1-a*a-b*b+a*b)*d-d*d
    r = sp.Rational
    minimal = {a:r(32,49), b:r(27,49), d:0, prod:0}
    assert K.subs(minimal) == 0 and (U+4*V).subs(minimal) == 0
    assert V.subs(minimal) == -r(1296,16807)
    assert (1-2*a+b).subs(minimal) == r(12,49)
    jac = (U+4*V).diff(a)*K.diff(b)-(U+4*V).diff(b)*K.diff(a)
    assert jac.subs(minimal) == -r(839808,823543)
    stu = {a:r(1,6), b:r(1,12), d:r(3,16), prod:r(1,12)}
    assert K.subs(stu) == 0 and (U.subs(stu), V.subs(stu)) == (r(5,36),r(1,36))
    z = sp.symbols('z')
    cubic = (z**3-3*d*z-prod).subs(stu)
    cuts = [-r(3,4),-r(1,2),-r(1,4),r(0),r(3,4),r(1)]
    vals = [cubic.subs(z,c) for c in cuts]
    assert all(vals[i]*vals[i+1] < 0 for i in (0,2,4))
    assert (1-2*a+b).subs(stu) == r(3,4)
    assert K.diff(prod) == r(4,3)
    w, y = sp.symbols('w y')
    repeated = {d:w*w, prod:-2*w**3}
    Kr = K.subs(repeated)
    delta_minus, delta_plus = 1-2*a+b, 1+a-2*b
    assert sp.factor(Kr.subs(w, -delta_minus)+9*a*a*(a-b)**2) == 0
    assert sp.factor(Kr.subs(w, -delta_plus)+9*b*b*(a-b)**2) == 0
    assert sp.factor(Kr.subs(w, -w)-Kr) == 16*w**3/3
    # For the special spin curve the positive endpoint has an angular scalar zero.
    example = {a:r(9,16), b:r(1,2)}
    polynomial = sp.Poly(Kr.subs(example),w)
    assert polynomial.eval(r(3,16)) == 0
    roots = sp.nroots(polynomial, maxsteps=200)
    good = [u for u in roots if abs(complex(u)-3/16)>1e-7]
    assert len(good) == 3 and len({round(abs(complex(u)),5) for u in good}) >= 2
    print("Sharp-end spin Jacobian", jac.subs(minimal), "and STU drift", (U.subs(stu), V.subs(stu)))
    print("Repeated-charge pole control including degenerate positive endpoint:", [str(u) for u in roots])


def coordinate_wave():
    # Form the full Lorentzian metric away from the coordinate axes in physical time,
    # log radius, eta and the two Calabi angles. No reduced inverse is used here.
    mp.mp.dps = 48
    a,b = mp.mpf(1)/6,mp.mpf(1)/12
    def fields(t, y, ks):
        x = mp.exp(t)
        A=(a+b)/2
        h=a-b
        Q=1-A-3*h*y/2
        G=(1-y*y)*(A+h*y/2)
        mean_sq=sum(k*k for k in ks)/6
        P=1-a-b-a*b+a*a+b*b-mean_sq
        L=mp.root(mp.fprod(Q+k for k in ks),3)/12
        xi=mp.eye(5)
        du, dt, dy, dp, dq=[xi[:,i] for i in range(5)]
        sigma=dp+y*dq
        U=((P-3*h*y)*sigma-3*h*G*dq)/48
        hhat=dt*dt.T+sigma*sigma.T+dy*dy.T/G+G*dq*dq.T
        timex=x*du+U
        return L*hhat-timex*timex.T/(L*L),L,G
    t,y=mp.mpf(2)/7,mp.mpf(1)/5
    max_error=mp.mpf('0')
    for epsilon in (mp.mpf('0.002'),mp.mpf('0.00002'),mp.mpf('0')):
        ks=mp.polyroots([1,0,-mp.mpf(9)/16,-mp.mpf(1)/12-epsilon])
        for z,q,p in [(1+3j,mp.mpf(2)/3,mp.mpf(-1)/5),(4-121j,mp.mpf(-1)/7,mp.mpf(2)/9)]:
            def profile(Y):
                return mp.exp(Y/3)*(1+Y*Y)
            def current(T,Y):
                g,L,G=fields(T,Y,ks)
                u=mp.exp(z*T)*profile(Y)
                cov=mp.matrix([0,z*u,mp.exp(z*T)*mp.diff(profile,Y),1j*q*u,1j*p*u])
                return mp.sqrt(abs(mp.det(g)))*mp.lu_solve(g,cov)
            cur=current(t,y)
            div=(mp.diff(lambda T:current(T,y)[1],t)+mp.diff(lambda Y:current(t,Y)[2],y)
                 +1j*q*cur[3]+1j*p*cur[4])
            g,L,G=fields(t,y,ks)
            measured=L*div/(mp.sqrt(abs(mp.det(g)))*mp.exp(z*t))
            angular=mp.diff(lambda Y:fields(t,Y,ks)[2]*mp.diff(profile,Y),y)
            expected=(z*z+z-q*q-(p-y*q)**2/G)*profile(y)+angular
            max_error=max(max_error,abs(measured-expected))
            assert abs(mp.det(g)) > mp.mpf('1e-10')
    assert max_error < mp.mpf('1e-38')
    print("Five-dimensional stationary wave at and near zero discriminant: maximum error",
          mp.nstr(max_error,4))


def angular_resolvent():
    # Start arbitrarily close to the real-part resonance, simultaneously increasing n.
    worst=0.0
    for n in (1,11,1001,100001):
        for lam in (0,0.1*n,n-0.3,n,n+0.25,1.5*n,5*n):
            for im in (-57,0.01,1,33,398):
                z=complex(n,im)
                gain=abs(im)*(1+abs(z)+abs(lam))/abs(z*z-lam*lam)
                worst=max(worst,gain)
                assert gain <= 2*2**0.5
    print("Largest scaled first-order resolvent factor in the near-pole controls:", worst)


if __name__ == '__main__':
    parameter_tests()
    coordinate_wave()
    angular_resolvent()
