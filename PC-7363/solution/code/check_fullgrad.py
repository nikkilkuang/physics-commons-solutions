"""Exact test of the full derivative of B_l (solution.md, Sec. 4) by enumeration, without sampling: p = 5 states, f_0 = 0, l = 1 and 2, every vertex has 0, 1 or 2 children with given probabilities w.
For a degree law w that is not Poisson the formula reads
   p dB_l/df_b = (m/2) { G_b[P_l,P_l] - 2 G_b[P~_{l+1},P_l] + 2 sum_{k=1..l} m^k E[ log sum_a U_k(a) H(a-b) - log sum_a U'_k(a) H(a-b) ] } + const ,     m = mean degree,
where a vertex through which the path passes has its other children from the law w~_{D-1} = D w_D/m, so that the root message in U'_k is drawn from P~_{l+1} = F_{w~}(P_l) and the other children of v_j give P~_{l-j+1} = F_{w~}(P_{l-j}). For a Poisson law w~ = w, m = 2 alpha.
The derivative along df = (0, t, -t, -t, t) is compared with central differences of B_l.          usage: check_fullgrad.py"""
import numpy as np
p = 5; n = 1/p; A = np.arange(p); W = np.array([.25, .4, .35]); m = float(W @ [0, 1, 2]); WT = np.array([W[1], 2*W[2]])/m
def H(nu, f): return np.array([[nu @ f[(A-a+b) % p] for a in A] for b in range(p)]).transpose(2, 0, 1)          # H(a-b) = sum_c f(c-a+b) nu(c): [atom, b, a]
def types(P, f): q, nu = P; h = H(nu, f); b = np.flatnonzero(f > 0); return (q[:, None]*n*f[b]).ravel(), h[:, b].reshape(-1, p)          # one child: message and displacement
def F(P, f, w):          # law of the posterior of a vertex whose children have messages from P and number from w
    q, h = types(P, f); Q = [np.array([w[0]])]; V = [np.full((1, p), n)]
    if len(w) > 1: Z = n*h.sum(1); Q.append(w[1]*q); V.append(n*h/Z[:, None])
    if len(w) > 2: i, j = np.triu_indices(len(q)); g = h[i]*h[j]; Z = n*g.sum(1); Q.append(w[2]*q[i]*q[j]*np.where(i == j, 1, 2)); V.append(n*g/np.maximum(Z, 1e-300)[:, None])
    Q, V = np.concatenate(Q), np.concatenate(V); return Q[Q > 0], V[Q > 0]
def ElogZ(P, f, w):
    q, h = types(P, f); s = w[1]*float(q @ np.log(n*h.sum(1)))
    for i in range(0, len(q), 500): Z = n*(h[i:i+500] @ h.T); s += w[2]*float(q[i:i+500] @ np.log(np.where(Z > 0, Z, 1)) @ q)
    return s
def G(P1, P2, f): (q1, v1), (q2, v2) = P1, P2; h = H(v2, f); return np.array([float(q1 @ np.log(np.maximum(v1 @ h[:, b].T, 1e-300)) @ q2) for b in range(p)])          # G_b, b = 0 is not used
def start(): return np.array([1.]), np.eye(p)[:1]
def laws(f, l): P = [start()]; [P.append(F(P[-1], f, W)) for _ in range(l)]; return P
def B(f, l): P = laws(f, l)[-1]; return m/2*float(n*f[1:] @ G(P, P, f)[1:])-ElogZ(P, f, W)
def up(P, own, f):          # posterior of a vertex given its parent (message from P, any displacement) and its other children (own); weights of Bayes: the planted law
    q, h = types(P, f); u = (h[:, None, :]*own[1][None]).reshape(-1, p); s = u.sum(1); return (q[:, None]*own[0][None]).ravel(), u/s[:, None]
def Elog(P, PH, f, chunk=400000):
    h = H(PH[1], f); r = np.zeros(p)
    for i in range(0, len(P[0]), chunk): r += [float(P[0][i:i+chunk] @ np.log(np.maximum(P[1][i:i+chunk] @ h[:, b].T, 1e-300)) @ PH[0]) for b in range(p)]
    return r
if __name__ == "__main__":
    df = np.array([0, 1., -1., -1., 1.]); f = np.array([0, 1.7, .8, .8, 1.7]); f *= p/f.sum(); print("p = 5, f = (0, %.3f, %.3f, %.3f, %.3f), degree law %s, mean %.2f" % (*f[1:], W.tolist(), m))
    for l in (1, 2):
        P = laws(f, l); T = [F(P[j], f, WT) for j in range(l+1)]          # T[j] = P~_{j+1}
        g = [G(P[l], P[l], f)-2*G(T[l], P[l], f)]; U, V = P[l], T[l]
        for k in range(1, l+1): U, V = up(U, T[l-k], f), up(V, T[l-k], f); g.append(2*m**k*(Elog(U, P[l-k], f)-Elog(V, P[l-k], f)))
        c = np.cumsum([m/2*n*float(df[1:] @ x[1:]) for x in g]); e = 1e-3; D = lambda e: (B(f+e*df, l)-B(f-e*df, l))/(2*e); fd = (4*D(e)-D(2*e))/3
        print("l = %d (%d messages in P_l): explicit part %.9f, with the terms k <= 1..%d: %s; finite differences of B_l %.9f" % (l, len(P[l][0]), c[0], l, ", ".join("%.9f" % x for x in c[1:]), fd))
