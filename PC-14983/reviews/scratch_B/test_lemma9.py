"""Vectorised version of the search for curved saddle triangles (Lemma 8). See test_lemma8.py for the notation."""
import os
os.environ['OMP_NUM_THREADS'] = '1'
import sys, time, numpy as np
A = np.array([[0., 0.], [1., 0.], [0., 1.]])

CUB = None      # (2,7) array of cubic coefficients (global per job)
def cub(x, y):
    u = 1-x-y; return [u*u*x, u*x*x, u*u*y, u*y*y, x*x*y, x*y*y, u*x*y]
def dcub(x, y):
    u = 1-x-y
    return [(-2*u*x+u*u, -2*u*x), (-x*x+2*u*x, -x*x), (-2*u*y, -2*u*y+u*u), (-y*y, -y*y+2*u*y), (2*x*y, x*x), (y*y, 2*x*y), (-x*y+u*y, -x*y+u*x)]
def F(K, x, y):          # K (...,6)
    u1 = 1-x-y; a = u1*x; b = u1*y; c = x*y
    P = K[..., 0]*a+K[..., 1]*b+K[..., 2]*c; Q = K[..., 3]*a+K[..., 4]*b+K[..., 5]*c
    cc = cub(x, y)
    for i in range(7): P = P+CUB[0, i]*cc[i]; Q = Q+CUB[1, i]*cc[i]
    return P, Q

def Jac(K, z):
    x, y = z; d = dcub(x, y)
    C = np.array([[sum(CUB[i, m]*d[m][j] for m in range(7)) for j in range(2)] for i in range(2)])
    return C+np.stack([np.stack([K[:, 0]*(1-2*x-y)-K[:, 1]*y+K[:, 2]*y, -K[:, 0]*x+K[:, 1]*(1-x-2*y)+K[:, 2]*x], -1),
                     np.stack([K[:, 3]*(1-2*x-y)-K[:, 4]*y+K[:, 5]*y, -K[:, 3]*x+K[:, 4]*(1-x-2*y)+K[:, 5]*x], -1)], -2)

def eigdir(J, lam):
    # eigenvector for eigenvalue lam (B,)
    v1 = np.stack([J[:, 0, 1], lam-J[:, 0, 0]], -1); v2 = np.stack([lam-J[:, 1, 1], J[:, 1, 0]], -1)
    n1 = np.linalg.norm(v1, axis=1); n2 = np.linalg.norm(v2, axis=1)
    v = np.where((n1 > n2)[:, None], v1, v2); return v/np.linalg.norm(v, axis=1)[:, None]

def residual(K, br, h=0.05, T=30.):
    """K (B,6), br (B,6) signs -> residual (B,3), nan if invalid"""
    B = len(K)
    r = np.cross(K[:, :3], K[:, 3:]); inv = 1/r; u = inv/inv.sum(1)[:, None]     # (u3,u2,u1)
    N = np.stack([u[:, 1], u[:, 0]], -1)
    X0 = []; SG = []; D = []; Z0 = []
    bad = np.zeros(B, bool)
    for i in range(3):
        a, b = A[i], A[(i+1) % 3]; m = 0.5*(a+b); d = m-N; d = d/np.linalg.norm(d, axis=1)[:, None]
        for (z, sg, tgt, col) in ((a, 1., b-a, 2*i), (b, -1., a-b, 2*i+1)):
            J = Jac(K, z)*sg; tr = J[:, 0, 0]+J[:, 1, 1]; de = J[:, 0, 0]*J[:, 1, 1]-J[:, 0, 1]*J[:, 1, 0]
            bad |= de >= 0
            lam = tr/2+np.sqrt(np.maximum(tr**2/4-de, 0)); v = eigdir(J, lam)
            v = v*np.where(v@tgt >= 0, 1., -1.)[:, None]*br[:, col][:, None]
            Z0.append(np.broadcast_to(z, (B, 2))); X0.append(z+1e-6*v); SG.append(np.full(B, sg)); D.append(d)
    Z0 = np.concatenate(Z0); S = np.concatenate(X0); SG = np.concatenate(SG); D = np.concatenate(D); NN = np.concatenate([N]*6); KK = np.concatenate([K]*6)
    nrm = np.stack([-D[:, 1], D[:, 0]], -1)
    def rhs(S):
        P, Q = F(KK, S[:, 0], S[:, 1]); n = np.sqrt(P*P+Q*Q)+1e-300
        rr = np.clip(np.hypot(S[:, 0]-Z0[:, 0], S[:, 1]-Z0[:, 1]), 1e-6, 1.0); g = SG*rr/n
        return np.stack([P*g, Q*g], -1)
    out = np.full(len(S), np.nan); s0 = ((S-NN)*nrm).sum(1)
    # do not count the start; go
    for it in range(int(T/h)):
        k1 = rhs(S); k2 = rhs(S+h/2*k1); k3 = rhs(S+h/2*k2); k4 = rhs(S+h*k3); S1 = S+h/6*(k1+2*k2+2*k3+k4)
        s1 = ((S1-NN)*nrm).sum(1); cr = (s0*s1 < 0) & np.isnan(out)
        if cr.any():
            idx = np.where(cr)[0]
            # cubic Hermite refine
            k1c = k1[idx]; kn = rhs(S1)[idx]; a = S[idx]; b = S1[idx]; lo = np.zeros(len(idx)); hi = np.ones(len(idx)); sa = s0[idx]
            def herm(t):
                t = t[:, None]; return (2*t**3-3*t**2+1)*a+(t**3-2*t**2+t)*h*k1c+(-2*t**3+3*t**2)*b+(t**3-t**2)*h*kn
            for _ in range(40):
                mid = (lo+hi)/2; sm = ((herm(mid)-NN[idx])*nrm[idx]).sum(1); left = sm*sa > 0; lo = np.where(left, mid, lo); hi = np.where(left, hi, mid)
            pt = herm((lo+hi)/2); rr = ((pt-NN[idx])*D[idx]).sum(1); ok = rr > 0
            out[idx[ok]] = rr[ok]
        S = np.where(np.abs(S1) < 50, S1, S); s0 = s1
    out = out.reshape(6, B); res = np.stack([np.log(out[2*i]/out[2*i+1]) for i in range(3)], -1); res[bad] = np.nan
    return res

