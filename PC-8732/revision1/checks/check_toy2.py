#!/usr/bin/env python3
"""Two channels: the parts of the argument in which channels can be mixed.  As check_toy.py (exactly solvable hole, Gaussian states, periodic time axis), but with two partial waves (photons, l = 1 and l = 2, real barrier),
an emission that is correlated between the two channels and modulated in time (differently in each), and errors of the reflection law that mix the channels: the outgoing modes are changed by a random unitary, local in time.
Tested: the c's commute with everything that has gone out, in both channels; (4.5); (3.3) with true entropies; (7.2); (7.3) with the number of quanta of all channels; the sum over the slot.
Assumption 3 holds with eps_3 = 0 by definition: N_H is replaced by the true mean number N_slot(w) of the slot.          usage: check_toy2.py [eps] [correlation] [processes]"""
import sys, barrier as br, packets as pk, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
g = br.g; eps = float(sys.argv[1]) if len(sys.argv) > 1 else .02; corr = float(sys.argv[2]) if len(sys.argv) > 2 else .8; ok = True; CH = [(1, 1), (1, 2)]; dag = lambda X: X.conj().T
def check(name, a, b, tol=1e-9):                                      # a <= b
    global ok; good = a <= b+tol; ok &= bool(good); print(f"  {'ok  ' if good else 'FAIL'} {name}: {a:.6g} <= {b:.6g}")
TT, L, lam = 900., 720., 60.; w = 2*np.pi*np.arange(1, int(2.3*TT/2/np.pi)+1)/TT; D = len(w); tab = br.table(f"toy2_{D}", w, CH); r = [tab[c][0] for c in CH]; G = [tab[c][1] for c in CH]
w1, w2, eta, q, m, k1, k2, d0 = .45, 1.95, .2, .1, 24, 6, 12, 12; W = w2-w1; T = 2*np.pi/W; mp = m-k2; P = m*T; nP = int((L-2*lam)/P)-1; ua = (TT-L)/2; t0 = ua+lam
nt = 4*D; tt = np.arange(nt)*TT/nt; Ft = np.exp(-1j*np.outer(tt, w))/np.sqrt(nt); env = lambda ph, per: pk.step((tt-ua)/40)*pk.step((ua+L-tt)/40)*(1+.6*np.cos(2*np.pi*tt/per+ph)); Kt = [dag(Ft)@(env(*z)[:, None]*Ft) for z in ((0., T), (1.5, 1.7*T))]
nb = w**2/(w**2+.15**2)/np.expm1(w/br.TH); Z2 = np.zeros((D, D)); Gb = np.block([[Kt[a]@np.diag(nb*(1 if a == b else corr))@dag(Kt[b]) for b in (0, 1)] for a in (0, 1)]); Gb = (Gb+dag(Gb))/2; ev_, U_ = np.linalg.eigh(Gb); Gh = (U_*np.sqrt(np.maximum(ev_, 0)))@dag(U_)
ent = lambda X: float(g(np.linalg.eigvalsh((X+dag(X))/2)).sum()); cond = lambda N, d: ent(N)-ent(N[d:, d:])
bd = lambda a, b: np.block([[a, Z2], [Z2, b]]); tr = [np.sqrt(z) for z in G]                          # one-particle space (b1, b2, a1, a2); the vector u stands for the operator sum u_i^* z_i
Vf = np.vstack([bd(np.diag(tr[0]), np.diag(tr[1])), bd(np.diag(r[0].conj()), np.diag(r[1].conj()))]).astype(complex); Vc = np.vstack([bd(np.diag(-r[0]), np.diag(-r[1])), bd(np.diag(tr[0]), np.diag(tr[1]))]); Va = np.vstack([np.zeros((2*D, 2*D)), np.eye(2*D)]).astype(complex)
if eps:
    rng = np.random.default_rng(7); c = np.arange(0, TT, 6.); Z = np.zeros((4*D, len(c)), complex)
    for i, tc in enumerate(c): Z[:, i] = np.concatenate([rng.normal()*np.exp(1j*w*(tc+rng.uniform(-20, 20)))*np.exp(-((w-rng.uniform(.4, 1.8))/.35)**2)*np.exp(1j*rng.uniform(0, 6.3)) for _ in range(4)])
    e_, u_ = np.linalg.eigh((Z*rng.choice([-1, 1], len(c)))@dag(Z)); Vr = (u_*np.exp(1j*eps*e_/abs(e_).max()))@dag(u_); Vf, Vc = Vr@Vf, Vr@Vc
