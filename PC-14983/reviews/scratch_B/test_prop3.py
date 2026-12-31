"""Existence of T' near T (type X), exponents (3.2),(3.4), and rank of the nine gaps.
usage: python3 test_prop3.py [case]"""
import os
os.environ['OMP_NUM_THREADS']='1'
import sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from model import *
_ctx={}
def _g(w):
    m,th_of,ep,eq,guess=_ctx['a']; return gaps(m,th_of(np.array(w)),ep,eq,guess)[0]
def pmap(ws):
    import multiprocessing as mp
    with ProcessPoolExecutor(max_workers=18, mp_context=mp.get_context('fork')) as ex: return list(ex.map(_g,ws))
np.set_printoptions(precision=5, suppress=True, linewidth=170)

def solve_T(model):
    """find e_T with Delta(d,e)=0 (double eye), beta^p=beta^q=0, by shooting from the degenerate points."""
    c = model.c
    def Delta(e):
        th = np.zeros(11); th[8:] = e; f = model.field(th)
        # rescaled strip equation in (X,c): dc/dX ; start at X=x0 on the root of n_p (direction), with first-order start
        out = []
        for i in range(3):
            r = []
            for side in (0, 1):
                x0 = 1e-7 if side == 0 else 1-1e-7
                # find direction c0: zero of c'=(Q/Z^2 - c(2X-1)P/Z^2) at X=x0
                def cp(cc, X=x0):
                    Z = X*(X-1); v = f(0, np.array([X, cc*Z])); return (v[1]-cc*(2*X-1)*v[0])/Z**2
                cc = c[i]
                for _ in range(60):
                    h = 1e-6; g = cp(cc); dg = (cp(cc+h)-cp(cc-h))/(2*h); cc -= g/dg
                    if abs(g/dg) < 1e-13: break
                def rhs(X, y):
                    Z = X*(X-1); v = f(0, np.array([X, y[0]*Z])); return [(v[1]-y[0]*(2*X-1)*v[0])/Z**2/(v[0]/Z**2)/Z]
                sol = solve_ivp(rhs, (x0, 0.5), [cc], method='DOP853', rtol=1e-11, atol=1e-13)
                r.append(sol.y[0, -1])
            out.append(r[0]-r[1])
        return np.array(out)
    e = np.zeros(3)
    for it in range(20):
        D = Delta(e); J = np.zeros((3, 3)); h = 1e-5
        for k in range(3):
            de = np.zeros(3); de[k] = h; J[:, k] = (Delta(e+de)-Delta(e-de))/(2*h)
        s = np.linalg.solve(J, D); e = e-s
        if np.linalg.norm(s) < 1e-11: break
    return e, J, Delta(e)

def residues(model, th, side):
    """residues of the quadratic part at p or q of the field with beta=0"""
    f = model.field(th); z0 = np.array([0., 0.]) if side == 'p' else np.array([1., 0.])
    h = 1e-3
    def q2(u):   # quadratic part in direction u: use even part
        g = lambda s: f(0, z0+s*np.array(u))
        a = (g(h)+g(-h))/2/h**2; b = (g(2*h)+g(-2*h))/2/(2*h)**2
        return (4*a-b)/3
    q10 = q2([1, 0]); q01 = q2([0, 1]); q11 = q2([1, 1])-q10-q01
    # P2 = p20 x^2+p11 xy + p02 y^2
    P2 = [q10[0], q11[0], q01[0]]; Q2 = [q10[1], q11[1], q01[1]]
    # invariant directions y=k x : Q2(1,k)-k P2(1,k)=0
    poly = np.array([-P2[2], Q2[2]-P2[1], Q2[1]-P2[0], Q2[0]])
    ks = np.sort(np.real(np.roots(poly)))
    # residues: at direction k: radial P2(1,k), angular derivative; ratio = -(sum l)/l_i
    l = []
    for k in ks:
        rad = P2[0]+P2[1]*k+P2[2]*k*k
        ang = np.polyval(np.polyder(poly), k)
        l.append(-rad/ang)            # l_i / sum l
    ks = list(ks)
    if side == 'p': l = l[::-1]; ks = ks[::-1]      # slope at p is -c_i -> order 1,2,3 = decreasing slope
    return np.array(l), ks

