#!/usr/bin/env python3
"""The step from the true hole to the ideal hole (sections 3 and 7 of step4_stationarity.md): the error delta_5.  Exactly solvable hole as in check_toy.py (one channel, photon l = 1, real barrier, emission modulated in time; band from 0.2, where the packets c hold many quanta).
The ideal hole has f = t b + r' a exactly.  The true hole is changed by a small unitary V of everything that is not yet out (random, local in time): f_true = V f.  For the true hole the c's of the ideal hole do NOT commute with
the radiation that has gone out; they are used only in the ideal state.  Both states of the radiation come from pure states, so delta_5 = (1 - |<Psi|V|Psi>|^2)^(1/2) bounds their trace distance, with <Psi|V|Psi> = 1/det(1 + N(1 - V)).
Assumption 3 holds with eps_3 = 0 by definition: N_H is replaced by the true mean number N_slot(w) of the slot.          usage: check_toy3.py [processes]"""
import sys, barrier as br, packets as pk, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
g = br.g; ok = True; dag = lambda X: X.conj().T
def check(name, a, b, tol=1e-9):                                      # a <= b
    global ok; good = a <= b+tol; ok &= bool(good); print(f"  {'ok  ' if good else 'FAIL'} {name}: {a:.6g} <= {b:.6g}")
TT, L, lam = 900., 720., 60.; w = 2*np.pi*np.arange(1, int(2.3*TT/2/np.pi)+1)/TT; D = len(w); r, G = br.table(f"toy2_{D}", w, [(1, 1), (1, 2)])[(1, 1)]; tr = np.sqrt(G)
w1, w2, eta, q, m, k1, k2, d0 = .2, 1.7, .08, .05, 32, 8, 16, 10; W = w2-w1; T = 2*np.pi/W; mp = m-k2; P = m*T; nP = int((L-2*lam)/P)-1; ua = (TT-L)/2; t0 = ua+lam; js = np.arange(1-k1, mp+k1+1); first = np.arange(1-k1-d0, 1)
nt = 4*D; tt = np.arange(nt)*TT/nt; Ft = np.exp(-1j*np.outer(tt, w))/np.sqrt(nt); env = pk.step((tt-ua)/40)*pk.step((ua+L-tt)/40)*(1+.6*np.cos(2*np.pi*tt/T)); Kt = dag(Ft)@(env[:, None]*Ft)
nb = w**2/(w**2+.15**2)/np.expm1(w/br.TH); Gb = (Kt*nb)@dag(Kt); Gb = (Gb+dag(Gb))/2; e_, U_ = np.linalg.eigh(Gb); Gh = (U_*np.sqrt(np.maximum(e_, 0)))@dag(U_)
ent = lambda X: float(g(np.linalg.eigvalsh((X+dag(X))/2)).sum()); cond = lambda N, d: ent(N)-ent(N[d:, d:]); J = lambda A: ent(Gh@A@Gh)
Vf, Va = np.vstack([np.diag(tr), np.diag(r.conj())]).astype(complex), np.vstack([np.zeros((D, D)), np.eye(D)]).astype(complex)                 # f(w), a(w) in the space (b, a); the vector u stands for sum u_i^* z_i
rng = np.random.default_rng(11); c = np.arange(0, TT, 6.); Z = np.zeros((2*D, len(c)), complex)
for i, tc in enumerate(c): Z[:, i] = np.concatenate([np.exp(1j*w*tc), np.exp(1j*w*(tc+rng.uniform(-20, 20)))])*np.exp(-((np.concatenate([w, w])-rng.uniform(.1, 1.8))/.35)**2)*np.exp(1j*rng.uniform(0, 6.3))
ev, Uk = np.linalg.eigh((Z*rng.choice([-1, 1], len(c)))@dag(Z)); V_ = lambda eps: (Uk*np.exp(1j*eps*ev/abs(ev).max()))@dag(Uk); NN = np.zeros((2*D, 2*D), complex); NN[:D, :D] = Gb
inb = (w > w1-eta) & (w < w2+eta); phi = np.where(inb, pk.window(w, w1, w2, eta), 0)/np.sqrt(W)*np.sqrt(2*np.pi/TT); pack = lambda t: phi[:, None]*np.exp(1j*np.outer(w, np.atleast_1d(t)))
def symbols(Gf):                                                     # folded symbols for the true occupation
    occ = CubicSpline(w, np.diag(Gf).real*TT/L); B = pk.Band(w1, w2, eta, q, CubicSpline(w, r), lambda x: np.maximum(occ(x), 0), gam=CubicSpline(w, G)); kk, yc = B.fourier(B.y); _, rc = B.fourier(B.rho); tail = lambda c, k: np.abs(c[np.abs(kk) >= k]).sum()
    return B, {l: yc[l].conj() for l in range(-k1, k1+1)}, tail(yc, k1+1), tail(rc, min(k2-k1, d0)+1), np.abs(yc).sum()
