"""Mass formula (2.8) with (11.4) when a critical point of rho_bar lies EXACTLY ON THE INTERFACE (B3, item 5); numerical support, not part of a proof.

Surface: the half plane {rho > 0} minus the disc {|Z - 41/40| < 9/40}.  The circle is a circle of the axis, there is no Sigma, so O-hat is an annulus,
and there is exactly one critical point, of order 1.  Coordinates omega = (Z-1)/(Z+1) = exp(S + i phi), -log 9 < S < 0; infinity is omega = 1.
Data as in check_mass_formula_annulus.py: q = e^{2v}|dZ|^2, b = e^v b0, |db| = 1 on the axis, mass m = 3/10. (See the note there on the regularity at the circle.)
f = T sin(pi (phi-p1)/(p2-p1)) s(S) (1 + 2/5 sin phi) for p1 < phi < p2, f = 0 outside, N = 1.  The interface {phi = p1} u {phi = p2} plays the role of
dB_R (the statement is local): f vanishes on it, its normal derivative does not, so qbar and the mean curvature jump.  p1 is tuned so that the
critical point lies on {phi = p1}.  Spectral elements with edges on the interface; all terms of the formula are computed separately:
   16 pi m = I1 + I2 + 2P + J,   I1 = int e^U Rbar dV,  I2 = 2 int |grad U|^2 dx,  2P = 8 pi^2 rho_bar(x_1),  J = 2 oint e^U (H_in - H_out) dA.
For comparison p1 is also moved by +-0.1, so that the critical point is in the core or outside.
Run: python3 check_interface_flux.py [order in S] [order in phi]     (default 24 15, and 36 22 for the largest T; about 90 s)
"""
import sys, time, numpy as np, sympy as sp
from numpy.polynomial import legendre as Leg
L9 = np.log(9.); m = .3
S, ph, T_, p1_, p2_ = sp.symbols('S phi T p1 p2', real=True); q14, q94 = sp.Rational(41, 40), sp.Rational(9, 40)
w2 = sp.exp(2*S); d2 = 1-2*sp.exp(S)*sp.cos(ph)+w2; x = (1-w2)/d2; y = 2*sp.exp(S)*sp.sin(ph)/d2; r2 = x*x+y*y      # Z = (1+omega)/(1-omega)
v = sp.Rational(3, 10)/sp.sqrt(1+r2)+sp.Rational(2, 5)*y/(1+r2)**2; psi = v+sp.log(2*sp.exp(S)/d2)                        # q = e^{2 psi}(dS^2+dphi^2)
D = (x-q14)**2+y*y-q94**2; b = sp.exp(v)*x*D/(D+4*q94*q14*x**2/(1+r2))
f = T_*sp.sin(sp.pi*(ph-p1_)/(p2_-p1_))*(1+sp.Rational(2, 5)*sp.sin(ph))*(1+sp.Rational(3, 5)*S**2*(S+2*sp.log(3))**2)
def jet(F, args): return sp.lambdify(args, [F, sp.diff(F, S), sp.diff(F, ph), sp.diff(F, S, 2), sp.diff(F, S, ph), sp.diff(F, ph, 2)], 'numpy', cse=True)
jpsi, jb, jf_ = jet(psi, (S, ph)), jet(b, (S, ph)), jet(f, (S, ph, T_, p1_, p2_))
x_, y_ = sp.symbols('x y', real=True); r2_ = x_**2+y_**2; v_ = sp.Rational(3, 10)/sp.sqrt(1+r2_)+sp.Rational(2, 5)*y_/(1+r2_)**2; D_ = (x_-q14)**2+y_**2-q94**2; b_ = x_*D_/(D_+4*q94*q14*x_**2/(1+r2_)); lap = lambda F: sp.diff(F, x_, 2)+sp.diff(F, y_, 2)
curv = sp.lambdify((x_, y_), -(2*lap(v_)+sp.diff(v_, x_)**2+sp.diff(v_, y_)**2+2*(sp.diff(v_, x_)*sp.diff(b_, x_)+sp.diff(v_, y_)*sp.diff(b_, y_))/b_+lap(b_)/b_), 'numpy', cse=True)     # b R dA/(2 b dx dy) for f = 0
def gll(p):
    c = np.zeros(p+1); c[p] = 1; return np.concatenate(([-1.], np.sort(Leg.legroots(Leg.legder(c)).real), [1.]))
