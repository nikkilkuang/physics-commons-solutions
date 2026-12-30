"""Numerical test of the uniform linear estimate (Proposition 6.1) for several holes, in weighted L2 norms.

For the linearised operator L at the glued metric the constant
    C(m) = sup { |u|_nu / |f|_(nu-2) :  L u = f + sum_a lambda_a Theta_a,  <u, Theta_a> = 0 },
    |u|_nu^2 = int w^(-2 nu - 3) |u|^2 dv,   |f|_(nu-2)^2 = int w^(-2(nu-2) - 3) |f|^2 dv,   w = min(1, m + distance to the centres),
is computed by a Lanczos iteration for S^T M_u S M_d (S = solution operator, M_u and M_d = weighted mass matrices; M_d carries the
weight of the dual norm of |f|_(nu-2)). The proposition (with the blow-up proof repeated in these norms) predicts that C(m) stays
bounded as m -> 0. The same number without the parameters lambda_a must grow like 1/m^2, because of the translations of the holes.
Elements of order 2 and 3 do not resolve this growth, elements of order 4 and 5 do (see README.txt).
Usage: uniform_inverse.py CONFIG order hhole grading maxh nu m1 m2 ...      (s = 1)"""
import sys, time, math
from static_fem import *

def top_singular(apply, M, n, steps=30, seed=0):
    """largest eigenvalue of an operator that is self-adjoint and positive in the inner product p.M p, by Lanczos with full reorthogonalisation"""
    rng = np.random.default_rng(seed); q = M @ rng.standard_normal(n); q /= math.sqrt(q @ (M @ q)); Q, MQ, al, be = [q], [M @ q], [], []; old = 0
    for k in range(steps):
        v = apply(Q[-1]); al.append(v @ MQ[-1])
        for _ in range(2):
            for q, mq in zip(Q, MQ): v = v - (v @ mq)*q
        b = math.sqrt(max(v @ (M @ v), 0)); T = np.diag(al) + np.diag(be, 1) + np.diag(be, -1); ev = np.linalg.eigvalsh(T); new = ev[-1]
        if k > 6 and abs(new - old) < 1e-4*new: break
        old = new; be.append(b); Q.append(v/b); MQ.append(M @ Q[-1])
    return new, k + 1

if __name__ == '__main__':
    name = sys.argv[1]; order = int(sys.argv[2]); hh, gr, mh, nu = map(float, sys.argv[3:7])
    print(f'{name} order={order} hhole={hh} grading={gr} maxh={mh} nu={nu}', flush=True)
    for m in map(float, sys.argv[7:]):
        t = time.time(); bg = Background(name, m, 1.0); P = Problem(bg, order=order, hhole=hh, grading=gr, maxh=mh); fr = np.nonzero(P.free)[0]; n = len(fr)
        z = P.zvals(); A = (P.matrix(z, np.zeros((len(z), 7))) + P.pen)[fr][:, fr].tocsr(); A.sort_indices(); At = A.T.tocsr(); At.sort_indices()
        w = np.minimum(1, m + np.min([np.linalg.norm(P.S.Xq.reshape(-1, 3) - np.array(q), axis=1) for q in bg.q], axis=0))
        def mass(weight):
            """matrix of int weight <u,k> dv"""
            W = (weight*P.w0*P.W).reshape(P.ne, P.nq); phi = P.S.phi; loc = np.einsum('eq,qa,qb->eab', W, phi, phi, optimize=True); c = P.S.conn; nn = P.nn
            m1 = sp.coo_matrix((loc.ravel(), (np.repeat(c, nn, axis=1).ravel(), np.tile(c, (1, nn)).ravel())), shape=(P.S.nnode,)*2).tocsr(); return sp.kron(sp.diags(P.mult), m1).tocsr()[fr][:, fr]
        Mu, Md = mass(w**(-2*nu - 3)), mass(w**(2*(nu - 2) + 3))
        sv = pypardiso.PyPardisoSolver(); sv.factorize(A)
        def so(trans, b):
            """solves A x = b, or A^T x = b if trans, with the one factorisation of A"""
            sv.set_iparm(12, 2 if trans else 0); x = sv.solve(A, b); assert np.abs((At if trans else A) @ x - b).max() < 1e-6*np.abs(b).max(); return x
        B = np.stack([P.lin(batched(v_border, z, P.Th[a], P.bgd))[fr] for a in P.keys], axis=1); K = np.stack([P.cons[a][fr] for a in P.keys], axis=1)
        AB = np.stack([so(False, b) for b in B.T], axis=1); AK = np.stack([so(True, b) for b in K.T], axis=1); G1, G2 = K.T @ AB, B.T @ AK
        def S(b): x = so(False, b); return x - AB @ np.linalg.solve(G1, K.T @ x)
        def St(b): x = so(True, b); return x - AK @ np.linalg.solve(G2, B.T @ x)
        c1, k1 = top_singular(lambda p: St(Mu @ S(Md @ p)), Md, n); c0, k0 = top_singular(lambda p: so(True, Mu @ so(False, Md @ p)), Md, n)
        sv.free_memory(everything=True)
        print(f'   m={m:.0e} ne={P.ne} unknowns={n}:  C(m) with the parameters lambda_a: {math.sqrt(c1):8.3f}  (Lanczos steps {k1});  without them: {math.sqrt(c0):.3e}  (steps {k0});  time {time.time()-t:.0f}s', flush=True)
