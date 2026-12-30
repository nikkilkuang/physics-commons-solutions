"""Referee R1: direct test of the uniform estimate of Prop 6.1 in the exactly solvable-by-modes case of ONE centred hole
(q=0, c=0, R=0, so mu=m, A=B=1), full glued metric (5.4) with r1=m^{1/2}, both horizons, full operator L (3.2) with the 3k term.
t = log(2|x|/m) in [0,T], T=log(4/m); regular tensors = even functions of t about both ends (inversion symmetry of isotropic coordinates),
so a cosine collocation is spectrally accurate.
Output: sup-norm operator norm of  w^{-nu} L^{-1} w^{nu-2}  for each mode; for l=1 even also with the bordered system (Theta, lambda)."""
import numpy as np, sympy as sp, pickle, sys
D = pickle.load(open('reviews/scratch_R1/radial_op.pkl', 'rb'))
syms, Ls = D['syms'], D['ell']
ML = [sp.lambdify(syms+[Ls], [[m[i, j] for j in range(7)] for i in range(7)], 'numpy') for m in D['L']]
COSM = 3.0
class Jet:
    """Taylor coefficients c[q]=F^(q)/q!, q<=3"""
    def __init__(s, c): s.c = [np.asarray(z, float) for z in c]
    @staticmethod
    def const(v, like): return Jet([np.full_like(like, v), 0*like, 0*like, 0*like])
    def __add__(a, b): b = b if isinstance(b, Jet) else Jet.const(b, a.c[0]); return Jet([x+y for x, y in zip(a.c, b.c)])
    __radd__ = __add__
    def __neg__(a): return Jet([-x for x in a.c])
    def __sub__(a, b): return a+(-b if isinstance(b, Jet) else -b)
    def __rsub__(a, b): return (-a)+b
    def __mul__(a, b):
        if not isinstance(b, Jet): return Jet([b*x for x in a.c])
        return Jet([sum(a.c[i]*b.c[q-i] for i in range(q+1)) for q in range(4)])
    __rmul__ = __mul__
    def inv(a):
        o = [1/a.c[0]]
        for q in range(1, 4): o.append(-sum(a.c[i]*o[q-i] for i in range(1, q+1))/a.c[0])
        return Jet(o)
    def __truediv__(a, b): return a*(b.inv() if isinstance(b, Jet) else 1/b)
    def __rtruediv__(a, b): return a.inv()*b
    def exp(a):
        o = [np.exp(a.c[0])]
        for q in range(1, 4): o.append(sum(i*a.c[i]*o[q-i] for i in range(1, q+1))/q)
        return Jet(o)
    def sqrt(a):
        o = [np.sqrt(a.c[0])]
        for q in range(1, 4): o.append((a.c[q]-sum(o[i]*o[q-i] for i in range(1, q)))/(2*o[0]))
        return Jet(o)
    def d(a, q): return a.c[q]*[1, 1, 2, 6][q]
def chi(z):
    """smooth cut-off: 1 for z<=1, 0 for z>=2"""
    v = z.c[0]; out = [np.where(v <= 1, 1., 0.)]+[0*v]*3
    mask = (v > 1.02) & (v < 1.98)
    lo = (v > 1) & (v <= 1.02); hi = (v < 2) & (v >= 1.98)
    zz = Jet([c[mask] for c in z.c])
    h1 = (-1.0*(2-zz).inv()).exp(); h2 = (-1.0*(zz-1).inv()).exp()
    r_ = h1/(h1+h2)
    out = [o.copy() for o in out]
    for q in range(4): out[q][mask] = r_.c[q]
    out[0][lo] = 1.; out[0][hi] = 0.
    return Jet(out)
def background(m, t):
    rho = Jet([m/2*np.exp(t)*k for k in (1, 1, 1/2, 1/6)])
    H = 0.5/rho; Phi = 1+rho*rho/4; N0 = (1-rho*rho/4)/Phi
    r1 = np.sqrt(m)
    ca = chi(rho/r1); c0 = chi(2*rho)
    Nin = (1-m*H)/(1+m*H); Uin = (1+m*H)*(1+m*H)
    psi = 1+m*c0*H; phi = 1-m*c0*H
    Nout2 = (N0*phi/psi)*(N0*phi/psi); Uout2 = (psi*psi*psi*psi)/(Phi*Phi)
    N2 = ca*(Nin*Nin)+(1-ca)*Nout2; U2 = ca*(Uin*Uin)+(1-ca)*Uout2
    N = N2.sqrt(); S = U2.sqrt()*rho
    return rho.c[0], N, S
