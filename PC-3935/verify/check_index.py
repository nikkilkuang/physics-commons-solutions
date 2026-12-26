"""Proposition 7.5 (index formula) on the 15 numerical lens-space solutions of Section 10.4 (lens_data.json, Lambda = 1).     usage: python3 check_index.py     (about 30 s)
      int_M u l1^(2/3) [ 4 d^2 l1 + (3/4-d^2/3)|D|^2 ] dmu  =  -3 pi * int_T iota <e3,t> u l1^(2/3) dl ,        T = {l1 = l2},  l1 >= l2 >= l3 the eigenvalues of W = -E.
The solutions are T^2-symmetric, g = e^{2f}|dz|^2 + v^2 dphi^2 over a 4p-gon in the disc, so T consists of circles over isolated points q of the polygon, e3 = t = d_phi/v there, and iota
is the index at q of the line field of l1.  All derivatives (up to third order) are computed from the Zernike expansions by Taylor arithmetic; the differentiation matrices of the
solver are not used.  Both sides are divided by the length 2 pi of the phi-interval.  A layer along the sides of the polygon, where u or v tends to 0 and rounding errors are amplified, is
left out of the integral (parameter CUT; the error is of the order CUT^2).  Printed: the zeros with index, both sides, relative difference."""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import json, sys, numpy as np, multiprocessing as mp_
from lens_solver import Poly, nbas
from math import factorial
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lens_data.json')))
CUT = 1e-3
ORD = [(i, j) for i in range(4) for j in range(4-i)]                                           # Taylor coefficients in (x, y) up to order 3
def mul(a, b): return {(i, j): sum(a[(k, l)]*b[(i-k, j-l)] for k in range(i+1) for l in range(j+1)) for i, j in ORD}
def lin(a, b, s=1.): return {o: a[o]+s*b[o] for o in ORD}
def scal(a, s): return {o: a[o]*s for o in ORD}
def quad(z, c0, cx, cy, c2):                                                                  # jet of c0 + cx x + cy y + c2 |z|^2
    j = {o: np.zeros(z.shape) for o in ORD}; x, y = z.real, z.imag
    j[(0, 0)] = c0+cx*x+cy*y+c2*(x*x+y*y); j[(1, 0)] = cx+2*c2*x; j[(0, 1)] = cy+2*c2*y; j[(2, 0)] = j[(0, 2)] = np.full(z.shape, 1.*c2); return j
def jets(i, z):
    row = rows[i]; p = row['p']; X = np.array(row['X']); m = (len(X)-1)//3; P = Poly(p, row['cb'], float(X[-1])); idx = nbas(p, int(row['deg'])); rm = P.rm
    s = quad(z, -1., 0, 0, 2/rm**2); one = quad(z, 1., 0, 0, 0); zx = {o: np.zeros(z.shape, complex) for o in ORD}; zx[(0, 0)] = z/rm; zx[(1, 0)] = np.full(z.shape, 1/rm+0j); zx[(0, 1)] = np.full(z.shape, 1j/rm)
    res = [quad(z, 0., 0, 0, 0) for _ in range(3)]; zp = {o: one[o].astype(complex) for o in ORD}; kk = 0
    for k in sorted({k for k, n in idx}):
        while kk < k: zp = mul(zp, zx); kk += 1
        nn = [(n, q) for q, (k2, n) in enumerate(idx) if k2 == k]; J = [one, lin(scal(s, (k+2)/2), one, -k/2)]
        for n in range(2, max(n for n, _ in nn)+1):                                           # Jacobi polynomials P_n^{(0,k)}
            c = 2*n+k; J.append(scal(lin(lin(mul(s, scal(J[n-1], (c-1)*c*(c-2))), J[n-1], -(c-1)*k*k), J[n-2], -2.*(n-1)*(n+k-1)*c), 1/(2*n*(n+k)*(c-2))))
        for q in range(3):
            t = {o: sum(J[n][o]*X[q*m+a] for n, a in nn) for o in ORD}; pr = mul(t, zp); res[q] = {o: res[q][o]+pr[o].real for o in ORD}
    u, v, f = res
    for C in P.H: u = mul(u, quad(z, 1., -2*C.real, -2*C.imag, 1.))
    for C in P.X: v = mul(v, quad(z, 1., -2*C.real, -2*C.imag, 1.))
    g = quad(z, 1., 0, 0, -1.); g0 = g[(0, 0)]; h = scal(g, 1/g0); h[(0, 0)] = 0*g0; h2 = mul(h, h); L = lin(lin(h, h2, -.5), mul(h2, h), 1/3); L[(0, 0)] = np.log(g0/2); f = lin(f, L, -1.)      # f = log(2/(1-|z|^2)) + sum
    D = lambda j: (lambda a, b: j[(a, b)]*factorial(a)*factorial(b)); return P, D(u), D(v), D(f)
