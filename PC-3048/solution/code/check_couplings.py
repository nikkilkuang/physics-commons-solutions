"""Independent checks of the couplings at the square-well A3 point (../data/a3_msa_d03.npz) and of Gamma for hard spheres.
usage: check_couplings.py reduced   : mu1, mu2, mu3, mu4 from the bordered static equation at fixed sum a* y (no use of the formulas of solution.md Sec. 4)
       check_couplings.py gamma     : Gamma from <L|M_Q|R> with explicit three-dimensional vectors at finite Q (no analytic derivatives), hard spheres"""
import sys, numpy as np
from mct3d import *
def reduced_eq():
    from find_a3 import reduced
    z = np.load('../data/a3_msa_d03.npz'); phi, u, d = float(z['phi']), float(z['u']), float(z['delta']); M, h = 500, 0.4; mk = lambda p, v: MCT(SquareWell(p, v, d, 'MSA'), M, h); m = mk(phi, u); f = z['f']; cr = m.critical(f)
    for smax, deg, n in ((0.02, 5, 9), (0.04, 6, 11), (0.08, 7, 13)):
        c, _ = reduced(m, f, cr, smax=smax, n=n, deg=deg); print(f'range |g|<{smax}: c0={c[0]:.1e} c1={c[1]:.1e} c2={c[2]:.1e} mu3={c[3]:.5f} mu4={c[4]:.3f}', flush=True)
    for nm, e in (('n', 1e-4), ('u', 5e-4)):
        P = [reduced(mk(phi*(1+s*e), u) if nm == 'n' else mk(phi, u*(1+s*e)), f, cr, smax=0.03)[0] for s in (1, -1)]; d_ = (P[0]-P[1])/(2*e); print(f'd/dln {nm}: dsigma={-d_[0]:.5f}  dmu1={d_[1]:.5f}  dmu2={d_[2]:.4f}', flush=True)
def gamma():
    m = MCT(SquareWell(0.51586676), 300, 0.2); sf = m.sf; f, it = m.solve_f(tol=1e-11, itmax=6000); cr = m.critical(f); q = m.q; h = m.h; S = m.S
    ev = lambda y: make_interp_spline(np.concatenate([-q[:6][::-1], q]), np.concatenate([y[:6][::-1], y]), k=5); lf, ra = ev(f), ev(cr['a']); lL = ev(cr['b']/(S*(1-f))/(q**2*h/(2*np.pi**2))); A = lambda K: sf.S(K)*(1-lf(K))/K
    def EQ(Q, nk=150, nl=150, nt=60, kmax=59.0):
        gl = lambda n: (lambda x, w: (0.5*kmax*(x+1), 0.5*kmax*w))(*leggauss(n)); k, wk = gl(nk); el, wl = gl(nl); xt, wt = leggauss(nt); tot = 0.0
        LL, T = np.meshgrid(el, xt, indexing='ij'); W = np.outer(wl*el**2, wt)*2*np.pi/(2*np.pi)**3; l = np.stack([LL*np.sqrt(1-T*T), 0*T, LL*T], -1); cl = sf.c_q(el)[:, None]*np.ones_like(T); Fl = (sf.S(el)*lf(el))[:, None]*np.ones_like(T)
        for i in range(nk):
            kk = np.array([0, 0, k[i]]); pm = np.linalg.norm(kk-l, axis=-1); Rp = np.where(pm < 59.8, sf.S(pm.ravel()).reshape(pm.shape)*(1-lf(pm))*ra(pm), 0.0); acc = 0
            for ax in range(3):
                e = np.zeros(3); e[ax] = Q/2; g = []
                for sg in (1, -1):
                    K = kk+sg*e; Kn = np.linalg.norm(K); P = K-l; Pn = np.linalg.norm(P, axis=-1); g.append(A(Kn)*((P@K)*sf.c_q(Pn.ravel()).reshape(Pn.shape)+(l@K)*cl)/Kn)
                acc = acc+np.sum(W*g[0]*g[1]*m.n*Fl*Rp)/3
            tot += wk[i]*k[i]**2/(2*np.pi**2)*lL(k[i])*acc
        return tot
    E0 = EQ(0.0); print(f"eigenvalue on the grid {cr['E']:.6f}, from three-dimensional vectors {E0:.6f}", flush=True)
    for Q in (0.05, 0.1): print(f'Q={Q}: Gamma = {(E0-EQ(Q))/Q**2:.5f}', flush=True)
    print(f'formula of solution.md Sec. 3: Gamma = {m.gradient(f, cr):.5f}')
{'reduced': reduced_eq, 'gamma': gamma}[sys.argv[1]]()