def build(m, l, par, n):
    T = np.log(4/m); t = (np.arange(n)+.5)*T/n
    rho, N, S = background(m, t)
    args = [N.d(q) for q in range(4)]+[S.d(q) for q in range(4)]*2+[float(l*(l+1))]
    def ev(fn):
        A = fn(*args); return np.array([[np.broadcast_to(np.asarray(A[i][j], float), (n,)) for j in range(7)] for i in range(7)])
    M0, M1, M2 = [ev(fn) for fn in ML]
    for i_ in range(7): M0[i_, i_] = M0[i_, i_]+COSM      # the term +3k of (3.2)
    if l == 1:
        for M in (M0, M1, M2): M[3] = M[3]-M[4]
    idx = {'even': {0: [0, 1, 3], 1: [0, 1, 2, 3]}.get(l, [0, 1, 2, 3, 4]), 'odd': {1: [5]}.get(l, [5, 6])}[par]
    M0, M1, M2 = [M[np.ix_(idx, idx)] for M in (M0, M1, M2)]
    k = np.arange(n); w0 = np.pi/T
    C = np.cos(np.outer(t, k)*w0); Ci = np.linalg.inv(C)
    D1 = (-np.sin(np.outer(t, k)*w0)*(k*w0))@Ci; D2 = (-np.cos(np.outer(t, k)*w0)*(k*w0)**2)@Ci
    sg, s1, s2 = np.sin(w0*t), w0*np.cos(w0*t), -w0**2*np.sin(w0*t)
    p = len(idx); Id = np.eye(p)
    # a = Tm y ; a1 = a2 + sigma^2 c ; odd comps = sigma*e
    Tm = np.zeros((p, p, n)); T1 = 0*Tm; T2 = 0*Tm; To = np.zeros((p, p, n))
    for a_, i in enumerate(idx):
        if i == 0:
            Tm[a_, a_] = sg**2; T1[a_, a_] = 2*sg*s1; T2[a_, a_] = 2*s1**2+2*sg*s2; Tm[a_, 1] = 1
            To[a_, a_] = 1/sg**2; To[a_, 1] = -1/sg**2
        elif i in (2, 5):
            Tm[a_, a_] = sg; T1[a_, a_] = s1; T2[a_, a_] = s2; To[a_, a_] = 1/sg
        else: Tm[a_, a_] = 1; To[a_, a_] = 1
    e = np.einsum
    A2 = e('ijn,jkn->ikn', M2, Tm); A1 = 2*e('ijn,jkn->ikn', M2, T1)+e('ijn,jkn->ikn', M1, Tm)
    A0 = e('ijn,jkn->ikn', M2, T2)+e('ijn,jkn->ikn', M1, T1)+e('ijn,jkn->ikn', M0, Tm)
    A2, A1, A0 = [e('ijn,jkn->ikn', To, A) for A in (A2, A1, A0)]
    Lh = np.zeros((p*n, p*n))
    for i in range(p):
        for j in range(p):
            Lh[i*n:(i+1)*n, j*n:(j+1)*n] = A2[i, j][:, None]*D2+A1[i, j][:, None]*D1+np.diag(A0[i, j])
    blk = lambda Q: np.block([[np.diag(Q[i, j]) for j in range(p)] for i in range(p)])
    return dict(t=t, rho=rho, N=N, S=S, Lh=Lh, Tm=blk(Tm), To=blk(To), p=p, n=n, m=m, l=l, idx=idx, T=T)
def norm(b, nu, border=False):
    n, p, m, rho = b['n'], b['p'], b['m'], b['rho']
    w = np.minimum(1, m+rho); W = np.tile(w, p)
    if not border:
        # w commutes with Tm, To (block diagonal in the grid index): equilibrate first, then invert
        Ls = (W**(2-nu))[:, None]*b['Lh']*(W**nu)[None, :]
        K = b['Tm']@np.linalg.solve(Ls, b['To'])
        return np.abs(K).sum(1).max(), None
    # l=1 even : Theta
    y = rho/m; rr = y*(1+1/(2*y))**2; f = 1-2/rr
    Mst = m
    Tcomp = np.array([2/rr**2, 2/rr**2, 2*np.sqrt(np.maximum(f, 0))/rr**2, -2/rr**2])/Mst
    ch = chi(Jet([y/4, 0*y, 0*y, 0*y])).c[0]
    Th = (Tcomp*ch).reshape(-1)
    g = np.array([1, 1, 2*b['l']*(b['l']+1), 2.])           # inner product weights int over S^2
    dv = b['N'].c[0]*b['S'].c[0]**3*b['T']/n
    row = ((Tcomp*ch)*g[:, None]*dv[None, :]).reshape(-1)@b['Tm']
    nn = p*n
    B = np.zeros((nn+1, nn+1)); B[:nn, :nn] = (W**(2-nu))[:, None]*b['Lh']*(W**nu)[None, :]
    B[:nn, nn] = -(W**(2-nu))*(b['To']@Th); B[nn, :nn] = row*W**nu
    sc = np.abs(row).max(); B[nn] /= sc
    sl = np.abs(B[:nn, nn]).max(); B[:nn, nn] /= sl
    R = np.zeros((nn+1, nn)); R[:nn] = b['To']
    sol = np.linalg.solve(B, R)
    K = b['Tm']@sol[:nn]
    lam = sol[nn]/sl
    return np.abs(K).sum(1).max(), m**(1-nu)*np.abs(lam).sum()
if __name__ == '__main__':
    nu = float(sys.argv[1]) if len(sys.argv) > 1 else -0.1
    dens = int(sys.argv[2]) if len(sys.argv) > 2 else 22
    ms = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]
    print('nu =', nu, ' columns: m =', ms)
    for (l, par) in [(0, 'even'), (1, 'odd'), (1, 'even'), (2, 'odd'), (2, 'even'), (3, 'odd'), (3, 'even'), (4, 'odd'), (4, 'even')]:
        out = []; outb = []; lam = []
        for m in ms:
            n = int(dens*np.log(4/m)); b = build(m, l, par, n)
            out.append(norm(b, nu)[0])
            if (l, par) == (1, 'even'):
                q = norm(b, nu, True); outb.append(q[0]); lam.append(q[1])
        print(f'l={l} {par:4s} ||w^-nu L^-1 w^(nu-2)||_inf :', ' '.join('%9.3g' % z for z in out), flush=True)
        if outb:
            print('          with (Theta,lambda), <u,Theta>=0  :', ' '.join('%9.3g' % z for z in outb))
            print('          m^(1-nu)|lambda| / ||f||          :', ' '.join('%9.3g' % z for z in lam), flush=True)