inb = (w > w1-eta) & (w < w2+eta); phi = np.where(inb, pk.window(w, w1, w2, eta), 0)/np.sqrt(W)*np.sqrt(2*np.pi/TT); pack = lambda t: phi[:, None]*np.exp(1j*np.outer(w, np.atleast_1d(t)))
emb = lambda a, X: np.vstack([X, 0*X]) if a == 0 else np.vstack([0*X, X]); both = lambda X: np.hstack([emb(0, X), emb(1, X)])
Gf = dag(Vf[:2*D])@Gb@Vf[:2*D]; Gf = (Gf+dag(Gf))/2; Ns = [np.diag(Gf).real[a*D:(a+1)*D]*TT/L for a in (0, 1)]; B, yl, ty, tR, Y1, ry = [], [], [], [], [], []; k0 = min(k2-k1, d0)
for a in (0, 1):
    occ = CubicSpline(w, Ns[a]); b = pk.Band(w1, w2, eta, q, CubicSpline(w, r[a]), lambda x: np.maximum(occ(x), 0), gam=CubicSpline(w, G[a])); kk, yc = b.fourier(b.y); _, rc = b.fourier(b.rho); tail = lambda c, k: np.abs(c[np.abs(kk) >= k]).sum()
    B.append(b); yl.append({l: yc[l].conj() for l in range(-k1, k1+1)}); ty.append(tail(yc, k1+1)); tR.append(tail(rc, k0+1)); Y1.append(np.abs(yc).sum())
    z = np.where((w > w1+eta) & (w < w2-eta), pk.step(G[a]/q-1)*pk.step((w-w1)/eta-1)*pk.step((w2-w)/eta-1), 0); ry.append(r[a]*z/tr[a])
S0, Send = ent(Gb), ent(dag(Vc[:2*D])@Gb@Vc[:2*D]); J = lambda A: ent(Gh@A@Gh); nbar = [b.nu.mean() for b in B]; cbar = [(b.nu*abs(b.rho)**2*b.y**2).mean() for b in B]
def offset(arg):
    s, full, epsp = arg; used = np.zeros((4*D, 0), complex); uf = []; S = S0; com = 0.; e5 = [0., 0.]; cmax = [0., 0.]; th = np.zeros(300); Nsum = [0., 0.]; asum = [0., 0.]; out = []; first = np.arange(1-k1-d0, 1); js = np.arange(1-k1, mp+k1+1)
    for p in range(nP):
        tp = t0+p*P+s; f = pack(tp+np.arange(1, m+1)*T); near = np.hstack([pack(tp+first*T), f]); old = pack(t0+s+np.arange(1-k1-d0, max(m*p-k1-d0, -k1-d0)+1)*T)      # all packets of the lattice in the slot that go out before those in `near`
        used = np.hstack([used, Vf@both(f)]); uf.append(f); bnd = 0.
        for a in (0, 1):
            rf = np.hstack([both(near), both(old)]); rows = Vf@rf; av = Va@emb(a, pack(tp+js*T)); Bt = dag(rows)@av; nn = near.shape[1]; lin = np.zeros((2*nn, len(js)), complex); lin[a*nn:(a+1)*nn] = dag(near)@(r[a][:, None]*pack(tp+js*T)); e5[a] = max(e5[a], np.linalg.norm(Bt[:2*nn]-lin, 2))
            if old.shape[1]: dd = js[None, :]+m*p-np.arange(1-k1-d0, m*p-k1-d0+1)[:, None]; no = old.shape[1]; np.maximum.at(th, dd, np.maximum(abs(Bt[2*nn:2*nn+no]), abs(Bt[2*nn+no:])))
            Y = np.array([[yl[a].get(j-k, 0) for k in range(1, mp+1)] for j in js]); ek = (av-rows@Bt)@Y.conj(); cmax[a] = max(cmax[a], np.linalg.eigvalsh(dag(ek)@ek)[-1]); com = max(com, abs(dag(used)@ek).max())
            if epsp is None: continue
            chi = (1+epsp[a])**-.5*rf@(Bt@Y.conj()); dl = chi-emb(a, ry[a][:, None]*pack(tp+np.arange(1, mp+1)*T)); asum[a] += np.einsum('ik,ij,jk->', dl.conj(), Gf, dl).real
            fa = emb(a, f); Zv = np.hstack([fa[:, :mp], -chi]); N = dag(Zv)@Gf@Zv; Nsum[a] = Nsum[a]+N; bnd += cond(N, mp)+sum(float(g(np.real(np.vdot(v, Gf@v)))) for v in fa[:, mp:].T)
        if epsp is not None: Sn = J(np.eye(2*D)-used[:2*D]@dag(used[:2*D])) if full else np.nan; out.append((S-Sn, bnd)); S = Sn
    if epsp is None: return com, cmax, e5, th
    SG = J(Vf[:2*D]@dag(Vf[:2*D])-used[:2*D]@dag(used[:2*D])) if full else np.nan
    return np.array(out), S, SG, [n/nP for n in Nsum], [z/nP/mp for z in asum], full
