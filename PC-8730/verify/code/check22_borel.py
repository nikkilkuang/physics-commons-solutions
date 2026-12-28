"""Theorem 1(e), test that uses no thimbles: the exact integral against the Borel sum of the 1/M series at one critical point.

  I_n(M) = int_R du e^{M (2 pi u - C u^2/2)} [ Gamma(M(1+iu)) Gamma(M(1-iu)) M^(-2M) ]^n
is the integral of e^{M S} over R^(1+2n) with S from Lemma 6 (Appendix C), without any other factor.  The integral over the thimble of a
critical point is the Borel sum of its 1/M series, as long as no other critical point lies on the same Stokes line.  The series is
computed from the derivatives of S at this point only.  All critical points below u_0 have u=0 and S = 2 pi i N, N odd (Appendix C.1).  So
  [ I_n - (Borel sum at u_0) ] / (Borel sum at u=0 without the phase)  =  sum_N weight_N e^{2 pi i N M}.
With q=2,3,...: the angles add up to 2 pi q in place of 2 pi, and C is close to the real axis.  This is the exponent for q components after the
integral over the emission times (end of Appendix C.2).  The points below u(2 pi q) have p = 2 pi (q-J), 0<J<2q; bound on all their weights.
With q=Z: Z_n itself, i.e. with the factor u of the density of states (M = mu-1/2 here).  It is equal to the Borel sum at u_0 for every C (Theorem 1(e)).
With q=S: A = int_0^oo du u (2 sinh 2 pi M u)^|pi| (...), the integral over the energy for a topology with |pi| components after the integral over the
emission times, equation (C.16).  |pi|=3: A = I(6 pi)-3 I(2 pi) with the Borel sums I at the saddles with these total angles.
|pi|=2: A = I(4 pi)+int_0^oo du u (2 e^{-4 pi M u}-2) (...); the second term comes from the edge u=0.
usage: check22_borel.py n order [q=2|q=Z|q=S] B tau [B tau ...]"""
import sys, math, cmath
import mpmath as mp

mp.mp.dps = 60
MS = (mp.mpf('2.3'), mp.mpf('3.7'), mp.mpf('5.3'))


def solve(C, n, p):
    """solution of C u + 2 n arctan u = p with Re u>0 (u=0 for p=0), continued from Im C=0"""
    if p == 0: return mp.mpc(0)
    u = complex(float(p)/(C.real+2*n)); f = lambda c, u: (c*u+2*n*cmath.atan(u)-float(p))/(c+2*n/(1+u*u))
    for t in range(401):
        c = complex(C.real, C.imag*t/400)
        for _ in range(200):
            d = f(c, u); u -= d if abs(d) < .5*abs(u) else .5*abs(u)*d/abs(d)
            if abs(d) < 1e-14*abs(u): break
    u = mp.mpc(u); C = mp.mpc(C)
    for _ in range(8): u -= (C*u+2*n*mp.atan(u)-p)/(C+2*n/(1+u*u))
    assert abs(C*u+2*n*mp.atan(u)-p) < mp.mpf(10)**-50 and u.real > 0
    return u


def mul(a, b, L):
    return [mp.fsum(a[i]*b[k-i] for i in range(max(0, k-len(b)+1), min(k, len(a)-1)+1)) for k in range(min(L, len(a)+len(b)-1))]


