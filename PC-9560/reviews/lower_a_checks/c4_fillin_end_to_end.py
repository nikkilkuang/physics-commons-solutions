#!/usr/bin/env python3
"""Referee check C4 (Prop. 3.3 end to end, zones .5<=s<=1, axisymmetric data about v = b/a, K_0 != 0, Ric != 0, boost != 0).
The compactly supported correction (h',k') is constructed EXPLICITLY (Legendre modes; my own solver, not Lemma 3.4), so that
(g_-,K_-) is the complete fill-in of the text; then the exact nonlinear constraints are evaluated from jets.
 h' = u nn + H (TT - |T|^2/2 (1-nn)),  k' = kk nn + a1 (Tn+nT) + Phi (TT - |T|^2/2 (1-nn)),  T = e_z - c n, c = n_z."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jets import *
from numpy.polynomial import chebyshev as Ch, legendre as Le
PI = np.pi; V = 4*PI/3; ok = True; R3 = range(3); d3 = np.eye(3)
def rep(name, good, info=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ")+name+"   "+info, flush=True)
# ---------------- data at p
a, vz = 0.3, 0.45; b = np.array([0, 0, a*vz]); v = b/a; gm = 1/np.sqrt(1-vz**2)
K0 = np.diag([0.8, 0.8, -0.5]); Ric = np.diag([0.6, 0.6, -0.9]); Ric = Ric+(16*PI*a-np.trace(K0)**2+np.sum(K0**2)-np.trace(Ric))/3*d3
al3, al2 = 0.4, 0.7; al1 = al3-4*PI*b[2]                       # K_1 = al1 z delta + al2 z ez ez + al3 (y ez + ez y), D(K_1) = 2(al3-al1) ez = 8 pi b
lam, kap = 0.08, 0.05
gl, wl = Le.leggauss(200)
def chi1(s): return kap+(1-kap)*step(2*(s-1+lam)/lam)[0]
def M(s):
    A = np.minimum(s, 1-lam); part = (1-kap)*((1-lam)**3-A**3)/3; lo = np.clip(s, 1-lam, 1-lam/2); hi = 1-lam/2
    x = (lo+hi)[..., None]/2+(hi-lo)[..., None]/2*gl; return 4*PI*(part+np.sum((hi-lo)[..., None]/2*wl*(1-chi1(x))*x*x, -1))
I1 = V*(1-0.343)-M(np.array([0.7]))[0]; x = 0.625+0.035*gl; Vchi = 4*PI*(np.sum(0.035*wl*step((x-0.59)/0.07)[0]*x*x)+(0.343-0.66**3)/3)
m1 = (a*(V-I1-kap*Vchi)-gm**2*kap*(0.343*V-Vchi))/gm              # (3.1)
t_ = np.linspace(0, 1, 4001); tt = gm*(1+t_); cst = 4*PI*kap*(gm**2/2+np.trapezoid((1-step(t_)[0])*tt, tt))
Lm = d3+(gm-1)*np.outer(v, v)/vz**2
print("a=%.2f |b|/a=%.2f gamma=%.4f  m_1/m_*=%.4f" % (a, vz, gm, m1/(V*a/gm)))
# ---------------- tensors as jets
def base(Y):
    y = [J.var(Y, i) for i in R3]; s = (y[0]*y[0]+y[1]*y[1]+y[2]*y[2])**0.5; return y, s, [q/s for q in y]
def out_tensors(y, s, n):
    c1 = chi1(s.v); Ms = M(s.v); dM = -4*PI*(1-c1)*s.v**2; dc1 = (1-kap)*step(2*(s.v-1+lam)/lam)[1]*2/lam
    MJ = s.f(Ms, dM, 4*PI*dc1*s.v**2-8*PI*(1-c1)*s.v); C1 = s.f(c1, dc1, 0*dc1)
    Kq = [sum(K0[i, j]*y[j] for j in R3) for i in R3]; Ry = [sum(Ric[i, j]*y[j] for j in R3) for i in R3]; yRy = sum(Ry[i]*y[i] for i in R3); S = np.trace(Ric); s2 = s*s
    # g_2 = -(1/3) R_ikjl y^k y^l with the 3D Riemann tensor of Ric
    g2 = [[(-1/3)*(Ric[i, j]*s2-Ry[i]*y[j]-y[i]*Ry[j]+float(i == j)*yRy-0.5*S*(float(i == j)*s2-y[i]*y[j])) for j in R3] for i in R3]
    u = 2*a*MJ/s; hout = [[g2[i][j]+Kq[i]*Kq[j]+u*n[i]*n[j] for j in R3] for i in R3]
    B = [3*b[i]*MJ/s2 for i in R3]; C = [4*PI*b[i]*(s*(C1-1.0))+B[i] for i in R3]; Bn = sum(B[i]*n[i] for i in R3); Cn = sum(C[i]*n[i] for i in R3); BT = [B[i]-Bn*n[i] for i in R3]
    e = [0, 0, 1.]; K1 = [[(al1*float(i == j)+al2*e[i]*e[j])*y[2]+al3*(y[i]*e[j]+e[i]*y[j]) for j in R3] for i in R3]
    return hout, [[K1[i][j]+Cn*n[i]*n[j]+BT[i]*n[j]+n[i]*BT[j] for j in R3] for i in R3], Kq, c1
def UX(y):
    X = [sum(Lm[i, j]*y[j] for j in R3) for i in R3]; R2 = sum(X[i]*X[i] for i in R3)
    return X, m1*R2**-0.5+(cst-2*PI/3*kap*R2), [(-m1)*(X[i]*R2**-1.5)-4*PI/3*kap*X[i] for i in R3]
Q = gm**2*np.outer(v, v)+Lm.T@Lm; Q0 = gm**2*v+gm*(Lm.T@v)
def h3k3(y):
    X, U, Up = UX(y); dy = [sum(Lm[j, i]*Up[j] for j in R3) for i in R3]; dt = gm*sum(v[i]*Up[i] for i in R3)
    return [[2.0*Q[i, j]*U for j in R3] for i in R3], [[Q[i, j]*dt-Q0[j]*dy[i]-Q0[i]*dy[j] for j in R3] for i in R3]
def gSKS(y, r):                                              # exact slice T=v.X of the static metric
    X, U, Up = UX(y); N2 = 1.0-2*r*r*U; ps = 1.0+0.5*r*r*U; p4 = ps**4; LL = Lm.T@Lm; e = gm*v
    g = [[p4*LL[i, j]-N2*(e[i]*e[j]) for j in R3] for i in R3]; nu = (1.0/N2-vz**2/p4)**-0.5
    lN = [(-r*r)*Up[i]/N2 for i in R3]; NN = [(-r*r)*Up[i] for i in R3]; lp = [0.5*r*r*Up[i]/ps for i in R3]       # dN/N, N dN, dpsi/psi
    K = [[None]*3 for _ in R3]
    for i in R3:
        for j in R3:
            t = -1.0*sum(lN[k]*(e[i]*Lm[k, j]+e[j]*Lm[k, i]) for k in R3)
            q = sum(v[k]*(NN[k]/p4*(e[i]*e[j])+2*sum(lp[q_]*(Lm[q_, i]*Lm[k, j]+Lm[q_, j]*Lm[k, i]) for q_ in R3)-2*lp[k]*LL[i, j]) for k in R3)
            K[i][j] = -1.0*(nu*(t+q))
    return g, K
def gS_rest(y, r):                                           # g_S - delta - r^2 h_3 = ((1+x)^4-1-4x) L^T L, x = r^2 U/2 (no cancellation)
    X, U, Up = UX(y); xx = 0.5*r*r*U; q = xx*xx*(6.0+4.0*xx+xx*xx); LL = Lm.T@Lm; return [[q*LL[i, j] for j in R3] for i in R3]
def cut(s): return s.f(*[f/0.07**k for k, f in enumerate(step((s.v-0.59)/0.07))])
def zone2_linear(y, s, n):
    hout, kout, Kq, c1 = out_tensors(y, s, n); h3, k3 = h3k3(y); c = cut(s)
    return [[c*hout[i][j]+(1.0-c)*h3[i][j] for j in R3] for i in R3], [[c*kout[i][j]+(1.0-c)*k3[i][j] for j in R3] for i in R3], h3, k3, c
# ---------------- F_0, F_1 on a grid and the explicit solver
Ns, Nc = 150, 34; sa, sb = 0.59, 0.66
th = PI*(np.arange(Ns)+0.5)/Ns; xs = np.cos(th); sg = (sa+sb)/2+(sb-sa)/2*xs; cg, wg = Le.leggauss(Nc)
SS, CC = np.meshgrid(sg, cg, indexing='ij'); Yg = np.column_stack([(SS*np.sqrt(1-CC**2)).ravel(), 0*SS.ravel(), (SS*CC).ravel()])
y, s, n = base(Yg); h0, k0, *_, c = zone2_linear(y, s, n); e_ = c.v*kap*a+(1-c.v)*gm**2*kap
F0 = L(h0)-16*PI*e_; F1 = D(k0)-8*PI*e_[:, None]*v; nn = Yg/s.v[:, None]; Fn = np.sum(F1*nn, 1); FT = (F1[:, 2]-CC.ravel()*Fn)/(1-CC.ravel()**2)
F0, Fn, FT = [f.reshape(Ns, Nc) for f in (F0, Fn, FT)]
Tm = 2/Ns*np.cos(np.outer(np.arange(Ns), th)); Tm[0] /= 2                                       # values -> Chebyshev coefficients in s
P = np.array([Le.legval(cg, np.eye(Nc)[l]) for l in range(Nc)]); Leg = (P*wg*(2*np.arange(Nc)[:, None]+1)/2)   # values -> Legendre coefficients in c
dP = np.array([Le.legval(cg, Le.legder(np.eye(Nc)[l])) if l else 0*cg for l in range(Nc)])
def ders(c_, k): return Le.legder(np.eye(Nc)[c_], k)
def pad(p): q = np.zeros(Nc); q[:len(p)] = p; return q
jac = 2/(sb-sa)
def integ(fv):                                               # int_{sa}^s f ds on the grid
    C_ = Ch.chebint(Tm@fv, lbnd=-1)/jac; return Ch.chebval(xs, C_), Ch.chebval(1.0, C_)
fl = F0@Leg.T                                                # f_l(s)
i0, e0 = integ(sg**2*fl[:, 0]); i1, e1 = integ(sg**3*fl[:, 1])
uv = -0.5*i0/sg; u1v = -0.5*i1/sg**2                           # u = uv + u1v c
Hc = np.zeros((Ns, Nc))
for l in range(2, Nc): Hc += np.outer(-2*sg**2*fl[:, l]/((l-1)*l*(l+1)*(l+2)), pad(ders(l, 2)))   # H in Legendre coefficients
FnL = Fn@Leg.T; dFn = np.array([Le.legval(cg, Le.legder(FnL[i])) for i in range(Ns)])
Is = np.sum(wg*(1-cg**2)*(FT+0.5*dFn), 1); ia, ea = integ(sg**2*Is); a1 = -0.75*ia/sg**2; a1p = -0.75*Is-2*a1/sg
kv = -0.5*sg[:, None]*Fn+a1[:, None]*cg; RHS = -sg[:, None]*FT-(sg*a1p)[:, None]-3*a1[:, None]-0.5*sg[:, None]*dFn+a1[:, None]
Pc = np.zeros((Ns, Nc)); nr = np.zeros(Nc)
for l in range(1, Nc):
    w_ = wg*(1-cg**2)*dP[l]; cl = RHS@w_/np.sum(w_*dP[l]); nr[l] = np.max(abs(cl))
    if l >= 2: Pc += np.outer(-2*cl/((l-1)*(l+2)), pad(ders(l, 2)))
sc0, sc1 = np.max(abs(F0)), np.max(abs(F1))
rep("solvability = vanishing moments: end values of the three radial integrals and l=1 part of the last equation", max(abs(e0), abs(e1))/sc0 < 1e-9 and abs(ea)/sc1 < 1e-9 and nr[1]/sc1 < 1e-9, "%.0e %.0e %.0e %.0e" % (abs(e0)/sc0, abs(e1)/sc0, abs(ea)/sc1, nr[1]/sc1))
C2 = dict(u=Tm@np.column_stack([uv, u1v]+[0*uv]*(Nc-2)), H=Tm@Hc, k=Tm@(kv@Leg.T), a=Tm@np.column_stack([a1]+[0*a1]*(Nc-1)), Ph=Tm@Pc)   # (Chebyshev, Legendre) coefficients
rep("spectral tails", all(np.max(abs(c_[-10:]))+np.max(abs(c_[:, -4:])) < 2e-5*np.max(abs(c_)) for c_ in C2.values()), str({k: "%.0e" % ((np.max(abs(c_[-10:]))+np.max(abs(c_[:, -4:])))/np.max(abs(c_))) for k, c_ in C2.items()}))
def ev(co, s, c):                                            # jet of f(s,c), zero outside (sa,sb)
    X_ = np.clip((s.v-(sa+sb)/2)*jac, -1, 1); inside = (s.v > sa) & (s.v < sb)
    f = lambda i, j: inside*Le.legval(c.v, (Ch.chebval(X_, Ch.chebder(co, i)*jac**i) if i else Ch.chebval(X_, co)), tensor=False) if j == 0 else inside*Le.legval(c.v, Le.legder((Ch.chebval(X_, Ch.chebder(co, i)*jac**i) if i else Ch.chebval(X_, co)), j), tensor=False)
    f0, fs, fc, fss, fsc, fcc = f(0, 0), f(1, 0), f(0, 1), f(2, 0), f(1, 1), f(0, 2); o = lambda p, q: np.einsum('ni,nj->nij', p, q); e = lambda z: z[:, None]; E = lambda z: z[:, None, None]
    return J(f0, e(fs)*s.g+e(fc)*c.g, E(fs)*s.h+E(fc)*c.h+E(fss)*o(s.g, s.g)+E(fcc)*o(c.g, c.g)+E(fsc)*(o(s.g, c.g)+o(c.g, s.g)))
def corr(y, s, n):
    c = n[2]; T = [float(i == 2)-c*n[i] for i in R3]; T2 = sum(T[i]*T[i] for i in R3); f = {k: ev(co, s, c) for k, co in C2.items()}
    tfT = [[T[i]*T[j]-0.5*T2*(float(i == j)-n[i]*n[j]) for j in R3] for i in R3]
    return [[f['u']*n[i]*n[j]+f['H']*tfT[i][j] for j in R3] for i in R3], [[f['k']*n[i]*n[j]+f['a']*(T[i]*n[j]+n[i]*T[j])+f['Ph']*tfT[i][j] for j in R3] for i in R3]
# ---------------- check L(h') = -F_0, D(k') = -F_1 at random points
rng = np.random.default_rng(3); W = rng.normal(size=(1500, 3)); W /= np.linalg.norm(W, axis=1)[:, None]
Yr = W*(0.57+0.11*rng.random(1500))[:, None]; y, s, n = base(Yr); h0, k0, h3, k3, c = zone2_linear(y, s, n); hp, kp = corr(y, s, n); e_ = c.v*kap*a+(1-c.v)*gm**2*kap
tot = [[h0[i][j]+hp[i][j] for j in R3] for i in R3]; totk = [[k0[i][j]+kp[i][j] for j in R3] for i in R3]
r0, r1 = np.max(abs(L(tot)-16*PI*e_)), np.max(abs(D(totk)-8*PI*e_[:, None]*v))
rep("L(h_0+h') = 16 pi e and D(k_0+k') = 8 pi e v at 1500 random points", r0/sc0 < 1e-5 and r1/sc1 < 1e-5, "max residual %.1e, %.1e (|F_0| ~ %.0f, |F_1| ~ %.0f; 16 pi e >= %.2f)" % (r0, r1, sc0, sc1, 16*PI*e_.min()))
# ---------------- the full data set, exact constraints
def data(Y, r):
    y, s, n = base(Y); g = [[None]*3 for _ in R3]; K = [[None]*3 for _ in R3]
    zone_out = s.v > 0.7; zone_in = s.v < 0.55
    hout, kout, Kq, c1 = out_tensors(y, s, n)
    # zone (ii)
    h0, k0, h3, k3, c = zone2_linear(y, s, n); hp, kp = corr(y, s, n); gS, KS = gSKS(y, r); rest = gS_rest(y, r)
    assert max(np.max(abs(gS[i][j].v-float(i == j)-r*r*h3[i][j].v-rest[i][j].v)) for i in R3 for j in R3) < 1e-14
    # zone (iii): f = zeta q
    z0, z1, z2 = step((s.v-0.7)/0.2); z1 = z1/0.2; z2 = z2/0.04; ee = 1e-5; z3 = (step((s.v+ee-0.7)/0.2)[2]-step((s.v-ee-0.7)/0.2)[2])/0.04/(2*ee)
    Z0, Z1, Z2 = s.f(z0, z1, z2), s.f(z1, z2, z3), s.f(z2, z3, 0*z3); q = 0.5*sum(Kq[i]*y[i] for i in R3)
    df = [Z1*q*n[i]+Z0*Kq[i] for i in R3]
    m = lambda A_, B_, C_: J(np.where(zone_out, A_.v, np.where(zone_in, C_.v, B_.v)), np.where(zone_out[:, None], A_.g, np.where(zone_in[:, None], C_.g, B_.g)), np.where(zone_out[:, None, None], A_.h, np.where(zone_in[:, None, None], C_.h, B_.h)))
    for i in R3:
        for j in R3:
            dl = float(i == j); Hf = Z2*q*n[i]*n[j]+Z1*(q*(dl-n[i]*n[j])/s+n[i]*Kq[j]+Kq[i]*n[j])+Z0*K0[i, j]
            g3 = 0.3*(y[i]*y[j]*y[2]+dl*y[2]*y[2]*y[2]); K2 = 0.2*(y[i]*y[j]+dl*y[2]*y[2])          # some O(r^3) remainders g_3, K_2
            g[i][j] = m(dl+r**2*(hout[i][j]-df[i]*df[j])+r**3*Z0*g3, dl+r**2*(h0[i][j]+hp[i][j])+(1.0-c)*rest[i][j], dl+r**2*h3[i][j]+rest[i][j])
            K[i][j] = m(r*Hf+r**2*kout[i][j]+r**3*Z0*K2, r**2*(k0[i][j]+kp[i][j])+(1.0-c)*(KS[i][j]-r**2*k3[i][j]), KS[i][j])
    m16, J8, G, gi = constraints(g, K); mu, Jv = m16/(16*PI), J8/(8*PI)
    e = np.where(zone_out, c1*a, np.where(zone_in, gm**2*kap, c.v*kap*a+(1-c.v)*gm**2*kap)); return mu, Jv, np.sqrt(np.einsum('nij,ni,nj->n', gi, Jv, Jv)), e, G
sr = np.concatenate([0.5+0.5*rng.random(2500), 0.55+0.15*rng.random(2500)]); W = rng.normal(size=(5000, 3)); W /= np.linalg.norm(W, axis=1)[:, None]; Y = W*sr[:, None]; rows = []
for r in (4e-2, 2e-2, 1e-2, 1e-4, 1e-5, 1e-6, 1e-7):
    mu, Jv, Jn, e, G = data(Y, r); er = np.maximum(abs(mu/r**2-e), np.max(abs(Jv/r**2-e[:, None]*v), 1)); io = sr <= 0.7
    ev_ = np.linalg.eigvalsh(G); rows.append((r, er[io].max(), er[~io].max(), ((mu-Jn)/r**2/e).min(), ev_.min(), ev_.max()))
    print("   r=%.0e  sup|(mu,J)/r^2-e(1,v)|: gluing+inner %.2e, outer %.2e;  min (mu-|J|)/(r^2 e) = %.4f (limit %.2f);  eigenvalues of g_- in [%.4f, %.4f]" % (rows[-1][0], rows[-1][1], rows[-1][2], rows[-1][3], 1-vz, rows[-1][4], rows[-1][5]))
rep("gluing+inner zone error O(r^4), outer zone O(r^3)", 3.6 < rows[1][1]/rows[2][1] < 4.4 and 1.7 < rows[1][2]/rows[2][2] < 2.3, "ratios %.2f, %.2f" % (rows[1][1]/rows[2][1], rows[1][2]/rows[2][2]))
rep("strict DEC in all zones for small r, margin -> (1-|v|) e", rows[-1][3] > 0 and abs(rows[-1][3]-(1-vz)) < 0.05, "min (mu-|J|)/(r^2 e) = %.4f" % rows[-1][3])
print("ALL PASS" if ok else "SOME FAILED"); sys.exit(0 if ok else 1)