def offset(arg):
    s, eps = arg; Vt = V_(eps)@Vf; Gt, Gi = [dag(X[:D])@Gb@X[:D] for X in (Vt, Vf)]; B, yl, ty, tR, Y1 = symbols(Gt); epsp = (1+ty)**2-1+(q**-.5+ty)**2*tR**2; sgn, ld = np.linalg.slogdet(np.eye(2*D)+NN@(np.eye(2*D)-V_(eps))); d5 = max(np.sqrt(-np.expm1(-2*ld)), np.linalg.norm(Gt-Gi, 2))
    Y = np.array([[yl.get(j-k, 0) for k in range(1, mp+1)] for j in js]); ry = r*np.where((w > w1+eta) & (w < w2-eta), pk.step(G/q-1)*pk.step((w-w1)/eta-1)*pk.step((w2-w)/eta-1), 0)/tr
    ut, ui = [np.zeros((2*D, 0), complex)]*2; St = Si = J(np.eye(D)); out = []; Nav = 0.; aa = 0.; com = com0 = 0.
    for p in range(nP):
        tp = t0+p*P+s; f = pack(tp+np.arange(1, m+1)*T); old = pack(t0+s+np.arange(1-k1-d0, max(m*p-k1-d0, -k1-d0)+1)*T); rf = np.hstack([old, pack(tp+first*T), f]); av = Va@pack(tp+js*T); rows = Vf@rf; Bt = dag(rows)@av; ek = (av-rows@Bt)@Y.conj(); ut, ui = np.hstack([ut, Vt@f]), np.hstack([ui, Vf@f]); com = max(com, abs(dag(ut)@ek).max()); com0 = max(com0, abs(dag(ui)@ek).max())      # the c's of the ideal hole and what has gone out of the true hole
        Tn, In = [J(np.eye(D)-u[:D]@dag(u[:D])) for u in (ut, ui)]; dT, dI = St-Tn, Si-In; St, Si = Tn, In; nq = np.trace(dag(f)@Gt@f).real; Nb = d5+nq/m; err = 8*d5*m*float(g(2*Nb/d5))+4*float(g(d5))                                      # (3.2)
        chi = (1+epsp)**-.5*rf@(Bt@Y.conj()); dl = chi-ry[:, None]*pack(tp+np.arange(1, mp+1)*T); aa += np.einsum('ik,ij,jk->', dl.conj(), Gt, dl).real; Zv = np.hstack([f[:, :mp], -chi]); Nt, Ni, Mg = dag(Zv)@Gt@Zv, dag(Zv)@Gi@Zv, dag(Zv)@Zv; Nav = Nav+Nt       # second moments: true, ideal, Gram matrix
        rest = lambda Gx: sum(float(g(np.real(np.vdot(v, Gx@v)))) for v in f[:, mp:].T)
        out.append((dT, dI, err, cond(Ni, mp)+rest(Gi), cond(Nt, mp), cond(Ni, mp), np.linalg.eigvalsh(Nt+d5*Mg-Ni)[0], np.trace(Mg).real))
    return np.array(out), Nav/nP, aa/nP/mp, d5, com, com0
if __name__ == "__main__":
    EPS = (3e-6, 3e-4, 3e-2); ns = int(m*(1+2*eta/W))+2; off = np.arange(ns)*P/ns; jobs = [(s, e) for e in EPS for s in off]; print(f"{D} modes, T = {T:.2f}, P = {P:.0f}, {nP} periods of {m} packets, k1 = {k1}, k2 = {k2}, q = {q}; {ns} offsets")
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 8) as ex: res = list(ex.map(offset, jobs, chunksize=4))
    for i, eps in enumerate(EPS):
        R = res[i*ns:(i+1)*ns]; X = np.array([z[0] for z in R]); d5 = R[0][3]; Gt = dag((V_(eps)@Vf)[:D])@Gb@(V_(eps)@Vf)[:D]; B, yl, ty, tR, Y1 = symbols(Gt); A = L/(nP*P); print(f"size of the disturbance {eps}: delta_5 = {d5:.2e}; largest commutator of a c of the ideal hole with what has gone out of the true hole: {max(z[4] for z in R):.1e}"); check("      the same for the ideal hole", max(z[5] for z in R), 1e-9)
        check("(3.2) S_x(F|R) - S0(F|R0), largest", (X[:, :, 0]-X[:, :, 1]).max(), X[:, :, 2].min()); check("      largest part of the bound that is used", (abs(X[:, :, 0]-X[:, :, 1])/X[:, :, 2]).max(), 1.); check("(3.3) S0(F|R0) - bound in the ideal state, largest", (X[:, :, 1]-X[:, :, 3]).max(), 0.)
        check("section 7: N0 <= N_x + delta_5 M, minus smallest eigenvalue", -X[:, :, 6].min(), 1e-10); check("section 7: Tr M", X[:, :, 7].max(), 2*mp/q); check("(7.2) S(N0) - S(N_x), largest", (X[:, :, 5]-X[:, :, 4]).max(), 2*mp*float(g(d5/q)))
        aa = np.mean([z[2] for z in R]); k = np.sqrt(max(aa, 1e-14)); id_ = np.arange(mp); tz = lambda f: np.array([[np.mean(f*np.exp(1j*B.th*T*(j-i))) for j in id_] for i in id_]); C_ = tz(-B.nu*B.rho*B.y); Nr = np.block([[tz(B.nu), C_], [dag(C_), tz(B.nu*abs(B.rho)**2*B.y**2)]]); Sr = cond(Nr, mp); nbar = B.nu.mean()
        err5 = 2*float(g(d5/q))+8*d5*float(g(2+2*nbar/d5))+4/m*float(g(d5)); avg = np.mean(X[:, :, 0].sum(1)); b74 = L/P*((1+k)*Sr+k2*float(g(nbar)))+nP*mp*float(g((1+1/k)*aa)); check("(7.4) mean over the offsets of the fall in the periods", avg, b74+L/T*err5); print(f"       without err_5 the bound is {b74:.4f}; (L/T) err_5 = {L/T*err5:.4f}")
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