def grads(u, f):                                                                              # gradients of a = A-C and b = 2B, where Hess_h U = [[A, B], [B, C]]
    ux, uy, fx, fy = u(1, 0), u(0, 1), f(1, 0), f(0, 1)
    return ((u(3, 0)-u(1, 2)-2*(f(2, 0)*ux+fx*u(2, 0))+2*(f(1, 1)*uy+fy*u(1, 1)), u(2, 1)-u(0, 3)-2*(f(1, 1)*ux+fx*u(1, 1))+2*(f(0, 2)*uy+fy*u(0, 2))),
            (2*(u(2, 1)-f(2, 0)*uy-fx*u(1, 1)-f(1, 1)*ux-fy*u(2, 0)), 2*(u(1, 2)-f(1, 1)*uy-fx*u(0, 2)-f(0, 2)*ux-fy*u(1, 1))))
def block(i, z):                                                                              # the trace-free part (a, b) of the 2x2 block of Hess U, and its gradient
    P, u, v, f = jets(i, z); return (u(2, 0)-u(0, 2)-2*f(1, 0)*u(1, 0)+2*f(0, 1)*u(0, 1), 2*(u(1, 1)-f(1, 0)*u(0, 1)-f(0, 1)*u(1, 0)))+grads(u, f)
def density(i, z):
    P, u, v, f = jets(i, z); U, V, e2 = u(0, 0), v(0, 0), np.exp(-2*f(0, 0)); ef = np.sqrt(e2); ux, uy, vx, vy, fx, fy = u(1, 0), u(0, 1), v(1, 0), v(0, 1), f(1, 0), f(0, 1)
    A = u(2, 0)-fx*ux+fy*uy; B = u(1, 1)-fx*uy-fy*ux; C = u(0, 2)+fx*ux-fy*uy                  # Hess_h U
    W11, W22, W12, W3 = -1/3-e2*A/U, -1/3-e2*C/U, -e2*B/U, -1/3-e2*(ux*vx+uy*vy)/(U*V)         # W = -E = -(1/3) g - Hess u/u   (Lambda = 1)
    P1, Q1 = grads(u, f)
    a, b = A-C, 2*B; r2 = a*a+b*b; psi = np.arctan2(-b, -a)/2; px, py = [(a*Q1[k]-b*P1[k])/(2*r2) for k in (0, 1)]                                     # n = (cos psi, sin psi): top eigenvector
    m, r = (W11+W22)/2, np.hypot(W11-W22, 2*W12)/2; l1, mu = m+r, m-r; dl = abs(mu-W3)/(2*l1); n = np.cos(psi), np.sin(psi); t = -n[1], n[0]
    al, be = ef*(px-fy), ef*(py+fx); l2 = ef*(ux*t[0]+uy*t[1])/U; dn = ef*(vx*n[0]+vy*n[1])/V                                                          # connection form eta_12 in M, d_{e2} log u, d_n log v
    DD = (l2*t[0]+dn*n[0]-be)**2+(l2*t[1]+dn*n[1]+al)**2                                       # D = V12 - V13,  V12 = e3 x eta_12,  V13 = -(d_{e2} log u) e2 - (d_n log v) n
    return U*V*l1**(2/3)*(4*dl**2*l1+(.75-dl**2/3)*DD)/e2, l1, mu, W3, U, V
