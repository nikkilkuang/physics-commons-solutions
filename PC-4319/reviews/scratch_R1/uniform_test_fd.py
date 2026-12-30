"""Referee R1: same test as uniform_test.py but with the weight conjugated into the unknown (w ~ S, the areal radius, which is comparable
to w=min(1,m+rho) and even at both ends) and with LOCAL 8th order finite differences on a uniform grid in t=log(2 rho/m).
Usage: uniform_test_fd.py nu points_per_unit_t"""
import numpy as np, sys
import uniform_test as ut
from uniform_test import background, ML, chi, Jet
import scipy.sparse as sps, scipy.sparse.linalg as spl
c1 = {1: 4/5, 2: -1/5, 3: 4/105, 4: -1/280}
c2 = {0: -205/72, 1: 8/5, 2: -1/5, 3: 8/315, 4: -1/560}
def dmat(n, h):
    """derivative matrices for functions that are EVEN about both ends (half-shifted grid)"""
    def refl(j):
        while j < 0 or j >= n:
            if j < 0: j = -1-j
            if j >= n: j = 2*n-1-j
        return j
    D1 = sps.lil_matrix((n, n)); D2 = sps.lil_matrix((n, n))
    for i in range(n):
        D2[i, i] += c2[0]/h**2
        for q in range(1, 5):
            for sgn in (1, -1):
                j = refl(i+sgn*q)
                D1[i, j] += sgn*c1[q]/h; D2[i, j] += c2[q]/h**2
    return D1.tocsr(), D2.tocsr()
def build(m, l, par, dens, nu, cosm=3.0, d_in=None):
    T = np.log(4/m); n = int(dens*T); h = T/n; t = (np.arange(n)+.5)*h
    rho, N, S = background(m, t)
    args = [N.d(q) for q in range(4)]+[S.d(q) for q in range(4)]*2+[float(l*(l+1))]
    def ev(fn):
        A = fn(*args); return np.array([[np.broadcast_to(np.asarray(A[i][j], float), (n,)) for j in range(7)] for i in range(7)]).copy()
    M0, M1, M2 = [ev(fn) for fn in ML]
    for i in range(7): M0[i, i] += cosm
    if l == 1:
        for M in (M0, M1, M2): M[3] = M[3]-M[4]
    idx = {'even': {0: [0, 1, 3], 1: [0, 1, 2, 3]}.get(l, [0, 1, 2, 3, 4]), 'odd': {1: [5]}.get(l, [5, 6])}[par]
    M0, M1, M2 = [M[np.ix_(idx, idx)] for M in (M0, M1, M2)]
    s, s_1, s_2 = S.d(0), S.d(1), S.d(2)
    # conjugation a = s^nu ahat, output fhat = s^{2-nu} f
    q1 = nu*s_1/s; q2 = nu*s_2/s+nu*(nu-1)*(s_1/s)**2
    M0 = s**2*(M0+M1*q1+M2*q2); M1 = s**2*(M1+2*M2*q1); M2 = s**2*M2
    w0 = np.pi/T
    # sigma: odd at both ends, ~ min(t,1,T-t)-like so that sigma is O(1) in the bulk
    sg = np.tanh(t)*np.tanh(T-t)/np.tanh(T); th1, th2 = np.tanh(t), np.tanh(T-t)
    ds = ((1-th1**2)*th2-th1*(1-th2**2))/np.tanh(T)
    dds = (-2*th1*(1-th1**2)*th2-2*(1-th1**2)*(1-th2**2)-2*th1*th2*(1-th2**2))/np.tanh(T)
    p = len(idx)
    Tm = np.zeros((p, p, n)); T1 = 0*Tm; T2 = 0*Tm; To = np.zeros((p, p, n))
    for a_, i in enumerate(idx):
        if i == 0:
            Tm[a_, a_] = sg**2; T1[a_, a_] = 2*sg*ds; T2[a_, a_] = 2*ds**2+2*sg*dds; Tm[a_, 1] = 1
            To[a_, a_] = 1/sg**2; To[a_, 1] = -1/sg**2
        elif i in (2, 5):
            Tm[a_, a_] = sg; T1[a_, a_] = ds; T2[a_, a_] = dds; To[a_, a_] = 1/sg
        else: Tm[a_, a_] = 1; To[a_, a_] = 1
    e = np.einsum
    A2 = e('ijn,jkn->ikn', M2, Tm); A1 = 2*e('ijn,jkn->ikn', M2, T1)+e('ijn,jkn->ikn', M1, Tm)
    A0 = e('ijn,jkn->ikn', M2, T2)+e('ijn,jkn->ikn', M1, T1)+e('ijn,jkn->ikn', M0, Tm)
    A2, A1, A0 = [e('ijn,jkn->ikn', To, A) for A in (A2, A1, A0)]
    D1, D2 = dmat(n, h)
    dg = lambda v: sps.diags(v)
    Lh = sps.bmat([[dg(A2[i, j])@D2+dg(A1[i, j])@D1+dg(A0[i, j]) for j in range(p)] for i in range(p)]).tocsc()
    blk = lambda Q: sps.bmat([[dg(Q[i, j]) for j in range(p)] for i in range(p)]).tocsc()
    return dict(t=t, h=h, rho=rho, N=N, S=S, Lh=Lh, Tm=blk(Tm), To=blk(To), p=p, n=n, m=m, l=l, idx=idx, nu=nu)
