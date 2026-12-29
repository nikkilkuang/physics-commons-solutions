#!/usr/bin/env python3
"""An exactly solvable hole: the inequalities for one slot (sections 3, 4 and 6 to 9 of step4_stationarity.md) are evaluated on both sides (equation numbers are those of the text).
One channel (photon, l = 1 or the given l) with the amplitude r'(w) of the real barrier, periodic time axis; all states are gauge-invariant Gaussian states, so every entropy is exact.
Waves b come from the direction of the horizon, a from outside (vacuum): f = t b + r' a goes out, c = -r'^* b + t a falls back. The b's are thermal noise, multiplied in time with 1 + depth*cos(2 pi t/T):
for depth > 0 the emission is NOT stationary, and it is modulated with just the period T of the packet lattice.  With eps > 0 the outgoing modes are changed by a random unitary, local in time (errors of the reflection law).
Assumption 3 holds with eps_3 = 0 by definition: N_H is replaced by the true mean number N_slot(w) of the slot.          usage: check_toy.py [eps] [depth] [processes] [l] [low]
With "low" the band begins at 0.2 (else at 0.45), where the barrier reflects nearly everything; there the packets c hold more quanta than the f."""
import sys, time, barrier as br, packets as pk, numpy as np          # barrier first: it sets one thread per process
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
g = br.g; eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.; depth = float(sys.argv[2]) if len(sys.argv) > 2 else .6; t0 = time.time(); ok = True
TT, L, lam = 1800., 1400., 90.; w = 2*np.pi*np.arange(1, int(2.4*TT/2/np.pi)+1)/TT; D = len(w); ell = int(sys.argv[4]) if len(sys.argv) > 4 else 1; r, G = br.table(f"toy{D}"+("" if ell == 1 else f"_l{ell}"), w, [(1, ell)])[(1, ell)]; tr = np.sqrt(G)
low = len(sys.argv) > 5 and sys.argv[5] == "low"; w1, w2, eta, q, m, k1, k2, d0 = (.2, 1.7, .08, .05, 64, 14, 28, 14) if low else (.45, 1.95, .2, .1, 48, 10, 20, 14); W = w2-w1; T = 2*np.pi/W; mp = m-k2; P = m*T; nP = int((L-2*lam)/P)-1; ua = (TT-L)/2; tstart = ua+lam
def check(name, a, b, tol=1e-9):                                      # a <= b
    global ok; good = a <= b+tol; ok &= bool(good); print(f"  {'ok  ' if good else 'FAIL'} {name}: {a:.6g} <= {b:.6g}")
nt = 4*D; tt = np.arange(nt)*TT/nt; Ft = np.exp(-1j*np.outer(tt, w))/np.sqrt(nt); env = pk.step((tt-ua)/60)*pk.step((ua+L-tt)/60)*(1+depth*np.cos(2*np.pi*tt/T))
Kt = Ft.conj().T@(env[:, None]*Ft); nb = w**2/(w**2+.15**2)/np.expm1(w/br.TH); Gb = (Kt*nb)@Kt.conj().T; Gb = (Gb+Gb.conj().T)/2; e, U = np.linalg.eigh(Gb); Gh = (U*np.sqrt(np.maximum(e, 0)))@U.conj().T
ent = lambda X: float(g(np.linalg.eigvalsh((X+X.conj().T)/2)).sum()); cond = lambda N, d: ent(N)-ent(N[d:, d:])
Vf, Va, Vc = np.vstack([np.diag(tr), np.diag(r.conj())]).astype(complex), np.vstack([np.zeros((D, D)), np.eye(D)]).astype(complex), np.vstack([np.diag(-r), np.diag(tr)])      # f(w), a(w), c(w) in the space (b, a)
if eps:
    rng = np.random.default_rng(5); c = np.arange(0, TT, 6.); Z = np.zeros((2*D, len(c)), complex)
    for i, tc in enumerate(c): Z[:, i] = np.concatenate([np.exp(1j*w*tc), np.exp(1j*w*(tc+rng.uniform(-20, 20)))])*np.exp(-((np.concatenate([w, w])-rng.uniform(.2, 1.8))/.35)**2)*np.exp(1j*rng.uniform(0, 6.3))
    ev, Uk = np.linalg.eigh((Z*rng.choice([-1, 1], len(c)))@Z.conj().T); Vr = (Uk*np.exp(1j*eps*ev/abs(ev).max()))@Uk.conj().T; Vf, Vc = Vr@Vf, Vr@Vc