def one(i, nt=360, nr=90):
    row = rows[i]; p = row['p']; P = jets(i, np.array([0j]))[0]; Cs = np.array(P.H+P.X); g = lambda z: np.min(1+abs(z)[..., None]**2-2*(z[..., None]*np.conj(Cs)).real, axis=-1)
    xs = np.linspace(-.95, .95, 77); Z = xs[:, None]+1j*xs[None]; Z = np.where(abs(Z) < .999, Z, .999); N = np.hypot(*[q.reshape(Z.shape) for q in block(i, Z.ravel())[:2]]); N[g(Z) < .03] = np.inf
    c = N[1:-1, 1:-1]; low = np.isfinite(c) & np.all([c <= N[1+k:76+k, 1+l:76+l] for k in (-1, 0, 1) for l in (-1, 0, 1)], axis=0); w = Z[1:-1, 1:-1][low]; zs = []
    for _ in range(12):                                                                       # Newton's method from the local minima of |(a, b)| on the grid
        a, b, (ax, ay), (bx, by) = block(i, w); det = ax*by-ay*bx; st = np.where(np.hypot(a, b) > 1e-11, (a*by-b*ay)/det+1j*(b*ax-a*bx)/det, 0); w = w-st*np.minimum(1, .05/np.maximum(abs(st), 1e-300)); w = np.where(abs(w) < .97, w, .97)
    for q, e in zip(w, np.hypot(*block(i, w)[:2])):
        if e < 1e-9 and g(np.array([q]))[0] > 1e-3 and all(abs(q-c) > 1e-5 for c in zs): zs.append(q if abs(q) > 1e-6 else 0j)
    rhs = 0; info = []
    for w in zs:
        th = np.arange(401)*2*np.pi/400; a, b = block(i, w+1e-2*np.exp(1j*th))[:2]; ph = np.unwrap(np.arctan2(-b, -a)); io = (ph[-1]-ph[0])/(4*np.pi); _, l1, mu, W3, U, V = [q[0] for q in density(i, np.array([w+1e-9]))]
        assert l1 > W3+1e-3; rhs += -3*np.pi*io*U*V*l1**(2/3); info.append('%.3f(index %+.2f)' % (abs(w), io))
    off = [w for w in zs if abs(w) > 1e-3]; t = max(off, key=lambda w: w.real) if off else 0j; e = np.exp(-1j*np.angle(t)) if off else 1.; lhs = 0; bump = lambda x: np.where(x < 1, np.exp(-np.minimum(x, .999999)**4/(1-np.minimum(x, .999999)**4)), 0.)
    r0 = .5*abs(t) if off and 0j in zs else 0.                                                # partition of unity: a disc about 0 and the sector |arg z| < pi/p seen from t
    def polar(c, inside, wgt, nt, nr):
        th = (np.arange(nt)+.5)*2*np.pi/nt; lo, hi = np.zeros(nt), np.ones(nt); mob = lambda w: (w+c)/(1+np.conj(c)*w)
        for _ in range(60): mid = (lo+hi)/2; k = inside(mob(mid*np.exp(1j*th))); lo, hi = np.where(k, mid, lo), np.where(k, hi, mid)
        x, gw = np.polynomial.legendre.leggauss(nr); r = lo[:, None]*(x[None]+1)/2; w = r*np.exp(1j*th)[:, None]; z = mob(w); jac = ((1-abs(c)**2)/abs(1+np.conj(c)*w)**2)**2
        return np.sum(density(i, z.ravel())[0].reshape(z.shape)*wgt(z)*jac*r*gw[None]*lo[:, None]/2)*2*np.pi/nt
    if off:
        lhs = p*polar(t, lambda z: (g(z) > CUT) & (abs(np.angle(z*e+1e-300)) < np.pi/p), (lambda z: 1-bump(abs(z)/r0)) if r0 else (lambda z: 1.), nt, nr)
        if r0: lhs += polar(0j, lambda z: abs(z) < r0, lambda z: bump(abs(z)/r0), nt//3, nr*2//3)
    else: lhs = polar(0j, lambda z: g(z) > CUT, lambda z: 1., nt//2, nr//2)
    return i, 'p=%d kc/kb=%.4f  zeros at |z| = %s' % (p, row['ratio'], ', '.join(sorted(info))), lhs, rhs
if __name__ == '__main__':
    np.seterr(invalid='ignore', divide='ignore', over='ignore'); ok = True
    with mp_.Pool(2) as pool:
        for i, txt, l, r in pool.imap(one, range(len(rows)), chunksize=1):
            good = r != 0 and abs(l/r-1) < 1e-5; ok &= good; print(txt+'\n      left side %.7f   right side %.7f   relative difference %.1e' % (l, r, l/r-1), 'PASS' if good else 'FAIL', flush=True)
    print('ALL PASS' if ok else 'SOME FAILED')
