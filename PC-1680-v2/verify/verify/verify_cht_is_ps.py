"""Exact check: the CHT metric at l = 2m/(1+m^2), m = u, n = u t (t = w^2), varkappa = 1 is the PS metric used for the seeds (k = 1).
Compared in the field Q(x,y,u,w): meridional factor, G_tt, G_phiphi, G_psipsi, G_phipsi, G_tphi, G_tpsi (the last three through
the squares of the ratios; signs at one numerical point).   Run: python3 verify_cht_is_ps.py"""
import os, pickle, time, sympy as sp
from sympy import ZZ
from sympy.polys.fields import field
import cht_metric as C, ps_metric as Q
t0 = time.time(); K, X, Y, U, W = field("x,y,u,w", ZZ)
A = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_gram.pkl"), "rb"))
M, N, L = U, U*W**2, 2*U/(1+U**2)
ev = lambda e: eval(str(sp.together(e)), {'x': X, 'y': Y, 'm': M, 'n': N, 'l': L, 'u': U, 'w': W})
S2 = (1-U**2)*(1-U**2*W**4)                                     # s^2
h1, h2 = ev(C.Hf(C.x, C.y)), ev(C.Hf(C.y, C.x)); q1, q2 = ev(Q.Hf(Q.x, Q.y)), ev(Q.Hf(Q.y, Q.x))
rep = lambda nm, ok: (print("  %-28s %s (%.1f s)" % (nm, ok, time.time()-t0), flush=True), None)[1] if ok else (_ for _ in ()).throw(AssertionError(nm))
rep("G_tt", h1*q2 == h2*q1)
nuf = (1-ev(Q.nu))**2; D = q1*(X-Y)**2*nuf; den = ev(Q.den_phi); lam = ev(Q.lam)
rep("Lambda", ev(C.Lampref)*h1*nuf == 2*q1)
R1, R2, R3, r12 = ev(C.R1sq), ev(C.R2sq), ev(C.R3sq), ev(C.r12)
gtp = (M+N)*(1+Y)*ev(C.o_ring)/h1; gts = (M+N)*(1-X**2)*Y/h1            # / r1 , / r2
rep("G_tphi^2", gtp**2*R1 == (2*lam*ev(Q.o_phi)/den/q1)**2*S2); rep("G_tpsi^2", gts**2*R2 == (2*lam*ev(Q.o_psi)/q1)**2*S2)
fp = 2/(M*N*(1-M*N)*ev(C.Ph)*(X-Y)**2)
rep("G_phiphi", -((M+N)**2*R1*(1+Y)**2*ev(C.o_ring)**2/h2+fp*ev(C.Fnum(C.x, C.y))*h1/h2)/h1 == ev(A['Aphph'])/(D*den**2))
rep("G_psipsi", -((M+N)**2*R2*(1-X**2)**2*Y**2/h2-fp*ev(C.Fnum(C.y, C.x))*h1/h2)/h1 == ev(A['Apsps'])/D)
gps = -((M+N)**2*r12*(1+Y)*ev(C.o_ring)*(1-X**2)*Y/h2+2*(M+N)*(1-X**2)*(1-Y**2)*ev(C.jj)/((1-M*N)*ev(C.Ph)*(X-Y))*h1/h2)/h1
rep("G_phipsi^2", gps**2*R3 == (ev(A['Aphps'])/(D*den))**2)
pt = {C.x: 0.2, C.y: -1.8, C.m: 0.27, C.n: 0.27*0.81, C.l: 2*0.27/(1+0.27**2)}; pq = {Q.x: 0.2, Q.y: -1.8, Q.u: 0.27, Q.w: 0.9}
num = lambda z: float(z.numer.as_expr().subs({'x': .2, 'y': -1.8, 'u': .27, 'w': .9})/z.denom.as_expr().subs({'x': .2, 'y': -1.8, 'u': .27, 'w': .9}))
sg = [(num(gtp), num(2*lam*ev(Q.o_phi)/den/q1)), (num(gts), num(2*lam*ev(Q.o_psi)/q1)), (num(gps), num(ev(A['Aphps'])/(D*den)))]
print("  signs of G_tphi, G_tpsi, G_phipsi agree at the test point:", all((a > 0) == (b > 0) for a, b in sg)); assert all((a > 0) == (b > 0) for a, b in sg)
print("CHT at the balance condition = PS seed, all components.  %.1f s" % (time.time()-t0))
