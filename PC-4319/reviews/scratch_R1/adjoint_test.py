"""Referee R1: spectral test on T^3 x R (static metrics, no Einstein condition) of
  (3.1)->(3.2) linearisation of F, Lemma 3.3 (adjoint, with Z), Lemma 3.1 (symbol), (4.1) sign conventions are tested elsewhere."""
import numpy as np
rng = np.random.default_rng(12345)
n = 28
x = 2*np.pi*np.arange(n)/n
X = np.meshgrid(x, x, x, indexing='ij')
kf = np.fft.fftfreq(n, 1/n)
def d(F, i):
    """derivative of an array whose last 3 axes are space; i=0 is tau"""
    if i == 0: return np.zeros_like(F)
    ax = F.ndim-3+(i-1)
    sh = [1]*F.ndim; sh[ax] = n
    return np.real(np.fft.ifft(1j*kf.reshape(sh)*np.fft.fft(F, axis=ax), axis=ax))
def rnd(amp, modes=1):
    out = np.zeros((n, n, n))
    for _ in range(5):
        k = rng.integers(-modes, modes+1, 3); ph = rng.uniform(0, 2*np.pi)
        out += rng.normal()*np.cos(k[0]*X[0]+k[1]*X[1]+k[2]*X[2]+ph)
    return amp*out
def static_tensor(amp):
    k = np.zeros((4, 4, n, n, n))
    k[0, 0] = rnd(amp)
    for i in range(1, 4):
        for j in range(i, 4):
            k[i, j] = k[j, i] = rnd(amp)
    return k
E_ = lambda s, *a: np.einsum(s, *a, optimize=True)
def inv(g): return np.moveaxis(np.linalg.inv(np.moveaxis(g, (0, 1), (-2, -1))), (-2, -1), (0, 1))
def chris(g):
    gi = inv(g); dg = np.array([d(g, c) for c in range(4)])   # dg[c,a,b]
    low = 0.5*(np.transpose(dg, (1, 0, 2, 3, 4, 5)) + np.transpose(dg, (1, 2, 0, 3, 4, 5)) - dg)   # low[d,b,c] = 1/2( d_b g_dc + d_c g_db - d_d g_bc)
    # dg[b,d,c] -> index order [d,b,c]
    return gi, E_('ad...,dbc...->abc...', gi, low)
def ricci(g):
    gi, G = chris(g)
    dG = np.array([d(G, c) for c in range(4)])    # dG[e,a,b,c]
    R = E_('aabc...->bc...', dG) - E_('caab...->bc...', dG) + E_('aad...,dbc...->bc...', G, G) - E_('acd...,dab...->bc...', G, G)
    return R, gi, G
def ein(g):
    R, gi, G = ricci(g); S = E_('ab...,ab...->...', gi, R)
    return R-0.5*S*g
def cov1(w, G): return np.array([d(w, i) for i in range(4)]) - E_('aij...,a...->ij...', G, w)
def cov2(k, G): return np.array([d(k, c) for c in range(4)]) - E_('eca...,eb...->cab...', G, k) - E_('ecb...,ae...->cab...', G, k)
def lie(w, G):
    D = cov1(w, G); return D+np.swapaxes(D, 0, 1)
gt = np.zeros((4, 4, n, n, n)); gt[0, 0] = 1.3+rnd(0.05)
for i in range(1, 4): gt[i, i] = 1
gt[1:, 1:] += static_tensor(0.03)[1:, 1:]
print('min eig of background', np.linalg.eigvalsh(np.moveaxis(gt, (0, 1), (-2, -1))).min())
gti, Gt = chris(gt)
def F(g):
    gi, G = chris(g)
    W = E_('ik...,ikj...->j...', gti, cov2(g, Gt))
    return ein(g)+3*g-0.5*lie(W, G)