inb = (w > w1-eta) & (w < w2+eta); phi = np.where(inb, pk.window(w, w1, w2, eta), 0)/np.sqrt(W)*np.sqrt(2*np.pi/TT); pack = lambda t: phi[:, None]*np.exp(1j*np.outer(w, np.atleast_1d(t)))      # grid vectors, norm^2 = sum |phi|^2
Gf = Vf[:D].conj().T@Gb@Vf[:D]; Gf = (Gf+Gf.conj().T)/2; Ns = np.diag(Gf).real*TT/L; occ = CubicSpline(w, Ns); gam = CubicSpline(w, G)                      # (1.1)
B = pk.Band(w1, w2, eta, q, CubicSpline(w, r), lambda x: np.maximum(occ(x), 0), gam=gam); kk, yc = B.fourier(B.y); _, rc = B.fourier(B.rho); tail = lambda c, k: np.abs(c[np.abs(kk) >= k]).sum()
yl = {l: yc[l].conj() for l in range(-k1, k1+1)}; k0 = min(k2-k1, d0); Y1, ty, tR = np.abs(yc).sum(), tail(yc, k1+1), tail(rc, k0+1)                       # y = sum_l y_l exp(-i l w T);  (4.4)
fl = (w > w1+eta) & (w < w2-eta); zeta = np.where(fl, pk.step(G/q-1)*pk.step((w-w1)/eta-1)*pk.step((w2-w)/eta-1), 0); ry = r*zeta/tr                           # r^ y on the grid; zero in the roll-off zones
S0, Send = ent(Gb), ent(Vc[:D].conj().T@Gb@Vc[:D]); J = lambda A: ent(Gh@A@Gh)                       # hole at the beginning; hole when everything has gone out; entropy of a set of modes with projection A in the space of b
h = np.log1p(1/np.maximum(Ns, 1e-300)); W2 = phi**2*W*TT/2/np.pi; sh = lambda v, k: CubicSpline(w, v)(np.clip(w+k*W, w[0], w[-1]))*((w+k*W > w[0]) & (w+k*W < w[-1])); part = lambda k: np.where((w+k*W > w1-eta) & (w+k*W < w2+eta), pk.window(np.clip(w+k*W, w1-eta+1e-9, w2+eta-1e-9), w1, w2, eta)**2, 0)
ht = (1-W2)**2*h+W2*(part(1)*sh(h, 1)+part(-1)*sh(h, -1))                                               # (9.4)
def offset(a):
    s, full, epsp = a; out = []; used = np.zeros((2*D, 0), complex); uf = []; S = S0; com = cmax = e5 = 0.; th = np.zeros(400); Nsum = 0.; asum = np.zeros(mp); first = np.arange(1-k1-d0, 1)
    for p in range(nP):
        tp = tstart+p*P+s; f = pack(tp+np.arange(1, m+1)*T); row = pack(tp+first*T); js = np.arange(1-k1, mp+k1+1); av = Va@pack(tp+js*T); near = np.hstack([row, f])
        rf = near if p == 0 else np.hstack([row, np.hstack(uf)[:, :-(k1+d0)] if m*p > k1+d0 else row[:, :0], f]); rows = Vf@rf; Bt = rows.conj().T@av       # all packets that have gone out in the slot (section 4: the set I)
        if p: nf = m*p-k1-d0; far = abs(Bt[k1+d0:k1+d0+nf]); dd = js[None, :]+m*p-np.arange(1, nf+1)[:, None]; np.maximum.at(th, dd, far)     # rows that are not near, as a function of the distance d; theta of (1.3) is compared below
        Y = np.array([[yl.get(j-k, 0) for k in range(1, mp+1)] for j in js]); d = av-rows@Bt; ek = d@Y.conj(); C = ek.conj().T@ek; cmax = max(cmax, np.linalg.eigvalsh(C)[-1])                       # vectors are conjugate-linear: e_k = sum y_l d_{k+l} has the vector sum y_l^* d
        lin = near.conj().T@(r[:, None]*pack(tp+js*T)); e5 = max(e5, np.linalg.norm((Vf@near).conj().T@av-lin, 2)); uf.append(f); used = np.hstack([used, Vf@f]); com = max(com, abs(used.conj().T@ek).max())
        if epsp is None: continue
        chi = (1+epsp)**-.5*rf@(Bt@Y.conj()); dl = chi-ry[:, None]*pack(tp+np.arange(1, mp+1)*T); asum += np.einsum('ik,ij,jk->k', dl.conj(), Gf, dl).real          # (4.6)
        Zv = np.hstack([f[:, :mp], -chi]); N = Zv.conj().T@Gf@Zv; Nsum = Nsum+N; bound = cond(N, mp); rest = sum(g(np.real(np.vdot(v, Gf@v))) for v in f[:, mp:].T); Sn = J(np.eye(D)-used[:D]@used[:D].conj().T) if full else np.nan; out.append((S-Sn, bound+rest, bound)); S = Sn
    if epsp is None: return com, cmax, e5, th
    lat = np.arange(-int((tstart+s-ua+100)/T), int((ua+L+100-tstart-s)/T)+1); Lp = pack(tstart+s+lat*T); un = pack(tstart+s+np.concatenate([lat[lat < 1], lat[lat > nP*m]])*T); Pi = np.eye(D)-Lp@Lp.conj().T; X = Pi@Gf@Pi; hP = float(np.sum(h*np.diag(X).real)); left = ()
    if full:
        ev, V = np.linalg.eigh(Gf); Q = np.linalg.svd(Pi@V[:, ev > 1e-13*ev[-1]], full_matrices=False); Q = Q[0][:, Q[1] > 1e-6]; Kq = Q.conj().T@(Ns[:, None]*Q); left = (J(Vf[:D]@Vf[:D].conj().T-used[:D]@used[:D].conj().T), ent(un.conj().T@Gf@un), ent(X), float(np.log1p(np.linalg.eigvalsh(Kq)).sum()), hP, un.shape[1], np.trace(Q.conj().T@(Ns[:, None]*Q)).real)
    return s, np.array(out), S, left, Nsum/nP, asum.sum()/nP/mp, hP