def find_Tprime(model, epsp, epsq, eT, lp, lq, cp, cq, verbose=True, th0=None):
    bp, vp = local_triangle(cp, lp, 'p', epsp); bq, vq = local_triangle(cq, lq, 'q', epsq)
    # unknowns: w = (4 local + 4 local + 3) minus the two scale directions
    th = np.concatenate([bp, bq, eT]) if th0 is None else th0.copy()
    guess = {k: v.copy() for k, v in vp.items()}; guess.update({k: v+np.array([1., 0.]) for k, v in vq.items()})
    # scaled basis for the local parameters: (b ~ eps^2, a ~ eps)
    Dp = np.array([epsp**2, epsp**2, epsp, epsp]); Dq = np.array([epsq**2, epsq**2, epsq, epsq])
    # tangent of the curve of the fields (3.1) in hat coordinates: d/deps
    tp = np.array([2*bp[0], 2*bp[1], bp[2], bp[3]])/Dp; tq = np.array([2*bq[0], 2*bq[1], bq[2], bq[3]])/Dq
    def compl(t):
        U, s, Vt = np.linalg.svd(t.reshape(1, 4)); return Vt[1:].T    # 4x3 orthogonal complement
    Cp, Cq = compl(tp), compl(tq)
    def th_of(w):
        t = th.copy(); t[0:4] += Dp*(Cp@w[0:3]); t[4:8] += Dq*(Cq@w[3:6]); t[8:11] += w[6:9]; return t
    w = np.zeros(9); g, S = gaps(model, th_of(w), epsp, epsq, guess)
    if verbose: print('  initial gaps', g)
    J = None
    for it in range(12):
        h = 1e-5; _ctx['a']=(model,th_of,epsp,epsq,guess)
        ws=[w+sg*h*np.eye(9)[k] for k in range(9) for sg in (1,-1)]
        r=pmap(ws); J=np.array([(r[2*k]-r[2*k+1])/(2*h) for k in range(9)]).T
        s = np.linalg.solve(J, g);
        fac = 1.0
        w = w-fac*s; g, S = gaps(model, th_of(w), epsp, epsq, guess)
        if np.max(np.abs(g)) < 1e-9: break
    if verbose:
        print('  iterations', it+1, ' max gap', np.max(np.abs(g))); print('  w =', w)
        print('  Jacobian of the nine gaps:'); print(J); print('  singular values', np.linalg.svd(J)[1])
    return th_of(w), S, J, w, g

if __name__ == '__main__':
    case = sys.argv[1] if len(sys.argv) > 1 else 'a'
    rng = np.random.default_rng(5)
    if case == 'a': m = Model(c=(-1., 0., 1.), l=(3., 1., 4.)); epss = [(0.02, 0.02), (0.005, 0.005), (0.001, 0.001), (0.0002, 0.001)]
    if case == 'b': m = Model(c=(-1., .3, 1.5), l=(1.5, 1., 1.7)); epss = [(0.05, 0.02), (0.01, 0.02), (0.002, 0.004)]
    if case == 'c':
        m = Model(c=(-1., .3, 1.5), l=(3., 1., 4.), d=0.05, pert={'P': rng.normal(size=6)*3, 'Q': rng.normal(size=9)*3}); epss = [(0.01, 0.01), (0.003, 0.003), (0.0005, 0.001)]
    eT, JD, res = solve_T(m)
    print('e_T(d) =', eT, ' residual', res); print('dDelta/de ='); print(JD)
    th = np.zeros(11); th[8:] = eT
    lp, kp = residues(m, th, 'p'); lq, kq = residues(m, th, 'q')
    print('residues at p (normalised)', lp, 'slopes', kp); print('residues at q', lq, 'slopes', kq)
    cp = -np.array(kp); cq = np.array(kq)
    for ep, eq in epss:
        print('--- eps_p, eps_q =', ep, eq)
        L = np.sum(m.l)
        try:
            thp, S, J, w, g = find_Tprime(m, ep, eq, eT, lp*L, lq*L, cp, cq)
        except Exception as ex:
            print('  failed:', ex); continue
        lam = {k: S[k].lam for k in S}
        lim = {'I': lp[1]/lp[2], 'S1': lp[2]/lp[0], 'M': lp[0]/lp[1], 'Ip': lq[0]/lq[1], 'S2': lq[2]/lq[0], 'Mp': lq[1]/lq[2]}
        print('  exponents / limits (3.2):', {k: (round(float(lam[k]), 5), round(float(lim[k]), 5)) for k in lam})
        a = {k: np.log(lam[k]) for k in lam}
        A1 = np.log(m.l[2]**2/m.l[0]/m.l[1]); A2 = np.log(m.l[0]**2/m.l[1]/m.l[2])
        print('  a_S2+a_S1+a_M = %.5f (A_1=%.5f);  a_S2+a_S1+a_M\' = %.5f (-A_2=%.5f)' % (a['S2']+a['S1']+a['M'], A1, a['S2']+a['S1']+a['Mp'], -A2))
        for k in S: print('   ', k, S[k].z, 'lambda', S[k].lam)