def basis(xn, x):
    n = len(xn); C = np.linalg.inv(Leg.legvander(xn, n-1)); I = np.eye(n)
    return Leg.legvander(x, n-1)@C, np.stack([Leg.legval(x, Leg.legder(I[k])) if k else 0*x for k in range(n)], -1)@C, (np.stack([Leg.legval(x, Leg.legder(I[k], 2)) if k > 1 else 0*x for k in range(n)], -1)@C)
def gl(a, b, k): t, w = Leg.leggauss(k); return (b-a)/2*t+(a+b)/2, (b-a)/2*w
class Sol:
    def __init__(s, T, p1, p2, P, Q):
        s.T, s.p1, s.p2, s.P, s.Q = T, p1, p2, P, Q; s.xs, s.xq = gll(P), gll(Q)
        s.br = np.concatenate((np.linspace(p2-2*np.pi, p1, 6), np.linspace(p1, p2, 4)[1:])); s.ne = len(s.br)-1; s.core = np.arange(s.ne) >= 5     # elements in phi
        N = (P+1)*(s.ne*Q); idx = lambda e: np.add.outer(np.arange(P+1)*(s.ne*Q), (e*Q+np.arange(Q+1)) % (s.ne*Q)).ravel()                        # periodic in phi
        K = np.zeros((N, N)); rhs = np.zeros(N); gs, ws = Leg.leggauss(P+10); gq, wq = Leg.leggauss(Q+10); B, Bd, _ = basis(s.xs, gs); C, Cd, _ = basis(s.xq, gq)
        for e in range(s.ne):
            h = (s.br[e+1]-s.br[e])/2; SS = (gs-1)*L9/2; PP = s.br[e]+h*(gq+1); X, Y = np.meshgrid(SS, PP, indexing='ij'); W = np.outer(ws*L9/2, wq*h).ravel()
            Gs = np.einsum('ai,bj->abij', Bd*2/L9, C).reshape(len(W), -1); Gp = np.einsum('ai,bj->abij', B, Cd/h).reshape(len(W), -1); ii = idx(e)
            a1, a2, a3 = (z.ravel() for z in s.A(X, Y, s.core[e])); K[np.ix_(ii, ii)] += Gs.T@((W*a1)[:, None]*Gs+(W*a3)[:, None]*Gp)+Gp.T@((W*a3)[:, None]*Gs+(W*a2)[:, None]*Gp)
            if s.core[e]:                                        # right-hand side -(A - 1) grad rho
                rs, rp = (z.ravel() for z in s.drho(X, Y)); np.add.at(rhs, ii, -(Gs.T@(W*((a1-1)*rs+a3*rp))+Gp.T@(W*(a3*rs+(a2-1)*rp))))
        n = s.ne*Q; u = np.zeros(N); pn = np.concatenate([s.br[e]+(s.br[e+1]-s.br[e])/2*(s.xq[:-1]+1) for e in range(s.ne)]); u[:n] = -s.rho(np.full(n, -L9), pn)
        fr = np.arange(n, N-n); u[fr] = np.linalg.solve(K[np.ix_(fr, fr)], rhs[fr]-K[np.ix_(fr, np.arange(n))]@u[:n]); s.u = [u[idx(e)].reshape(P+1, Q+1) for e in range(s.ne)]
    def f(s, X, Y): return jf_(X, Y, s.T, s.p1, s.p2)
    def A(s, X, Y, core):
        if not core: o = np.ones_like(X); return o, o, 0*o
        F = s.f(X, Y); e = np.exp(-2*jpsi(X, Y)[0]); W = np.sqrt(1+e*(F[1]**2+F[2]**2)); return W-e*F[1]**2/W, W-e*F[2]**2/W, -e*F[1]*F[2]/W
    @staticmethod
    def rho(X, Y): w = np.exp(X+1j*Y); return ((1+w)/(1-w)).real
    @staticmethod
    def drho(X, Y): w = np.exp(X+1j*Y); g = 2*w/(1-w)**2; return g.real, -g.imag
    def jetr(s, X, Y, e, second=False):
        """rho_bar and its derivatives at points of element e"""
        X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); sh = X.shape; h = (s.br[e+1]-s.br[e])/2; B, Bd, B2 = basis(s.xs, X.ravel()*2/L9+1); C, Cd, C2 = basis(s.xq, (Y.ravel()-s.br[e])/h-1)
        t = lambda M, N_: np.einsum('ki,ij,kj->k', M, s.u[e], N_, optimize=True).reshape(sh); w = np.exp(X+1j*Y); g = 2*w/(1-w)**2; z = [t(B, C)+((1+w)/(1-w)).real, t(Bd*2/L9, C)+g.real, t(B, Cd/h)-g.imag]
        if second: g2 = 2*w*(1+w)/(1-w)**3; z += [t(B2*4/L9**2, C)+g2.real, t(Bd*2/L9, Cd/h)-g2.imag, t(B, C2/h**2)-g2.real]
        return z
    def crit(s, e, X):
        X = np.array(X, float)
        for _ in range(40):
            z = [float(q) for q in s.jetr(X[0], X[1], e, True)]; st = np.linalg.solve([[z[3], z[4]], [z[4], z[5]]], [z[1], z[2]]); X = X-st*min(1, .2/np.hypot(*st))
        return X, float(s.jetr(X[0], X[1], e)[0]), np.hypot(z[1], z[2])
    def dens(s, X, Y, e):
        rb, g1, g2 = s.jetr(X, Y, e); V, B = jpsi(X, Y), jb(X, Y); F = s.f(X, Y) if s.core[e] else [0*X]*6; em = np.exp(-2*V[0]); fx, fy = F[1], F[2]
        W = np.sqrt(1+em*(fx*fx+fy*fy)); vf = V[1]*fx+V[2]*fy; hxx, hxy, hyy = F[3]-2*V[1]*fx+vf, F[4]-V[1]*fy-V[2]*fx, F[5]-2*V[2]*fy+vf; Kd = -(V[3]+V[5])/W+em*(hxx*hyy-hxy**2)/W**3
        n2 = fx*fx+fy*fy; Wx = em*(F[3]*fx+F[4]*fy-n2*V[1])/W; Wy = em*(F[4]*fx+F[5]*fy-n2*V[2])/W; Q = em*(fx*B[1]+fy*B[2])/W
        Qx = -2*Q*V[1]+em*(F[3]*B[1]+F[4]*B[2]+B[3]*fx+B[4]*fy)/W-Q*Wx/W; Qy = -2*Q*V[2]+em*(F[4]*B[1]+F[5]*B[2]+B[4]*fx+B[5]*fy)/W-Q*Wy/W
        Lb = W*(B[3]+B[5])+Wx*B[1]+Wy*B[2]-(Qx*fx+Qy*fy+Q*(F[3]+F[5])); a1, a2, a3 = s.A(X, Y, s.core[e]); U1, U2 = g1/rb-B[1]/B[0], g2/rb-B[2]/B[0]
        return 4*np.pi*rb*(Kd-Lb/B[0]), 4*np.pi*rb*(a1*U1**2+2*a3*U1*U2+a2*U2**2)
    def integrals(s, ks=50, kp=50, Rb=8.2):
        I = np.zeros(2); w0 = (Rb**2+1)/(Rb**2-1); pR = np.arccos(1/w0)
        def add(X, Y, W, e): d = s.dens(X, Y, e); I[0] += (d[0]*W).sum(); I[1] += (d[1]*W).sum()
        for e in range(s.ne):
            cuts = [s.br[e]]+[c for c in (-pR, 0., pR) if s.br[e] < c < s.br[e+1]]+[s.br[e+1]]
            for lo, hi in zip(cuts[:-1], cuts[1:]):
                xs, wx = gl(-L9, 0, ks)
                if max(abs(lo), abs(hi)) <= pR+1e-12 and not s.core[e]:       # the circle |Z| = Rb cuts these strips; square-root behaviour at phi = +-pR
                    sg = 1 if hi > 1e-12 else -1; a0, a1 = sorted((abs(lo), abs(hi))); t0, t1 = np.sqrt(1-a1/pR if a1 < pR else 0), np.sqrt(1-a0/pR); t, wt = gl(t0, t1, kp); p = sg*pR*(1-t*t); wp = wt*2*t*pR
                    top = np.log(w0*np.cos(p)-np.sqrt(np.maximum(w0**2*np.cos(p)**2-1, 0))); tt, wtt = gl(0, 1, ks); add(-L9+tt[:, None]*(top+L9)[None], np.broadcast_to(p, (ks, kp)), np.outer(wtt, wp)*(top+L9)[None], e)
                else: p, wp = gl(lo, hi, kp); X, Y = np.meshgrid(xs, p, indexing='ij'); add(X, Y, np.outer(wx, wp), e)
        t, wt = gl(0, 1, 60); th, wth = gl(0, np.pi, 80); TT, TH = np.meshgrid(t, th, indexing='ij'); r = Rb/TT; Z = r*(np.sin(TH)+1j*np.cos(TH)); lw = np.log((Z-1)/(Z+1)); X, Y = np.minimum(lw.real, -1e-300), lw.imag
        w = np.exp(lw); J = r*Rb/TT**2*np.outer(wt, wth)/abs(2*w/(1-w)**2)**2
        for e in range(s.ne):
            k = (Y >= s.br[e]) & (Y < s.br[e+1]) & (not s.core[e])
            if k.any():                                                     # far from the core: I1 in the coordinate Z (no cancellation)
                I[1] += (s.dens(X[k], Y[k], e)[1]*J[k]).sum(); I[0] += (4*np.pi*s.jetr(X[k], Y[k], e)[0]*curv(Z.real[k], Z.imag[k])*(r*Rb/TT**2*np.outer(wt, wth))[k]).sum()
        J3 = 0.
        for p, e, nu in ((s.p1, 5, -1), (s.p2, s.ne-1, 1)):                    # nu: direction from the core to the outside; H = e^{-psi} d_nu(psi + log b), H_in = H/W, H_out = H
            X, wx = gl(-L9, 0, 80); Y = np.full_like(X, p); V, B, F = jpsi(X, Y), jb(X, Y), s.f(X, Y); W = np.sqrt(1+np.exp(-2*V[0])*(F[1]**2+F[2]**2)); J3 += (4*np.pi*s.jetr(X, Y, e)[0]*nu*(V[2]+B[2]/B[0])*(1/W-1)*wx).sum()
        return I[0], I[1], J3
