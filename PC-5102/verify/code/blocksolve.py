"""Direct solver for K(lam) = lam^2 M0 + lam M1 + M2 in the weak-form multi-element discretisation: static condensation onto the interface nodes.
Exact elimination (no iteration, no approximation); cost ~ sum N_e^3 instead of (sum N_e)^3. Optional: static=True replaces the l=0 rows at x=0 by the
regularity condition (Mode.static_rows); border=(B,C) solves [[K,B],[C,0]] (needed for the 2-dimensional kernel {dM,da} of the static m=0 problem).
For static=True the element that contains the horizon is NOT condensed: its Dirichlet problem is singular for m=0 (the dual zero modes L_zeta g,
zeta=Theta(r-r_+)d_T etc., are supported on the horizon), so its nodes are kept in the Schur system."""

import numpy as np, scipy.linalg as sl


def sub(md, lam, R, C, static=False):
    """K restricted to row nodes R and column nodes C (all channels); ordering (node, channel) with the node running fastest"""
    nq = md.nq
    nR, nC = len(R), len(C)
    K = np.zeros((nR * nq, nC * nq), complex, order="F")
    K4 = K.reshape((nR, nq, nC, nq), order="F")
    D1, D2 = md.Dx[np.ix_(R, C)], md.Dxx[np.ix_(R, C)]
    com, iR, iC = np.intersect1d(R, C, return_indices=True)
    lg, cx = lam * md.gtx[R], md.cxx[R]
    B = lg[:, None] * D1 + cx[:, None] * D2
    for p in range(nq):
        K4[:, p, :, :] = md.Cx[p][:, R].T[:, None, :] * D1[:, :, None]
        if len(com):
            K4[iR, p, iC, :] += (lam * md.Ct[p][:, com] + md.C0[p][:, com] + lam**2 * md.a**2 * md.s2[p][:, None]).T
            K4[iR, p, iC, p] += lam**2 * md.gtt[com]
        K4[:, p, :, p] += B
    if static and 0 in R:
        i0 = int(np.where(np.asarray(R) == 0)[0][0])
        j0 = np.where(np.asarray(C) == 0)[0]
        for p, l in enumerate(md.lq):
            if l == 0:
                K4[i0, p, :, :] = np.outer(md.Dx[0][C], md.d0["x"][p] + md.C0[p, :, 0])
                if len(j0):
                    K4[i0, p, j0[0], :] += md.d0["z"][p]
    return K


class BlockLU:
    def __init__(self, md, lam, static=False, border=None):
        self.md = md
        st = np.concatenate([[0], np.cumsum(md.N)])
        K = len(md.N)
        self.I = np.asarray(md.interfaces, int)
        nF = len(self.I)
        self.S = [np.arange(st[e] + (e > 0), st[e + 1] + (e == K - 1)) for e in range(K)]
        if static:
            self.I = np.concatenate([self.I, self.S[-1]])
            self.S = self.S[:-1]
            K -= 1
        nI = len(self.I)
        self.adj = [[k for k in (e - 1, e) if 0 <= k < nF] for e in range(K)]
        self.lu, self.Z, self.KI = [], [], []
        nq = md.nq
        Sc = sub(md, lam, self.I, self.I).reshape((nI, nq, nI, nq), order="F")
        self.nb = 0
        if border is not None:
            B, C = (np.asarray(z, complex) for z in border)
            k = self.nb = B.shape[1]
            B4, C4 = B.reshape(nq, md.nx, k), C.reshape(k, nq, md.nx)
            self.ZB = []
            self.C = [C4[:, :, S].reshape(k, -1) for S in self.S]
            pk = lambda A, S: A[:, S].reshape(nq * len(S), -1)  # (channel, node) with node fastest
            BI = B4[:, self.I].copy()
            CI = C4[:, :, self.I].copy()
            D = np.zeros((k, k), complex)
        for e in range(K):
            J = self.I[self.adj[e]]
            lu = sl.lu_factor(sub(md, lam, self.S[e], self.S[e], static), overwrite_a=True, check_finite=False)
            Z = sl.lu_solve(lu, sub(md, lam, self.S[e], J, static), overwrite_b=True, check_finite=False)
            KI = sub(md, lam, J, self.S[e])
            na = len(J)
            Sc[np.ix_(self.adj[e], range(nq), self.adj[e], range(nq))] -= (KI @ Z).reshape((na, nq, na, nq), order="F")
            self.lu.append(lu)
            self.Z.append(Z)
            self.KI.append(KI)
            if self.nb:
                ZB = sl.lu_solve(lu, pk(B4, self.S[e]), check_finite=False)
                self.ZB.append(ZB)
                BI[:, self.adj[e]] -= (KI @ ZB).reshape(nq, na, k)
                CI[:, :, self.adj[e]] -= (self.C[e] @ Z).reshape(k, nq, na)
                D -= self.C[e] @ ZB
        Sc = Sc.reshape((nI * nq, nI * nq), order="F")
        if self.nb:
            Sc = np.block([[Sc, BI.reshape(nq * nI, k)], [CI.reshape(k, -1), D]])
        self.Sc = sl.lu_factor(Sc, check_finite=False)

    def solve(self, b, g=None):
        """returns x, or (x, multipliers) for a bordered system"""
        md = self.md
        nq = md.nq
        B = b.reshape(nq, md.nx)
        y = []
        rI = B[:, self.I].astype(complex)
        h = np.zeros(self.nb, complex) if g is None else np.array(g, complex)
        for e, S in enumerate(self.S):
            v = sl.lu_solve(self.lu[e], B[:, S].reshape(-1), check_finite=False)
            y.append(v)
            rI[:, self.adj[e]] -= (self.KI[e] @ v).reshape(nq, -1)
            if self.nb:
                h -= self.C[e] @ v
        s = sl.lu_solve(self.Sc, np.concatenate([rI.reshape(-1), h]), check_finite=False)
        mu = s[len(s) - self.nb :]
        xI = s[: len(s) - self.nb].reshape(nq, -1)
        X = np.empty((nq, md.nx), complex)
        X[:, self.I] = xI
        for e, S in enumerate(self.S):
            X[:, S] = (y[e] - self.Z[e] @ xI[:, self.adj[e]].reshape(-1) - (self.ZB[e] @ mu if self.nb else 0)).reshape(nq, -1)
        return (X.reshape(-1), mu) if self.nb else X.reshape(-1)

    def solve_transposed(self, b):
        """x with K^T x = b (no border), from the same factorisation; used for the dual zero modes (projection.py)"""
        assert not self.nb
        md = self.md
        nq = md.nq
        B = b.reshape(nq, md.nx)
        rI = B[:, self.I].astype(complex)
        for e, S in enumerate(self.S):
            rI[:, self.adj[e]] -= (self.Z[e].T @ B[:, S].reshape(-1)).reshape(nq, -1)
        y = sl.lu_solve(self.Sc, rI.reshape(-1), trans=1, check_finite=False).reshape(nq, -1)
        X = np.empty((nq, md.nx), complex)
        X[:, self.I] = y
        for e, S in enumerate(self.S):
            X[:, S] = sl.lu_solve(
                self.lu[e], B[:, S].reshape(-1) - self.KI[e].T @ y[:, self.adj[e]].reshape(-1), trans=1, check_finite=False
            ).reshape(nq, -1)
        return X.reshape(-1)