def norm(b, border=False):
    n, p, m, rho, nu = b['n'], b['p'], b['m'], b['rho'], b['nu']
    nn = n*p
    if not border:
        X = np.linalg.solve(b['Lh'].toarray(), b['To'].toarray())
        K = b['Tm']@X
        return np.abs(K).sum(1).max(), None, K
    s = b['S'].d(0)
    y = rho/m; rr = y*(1+1/(2*y))**2; f = np.maximum(1-2/rr, 0)
    Tc = np.array([2/rr**2, 2/rr**2, 2*np.sqrt(f)/rr**2, -2/rr**2])/m
    ch = chi(Jet([y/4, 0*y, 0*y, 0*y])).c[0]
    Th = (Tc*ch*s**(2-nu)).reshape(-1)
    g = np.array([1, 1, 2*b['l']*(b['l']+1), 2.]); dv = b['N'].c[0]*s**3*b['h']
    row = b['Tm'].T@((Tc*ch)*g[:, None]*dv[None, :]*s**nu).reshape(-1)
    B = np.zeros((nn+1, nn+1)); B[:nn, :nn] = b['Lh'].toarray(); B[:nn, nn] = -(b['To']@Th)
    sl = np.abs(B[:nn, nn]).max(); B[:nn, nn] /= sl; B[nn, :nn] = row/np.abs(row).max()
    R = np.zeros((nn+1, nn)); R[:nn] = b['To'].toarray()
    sol = np.linalg.solve(B, R)
    K = b['Tm']@sol[:nn]
    return np.abs(K).sum(1).max(), m**(1-nu)*np.abs(sol[nn]/sl).sum(), K
if __name__ == '__main__':
    nu = float(sys.argv[1]); dens = int(sys.argv[2])
    ms = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]
    print('nu =', nu, 'points per unit t:', dens, ' m =', ms)
    for (l, par) in [(0, 'even'), (1, 'odd'), (1, 'even'), (2, 'odd'), (2, 'even'), (3, 'odd'), (3, 'even'), (4, 'odd'), (4, 'even')]:
        out = []; outb = []; lam = []
        for m in ms:
            b = build(m, l, par, dens, nu)
            out.append(norm(b)[0])
            if (l, par) == (1, 'even'):
                q = norm(b, True); outb.append(q[0]); lam.append(q[1])
        print(f'l={l} {par:4s} weighted ||L^-1||_inf :', ' '.join('%9.3g' % z for z in out), flush=True)
        if outb:
            print('     bordered with (Theta,lambda):', ' '.join('%9.3g' % z for z in outb))
            print('     m^(1-nu)|lambda|/||f||      :', ' '.join('%9.3g' % z for z in lam), flush=True)
