"""Computer-assisted part of Section 4 of solution.md (Propositions 4.5 and 4.6).  All decisions are made with Arb ball arithmetic.

On every cell [omega_a, omega_b] of the mesh in centers.json the program proves
  (C)  the contraction criterion (4.7) for H(x; omega) = 0 about the centre xbar(t) = (1-t) xbar_a + t xbar_b, where omega = omega_a + t d;
  (D)  omega tau'(omega) > tau(omega), that is alpha'(omega) < 0, from the bound (4.10) for dx/domega;
  (S)  tau > 0 and s > 0; on the last cell, which ends at pi/2, the statements of paragraph (vii) instead of s > 0.
At omega_0 = 0.885 it proves alpha(omega_0) > 3 and x(-alpha) + alpha < 0.0495 for the orbit in the time alpha t.

What a reader has to compare with the text: H with (4.2), DH with (4.4), the weights with (4.3), and in cell() the parts (i) to (vii) with the
paragraphs of the same names in Section 4.4.  Every test goes through need(), which raises an exception unless the test is certainly true.  The
centres and the approximate inverses are proposals of floating-point arithmetic; they need no trust.

usage: python3 certify_curve.py ../data/centers.json [processes [first stop [output.json]]]         (cells first, ..., stop-1 only, if given)"""
import json, random, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from flint import arb, acb, acb_mat, acb_series, ctx

ctx.prec, ctx.cap = 80, 3                                    # power series carry the orders 0, 1, 2
W_TAU, W_S = arb(16), arb(8)
half, zero, I = arb(1)/2, acb(0), acb(0, 1)

def need(ok, what):
    if ok is not True: raise ArithmeticError('NOT VERIFIED: '+what)
def up(x): return arb(x.upper())                             # exact upper end point of a ball
def largest(balls):                                          # exact upper bound for the maximum of nonnegative quantities
    r = arb(0)
    for x in balls: r = up(arb.max(r, up(x)))
    return r
def total(balls): return sum(balls, arb(0))

# A point x = (tau, s, z): z is a dictionary {k: z_k}, 0 < |k| <= n, with z[1] = z[-1] = 1.  Vectors are dictionaries {coordinate: value}; the
# coordinates of X are 'tau', 's' and the integers k with |k| >= 2, those of Y the integers k != 0.  The norm of Y is the sum of the absolute values.
def w(c): return W_TAU if c == 'tau' else W_S if c == 's' else abs(c)             # weights of X, (4.3)
def both_odd(j, l): return j % 2 == 1 and l % 2 == 1         # correct for negative numbers too: Python's % 2 is 0 or 1
def e(omega, k): return (-I*k*omega).exp()
def derivative(v, i):                                        # i-th derivative (i = 0, 1, 2) of the entries of a vector; an entry without the variable is an acb
    return {k: [1, 1, 2][i]*acb(c[i]) if isinstance(c, acb_series) else c if i == 0 else zero for k, c in v.items()}

def H(x, omega, kmax):
    """(4.2) for 0 < |k| <= kmax; the entries of x and omega are balls or power series"""
    tau, s, z = x; ph = {k: e(omega, k) for k in range(-kmax, kmax+1)}; p = {j: ph[j]*z[j] for j in z}; h = {}
    for k in range(-kmax, kmax+1):
        if k == 0: continue
        pairs = [(j, k-j) for j in z if k-j in z]
        odd = sum((p[j]*z[l] for j, l in pairs if both_odd(j, l)), zero); rest = sum((p[j]*z[l] for j, l in pairs if not both_odd(j, l)), zero)
        h[k] = (I*k*tau+ph[k])*z.get(k, zero)+odd+s*rest
    return h

def DH(x, omega, columns):
    """(4.4): the given columns of D_x H as dictionaries {k: entry}; entries that are not listed are 0"""
    tau, s, z = x; n = max(z); top = max([2*n]+[abs(c)+n for c in columns if c not in ('tau', 's')])
    ph = {k: e(omega, k) for k in range(-top, top+1)}; D = {}
    for c in columns:
        if c == 'tau': D[c] = {k: I*k*z[k] for k in z}
        elif c == 's': D[c] = {k: sum((ph[j]*z[j]*z[k-j] for j in z if k-j in z and not both_odd(j, k-j)), zero) for k in range(-2*n, 2*n+1) if k != 0}
        else:
            D[c] = {c+l: (1 if both_odd(c, l) else s)*(ph[c]+ph[l])*z[l] for l in z if c+l != 0}
            D[c][c] = I*c*tau+ph[c]                          # l = 0 does not occur in z
    return D