def series(C, n, p, N, dens=False):
    """a_0..a_N with  thimble integral = e^{M (V-2n)} (2 pi/M)^(n+1/2) sum_r a_r M^(-r);  also V"""
    C = mp.mpc(C); u0 = solve(complex(C), n, p); L = 2*N+2; F2 = -C-2*n/(1+u0*u0)
    # u(xi) with exponent V-xi^2/2:  H u' = -xi with H = p - C u - 2 n A,  A = arctan u,  (1+u^2) A' = u'
    u = [u0, 1/mp.sqrt(-F2)]; A = [mp.atan(u0), u[1]/(1+u0*u0)]; H = [mp.mpc(0), F2*u[1]]; Q = [1+u0*u0, 2*u0*u[1]]                 # Q = 1+u^2
    for k in range(2, L+1):
        a = -mp.fsum(Q[i]*(k-i)*A[k-i] for i in range(1, k))/(k*Q[0])                                                             # A_k = u_k/Q_0 + a
        s = mp.fsum(H[i]*(k-i+1)*u[k-i+1] for i in range(2, k))
        uk = (2*n*a*u[1]-s)/(F2*u[1]+k*H[1])
        u.append(uk); A.append(uk/Q[0]+a); H.append(F2*uk-2*n*a); Q.append(mp.fsum(u[i]*u[k-i] for i in range(k+1)))
    r = 1/max(abs(u[k])**(mp.mpf(1)/k) for k in range(L//2, L)); u = [x*r**k for k, x in enumerate(u)]; Q = [x*r**k for k, x in enumerate(Q)]   # xi -> r xi
    def inv(c):
        o = [1/c[0]]
        for k in range(1, L): o.append(-mp.fsum(c[i]*o[k-i] for i in range(1, k+1))/c[0])
        return o
    def power(c, e):                                                      # c^e
        o = [c[0]**e]
        for k in range(1, L): o.append(mp.fsum((e*i-(k-i))*c[i]*o[k-i] for i in range(1, k+1))/(k*c[0]))
        return o
    zi = inv([(1 if k == 0 else 0)+1j*x for k, x in enumerate(u[:L])]); wi = inv([(1 if k == 0 else 0)-1j*x for k, x in enumerate(u[:L])])
    P = [mul(power(Q, -mp.mpf(n)/2), [(k+1)*u[k+1]/r for k in range(L)], L)]                                                       # (1+u^2)^(-n/2) du/dxi
    if dens: P[0] = mul(P[0], u[:L], L)
    # Stirling: log Gamma(Mz) = ... + sum_k B_2k/(2k(2k-1)) (Mz)^(1-2k)
    z2, w2 = mul(zi, zi, L), mul(wi, wi, L); a, b = zi, wi; q = {}
    for j in range(1, N+1, 2):
        c = n*mp.bernoulli(j+1)/((j+1)*j); q[j] = [c*(x+y) for x, y in zip(a, b)]
        if j+2 <= N: a, b = mul(a, z2, L), mul(b, w2, L)
    for m in range(1, N+1):
        T = 2*(N-m)+1; t = [mp.mpc(0)]*T
        for j in range(1, m+1, 2): t = [x+j*y for x, y in zip(t, mul(q[j][:T], P[m-j][:T], T))]
        P.append([x/m for x in t])
    out = [mp.fsum(P[R-i][2*i]*mp.fac2(2*i-1)/r**(2*i) for i in range(R+1)) for R in range(N+1)]
    phi = lambda v: (1+1j*v)*mp.log(1+1j*v)+(1-1j*v)*mp.log(1-1j*v)
    return out, p*u0-C*u0*u0/2+n*phi(u0)


def borel(a, M, drop=0):
    """a_0 + int_0^oo dz e^{-M z} sum_{r>=1} a_r z^(r-1)/(r-1)!, the sum replaced by a diagonal Pade approximant"""
    N = len(a)-1-drop; b = [a[r]/mp.factorial(r-1) for r in range(1, N+1)]; s = 1/max(abs(b[k])**(mp.mpf(1)/k) for k in range(N//2, N))
    b = [x*s**k for k, x in enumerate(b)]; L = (N-1)//2; p, q = mp.pade(b[:2*L+1], L, L); T = 90/M
    f = lambda z: mp.exp(-M*z)*mp.polyval(p[::-1], z/s)/mp.polyval(q[::-1], z/s)
    return a[0]+mp.quad(f, [0]+[T*mp.mpf(2)**-k for k in range(7, -1, -1)])


def exact(C, n, M, u0, V, Th, dens=False):
    """trapezoidal rule on the line u = i y + x e^{-i arg(C)/2}, which passes the poles in the gap |y|<1"""
    rot = mp.exp(-1j*mp.arg(C)/2); y = u0.imag-u0.real*rot.imag/rot.real; y = max(min(y, mp.mpf('.6')), mp.mpf('-.6'))
    lg = lambda x: M*(Th*(1j*y+x*rot)-C*(1j*y+x*rot)**2/2)+n*(mp.loggamma(M*(1+1j*(1j*y+x*rot)))+mp.loggamma(M*(1-1j*(1j*y+x*rot)))-2*M*mp.log(M))
    low = (M*(V-2*n)).real; old = mp.mp.dps; mp.mp.dps = 25; R = 2*(Th+2*mp.pi*n)/abs(C)+3
    dg = int(35+max(0, (max(lg(R*k/200).real for k in range(-200, 201))-low)/mp.log(10))); mp.mp.dps = dg; cut = low-32*mp.log(10); e = []
    for s in (1, -1):
        a = mp.mpf(1)
        while lg(s*a).real > cut or a < R/4: a *= 1.2
        e.append(a)
    d = (1-abs(y))*rot.real; h = 2*mp.pi/(dg*mp.log(10)/d+M*abs(C)*max(e)*d)
    fac = (lambda x: 1j*y+x*rot) if dens else (lambda x: 1)
    t = [h*rot*mp.fsum(fac((k+o)*h)*mp.exp(lg((k+o)*h)) for k in range(-int(e[1]/h)-1, int(e[0]/h)+2)) for o in (mp.mpf(0), mp.mpf(1)/2)]
    mp.mp.dps = old; return (t[0]+t[1])/2, abs(t[0]/t[1]-1)


def whole(n, N, B, tau):
    C = complex(B, tau); Th = 2*mp.pi; a, V = series(C, n, Th, N, True); u0 = solve(C, n, Th); best = None
    for M in MS:
        E, err = exact(mp.mpc(C), n, M, u0, V, Th, True); b0, b1 = borel(a, M), borel(a, M, 4)
        dev = abs(E/((2*mp.pi/M)**(n+mp.mpf(1)/2)*mp.exp(M*(V-2*n))*b0)-1); acc = abs(b1/b0-1)+err
        if best is None or acc < best[1]: best = (dev, acc, M)
    dev, acc, M = best; size = abs(mp.exp(-M*V)); good = dev < 1e-3*size and dev < 100*acc
    print('  n=%d C=%.2f%+.2fi: |Im F(u_0)|/2pi=%.3f; M=%s: |Z_n/Borel sum at u_0 - 1|=%.0e (error estimate %.0e); e^{-M F(u_0)}=%.0e%s'
          % (n, B, tau, abs(V.imag)/(2*mp.pi), mp.nstr(M, 3), dev, acc, size, '' if good else '   FAIL'), flush=True)
    return good


def lower_points(n, N, q, B, tau):
    C = complex(B, tau); Th = 2*mp.pi*q; a, V = series(C, n, Th, N); u0 = solve(C, n, Th); best = None
    W = [series(C, n, abs(Th-2*mp.pi*J), 1)[1] for J in range(1, 2*q)]
    for M in (mp.mpf('1.3'), mp.mpf('1.9'), mp.mpf('3.1'), mp.mpf('5.3')):
        E, err = exact(mp.mpc(C), n, M, u0, V, Th); I0 = (2*mp.pi/M)**(n+mp.mpf(1)/2)*mp.exp(M*(V-2*n))*borel(a, M); dev = abs(E/I0-1)
        size = [abs(mp.exp(M*(w-V))) for w in W]; b = max(dev/x for x in size)
        if best is None or b < best[0]: best = (b, M, dev, size)
    b, M, dev, size = best
    print('  n=%d q=%d C=%.2f%+.2fi, M=%s: |exact/Borel sum at the saddle - 1|=%.0e; e^{M(V(p)-V)} for p=2 pi (q-J), J=1..%d: %s; all weights below %.0e%s'
          % (n, q, B, tau, mp.nstr(M, 3), dev, 2*q-1, ' '.join('%.0e' % x for x in size), b, '' if b < 1e-2 else '   FAIL'), flush=True)
    return b < 1e-2


def density(n, N, B, tau):
    C = mp.mpc(B, tau); M = mp.mpf('1.9'); g = lambda u: n*(mp.loggamma(M*(1+1j*u))+mp.loggamma(M*(1-1j*u))-2*M*mp.log(M)).real
    T = 2*12*mp.pi/abs(C)+4; f = lambda u: u*mp.exp(-M*C*u*u/2+g(u)); half = lambda w: mp.quad(lambda u: w(2*mp.pi*M*u)*f(u), [T*k/60 for k in range(61)])
    A3, A2, edge = half(lambda x: (2*mp.sinh(x))**3), half(lambda x: (2*mp.sinh(x))**2), half(lambda x: 2*mp.exp(-2*x)-2); I = {}
    for q in (3, 2, 1):
        a, V = series(complex(C), n, 2*mp.pi*q, N, True); I[q] = [(2*mp.pi/M)**(n+mp.mpf(1)/2)*mp.exp(M*(V-2*n))*borel(a, M, d) for d in (0, 4)]
    w, unc = (A3-I[3][0])/I[1][0], abs((I[3][1]-I[3][0])/I[1][0]); e, unc2 = (A2-I[2][0])/edge, abs((I[2][1]-I[2][0])/edge)
    good = abs(w+3) < 1e-4 and abs(e-1) < 1e-4
    print('  n=%d C=%.2f%+.2fi, M=%s: |pi|=3: |exact/Borel sum at the saddle with 6 pi - 1|=%.1e, coefficient of the saddle with 2 pi: %.8f%+.1ei (error estimate %.0e);'
          ' |pi|=2: |exact/Borel sum at the saddle with 4 pi - 1|=%.1e, the rest divided by the edge term: %.8f (error estimate %.0e)%s'
          % (n, B, tau, mp.nstr(M, 3), abs(A3/I[3][0]-1), w.real, w.imag, unc, abs(A2/I[2][0]-1), e.real, unc2, '' if good else '   FAIL'), flush=True)
    return good


if __name__ == '__main__':
    n, N = int(sys.argv[1]), int(sys.argv[2]); q = 1
    if sys.argv[3].startswith('q='): q = sys.argv.pop(3)[2:]; q = {'Z': 0, 'S': -1}[q] if q in 'ZS' else int(q)
    v = [float(x) for x in sys.argv[3:]]; ok = True
    for B, tau in zip(v[::2], v[1::2]):
        if q > 1: ok &= lower_points(n, N, q, B, tau); continue
        if q == 0: ok &= whole(n, N, B, tau); continue
        if q == -1: ok &= density(n, N, B, tau); continue
        C = complex(B, tau); a, V = series(C, n, 2*mp.pi, N); a1, _ = series(C, n, mp.mpf(0), N); u0 = solve(C, n, 2*mp.pi)
        want = 1 if V.imag*(1 if tau > 0 else -1) < -2*mp.pi else 0; best = None
        for M in MS:
            E, err = exact(mp.mpc(C), n, M, u0, V, 2*mp.pi); pre = (2*mp.pi/M)**(n+mp.mpf(1)/2)*mp.exp(-2*n*M)
            I0, I1 = pre*mp.exp(M*V)*borel(a, M), pre*borel(a1, M); acc = abs(borel(a, M, 4)/borel(a, M)-1)+err
            w = (E-I0)/I1*mp.exp(2j*mp.pi*M*(1 if tau > 0 else -1)); unc = acc*abs(E/I1)                      # weight of the point with N=-1 (tau>0)
            if best is None or unc < best[1]: best = (w, unc, M, abs(E/I0-1), abs(I1/E))
        w, unc, M, dev, rel = best; good = abs(w-want) < 1e-3 and unc < 1e-2; ok &= bool(good)
        print('  n=%d C=%.2f%+.2fi: Im F(u_0)/2pi=%+.3f; M=%s: |exact/Borel sum at u_0 - 1|=%.0e, one term of a point u=0: %.0e -> weight %.6f (error estimate %.0e)%s'
              % (n, B, tau, V.imag/(2*mp.pi), mp.nstr(M, 3), dev, rel, w.real, unc, '' if good else '   FAIL'), flush=True)
    print({-1: 'second exponential of the density of states:', 0: 'Z_n = Borel sum at u_0:', 1: 'weights of the points u=0:'}.get(q, 'weights of all points below the saddle:'), 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
