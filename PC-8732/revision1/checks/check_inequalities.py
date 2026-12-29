#!/usr/bin/env python3
"""The general inequalities of step4_stationarity.md (Lemmas A, C, D; (2.7), (3.2), (4.5), (7.3), (8.1) to (8.3), (9.2), (9.3)) on random cases, the sums that lead to (7.4), (8.4), (9.5) and (11.1), and small models for section 9 and section 10; the smallest slack (right side minus left side) is printed.  Equation numbers are those of the text.
The blocks are independent and run in parallel, each with its own random numbers."""
import barrier as br, numpy as np, packets as pk, sys
from concurrent.futures import ProcessPoolExecutor
g = br.g
def rep(name, slack, tol=1e-9): good = bool(slack >= -tol); return good, f"{'ok  ' if good else 'FAIL'} {name}: smallest slack {slack:.2e}"
ev = lambda X: np.linalg.eigvalsh((X+X.conj().T)/2); TG = lambda X: float(g(ev(X)).sum()); S = lambda N, k: TG(N)-TG(N[k:, k:])
def rp(rng, d, spread=1.): r_ = rng.integers(1, d+1); X = (rng.normal(size=(d, r_))+1j*rng.normal(size=(d, r_)))*np.exp(rng.normal(size=(d, 1))*spread); return X@X.conj().T*np.exp(rng.normal()*2-2)
def gauss_max(seed, cases=500):                                        # A(i) non-Gaussian states: random pure and mixed states of 3 oscillators with at most 3 quanta each, F = first one or two
    rng = np.random.default_rng(seed); nl = 4; a1 = np.diag(np.sqrt(np.arange(1, nl)), 1); I = np.eye(nl); A = [np.kron(np.kron(a1, I), I), np.kron(np.kron(I, a1), I), np.kron(np.kron(I, I), a1)]; vn = lambda p: float(-(p[p > 1e-15]*np.log(p[p > 1e-15])).sum()); lo = 9.
    N3 = np.add.outer(np.add.outer(np.arange(nl), np.arange(nl)), np.arange(nl)).ravel()
    for t in range(cases):
        rk = rng.integers(1, 6); wt = np.exp(-rng.uniform(0, 2)*N3); X = (rng.normal(size=(nl**3, rk))+1j*rng.normal(size=(nl**3, rk)))*wt[:, None]
        if t % 3 == 0: X[N3 != rng.integers(1, 5)] = 0                   # fixed total number: strong correlations between the oscillators
        rho = X@X.conj().T; rho /= np.trace(rho).real; N = np.array([[np.trace(rho@A[m].conj().T@A[m2]) for m in range(3)] for m2 in range(3)]); kF = rng.integers(1, 3)
        R = rho.reshape(nl**kF, nl**(3-kF), nl**kF, nl**(3-kF)); lo = min(lo, S(N, kF)-(vn(ev(rho))-vn(ev(np.einsum('iaib->ab', R)))))
    return [rep(f"A(i) S(F|C) <= S(N), {cases} random non-Gaussian states of three oscillators", lo)]
def matrices(seed, cases=6000):
    rng = np.random.default_rng(seed); m = [9.]*8
    for t in range(cases):
        d = rng.integers(2, 8); k = rng.integers(1, d); X, Y = rp(rng, d), rp(rng, d); p = rng.random(); l = 1+10*rng.random(); b_ = (rng.normal(size=d)+1j*rng.normal(size=d))*np.exp(-rng.uniform(0, 2)*np.arange(d)); th = np.abs(b_)*(1+rng.random(d))
        new = S(X+Y, k)-S(X, k), S(p*X+(1-p)*Y, k)-p*S(X, k)-(1-p)*S(Y, k), l*S(X, k)-S(l*X, k), S(X, k)+TG(Y)-S(X+Y, k), d*float(g(np.trace(Y).real/d))-TG(Y), float(g(np.diag(X).real).sum())-TG(X), TG(X[:k, :k])+TG(X[k:, k:])-TG(X), (th.sum()*np.sum(th*np.diag(X).real)-np.vdot(b_, X@b_).real)/np.trace(X).real
        m = [min(u, v) for u, v in zip(m, new)]
    return [rep(f"{nm}, {cases} cases", v) for nm, v in zip(("A(ii) monotone", "A(ii) concave", "A(ii) S(lN) <= l S(N)", "A(iii) S(N+N') <= S(N) + Tr g(N')", "A(iii) Tr g(N') <= d g(Tr N'/d)", "section 5: Tr g(N) <= sum g(N_mumu)", "(9.1) subadditivity", "(7.3) <delta^5, G delta^5> <= (sum theta)(sum theta <phi_i, G phi_i>), relative to Tr G"), m)]
def scalars(seed):
    rng = np.random.default_rng(seed); x, mu = 10**rng.uniform(-9, 4, (2, 400000)); D = g(mu)+np.log1p(1/mu)*(x-mu)-g(x); a, b = 10**rng.uniform(-9, 3, (2, 200000))
    return [rep("(8.2) lower bound, relative to g", (D/(g(mu)+g(x))).min()), rep("(8.2) upper bound, relative", (((x-mu)**2/mu-D)/((x-mu)**2/mu+g(mu)+g(x))).min()), rep("(8.3) g(a+b)-g(b) <= g(a)", (g(a)+g(b)-g(a+b)).min()), rep("(9.2) D g(N/D) <= D(1+ln(1+N/D))", (1+np.log1p(a)-g(a)).min()), rep("section 11: g(N) <= N(1+ln(1+1/N))", (a*(1+np.log1p(1/a))-g(a)).min())]