def approximate_inverse(D, N):
    """A_N as an exact dyadic matrix.  Rows 'tau', 's', j (2 <= |j| <= N), columns k (0 < |k| <= N).  numpy only proposes it."""
    rows = ['tau', 's']+[j for j in range(-N, N+1) if abs(j) >= 2]; ks = [k for k in range(-N, N+1) if k != 0]; at = {k: i for i, k in enumerate(ks)}
    D_N = np.zeros((2*N, 2*N), complex)
    for col, c in enumerate(rows):
        mirrored = c not in ('tau', 's') and c < 0           # the column -j is the mirror image of the column j
        for k, v in D[-c if mirrored else c].items():
            if abs(k) <= N: v = complex(v.real.mid(), v.imag.mid()); D_N[at[-k if mirrored else k], col] = v.conjugate() if mirrored else v
    A = np.linalg.inv(D_N)
    def mirror(B): C = B.conj()[:, ::-1]; return np.vstack([C[:2], C[2:][::-1]])
    A = (A+mirror(A))/2; need(np.array_equal(A, mirror(A)), 'A commutes with the mirror symmetry')
    return acb_mat(2*N, 2*N, [acb(v.real, v.imag) for v in A.ravel()]), rows, ks

def load(path):
    data = json.load(open(path)); nodes = []; h = float.fromhex
    for c in data['nodes']:
        z = {k: acb(h(u), h(v)) for k, (u, v) in enumerate(c['z'], 1)}; need(z[1] == 1, 'z_1 = 1')
        nodes.append((arb.pi()/2 if c['omega'] == 'pi/2' else arb(h(c['omega'])), arb(h(c['tau'])), arb(h(c['s'])), {**z, **{-k: z[k].conjugate() for k in z}}))
    return nodes, data['N']