def report(T, p1, p2, P, Q, X0, verbose=True):
    s = Sol(T, p1, p2, P, Q); (Xo, ro, go), (Xi, ri, gi) = s.crit(4, X0), s.crit(5, X0)          # continuation from outside and from inside
    return s, Xo, ro, Xi, ri
if __name__ == '__main__':
    a = [float(z) for z in sys.argv[1:]]; p2 = 2*np.pi-1.; t0 = time.time(); ok = []
    for T, start, S0, P, Q in ((.3, (3.2, 3.3), -1.03, 24, 15), (.7, (3.5, 3.6), -.98, 24, 15), (1.5, (4.2, 4.25), -.93, 24, 15), (1.5, (4.2, 4.25), -.93, 36, 22)):
        if a: P, Q = int(a[0]), int(a[1])
        g = lambda p1: report(T, p1, p2, P, Q, (S0, p1)); pa, pb = start; ga, gb = (g(p)[1][1]-p for p in (pa, pb))
        for _ in range(12):
            pc = pb-gb*(pb-pa)/(gb-ga); pa, ga, pb = pb, gb, pc; gb = g(pb)[1][1]-pb
            if abs(gb) < 1e-11: break
        print(f"T = {T}, orders {P} x {Q}: the critical point lies on the interface for p1 = p1* = {pb:.10f}")
        for dp in (-.1, 0., .1):
            s, Xo, ro, Xi, ri = report(T, pb+dp, p2, P, Q, (S0, pb)); ins = Xi[1] > s.p1 and dp != 0; X, r = (Xi, ri) if ins else (Xo, ro); I1, I2, J = s.integrals(); d = I1+I2+J+8*np.pi**2*r-16*np.pi*m; ok.append(abs(d) < (1e-6 if T < 1 else 1e-3 if P < 30 else 1e-5))
            same = f"; from outside and from inside: distance {np.hypot(*(Xo-Xi)):.0e}, difference of rho_bar {abs(ro-ri):.0e}" if dp == 0 else ""
            print(f"   p1 = p1* {dp:+.2f}: phi(x_1) - p1 = {X[1]-s.p1:+.6f} ({'ON THE INTERFACE' if dp == 0 else 'in the core' if ins else 'outside'});  I1 = {I1:.6f}, I2 = {I2:.6f}, J = {J:.6f}, 2P = {8*np.pi**2*r:.6f};  I1 + I2 + J + 2P - 16 pi m = {d:+.1e}{same}")
            if dp == 0: ok += [abs(X[1]-s.p1) < 1e-9, abs(J) > 1, np.hypot(*(Xo-Xi)) < 1e-4]
    print("ALL PASS" if all(ok) else "SOME FAILED", f"(16 pi m = {16*np.pi*m:.6f}; {time.time()-t0:.0f} s)")