Et = ein(gt)+3*gt
vol = np.sqrt(np.linalg.det(np.moveaxis(gt, (0, 1), (-2, -1))))       # = N sqrt(det h) = dv/d^3x
def ip(a, b): return E_('ia...,jb...,ij...,ab...->...', gti, gti, a, b)
def integ(f): return float((f*vol).mean()*(2*np.pi)**3)
def tr(k): return E_('ab...,ab...->...', gti, k)
Rt, _, _ = ricci(gt); St = tr(Rt)
def DEin(k):
    """formula in the text: DRic, DR of Section 3, DEin = DRic - 1/2 DR g - 1/2 R k"""
    Dk = cov2(k, Gt)
    # second covariant derivative nabla_e nabla_c k_ab
    DDk = np.array([d(Dk, e) for e in range(4)])
    DDk -= E_('fec...,fab...->ecab...', Gt, Dk)+E_('fea...,cfb...->ecab...', Gt, Dk)+E_('feb...,caf...->ecab...', Gt, Dk)
    lap = E_('ec...,ecab...->ab...', gti, DDk)
    t = tr(k); dt = np.array([d(t, i) for i in range(4)]); Ht = cov1(dt, Gt)
    # nabla^l nabla_i k_jl  -> DDk[l', i, j, l] g^{l' l}
    X1 = E_('ml...,mijl...->ij...', gti, DDk)
    DRic = 0.5*(-lap-Ht+X1+np.swapaxes(X1, 0, 1))
    dd = E_('ia...,jb...,ijab...->...', gti, gti, DDk)     # nabla^i nabla^j k_ij  (i=a,j=b)
    DR = -tr(Ht)+dd-ip(Rt, k)
    return DRic-0.5*DR*gt-0.5*St*k
def div(k): return E_('ca...,cab...->b...', gti, cov2(k, Gt))
def Lop(k): return DEin(k)+3*k-0.5*lie(div(k), Gt)
def Z(k): return -0.5*tr(k)*Et+0.5*ip(Et, k)*gt
k1, k2 = static_tensor(0.3), static_tensor(0.3)
h = 1e-4
num = (-F(gt+2*h*k1)+8*F(gt+h*k1)-8*F(gt-h*k1)+F(gt-2*h*k1))/(12*h)
an = Lop(k1)
print('linearisation (3.2): max|num-an| / max|an| = %.2e' % (np.abs(num-an).max()/np.abs(an).max()))
lhs = integ(ip(Lop(k1), k2)); r1 = integ(ip(k1, Lop(k2))); r2 = integ(ip(Z(k1), k2))
print('Lemma 3.3: <Lk1,k2>=%.10f  <k1,Lk2>=%.10f  <Zk1,k2>=%.10f  defect=%.2e' % (lhs, r1, r2, lhs-r1-r2))
print('           (|E| sup = %.3f; without Z the defect would be %.3e)' % (np.sqrt(ip(Et, Et)).max(), lhs-r1))
P = lambda k: Lop(k)-0.5*Z(k)
print('P=L-Z/2 self-adjoint: %.2e' % (integ(ip(P(k1), k2))-integ(ip(k1, P(k2)))))
Zf = np.zeros((4, n, n, n)); Zf[1:] = [rnd(1.) for _ in range(3)]
print('(2.1): int div Z = %.2e ;  int <div k,Z> + 1/2 int <k,L_Z g> = %.2e' % (integ(E_('ij...,ij...->...', gti, cov1(Zf, Gt))), integ(E_('ij...,i...,j...->...', gti, div(k1), Zf))+0.5*integ(ip(k1, lie(Zf, Gt)))))
# Lemma 3.1 : symbol at g (principal part of the linearisation of F at g with gauge metric gt); smallest singular value over random xi, both 4d and static
def symb(g, gt_, xi):
    gi, gti_ = np.linalg.inv(g), np.linalg.inv(gt_)
    basis = [(i, j) for i in range(4) for j in range(i, 4)]
    M = []
    for (i, j) in basis:
        k = np.zeros((4, 4)); k[i, j] = k[j, i] = 1 if i == j else 1/np.sqrt(2)
        xx = xi@gi@xi; t = np.trace(gi@k); kxx = xi@gi@k@gi@xi
        dk = k@gi@xi          # div_g k
        dkt = k@gti_@xi       # DW(k)
        ric = 0.5*(xx*k+np.outer(xi, xi)*t-np.outer(xi, dk)-np.outer(dk, xi))
        dr = xx*t-kxx
        out = ric-0.5*dr*g+0.5*(np.outer(xi, dkt)+np.outer(dkt, xi))
        M.append([out[a, b]*(1 if a == b else np.sqrt(2)) for (a, b) in basis])
    return np.array(M).T
mn = {}
for eps in (0, 0.05, 0.1, 0.2):
    best = 9; beststat = 9
    for _ in range(4000):
        xi = rng.normal(size=4); xi /= np.linalg.norm(xi)
        S = rng.normal(size=(4, 4)); S = (S+S.T); S *= eps/np.linalg.norm(S)
        best = min(best, np.linalg.svd(symb(np.eye(4)+S, np.eye(4), xi), compute_uv=False).min())
    mn[eps] = best
print('Lemma 3.1: min singular value of the symbol for |g-gt|<=eps:', {k_: round(v, 4) for k_, v in mn.items()})