def cell(node_a, node_b, N, last=False, seed=0):
    """(C), (D), (S) on one cell.  node_a is node_b is allowed: then only (C) and tau > 0 are proved, at this one frequency."""
    (om_a, tau_a, s_a, z_a), (om_b, tau_b, s_b, z_b) = node_a, node_b; point = node_a is node_b
    n = max(max(z_a), max(z_b)); J = N+n; d = om_b-om_a; need(N >= n >= 2 and om_a > 0 and (point or d > 0), 'cutoffs or mesh')
    z_a, z_b = ({k: z.get(k, zero) for k in range(-n, n+1) if k != 0} for z in (z_a, z_b)); dtau, ds, dz = tau_b-tau_a, s_b-s_a, {k: z_b[k]-z_a[k] for k in z_a}
    centre = lambda t: (tau_a+t*dtau, s_a+t*ds, {k: z_a[k]+t*dz[k] for k in z_a}); omega = lambda t: om_a+t*d
    unit = arb(half, half); at = lambda t: acb_series([t, 1])        # a ball that contains [0, 1]; the variable t as a power series about t

    # the operator A and a bound M for its norm
    cols = ['tau', 's']+list(range(2, J+1)); D_mid = DH(centre(half), omega(half), cols); test_DH(D_mid, centre(half), omega(half), n, N, seed)
    A_N, rows, ks = approximate_inverse(D_mid, N); tau_m = centre(half)[0]; need(tau_m > 0, 'tau_m > 0')
    def times_A(vectors):
        low = A_N*acb_mat(2*N, len(vectors), [v.get(k, zero) for k in ks for v in vectors]); images = []
        for i, v in enumerate(vectors):
            image = {c: low[r, i] for r, c in enumerate(rows)}; image.update({k: v[k]/(I*k*tau_m) for k in v if abs(k) > N}); images.append(image)
        return images
    norm = lambda v: total(w(c)*abs(v[c]) for c in v)                                        # norm of X
    M = largest([1/tau_m]+[total(w(c)*abs(A_N[r, i]) for r, c in enumerate(rows)) for i in range(len(ks))])

    # (i) the residual h(t) = H(xbar(t); omega(t)):  |A h(t)| <= Y0
    h = lambda t: H(centre(at(t)), omega(at(t)), 2*n)
    at_a, at_b, first, second = [norm(v) for v in times_A([derivative(h(arb(0)), 0), derivative(h(arb(1)), 0), derivative(h(half), 1), derivative(h(unit), 2)])]
    Y0 = up(largest([at_a, at_b])+second/8)
    # (ii) the columns tau, s and 2 <= j <= J of I - A DH: defect at t = 1/2 and variation along the cell
    D_all = DH(centre(at(unit)), omega(at(unit)), cols)
    defect = times_A([D_mid[c] for c in cols]); drift = times_A([derivative(D_all[c], 1) for c in cols]); column = []
    for c, u, v in zip(cols, defect, drift): u[c] -= 1; column.append((norm(u)+norm(v)/2)/w(c))
    # (iii) all columns |j| > J
    zeta0, zeta1 = (largest([total(f(k)*abs(v) for k, v in z.items()) for z in (z_a, z_b)]) for f in (lambda k: 1, abs)); S = largest([abs(s_a), abs(s_b)])
    Z0 = largest(column+[(abs(dtau)/2+(1+2*zeta0)/(J+1))/tau_m]); need(Z0 < 1, 'Z_0 < 1')
    # (iv) Lipschitz constant of D_x H, criterion (4.7)
    K = lambda E: largest([half, (zeta0+E/4)/W_S])
    E = up(arb(5)/4*Y0/(1-Z0)); Z = up(Z0+M*K(E)*E); need(Z < 1 and Y0+Z*E < E, 'criterion (4.7)'); need(S+E/W_S <= 1, '|s| <= 1')
    # (v) signs; all expressions are affine in t
    e_tau, e_s = E/W_TAU, E/W_S; need(tau_a-e_tau > 0 and tau_b-e_tau > 0, 'tau > 0'); result = dict(n=n, N=N, E=float(E), Y0=float(Y0), Z0=float(Z0), Z=float(Z), M=float(M))
    if point: return result, E
    if not last: need(s_a-e_s > 0 and s_b-e_s > 0, 's > 0')
    # (vi) the derivative dx/domega differs from the slope vbar of the centre by at most rho, (4.10); test (4.11)
    vtau, vs, V0, V1 = abs(dtau)/d, abs(ds)/d, total(abs(v) for v in dz.values())/d, total(abs(k)*abs(v) for k, v in dz.items())/d
    R = E*largest([V1/W_TAU, 1+zeta0+zeta1/2+E/2+vtau+V0+vs*(zeta0+E/4), (zeta0*zeta1+2*V0*zeta0)/W_S])
    rho = up(((first+second/2)/d+M*R)/(1-Z)); slope = dtau/d
    need(om_a*(slope-rho/W_TAU) > tau_a+e_tau and om_b*(slope-rho/W_TAU) > tau_b+e_tau, "omega tau' > tau")
    ball = lambda c, r: c+arb(0, up(r)); T, T1, om = ball(tau_a.union(tau_b), e_tau), ball(slope, rho/W_TAU), om_a.union(om_b); da = (T-om*T1)/T**2       # for the tables only
    result.update(rho=float(rho), dalpha=[float(da.lower()), float(da.upper())], alpha=[float((om/T).lower()), float((om/T).upper())])
    # (vii) the last cell
    if last:
        exact = {2: acb(2, -1)/5, -2: acb(2, 1)/5}           # (4.6): tau = 1, s = 0, z_2 and z_-2
        need(W_TAU*abs(tau_b-1)+W_S*abs(s_b)+total(abs(k)*abs(z_b[k]-exact.get(k, zero)) for k in z_b if abs(k) >= 2) < E, '(4.6) lies in the ball')
        z, om = centre(unit)[2], omega(unit); Q = sum((e(om, j)*z[j]*z[1-j] for j in z if 1-j in z), zero); r = up(E*zeta0+E*E/4); Q += acb(arb(0, r), arb(0, r))
        need(Q.real < 0, 'Re Q < 0'); result.update(Q=[str(Q.real), str(Q.imag)])
    return result, E