if __name__ == "__main__":
    ns = 2*m; off = np.arange(ns)*P/ns; fulls = set(off[::ns//6])
    with ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 8) as ex:
        o0 = list(ex.map(offset, [(s, False, None) for s in off[::ns//6]])); com = max(z[0] for z in o0); cmax = np.max([z[1] for z in o0], 0); e5 = np.max([z[2] for z in o0], 0); th = np.max([z[3] for z in o0], 0); tau1 = th.sum()
        epsp = [(1+ty[a])**2-1+(q**-.5+ty[a])**2*(tR[a]**2+2*e5[a]) for a in (0, 1)]; R = list(ex.map(offset, [(s, s in fulls, epsp) for s in off]))
    fu = [z for z in R if z[5]]; A = L/(nP*P); print(f"eps = {eps}, correlation of the channels {corr}; 2 x {D} modes, P = {P:.0f}, {nP} periods of {m} packets, k1 = {k1}; eps_5 = {e5[0]:.4f}, {e5[1]:.4f}; {ns} offsets")
    check("largest commutator of a c with what has gone out, both channels", com, 1e-10)
    for a in (0, 1): check(f"(4.5) largest eigenvalue of [e_k, e_k'^*], l = {a+1}", cmax[a], 1+epsp[a])
    check("(3.3) S(R_p-1) - S(R_p) - bound, largest", max((z[0][:, 0]-z[0][:, 1]).max() for z in fu), 0.); id_ = np.arange(mp)
    for a in (0, 1):
        b = B[a]; tz = lambda f: np.array([[np.mean(f*np.exp(1j*b.th*T*(j-i))) for j in id_] for i in id_]); X = tz(-b.nu*b.rho*b.y); Nr = np.block([[tz(b.nu), X], [dag(X), tz(b.nu*abs(b.rho)**2*b.y**2)]]); aa = np.mean([z[4][a] for z in R]); k = np.sqrt(max(aa, 1e-14)); Nav = np.mean([z[3][a] for z in R], 0)
        E = (1+k)*A*Nr-Nav; E[mp:, mp:] += (1+1/k)*aa*mp*np.eye(mp); check(f"(6.1), (7.1) mean second moments <= reference + errors, l = {a+1}: minus smallest eigenvalue", -np.linalg.eigvalsh(E)[0], 1e-9)
        check(f"(7.3) number of quanta in the errors of c, l = {a+1}", aa, 5*A*((epsp[a]/2)**2*cbar[a]+(ty[a]**2+Y1[a]**2*tR[a]**2)*nbar[a]+(e5[a]**2*(q**-.5+ty[a])**2*(m+k1+d0)/mp+2*Y1[a]**2*tau1**2)*sum(nbar)))
    tot = np.mean([z[0][:, 1].sum() for z in R])+np.mean([z[2] for z in fu]); check("sum over the slot: fall of the entropy <= mean of the bounds + S(G_s)", S0-Send, tot)
    I = sum(L*np.sum(g(Ns[a]/G[a])-g((1-G[a])*Ns[a]/G[a]))/TT for a in (0, 1)); check("fall of the entropy of the hole <= (L/2pi) sum_a int [g(n) - g((1-Gamma)n)] dw", S0-Send, I); print(f"       ratio {(S0-Send)/I:.3f}")
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