def job(seed, B=150, iters=14):
    global CUB
    rng = np.random.default_rng(seed); CUB = EPS*rng.normal(size=(2, 7))
    K = rng.normal(size=(40*B, 6)); K /= np.linalg.norm(K, axis=1)[:, None]
    ok = np.ones(len(K), bool)
    for a in A: ok &= np.linalg.det(Jac(K, a)) < -1e-3
    K = K[ok]
    # claim: N in the open triangle
    r = np.cross(K[:, :3], K[:, 3:]); inv = 1/r; u = inv/inv.sum(1)[:, None]
    br = np.where(rng.random((len(K), 1)) < .5, 1, rng.choice([1, -1], size=(len(K), 6)))
    R = residual(K, br); good = ~np.isnan(R).any(1); K = K[good][:B]; br = br[good][:B]; R = R[good][:B]
    for it in range(iters):
        n = len(K)
        if n == 0: break
        h = 1e-5; KK = np.concatenate([K]+[K+h*np.eye(6)[k] for k in range(6)]); bb = np.concatenate([br]*7)
        RR = residual(KK, bb).reshape(7, n, 3); R = RR[0]; J = np.stack([(RR[k+1]-R)/h for k in range(6)], -1)
        good = ~np.isnan(J).any((1, 2)); K = K[good]; br = br[good]; R = R[good]; J = J[good]
        if len(K) == 0: break
        step = np.einsum('nij,nj->ni', np.linalg.pinv(J, rcond=1e-10), R)
        ns = np.linalg.norm(step, axis=1); fac = np.minimum(1, 0.2/(ns+1e-300)); K = K-step*fac[:, None]; K /= np.linalg.norm(K, axis=1)[:, None]
    if len(K) == 0: return np.zeros((0, 14))
    R = residual(K, br, h=0.03)
    w = np.stack([K[:, 2]+K[:, 5], K[:, 1], K[:, 3]], -1)
    return np.concatenate([np.abs(R).max(1)[:, None], np.abs(w).max(1)[:, None], K, br], 1)

EPS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.
if __name__ == '__main__':
    import multiprocessing as mp
    t0 = time.time(); R = []
    with mp.get_context('fork').Pool(15) as P:
        it = P.imap_unordered(job, range(int(sys.argv[1]), int(sys.argv[2])))
        while time.time()-t0 < 54:
            try: R.append(it.next(timeout=max(0.1, 54-(time.time()-t0))))
            except Exception as e: print(type(e)); break
        P.terminate()
    R = np.concatenate(R) if R else np.zeros((0, 14)); np.save('lemma9_%s.npy' % sys.argv[3], R)
    fin = R[~np.isnan(R[:, 0])]; sol = fin[fin[:, 0] < 1e-5]
    print('batches', 'final points', len(fin), ' solutions (three gaps <1e-5):', len(sol), ' time', time.time()-t0)
    if len(sol):
        print('max |normal component on a side line| over the solutions', sol[:, 1].max())
        print('eps', EPS, ' max/eps', sol[:, 1].max()/max(EPS, 1e-300), ' median/eps', np.median(sol[:, 1])/max(EPS, 1e-300), ' number with normal component > 10 eps:', (sol[:, 1] > 10*EPS).sum())
        for s in sol[sol[:, 1] > 10*EPS][:5]: print(s)
        from collections import Counter
        print(Counter(tuple(int(v) for v in s[8:]) for s in sol))