def test_DH(D, x, omega, n, N, seed):
    """Test of the program, not a step of the proof: DH(x)v against the power series of H(x + eps v) for one random symmetric v with |k| <= N."""
    rnd = random.Random(seed); r = lambda: arb(rnd.randrange(-2**20, 2**20))/2**20; eps = acb_series([0, 1])
    v = {'tau': r(), 's': r(), **{j: acb(r(), r()) for j in range(2, N+1)}}; v.update({-j: v[j].conjugate() for j in range(2, N+1)})
    g = H((x[0]+eps*v['tau'], x[1]+eps*v['s'], {k: x[2].get(k, zero)+eps*v.get(k, zero) for k in range(-N, N+1) if k != 0}), omega, N+n)
    for k in g:
        t = sum((D[c].get(k, zero)*v[c] for c in ('tau', 's')), zero)+sum((D[j].get(k, zero)*v[j]+D[j].get(-k, zero).conjugate()*v[-j] for j in range(2, N+1)), zero)
        need((g[k][1]-t).contains(0) and abs(g[k][1]-t) < arb(2)**-30, 'DH against the derivative of H')

def junction(nodes, N):
    """Proposition 4.6: the orbit at omega_0 = 0.885.  (C) at this one frequency gives a small ball about the same centre as that of the first cell."""
    om, tau, s, z = nodes[0]; result, E = cell(nodes[0], nodes[0], N[0]); box = lambda c, r: c+arb(0, up(r))
    a, s_box = om/box(tau, E/W_TAU), box(s, E/W_S); need(a > 3 and s_box > 0 and s_box < 1, 'alpha(omega_0) > 3')
    def y(theta):                                            # encloses y(theta), (4.1), for every x in the ball: the sum of |z_k - zbar_k| is at most E/2
        part = lambda q: sum((v*(I*k*theta).exp() for k, v in z.items() if k % 2 == q), zero).real
        return box(s_box.sqrt()*part(1)+s_box*part(0), E/2)
    grid = [2*np.pi*i/2000 for i in range(2001)]; f = [float(y(arb(t)).mid()) for t in grid]; i = [i for i in range(2000) if f[i] < 0 <= f[i+1]][0]; lo, hi = grid[i], grid[i+1]
    while hi-lo > 2.0**-30: m = (lo+hi)/2; lo, hi = (m, hi) if float(y(arb(m)).mid()) < 0 else (lo, m)      # a proposal for the enclosure of the upward zero
    lo, hi = lo-2.0**-28, hi+2.0**-28; need(y(arb(lo)) < 0 and y(arb(hi)) > 0, 'upward zero')
    v = 1+y(arb(lo).union(arb(hi))-om); need(v > 0, '1 + y > 0'); h = a+v.log(); need(h > 0 and h < arb(495)/10000, 'x(-a) + a < 0.0495')
    return 'alpha(omega_0) = %s, E = %.1e, upward zero in [%.9f, %.9f], x(-a)+a = %s < 0.0495' % (a.str(12), float(E), lo, hi, h.str(6))

def job(arg):
    path, i = arg; nodes, N = load(path)
    try: return dict(cell=i, **cell(nodes[i], nodes[i+1], N[i], last=(i == len(N)-1), seed=i)[0])
    except ArithmeticError as error: return dict(cell=i, failed=str(error))

if __name__ == '__main__':
    path = sys.argv[1]; processes = int(sys.argv[2]) if len(sys.argv) > 2 else 8; nodes, N = load(path); cells = len(N)
    need(len(nodes) == cells+1 and nodes[0][0] == arb(0.885) and nodes[-1][0].contains(arb.pi()/2), 'mesh from the double 0.885 to pi/2')
    first, stop = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, cells); need(0 <= first < stop <= cells, 'range of cells')
    if first == 0: print('JUNCTION VERIFIED:', junction(nodes, N), flush=True)
    with ProcessPoolExecutor(processes) as pool: results = list(pool.map(job, [(path, i) for i in range(first, stop)]))
    bad = [r for r in results if 'failed' in r]
    if bad: print('NOT VERIFIED: %d of %d cells failed' % (len(bad), len(results))); [print(r) for r in bad[:10]]; sys.exit(1)
    top = lambda q: max(r[q] for r in results)
    print(('ALL %d CELLS VERIFIED on [0.885, pi/2]' if (first, stop) == (0, cells) else 'only the cells %d to %d of the mesh' % (first, stop-1)+' (%d) verified') % len(results)
          + ": max Z = %.4f, max E = %.2e, max |A| = %.1f, max rho = %.3f, alpha'(omega) in [%.3f, %.3f]" % (
              top('Z'), top('E'), top('M'), top('rho'), min(r['dalpha'][0] for r in results), max(r['dalpha'][1] for r in results)))
    if len(sys.argv) > 5: json.dump(results, open(sys.argv[5], 'w'), indent=0)