def finite_period(seed, cases=15):                                     # (8.1) random smooth rank-one symbols nu |v><v|, v = (1, -z)
    rng = np.random.default_rng(seed); n = 2048; th = 2*np.pi*np.arange(n)/n; lo = lc = 9.
    for t in range(cases):
        c = lambda q: sum((rng.normal()+1j*rng.normal())*np.exp(1j*k*th)*np.exp(-q*abs(k)) for k in range(-12, 13)); nu = np.exp(1.5*c(.8).real-rng.uniform(0, 6)); z = c(.6)*rng.uniform(.1, 6); v = np.array([np.ones(n), -z]); Sy = nu*v[:, None]*v[None].conj(); Sh = np.fft.fft(Sy, axis=2)/n; M = int(rng.integers(2, 40)); i = np.subtract.outer(np.arange(M), np.arange(M)) % n
        N = np.block([[Sh[0, 0][i], Sh[0, 1][i]], [Sh[1, 0][i], Sh[1, 1][i]]]); lam, lcc = nu*(1+abs(z)**2), nu*abs(z)**2; sinf = np.mean(g(lam)-g(lcc)); ntot = lam.mean(); h2 = np.array([np.sum(abs(Sh[:, :, d])**2) for d in range(n//2)]); left = S(N, M); lc = min(lc, TG(N[M:, M:])-M*np.mean(g(lcc))); dd = np.arange(n//2)
        for e in 10.**np.arange(-12, 0, 1.):
            for b in (0, 1, 2, 4, 8, 16, 32): r_ = M*(sinf+2*float(g(e)))+2*b*ntot+2*np.sum(np.maximum(dd-b, 0)*h2)/e; lo = min(lo, r_-left)
    return [rep(f"(8.1) one period of a stationary state, {cases} symbols x 84 pairs (eps, b)", lo), rep("(8.1) lower bound for the c", lc)]
def cut(seed, cases=20):                                               # (4.5) C <= 1+eps' for random contractions near a Toeplitz matrix
    rng = np.random.default_rng(seed); lo = lz = 9.; dir_ = 0.
    for t in range(cases):
        nn = 4096; th_ = 2*np.pi*np.arange(nn)/nn; k1, d0, mm = int(rng.integers(2, 12)), int(rng.integers(6, 20)), int(rng.integers(50, 80)); k2 = 2*k1; mp = mm-k2; q = 10**rng.uniform(-3, -.5); am = np.clip(.5+.5*np.cos(th_-rng.uniform(0, 6)), 1e-9, 1)**rng.uniform(.3, 2)*(1-10**rng.uniform(-4, -1)); rh = am*np.exp(1j*(rng.uniform(-3, 3)*np.sin(th_)+int(rng.integers(0, 4))*th_)); gap = 1-abs(rh)**2; ze = pk.step(gap/q-1); y = ze/np.sqrt(gap)
        f = lambda s: np.fft.fft(s)/nn; rd, yl = f(rh), f(y).conj(); kk = np.abs(np.fft.fftfreq(nn, 1/nn).round().astype(int)); ty, tr = np.abs(yl[kk > k1]).sum(), np.abs(rd[kk > min(k2-k1, d0)]).sum(); far = int(rng.integers(0, 30)); ii = np.arange(1-k1-d0-far, mm+1); jj = np.arange(1-k1, mp+k1+1)
        Bl = rd[np.subtract.outer(ii, jj) % nn]; E = rng.normal(size=Bl.shape)+1j*rng.normal(size=Bl.shape); e5 = 10**rng.uniform(-5, -1); E *= e5/np.linalg.norm(E, 2); Bt = Bl+E; Bt = Bt/max(1, np.linalg.norm(Bt, 2)); e5 = np.linalg.norm((Bt-Bl)[far:], 2)          # the first `far` rows are the packets of section 4 that are not near
        Y = np.array([[yl[(j-k) % nn] if abs(j-k) <= k1 else 0 for k in range(1, mp+1)] for j in jj]); C = Y.T@(np.eye(len(jj))-Bt.conj().T@Bt)@Y.conj(); lo = min(lo, (1+ty)**2-1+(q**-.5+ty)**2*(tr**2+2*e5)+1-ev(C)[-1]); e6 = np.linalg.norm(Bt-Bl, 2); lz = min(lz, (1+e6)**2/q*(1+1e-12)-(np.abs(Bt@Y.conj())**2).sum(0).max())          # section 7: norm of the functions that belong to the c, before the factor (1+eps')^(-1/2) <= 1
        if t < 3: M = np.block([[np.eye(len(ii)), Bt], [Bt.conj().T, np.eye(len(jj))]]); dv = np.hstack([-Bt.conj().T, np.eye(len(jj))]); ek = Y.T@dv; dir_ = max(dir_, np.abs(ek@M@ek.conj().T-C).max(), np.abs((ek@M)[:, :len(ii)]).max())     # [z_i, z_j^*] of (f, a); d_j = a_j - sum B_ij^* f_i; e_k = sum y_l d_{k+l}
    return [rep(f"(4.5) largest eigenvalue of [e_k, e_k'^*] <= 1+eps', {cases} random reflection laws with errors", lo), rep("      C computed directly from (4.1), (4.3), and [e_k, f_i^*] = 0: minus largest difference", -dir_), rep("section 7: |Z~_(m'+k)|^2 <= (1+eps_5)^2/q", lz)]
def continuity(seed, cases=1500):                                      # (3.2): |S(F|E) - S'(F|E)| <= 8 d k g(2N/d) + 4 g(d) for two states with the trace distance d and at most N quanta in each of the k oscillators of F
    rng = np.random.default_rng(seed); vn = lambda p: float(-(p[p > 1e-15]*np.log(p[p > 1e-15])).sum()); lo = lg = lp = 9.; nl, nE = 12, 6; num = np.repeat(np.arange(nl), nE)
    def state(beta, rk): X = (rng.normal(size=(nl*nE, rk))+1j*rng.normal(size=(nl*nE, rk)))*np.exp(-beta*num/2)[:, None]; r_ = X@X.conj().T; return r_/np.trace(r_).real
    cond = lambda r_: vn(ev(r_))-vn(ev(np.einsum('iaib->ab', r_.reshape(nl, nE, nl, nE)))); bnd = lambda k, N, d: 8*d*k*float(g(2*N/d))+4*float(g(d))
    for t in range(cases):                                            # one oscillator with at most 11 quanta, E of dimension 6; the second state has a small part with many quanta, or is turned a little
        r1 = state(rng.uniform(0, 6), rng.integers(1, 7)); p = 10**rng.uniform(-5, -.4)
        if t % 2: r2 = (1-p)*r1+p*state(rng.uniform(-3, 1), rng.integers(1, 40))
        else: H = rng.normal(size=(nl*nE, nl*nE))+1j*rng.normal(size=(nl*nE, nl*nE)); e, U = np.linalg.eigh(H+H.conj().T); U = (U*np.exp(1j*p*e/20))@U.conj().T; r2 = U@r1@U.conj().T
        d = float(np.abs(ev(r1-r2)).sum()/2); N = max(np.diag(r1).real@num, np.diag(r2).real@num)
        if d <= .5: b_ = bnd(1, N, d); lo = min(lo, 1-abs(cond(r1)-cond(r2))/b_)
    for t in range(cases):                                            # pure Gaussian states of E, F, R (2, 1 to 3, 4 oscillators) and the same after a small Gaussian unitary of everything
        k = int(rng.integers(1, 4)); n_ = 6+k; J = np.block([[np.zeros((n_, n_)), np.eye(n_)], [-np.eye(n_), np.zeros((n_, n_))]]); u = np.linalg.qr(rng.normal(size=(n_, n_))+1j*rng.normal(size=(n_, n_)))[0]; O = np.block([[u.real, -u.imag], [u.imag, u.real]]); r_ = np.exp(rng.uniform(0, rng.uniform(.05, 1.5), n_)); V1 = O@np.diag(np.r_[r_**2, r_**-2])@O.T
        H = rng.normal(size=(2*n_, 2*n_)); H = J@(H+H.T)*10**rng.uniform(-5, -1.3); Se = np.eye(2*n_); term = np.eye(2*n_)
        for j in range(1, 25): term = term@H/j; Se = Se+term
        V2 = Se@V1@Se.T; d = max(1-1/np.sqrt(np.linalg.det((V1+V2)/2)), 0)**.5; sub = lambda V, i: V[np.ix_(np.r_[i, i+n_], np.r_[i, i+n_])]; ent = lambda V, i: float(g(np.maximum(np.abs(np.linalg.eigvals(1j*sub(J, i)@sub(V, i)))-1, 0)/2).sum()/2); iE, iF, iR = np.arange(2), np.arange(2, 2+k), np.arange(2+k, n_)
        c1, c2 = [ent(V, np.r_[iF, iR])-ent(V, iR) for V in (V1, V2)]; lp = min(lp, -abs(c1+ent(V1, np.r_[iE, iF])-ent(V1, iE))); N = max((np.trace(sub(V, iF))-2*k)/4/k for V in (V1, V2))
        if 1e-7 < d <= .5: lg = min(lg, 1-abs(c1-c2)/bnd(k, N, d))
    return [rep(f"(3.2) continuity of S(F|E), {cases} pairs of states of an oscillator and a finite system, relative to the bound", lo), rep(f"(3.2) S(F|R) of pure Gaussian states and disturbed ones, {cases} pairs, relative to the bound", lg), rep("      S(F|R) = -S(F|E) in a pure state: minus largest difference", lp, 1e-6)]
def counts(seed, cases=200000):                                        # (2.7) and the number D_un of lattice packets in no period, (9.2); slot from 0 to L, packets at the times lam + (p-1)P + s + iT
    rng = np.random.default_rng(seed); T = 1.; m = rng.integers(1, 60, cases); P = m*T; lam = P*rng.uniform(1.01, 5, cases); L = 2*lam+P*rng.uniform(2, 60, cases); s = P*rng.random(cases); nP = np.floor((L-2*lam)/P).astype(int)-1; used = nP*m
    first, last = lam+s+T, lam+(nP-1)*P+s+m*T; tot = np.floor((L+lam-lam-s)/T)-np.ceil((-lam-lam-s)/T)+1                    # packets with times in [-lam, L+lam]
    return [rep("(2.7) L - 2 lam - 2P <= n_P P <= L - 2 lam", min((nP*P-(L-2*lam-2*P)).min(), (L-2*lam-nP*P).min())), rep("section 2: all packets of the periods lie between lam and L - lam", min((first-lam).min(), (L-lam-last)[nP > 0].min())), rep("(9.2) packets between -lam and L+lam that are in no period <= (4 lam + 2P)/T + 1", ((4*lam+2*P)/T+1-(tot-used)).min())]
def reflection_error(seed, cases=3000):                                # (7.3), the term with eps_5: several channels, errors of B that mix them, second moments with any correlations
    rng = np.random.default_rng(seed); lo = 9.
    for t in range(cases): ch, ni, k = rng.integers(1, 4), rng.integers(2, 9), rng.integers(1, 7); G = rp(rng, ch*ni); Th = (rng.normal(size=(ch*ni, k))+1j*rng.normal(size=(ch*ni, k)))*10**rng.uniform(-3, 0); lo = min(lo, (np.linalg.norm(Th, 2)**2*np.trace(G).real-np.trace(Th.conj().T@G@Th).real)/(np.linalg.norm(Th, 2)**2*np.trace(G).real))
    return [rep(f"(7.3) sum_k <delta_k^4, G delta_k^4> <= |Theta|^2 Tr G, up to three channels, {cases} cases, relative", lo)]
def klein(seed, floor=0., cases=3000):                                 # (9.3) Klein + Jensen; also with a small number added to N, and values of N down to 1e-30
    rng = np.random.default_rng(seed); lo = 9.
    for t in range(cases): d = rng.integers(2, 12); k = rng.integers(1, d+1); N = 10**rng.uniform(-30 if floor else -6, 1, d); Np = N+floor; Q, _ = np.linalg.qr(rng.normal(size=(d, k))+1j*rng.normal(size=(d, k))); X = rp(rng, k)*10**rng.uniform(-5, 1); lo = min(lo, np.trace(Q.conj().T@(N[:, None]*Q)).real+k*floor+np.trace(X@(Q.conj().T@(np.log1p(1/Np)[:, None]*Q))).real-TG(X))
    return [rep(f"(9.3) Tr g(X) <= Tr_Q N + (number added to N) dim Q + Tr X h, number added {floor:.0e}, {cases} cases", lo)]
def trace_bound(Li, lam):                                              # Lemma D: functions with |F - chi F| <= 1e-3 in the norm of Section 3.1 (positive-frequency part)
    TT = 6*Li; wm = 24*np.log(Li)/lam/6; w = 2*np.pi*np.arange(1, int(2.6*TT/2/np.pi))/TT; w = w[w >= wm]; nt = 6*len(w); t_ = (np.arange(nt)-nt//2)*TT/nt; ind = (np.abs(t_) <= Li/2).astype(float); lo = 9.; det = []
    M_ = (w**.5)[:, None]*(np.exp(1j*np.outer(w, t_))@(ind[:, None]*np.exp(-1j*np.outer(t_, w))))/nt*(w**-.5)[None]; U_, s_, V_ = np.linalg.svd(M_-np.eye(len(w))); Vq = V_.conj().T[:, s_ < 1e-3]
    for fN in (lambda w: 1/(np.exp(4*np.pi*w)-1)*w**4/(w**2+.1)**2, lambda w: np.exp(-w)*w, lambda w: (w > .5)*(w < 1.5)*1.): tr_ = float(np.sum(np.abs(Vq)**2*fN(w)[:, None])); lo = min(lo, (Li+lam)/2/np.pi*np.sum(fN(w))*2*np.pi/TT-tr_); det.append(tr_/(Li/TT*np.sum(fN(w))))
    return [rep(f"Lemma D: Tr P N <= (|I|+lambda)/(2 pi) int N, functions of one channel that lie in an interval, |I| = {Li:.0f}", lo), (True, "      Tr P N divided by |I|/(2 pi) int N: "+", ".join(f"{z:.3f}" for z in det))]
def section9(seed, nt_=96, nd=4, TL=22, lt=4):                       # section 9 as a whole: nd directions mu (axially symmetric waves), channels l = 0 ... nd-1, packets for l = 1, 2.  The slot is cut at fixed times of the original frame, the hole is displaced by yh, so the cuts are tilted in the frame x
    rng = np.random.default_rng(seed); W = 1.; T = 2*np.pi; TT = nt_*T; w1, w2, eta = .35, 1.35, .1; dw = W/nt_; w = dw*np.arange(int(.06/dw), int(2.2/dw)); n = len(w); L, lam = TL*T, lt*T; mu, wt = np.polynomial.legendre.leggauss(nd); yh = rng.uniform(.3, .45)*lam; ct = lambda X: X.conj().T
    Y = np.array([np.sqrt(wt*(l+.5))*np.polynomial.legendre.Legendre.basis(l)(mu) for l in range(nd)])                    # channel l as a vector over the directions (orthonormal)
    nt = 6*int(w[-1]/dw+1); t = (np.arange(nt)-nt/4)*TT/nt; fr = np.abs(np.fft.fftfreq(nt, 1/nt))*dw; E = np.exp(-1j*np.outer(t, w))*w**-.5; d = 1.2*T; th = pk.step(t/d)*pk.step((L-t)/d); A = np.fft.fft((1-th)[:, None]*E, axis=0)/nt*np.sqrt(fr)[:, None]; e, U = np.linalg.eigh(ct(A)@A); V = U[:, e < 1e-5]      # functions of one direction that lie in the slot (Section 3.1)
    ph = np.exp(-1j*np.outer(w, yh*mu))
    Sl = np.concatenate([np.stack([Y[l, j]*ph[:, j, None]*V for l in range(nd)]) .reshape(nd*n, -1) for j in range(nd)], axis=1)                    # all functions of the slot in the frame x, basis (l, w): orthonormal
    win = pk.window(w, w1, w2, eta)*((w > w1-eta) & (w < w2+eta)); N = np.array([.02*.3**l*w**3/(w**2+.1)*np.exp(-3*w)*10**(-9.*(l == 3)) for l in range(nd)]); fl = 1e-9; h = np.log1p(1/(N+fl)); A_ = (1, 2)
    R = rp(rng, Sl.shape[1], 2.); G = Sl@R@ct(Sl); G *= rng.uniform(.3, 3)*L/2/np.pi*N.sum()*dw/np.trace(G).real; dG = np.diag(G).real.reshape(nd, n); lhs = rhs = trQ = 0.; lo = l1 = 9.; ns = 6; hw = lambda f, k: np.interp(w+k*W, w, f, left=0, right=0)
    ht = np.array([(1-win**2)**2*h[l]+win**2*sum(hw(win, k)**2*hw(h[l], k) for k in (-1, 1)) if l in A_ else h[l] for l in range(nd)]); far = 0.
    for s in rng.random()*T/ns+np.arange(ns)*T/ns:
        tl = s+T*np.arange(nt_); one = np.sqrt(dw/W)*win[:, None]*np.exp(1j*np.outer(w, tl)); Lat = np.zeros((nd*n, 2*nt_), complex)
        for i, l in enumerate(A_): Lat[l*n:(l+1)*n, i*nt_:(i+1)*nt_] = one                                                                              # all packets of the lattice (the time axis is periodic)
        Qs = Sl-Lat@(ct(Lat)@Sl); u, sv, _ = np.linalg.svd(Qs, full_matrices=False); Q = u[:, sv > 1e-3]; tq = np.sum(np.abs(Q)**2*N.reshape(-1)[:, None]); lhs += TG(ct(Q)@G@Q)/ns; trQ += tq/ns; rhs += (tq+fl*Q.shape[1])/ns
        inn = np.r_[(tl < L+lam) | (tl > TT-lam)]; P = np.hstack([Q, Lat[:, np.r_[inn, inn]]]); far = max(far, np.abs(ct(P)@P-np.eye(P.shape[1])).max())
        for l in range(nd): full = (L+5*lam)/2/np.pi*N[l].sum()*dw; Nb = np.sum(win**2*N[l])*dw/W*(l in A_); lo = min(lo, 1-np.sum(np.abs(P[l*n:(l+1)*n])**2*N[l][:, None])/full); l1 = min(l1, (full-((L+2*lam)/T-1)*Nb-np.sum(np.abs(Q[l*n:(l+1)*n])**2*N[l][:, None]))/full)
    rhs += np.sum(ht*dG); return [rep(f"(9.3), (9.4): average over the offsets of Tr g on the functions orthogonal to the lattice, cuts tilted by {yh/lam:.2f} lambda, relative", 1-lhs/rhs), rep(f"Lemma D for the functions of all channels together and the packets (orthonormal up to {far:.0e}), relative", lo), rep("section 9: Tr_Q N_H <= (L+5 lambda)/(2 pi) int N_H - [(L+2 lambda)/T - 1] N_alpha in every channel, relative", l1)]
def logterm(ratios=(1., 3., 10., 100., 1000., 5000.)):                 # Lemma D: int |k| |chi^(k)|^2 dk <= 2/pi + (4/pi) ln(K(|I|+lambda/2)/2) + (part with |k| > K), chi = 1 on I with smooth edges of the length lambda/4
    lo = lp = 9e9
    for Li in ratios:                                                 # lambda = 1
        TT = 8*(Li+1); n = int(2**np.ceil(np.log2(256*TT))); t_ = (np.arange(n)-n//2)*TT/n; c = np.abs(np.fft.fft(pk.step(4*(Li/2+.25-np.abs(t_)))))*TT/n/np.sqrt(2*np.pi); k = np.abs(2*np.pi*np.fft.fftfreq(n, TT/n)); d = k*c**2*2*np.pi/TT
        lp = min(lp, (Li+.5)/np.sqrt(2*np.pi)-c.max(), np.sqrt(2/np.pi)-(k*c).max())
        for K in (10., 30., 100.): lo = min(lo, 2/np.pi+4/np.pi*np.log(K*(Li+.5)/2)+d[k > K].sum()-d.sum())
    return [rep(f"Lemma D: logarithmic term, |I|/lambda = {ratios[0]:.0f} ... {ratios[-1]:.0f}", lo), rep("Lemma D: pointwise bounds for the Fourier transform of chi", lp, 1e-6)]
def label_cost(seed, cases=400):                                       # (10.2), (10.5): pure states on N0 (x) F1 (x) F2 (x) Q (x) A (x) B.  The label is read off from A (what is left has the position and momentum A and other degrees of freedom B) with operators K_x = |x><x| (not orthogonal, sum K_x* K_x = 1), as with coherent states
    rng = np.random.default_rng(seed); vn = lambda A: (lambda e: float(-(e[e > 1e-15]*np.log(e[e > 1e-15])).sum()))(np.linalg.svd(A, compute_uv=False)**2); l3 = l4 = l5 = 9.; gain = big = 0.
    for t in range(cases):
        n0, f1, f2, q, a, b = rng.integers(2, 5), 2, 2, 2, rng.integers(2, 6), rng.integers(1, 4); psi = (rng.normal(size=(n0, f1, f2, q, a, b))+1j*rng.normal(size=(n0, f1, f2, q, a, b)))*np.exp(-rng.uniform(0, 4)*rng.random((n0, f1, f2, q, a, b))*3)
        if t % 2: z = np.zeros_like(psi); i = np.arange(min(n0, a)); z[i, rng.integers(0, 2, len(i)), rng.integers(0, 2, len(i)), 0, i, 0] = rng.dirichlet(np.ones(len(i))*3)**.5; psi = z+psi/np.linalg.norm(psi)*10**rng.uniform(-3, -.3)      # branches that the label tells apart
        psi /= np.linalg.norm(psi); nx = int(rng.integers(a, 4*a)); v = rng.normal(size=(a, nx))+1j*rng.normal(size=(a, nx)); e, U = np.linalg.eigh(v@v.conj().T); v = U@np.diag(e**-.5)@U.conj().T@v                          # sum_x |v_x><v_x| = 1; K_x = |v_x><v_x|/|v_x|
        S0, S1, S2 = vn(psi.reshape(n0, -1)), vn(psi.reshape(n0*f1, -1)), vn(psi.reshape(n0*f1*f2, -1)); left = S1-S2; right = 0.; SQ = vn(np.moveaxis(psi, 3, 0).reshape(q, -1)); Su = vn(psi.reshape(n0*f1*f2*q, -1)); big = max(big, S0-S1)
        for x in range(nx):
            z = np.einsum('i,nfgqib->nfgqb', v[:, x].conj(), psi); px = np.linalg.norm(z)**2                                    # state for given x (the vector |x> of A splits off)
            if px > 1e-14: z = z/px**.5; right += px*(vn(z.reshape(n0*f1, -1))-vn(z.reshape(n0*f1*f2, -1))); l5 = min(l5, vn(np.moveaxis(z, 2, 0).reshape(f2, -1))-(vn(z.reshape(n0*f1, -1))-vn(z.reshape(n0*f1*f2, -1))))
        l3 = min(l3, right-left); gain = max(gain, right-left); l4 = min(l4, (S0-S1)+(S1-S2)+SQ-(S0-Su))
    return [rep(f"(10.2) S(R_1) - S(R_2) <= sum_x p_x [S_x(R_1) - S_x(R_2)], label read off from what is left, {cases} states (largest difference {gain:.2f})", l3), rep("(10.5) S(R(u_P)) - S(R(u)) <= sum over the slots + S(Q)", l4), rep("section 10: S_x(R_1) - S_x(R_2) <= S_x(F) (labels that are left out)", l5)]
def label_before(seed, cases=400):                                     # (10.3): label read off from all earlier radiation N0 (x) Q with K operators P_x, sum P_x* P_x = 1; Q (waves that straddled earlier cuts) belongs to what is left in the bookkeeping of the slots; pure states on N0 (x) Q (x) F (x) R'
    rng = np.random.default_rng(seed); vn = lambda A: (lambda e: float(-(e[e > 1e-15]*np.log(e[e > 1e-15])).sum()))(np.linalg.svd(A, compute_uv=False)**2); lo = 9.; need = 0.
    for t in range(cases):
        n0, q, f, r, K = rng.integers(2, 6), rng.integers(1, 4), rng.integers(2, 4), rng.integers(2, 9), int(rng.integers(2, 6)); nq = n0*q; psi = (rng.normal(size=(nq, f, r))+1j*rng.normal(size=(nq, f, r)))*np.exp(-rng.uniform(0, 5)*rng.random((nq, f, r)))
        if t % 2: z = np.zeros_like(psi); k = np.arange(min(nq, r)); z[k, 0, k] = 1.; psi = z/np.linalg.norm(z)+psi/np.linalg.norm(psi)*10**rng.uniform(-3, -.3)      # earlier radiation and hole strongly entangled: here the label does cost something
        psi /= np.linalg.norm(psi); V = np.linalg.qr(rng.normal(size=(nq*K, nq))+1j*rng.normal(size=(nq*K, nq)))[0].reshape(K, nq, nq)
        if t % 4 == 1: V = np.zeros((K, nq, nq)); V[rng.integers(0, K, nq), np.arange(nq), np.arange(nq)] = 1.                                                          # projections
        left = vn(psi.reshape(n0, -1))-vn(np.moveaxis(psi.reshape(n0, q, f, r), 1, 2).reshape(n0*f, -1)); m = H = 0.                                              # S(R(u_(nu-1))) - S(R(u_nu)) = S(N0) - S(N0 F)
        for x in range(K):
            z = np.einsum('ij,jfr->ifr', V[x], psi); px = np.linalg.norm(z)**2
            if px > 1e-14: z = z/px**.5; m += px*(vn(z.reshape(nq, -1))-vn(z.reshape(nq*f, -1))); H -= px*np.log(px)                                                  # S_x(F R') - S_x(R') = S_x(N0 Q) - S_x(N0 Q F)
        lo = min(lo, m+H-left); need = max(need, left-m)
    return [rep(f"(10.3) label read off from the earlier radiation: S(R_1) - S(R_2) <= sum_x p_x [...]_x + entropy of p_x, {cases} states (largest cost {need:.2f})", lo)]
def straddle(cuts, TT=2600., ua=100., u=2300., w0=.12, w3=1.3, wa=.02, Om=1.6, d=25.):          # section 10, waves that straddle a cut: one channel, periodic time axis, function spaces of Section 3.1.  Q = functions of N(u) that are orthogonal to the functions before u_P and of the slots
    k = np.arange(max(1, int(np.ceil(wa*TT/2/np.pi))), int(Om*TT/2/np.pi)+1); w = 2*np.pi*k/TT; nt = 5*k[-1]; t = np.arange(nt)*TT/nt; fr = np.abs(np.fft.fftfreq(nt, 1/nt))*2*np.pi/TT; E = np.exp(-1j*np.outer(t, w))*w**-.5; ct = lambda X: X.conj().T; rng = np.random.default_rng(5)
    def space(a, b, delta): th = pk.step((t-a)/d)*pk.step((b-t)/d); A = np.fft.fft((1-th)[:, None]*E, axis=0)/nt*np.sqrt(fr)[:, None]; e, U = np.linalg.eigh(ct(A)@A); return U[:, e < delta]          # |(1-theta) F|^2 <= delta
    K = space(ua, u, 1e-6); edges = [ua, *cuts, u]; X = np.hstack([K@(ct(K)@space(a, b, 1e-10)) for a, b in zip(edges[:-1], edges[1:])]); near = np.linalg.norm(ct(X)@X-np.eye(X.shape[1]), 2); Qx, _ = np.linalg.qr(X); C_ = ct(K)@Qx; e, U = np.linalg.eigh(np.eye(K.shape[1])-C_@ct(C_)); Q = K@U[:, e > .5]
    ws = pk.step((w-w0)/w0)*pk.step((w3-w)/(w3/2)); out = []; low = 9.; mult = lambda f: (E*w).conj().T@(f[:, None]*E)/nt                  # C_f: multiplication of the field function by f, as a matrix between functions of the frequency
    for r in (50., 100., 200., 400.):                                # rho
        dist = np.min([np.abs(t-c) for c in edges], axis=0); chi = pk.step((dist-r/2)/(r/2))*(t > ua)*(t < u); C1 = mult(chi); out.append(np.linalg.norm(C1@(ws[:, None]*Q), 2)); C2 = mult(1-chi)
        for i in range(20): Y = (rng.normal(size=(len(w), 3))+1j*rng.normal(size=(len(w), 3)))*np.exp(-rng.uniform(0, 6)*w)[:, None]; Y = Q@(ct(Q)@Y)+(i % 2)*Y*10**rng.uniform(-3, 0); n2 = lambda Z: np.sum(abs(Z)**2); low = min(low, (2*n2((1-ws)[:, None]*Y)+2*n2(ws[:, None]*(ct(C2)@Y))-n2(ct(Q)@Y))/n2(Y)+3*out[-1])                    # second moments G = Y Y*, half of them only in Q
    return [rep(f"section 10: {K.shape[1]} functions of N(u), {X.shape[1]} of them before u_P and in the slots (orthonormal up to {near:.0e}), {Q.shape[1]} in Q; part of the functions of Q with 2 w_0 < w < w_3/2 that is farther than rho from all cuts, w_0 rho = 6, 12, 24, 48: "+", ".join(f"{z:.0e}" for z in out), min(1e-3-out[-1], min(-np.diff(out)))), rep("section 10: quanta in Q <= 2 N_w + 2 N_cut, random second moments, relative", low)]
def around(cuts, TT=2600., ua=100., u=2300., wa=.02, Om=1.6, d=25.):   # section 10, "An algebra for a single cut around N_nu": the functions that are added to those of the slots (cut-off functions of Section 3.1) commute with them up to numbers that vanish with the delta of the slots
    k = np.arange(max(1, int(np.ceil(wa*TT/2/np.pi))), int(Om*TT/2/np.pi)+1); w = 2*np.pi*k/TT; nt = 5*k[-1]; t = np.arange(nt)*TT/nt; f = np.fft.fftfreq(nt, 1/nt)*2*np.pi/TT; E = np.exp(-1j*np.outer(t, w))*w**-.5; ct = lambda X: X.conj().T; rev = np.concatenate([[0], np.arange(nt-1, 0, -1)]); out = []
    def space(a, b): th = pk.step((t-a)/d)*pk.step((b-t)/d); A = np.fft.fft((1-th)[:, None]*E, axis=0)/nt*np.sqrt(abs(f))[:, None]; return (th, *np.linalg.eigh(ct(A)@A))
    tk, ek, Uk = space(ua, u); K = Uk[:, ek < 1e-6]; edges = [ua, *cuts, u]; sp = [space(a, b) for a, b in zip(edges[:-1], edges[1:])]
    for ds in (1e-10, 1e-12, 1e-14):
        G = [(th, U[:, e < ds]) for th, e, U in sp]; Qx, _ = np.linalg.qr(np.hstack([K@(ct(K)@g) for _, g in G])); C_ = ct(K)@Qx; e, U = np.linalg.eigh(np.eye(K.shape[1])-C_@ct(C_)); Q = K@U[:, e > .5]      # functions of K orthogonal to the projections of the functions of the slots
        hS = np.fft.fft(np.hstack([th[:, None]*(E@g) for th, g in G]), axis=0)/nt; hQ = np.fft.fft(tk[:, None]*(E@Q), axis=0)/nt; out.append(max(np.linalg.norm(ct(hQ)@(f[:, None]*hS), 2), np.linalg.norm(ct(hQ)@(f[:, None]*hS[rev].conj()), 2)))     # commutators [phi(F), phi(G)*] and [phi(F), phi(G)] of the smeared fields, all frequencies
    return [rep("section 10, algebra for a single cut around the slots: commutators of the added functions with the modes of the slots for delta = 1e-10, 1e-12, 1e-14 of the slots: "+", ".join(f"{z:.0e}" for z in out), min(1e-4-out[0], min(-np.diff(out))))]
def any_state(seed, cases=60):                                         # section 1, remark to (5): for every state there is an ideal hole with the numbers B_lin and exactly the same second moments, f = B a + D b, D = (1-BB*)^(1/2), a in the vacuum, N_b = D^-1 G D^-1
    rng = np.random.default_rng(seed); n = 1024; th = 2*np.pi*np.arange(n)/n; lo, er = 9., 0.
    for t in range(cases):
        c = (rng.normal(size=7)+1j*rng.normal(size=7))*np.exp(-.5*np.arange(7)); r = np.exp(1j*np.outer(th, np.arange(-3, 4)))@c; r = r/abs(r).max(); rc = np.fft.fft(r)/n          # |r| <= 1, with the value 1 at one frequency
        m = int(rng.integers(5, 40)); i = np.arange(-int(rng.integers(0, 60)), m+1); B = rc[(i[:, None]-np.arange(1, m+1)[None]) % n]; e, U = np.linalg.eigh(np.eye(len(i))-B@B.conj().T); D, Di = (U*np.sqrt(e))@U.conj().T, (U/np.sqrt(e))@U.conj().T
        X = rng.normal(size=(len(i), 4))+1j*rng.normal(size=(len(i), 4)); G = X@X.conj().T; Nb = Di@G@Di; lo = min(lo, e.min(), ev(Nb).min()/ev(Nb).max()+1e-12); er = max(er, abs(D@Nb@D-G).max()/abs(G).max(), abs(B@B.conj().T+D@D-np.eye(len(i))).max())
    return [rep(f"section 1, remark to (5): an ideal hole with B_lin and any given second moments, {cases} random cases (error {er:.0e}); smallest eigenvalue of 1-BB* and of N_b", min(lo, 1e-9-er))]
def bookkeeping(seed, cases=5000):                                    # the sums of sections 7 to 11 with random numbers: (7.2), (3.3), (3.2) -> (7.4); (8.1), (8.3) in (7.4) -> (8.4); section 9 -> (9.5); (0.1) summed -> (11.1)
    rng = np.random.default_rng(seed); a = b = c = d = e = f = 9.; U = lambda lo, hi, n=None: 10**rng.uniform(lo, hi, n)
    for t in range(cases):
        nA = int(rng.integers(1, 6)); T = rng.uniform(2, 5); m = int(U(np.log10(64), 4)); P = m*T; k2 = 2*int(m**.5); mp = m-k2; lam = U(1, 4); L = 2*lam+P*rng.uniform(2, 60); nP = int((L-2*lam)/P)-1; W = 2*np.pi/T
        e3, k1_, d5, q, eps = rng.uniform(0, .2), U(-4, 1), U(-14, 0), U(-9, -.31), U(-6, -.5); r = (1+e3)*L/(nP*P); N = U(-7, .5, nA); aa = U(-12, 0, nA); NA = N.sum()
        I, X1 = U(-6, 0, nA), U(-6, 0, nA); nb, Hb, bb = U(-6, 0, nA), U(-8, 1, nA), rng.integers(0, 50); sref = mp*(I+X1)/W+2*mp*g(eps)+2*bb*nb+Hb/eps                          # right side of (8.1) with (8.3)
        Np = r*NA/nA+d5; one = ((1+k1_)*r*sref+mp*g((1+1/k1_)*aa)+2*mp*g(d5/q)+k2*(r*g(N)+g(d5))).sum()+8*d5*m*nA*g(2*Np/d5)+4*g(d5)                                             # mean over the periods and offsets for one period: (7.2), (3.3), (3.2)
        err5 = 2*g(d5/q)+(1+e3)*(8*d5*g(2+2*NA/(nA*d5))+4/m*g(d5)); r74 = ((1+e3)*L/P*((1+k1_)*sref+k2*g(N))+nP*mp*g((1+1/k1_)*aa)+L/T*err5).sum(); main = ((1+e3)*L/P*((1+k1_)*sref+k2*g(N))+nP*mp*g((1+1/k1_)*aa)).sum(); a = min(a, 1-nP*one/r74); e = min(e, 1-nP*(nA*(2*mp*g(d5/q)+k2*g(d5))+8*d5*m*nA*g(2*Np/d5)+4*g(d5))/(L/T*nA*err5)); f = min(f, 1-abs(nP*(one-nA*(2*mp*g(d5/q)+k2*g(d5))-8*d5*m*nA*g(2*Np/d5)-4*g(d5))/main-1)*1e9)
        err = (1+e3)*(1+k1_)*(2*g(eps)+(2*bb*nb+Hb/eps)/m)+g((1+1/k1_)*aa)+(1+e3)*k2/m*g(N)+err5; r84 = ((1+e3)*(1+k1_)*L/2/np.pi*(I+X1)+L/T*err).sum(); b = min(b, 1-r74/r84)
        X = N*W*(1+U(-4, 1, nA)); H = U(-6, 1, nA); l95 = ((L+5*lam)/2/np.pi*X-((L+2*lam)/T-1)*N+(1+e3)*L/2/np.pi*H).sum(); r95 = ((1+e3)*L/2/np.pi*(X-N*W+H)+5*lam/2/np.pi*X+N).sum(); c = min(c, (r95-l95)/r95)
        s0, kk, ns = U(-4, -2), rng.uniform(0, .5), int(rng.integers(1, 9)); rh = rng.uniform(.2, 1, ns); fall = (1-e3)*s0*L/rh*(1+U(-6, 0, ns)); kp, kq = U(-4, 0), U(-4, 0)                          # (3c): fall of S_BH in every slot
        d = min(d, 1-((1+e3)*((1+k1_)*(1+kk)+kp+kq)*s0*L/rh).sum()/((1+e3)/(1-e3)*((1+kk)*(1+k1_)+kp+kq)*fall.sum()))
    return [rep(f"(7.4) from (7.2), (3.3), (3.2), {cases} random cases, relative", a+1e-12), rep("(7.4), the part with delta_5 alone, relative", e), rep("(7.4), the other part is the same on both sides", f), rep("(8.4) from (7.4), (8.1), (8.3), relative", b+1e-12), rep("(9.5) from Lemma D and (9.4), relative", c+1e-12), rep("(11.1) from (0.1) and (3c), relative", d+1e-12)]
if __name__ == "__main__":
    jobs = [(gauss_max, 1), (gauss_max, 2), (gauss_max, 3), (matrices, 4), (matrices, 5), (scalars, 6), (finite_period, 7), (finite_period, 8), (finite_period, 9), (finite_period, 10), (cut, 11), (cut, 12), (klein, 13), (counts, 14), (reflection_error, 15), (trace_bound, 400., 100.), (trace_bound, 700., 120.), (logterm,), (section9, 16), (section9, 17), (label_cost, 18), (label_cost, 19), (label_before, 24), (label_before, 25), (straddle, (700., 1500.)), (straddle, (600., 1150., 1750.)), (any_state, 26), (around, (700., 1300., 1800.)), (klein, 20, 1e-9), (continuity, 21), (continuity, 22), (bookkeeping, 23)]
    with ProcessPoolExecutor(8) as ex: res = [r for f in [ex.submit(*j) for j in jobs] for r in f.result()]
    for good, line in res: print(line)
    print("ALL CHECKS PASSED" if all(r[0] for r in res) else "SOME CHECK FAILED")