if __name__ == "__main__":
    ns = int(m*(1+2*eta/W))+2; off = np.arange(ns)*P/ns          # so many offsets give the average exactly: 2 pi ns/P is larger than the width W + 2 eta of the packets
    fulls = set(off[::ns//6]); out0 = [offset((s, False, None)) for s in off[::ns//3]]; com, cmax, e5 = [max(z[i] for z in out0) for i in range(3)]; th = np.max([z[3] for z in out0], 0); tau1 = th.sum(); epsp = (1+ty)**2-1+(q**-.5+ty)**2*(tR**2+2*e5)
    with ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 12) as ex: R = list(ex.map(offset, [(s, s in fulls, epsp) for s in off], chunksize=2))
    print(f"eps = {eps}, depth of the modulation = {depth}, l = {ell}; band {w1} to {w2}, {D} modes, T = {T:.2f}, P = {P:.0f}, {nP} periods of {m} packets, k1 = {k1}, k2 = {k2}; eps_5 = |B-B_lin| = {e5:.4f}; {ns} offsets"); fu = [z for z in R if z[3]]
    print("section 4: the packets c"); check("largest commutator of a c with what has gone out", com, 1e-10); check("(4.5) largest eigenvalue of [e_k, e_k'^*]", cmax, 1+epsp)
    nz = np.nonzero(th)[0]; nz = nz[nz*T < TT/2]; Fp = np.fft.ifft(np.concatenate([[0], phi, np.zeros(3*D-1)]), norm='ortho'); tm = np.fft.fftfreq(4*D, 1/TT); check("(1.3) commutators of the a_j with packets more than D_0 earlier, largest ratio to theta_d", max(th[k]/(5*np.linalg.norm(Fp[abs(tm) > k*T/4])) for k in nz), 1.)
    print(f"       largest of them {th[nz].max():.1e}, sum over all distances tau_1 = {tau1:.1e}"); print("section 3: one offset"); check("(3.3) S(R_p-1) - S(R_p) - bound, largest", max((z[1][:, 0]-z[1][:, 1]).max() for z in fu), 0.); tel = [z[1][:, 0].sum()+z[2]-Send for z in fu]; check("(3.1) spread of the total fall between offsets", max(tel)-min(tel), 1e-8); check("(3.1) total fall minus direct value", abs(tel[0]-S0+Send), 1e-8)
    print("section 6: the average over all offsets"); A = L/(nP*P); ph = lambda f, i, j: np.mean(f*np.exp(1j*B.th*T*(j-i))); id_ = np.arange(mp); tz = lambda f: np.array([[ph(f, i, j) for j in id_] for i in id_]); X = tz(-B.nu*B.rho*B.y); Nr = np.block([[tz(B.nu), X], [X.conj().T, tz(B.nu*abs(B.rho)**2*B.y**2)]])
    Nav = np.mean([z[4] for z in R], 0); avg = np.mean([z[1][:, 2].mean() for z in R]); aa = np.mean([z[5] for z in R]); kap = np.sqrt(max(aa, 1e-14)); check("(7.2) mean of S(F'|C) <= its value in the mean state", avg, cond(Nav, mp), 1e-12)
    E = (1+kap)*A*Nr-Nav; Eb = E.copy(); Eb[mp:, mp:] += (1+1/kap)*aa*mp*np.eye(mp); check("(6.1), (7.1) mean second moments <= reference + errors: minus smallest eigenvalue", -np.linalg.eigvalsh(Eb)[0], 1e-9)
    nbar, cbar = B.nu.mean(), (B.nu*abs(B.rho)**2*B.y**2).mean(); check("(7.3) number of quanta in the errors of c", aa, 5*A*((epsp/2)**2*cbar+(ty**2+Y1**2*tR**2)*nbar+(e5**2*(q**-.5+ty)**2*(m+k1+d0)/mp+Y1**2*tau1**2)*nbar)); Sr = cond(Nr, mp); check("(7.2) mean of S(F'|C), with the measured number of quanta in the errors", avg, (1+kap)*A*Sr+mp*float(g((1+1/kap)*aa)))
    print(f"       for long periods with the packets c: {mp*np.mean(g(B.nu*(1+abs(B.rho)**2*B.y**2))-g(B.nu*abs(B.rho)**2*B.y**2)):.6g}, without them: {mp*np.mean(g(B.nu)):.6g}; the c hold {cbar/nbar:.2f} times as many quanta as the f"); print("section 8: finite period"); sinf = np.mean(g(B.nu*(1+abs(B.rho)**2*B.y**2))-g(B.nu*abs(B.rho)**2*B.y**2)); F_ = lambda f: np.abs(np.fft.fft(f)/B.n)**2; h2 = F_(B.nu)+F_(B.nu*abs(B.rho)**2*B.y**2)+F_(B.nu*B.rho*B.y); h2 = h2+F_(B.nu*(B.rho*B.y).conj()); dd = np.arange(1, 300); best = min(mp*(sinf+2*float(g(ee)))+2*b*(nbar+cbar)+2*np.sum(np.maximum(dd-b, 0)*h2[dd])/ee for b in range(0, 30) for ee in 10.**np.arange(-12, 0, .5)); check("(8.1) reference for one period", Sr, best); check("      not below the limit of long periods", mp*sinf, Sr)
    print("section 9: what is in no packet"); check("(9.1) S(G) - [packets at the ends + orthogonal to the lattice], largest", max(z[3][0]-z[3][1]-z[3][2] for z in fu), 0.); check("(9.3) entropy orthogonal to the lattice - bound, largest", max(z[3][2]-z[3][3]-z[3][4] for z in fu), 0.); hav = np.mean([z[6] for z in R]); hex_ = np.sum(ht*np.diag(Gf).real); check("(9.4) average over the offsets of Tr G Pi h Pi, relative difference to the integral with h~", abs(hav/hex_-1), 1e-4)
    un = np.mean([z[3][1] for z in fu]); Dun = max(z[3][5] for z in fu); check("(9.2) entropy of the packets at the ends", un, Dun*float(g(L/T*nbar/Dun))); nl = np.mean([z[1][:, 1].sum() for z in R]); tot = nl+np.mean([z[3][1]+z[3][2] for z in fu]); check("sum: fall of the entropy <= average of all bounds", S0-Send, tot)
    tru = [float(z[3][6]) for z in fu]; check("Lemma D: Tr_Q N_H", max(tru), ((L+5*lam)/2/np.pi*np.sum(Ns)*2*np.pi/TT-((L+2*lam)/T-1)*nbar))
    I = L*np.sum(g(Ns/G)-g((1-G)*Ns/G))/TT; print("result"); check("fall of the entropy of the hole <= (L/2pi) int [g(n) - g((1-Gamma)n)] dw", S0-Send, I); print(f"       ratio {(S0-Send)/I:.3f}"); print(f"{'ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED'}"); print(f"({time.time()-t0:.0f} s)", file=sys.stderr)
