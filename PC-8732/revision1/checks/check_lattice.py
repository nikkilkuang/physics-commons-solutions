#!/usr/bin/env python3
"""The point of the repair (section 6 of step4_stationarity.md).  Periodic time axis, so the averages can be computed exactly.
1. Random matrices of second moments G(w', w): the average over the positions of ONE lattice of period P keeps the elements with w-w' = 2 pi k/P; the average over positions and offsets keeps only the diagonal, (6.3).
2. A radiation field whose emission is modulated in time.  The mean number of quanta at every frequency is the same function N(w) for all offsets, but the bound S(F|C) from the second moments averaged over ONE lattice depends on
   the offset.  If the emission is modulated with the spacing T of the packets, it is LARGER than the stationary value for some offsets: so the original argument (one lattice) does not give the stationary value as an upper bound.
   (If it is modulated with the whole period P, it was below the stationary value for all offsets in this example.)  The average over all offsets is below the stationary value in both cases, as Lemmas A and B say.
3. Packets with sharp band edges, one per time T = 2 pi/W: here the average over one lattice is already stationary (no pair w-w' = 2 pi k/T, k != 0, inside the band).  With the smooth packets (2.1) this fails at the band edges."""
import barrier as br, packets as pk, numpy as np
from scipy.interpolate import CubicSpline
rng = np.random.default_rng(3); ok = True; g = br.g
def check(name, good, txt=""):
    global ok; ok &= bool(good); print(("ok   " if good else "FAIL ")+name+(": "+txt if txt else ""))
T_, W = 4., 2*np.pi/4.; nT = 240; TT = nT*T_; w = 2*np.pi*np.arange(1, 440)/TT; D = len(w); mper = 12; P = mper*T_; nP = nT//mper; U = lambda t: np.exp(1j*w*t)      # shift by t: psi -> U psi
X = rng.normal(size=(D, 60))+1j*rng.normal(size=(D, 60)); G = X@X.conj().T; dw = np.subtract.outer(w, w)
sh = lambda G, t: U(t).conj()[:, None]*G*U(t)[None]                                                    # <(Z')_t, G Z_t> = <Z', sh(G,t) Z>
lat = sum(sh(G, .37*P+p*P) for p in range(nP))/nP; k = dw*P/2/np.pi; comb = np.abs(k-k.round()) < 1e-9; check("1. average over one lattice: elements off the comb w-w' = 2 pi k/P vanish", np.abs(lat[~comb]).max() < 1e-9*np.abs(G).max(), f"{np.abs(lat[~comb]).max():.1e}")
check("   elements on the comb keep their absolute value (they are not fixed by the diagonal)", np.allclose(np.abs(lat[comb]), np.abs(G[comb])), f"{int(comb.sum())-D} such elements beside the diagonal, up to {np.abs(G[comb & (np.abs(k)>.5)]).max()/np.diag(G).real.mean():.2f} of it")
off = np.arange(64)*P/64*1.; allo = sum(sh(G, s+p*P) for s in np.arange(4*mper*4)*P/(4*mper*4) for p in range(nP))/(4*mper*4*nP); check("   average over positions and offsets: only the diagonal is left, (6.3)", np.abs(allo-np.diag(np.diag(G))).max() < 1e-9*np.abs(G).max(), f"{np.abs(allo-np.diag(np.diag(G))).max()/np.abs(G).max():.1e}")
# 2. modulated emission
r, Ga = br.table("lattice439", w, [(1, 1)])[(1, 1)]; w1, w2, eta, q = .45, .45+W, .15, .1; tr = np.sqrt(Ga); nt = 4*D; tt = np.arange(nt)*TT/nt; F = np.exp(-1j*np.outer(tt, w))/np.sqrt(nt)
fl = (w > w1+eta) & (w < w2-eta); zeta = np.where(fl, pk.step(Ga/q-1)*pk.step((w-w1)/eta-1)*pk.step((w2-w)/eta-1), 0); ry = r*zeta/tr; phi = np.where((w > w1-eta) & (w < w2+eta), pk.window(w, w1, w2, eta), 0)*np.sqrt(2*np.pi/TT/W)
ent = lambda N: float(g(np.linalg.eigvalsh((N+N.conj().T)/2)).sum()); cond = lambda N, d: ent(N)-ent(N[d:, d:]); j = np.arange(1, mper+1); Z = np.hstack([phi[:, None]*np.exp(1j*np.outer(w, j*T_)), -(ry*phi)[:, None]*np.exp(1j*np.outer(w, j*T_))])
for depth, per in ((.8, P), (.8, T_)):
    env = 1+depth*np.cos(2*np.pi*tt/per); K = F.conj().T@(env[:, None]*F); G = tr[:, None]*((K*(1/np.expm1(w/br.TH)*w**2/(w**2+.2**2)))@K.conj().T)*tr[None]; N = np.diag(G).real; ref = cond((Z.conj().T*N)@Z, mper)
    offs = np.arange(48)*P/48; S = []; Nm = 0.
    for s in offs: Nl = sum(Z.conj().T@sh(G, s+p*P)@Z for p in range(nP))/nP; S.append(cond(Nl, mper)); Nm = Nm+Nl/len(offs)
    S = np.array(S); dev = np.abs(Nm-(Z.conj().T*N)@Z).max()/np.abs(Nm).max()
    check(f"2. emission modulated with period {per/T_:.0f} T, depth {depth}: S(F|C) from ONE lattice of period {mper} T, divided by the stationary value, for different offsets", (S.max()/ref > 1.001) if per == T_ else (S.max()-S.min() > 1e-3*ref), f"{S.min()/ref:.4f} ... {S.max()/ref:.4f}")
    check("   second moments averaged over positions and offsets = stationary ones", dev < 1e-9, f"{dev:.1e}"); check("   mean over the offsets <= stationary value", S.mean() <= ref+1e-12, f"{S.mean()/ref:.4f}")
# 3. sharp band
G = X@X.conj().T; ps = ((w > .45+1e-9) & (w < .45+W-1e-9)).astype(float); one = sum(sh(G, .3+i*T_) for i in range(nT))/nT; A = ps[:, None]*one*ps[None]; check("3. sharp band of width 2 pi/T, average over one lattice of spacing T: stationary", np.abs(A-np.diag(np.diag(A))).max() < 1e-9*np.abs(G).max(), f"{np.abs(A-np.diag(np.diag(A))).max():.1e}")
Bm = phi[:, None]*one*phi[None]; check("   smooth packets (2.1), one per T: not stationary at the band edges", np.abs(Bm-np.diag(np.diag(Bm))).max() > 1e-6*np.abs(Bm).max(), f"largest element beside the diagonal {np.abs(Bm-np.diag(np.diag(Bm))).max()/np.abs(Bm).max():.2f} of the largest one")
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
