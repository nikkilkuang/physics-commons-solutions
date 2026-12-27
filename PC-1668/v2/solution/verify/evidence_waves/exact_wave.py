"""Referee E, computation 10: the corrected wave V_n of (5.12) at finite n and its quadratic charge q(V_n) against formula (1), also in the two tubes of Section 5.7.
Own code: background jets from sympy, (r,z) derivatives by FFT on one periodic cell (b = product of cos^(2q), C^(2q-1)), phi exactly (theta = n phi),
first order by complex step, second order by a Cauchy integral in the amplitude. No code of the author is used."""
import sys, time
import numpy as np, sympy as sp
t0 = time.time(); r, z = sp.symbols('r z'); a = sp.Rational(3, 5)
Sig = r**2+a**2*z**2; Del = (r-sp.Rational(9, 5))*(r-sp.Rational(1, 5)); DD = (r**2+a**2)*Sig+2*r*a**2*(1-z**2)
A1, A2, X2 = Sig/Del, Sig/(1-z**2), DD*(1-z**2)/Sig; N = sp.sqrt(Sig*Del/DD); be = -2*a*r/DD; sq = Sig*sp.sqrt(X2/(Del*(1-z**2)))
Kr, Kz = -X2*sp.diff(be, r)/(2*N), -X2*sp.diff(be, z)/(2*N); Pr, Pz = sq*Kr/(A1*X2), sq*Kz/(A2*X2)
ORD = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
fn = {k: [sp.lambdify((r, z), sp.diff(e, r, i, z, j) if i+j else e, 'numpy', cse=True) for i, j in ORD] for k, e in dict(A1=A1, A2=A2, X2=X2, N=N, be=be, sq=sq, Kr=Kr, Kz=Kz, Pr=Pr, Pz=Pz).items()}
SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]; wt = np.array([1, 1, 1, 2, 2, 2.])
def background(R, Z):
    J = {k: [np.broadcast_to(np.asarray(f(R, Z), float), R.shape) for f in v] for k, v in fn.items()}; sh = R.shape
    def tens(entries):                              # value, first (r,z,phi) and second derivatives of a symmetric tensor
        T, d1, d2 = np.zeros(sh+(3, 3)), np.zeros(sh+(3, 3, 3)), np.zeros(sh+(3, 3, 3, 3))
        for (i, j), k in entries.items():
            for (p, q) in {(i, j), (j, i)}:
                T[..., p, q] = J[k][0]; d1[..., 0, p, q], d1[..., 1, p, q] = J[k][1], J[k][2]; d2[..., 0, 0, p, q], d2[..., 1, 1, p, q] = J[k][3], J[k][5]; d2[..., 0, 1, p, q] = d2[..., 1, 0, p, q] = J[k][4]
        return T, d1, d2
    return J, tens({(0, 0): 'A1', (1, 1): 'A2', (2, 2): 'X2'}), tens({(0, 2): 'Pr', (1, 2): 'Pz'}), tens({(0, 2): 'Kr', (1, 2): 'Kz'})
es = lambda s, *x: np.einsum(s, *x, optimize=True)
def curv(g, dg, ddg):
    gi = np.linalg.inv(g); L = (np.swapaxes(dg, -3, -2)+np.moveaxis(dg, -3, -1)-dg)/2       # L[k,i,j]: d_i g_kj, d_j g_ki, -d_k g_ij
    G = es('...kl,...lij->...kij', gi, L); d = ddg
    Rm = (es('...jkil->...ijkl', d)+es('...iljk->...ijkl', d)-es('...ikjl->...ijkl', d)-es('...jlik->...ijkl', d))/2+es('...pjk,...pil->...ijkl', G, L)-es('...pjl,...pik->...ijkl', G, L)
    return gi, G, es('...ik,...ijkl->...jl', gi, Rm)
def Phi(g, dg, ddg, P, dP):
    gi, G, Ric = curv(g, dg, ddg); det = np.linalg.det(g); sg = np.sqrt(det); tr = es('...ij,...ij->...', g, P); PP = es('...ij,...ik,...jl,...kl->...', P, g, g, P)
    H = sg*es('...ij,...ij->...', gi, Ric)+(tr**2/2-PP)/sg
    return H, es('...iik,...kj->...j', dP, g)+es('...ik,...ikj->...j', P, dg)-es('...ik,...jik->...j', P, dg)/2
def Minv(n, bg):                                    # rows of M_n^{-1} that return F
    J, (g, dg, ddg), (P, dP, _), (K, dK, _) = bg; gi, Gam, Ric = curv(g, dg, ddg); sg = J['sq'][0]; sh = sg.shape
    Pl = es('...ik,...kj->...ij', P, g); trP = es('...ii->...', Pl); PP = es('...ij,...ji->...', Pl, Pl); Rs = es('...ij,...ij->...', gi, Ric)
    E = -sg[..., None, None]*(es('...ik,...jl,...kl->...ij', gi, gi, Ric)-Rs[..., None, None]*gi/2)+(trP[..., None, None]*P-2*es('...ik,...kj->...ij', Pl, P))/sg[..., None, None]-gi*((trP**2/2-PP)/(2*sg))[..., None, None]
    M = np.zeros(sh+(24, 24), complex); I = -1j*n
    for q, al in enumerate(ORD):
        v = float(q == 0); d = np.array([q == 1, q == 2, I*v], complex); dd = np.zeros((3, 3), complex); dd[0, 0], dd[1, 1], dd[0, 1], dd[1, 0], dd[2, 2] = q == 3, q == 5, q == 4, q == 4, I*I*v
        dd[0, 2] = dd[2, 0] = I*d[0]; dd[1, 2] = dd[2, 1] = I*d[1]
        for c in range(4):
            if c == 0:
                hs = dd-es('...kij,k->...ij', Gam, d); up = es('...ik,...jl,...kl->...ij', gi, gi, hs); lap = es('...ij,...ij->...', gi, hs)
                G = sg[..., None, None]*(up-gi*lap[..., None, None])+v*E; Dd = -2*v*K; dD = [-2*(d[b]*K+v*dK[..., b, :, :]) for b in (0, 1)]
            else:
                k = c-1; e = np.zeros(3); e[k] = 1; t = es('...lj,l,i->...ij', P, d, e); G = v*dP[..., k, :, :]+d[k]*P-t-np.swapaxes(t, -1, -2)
                s1 = es('...j,i->...ij', g[..., k, :], d); Dd = -(v*dg[..., k, :, :]+s1+np.swapaxes(s1, -1, -2)); dD = []
                for b in (0, 1):
                    s2 = es('...j,i->...ij', dg[..., b, k, :], d)+es('...j,i->...ij', g[..., k, :], dd[b]); dD.append(-(d[b]*dg[..., k, :, :]+v*ddg[..., b, k, :, :]+s2+np.swapaxes(s2, -1, -2)))
            col = 4*q+c; w = float(n)**sum(al)
            for m, (i, j) in enumerate(SYM):
                M[..., m, col] = G[..., i, j]*w/n**2; M[..., 6+m, col] = Dd[..., i, j]*w/n; M[..., 12+m, col] = dD[0][..., i, j]*w/n**2; M[..., 18+m, col] = dD[1][..., i, j]*w/n**2
    sc = np.abs(M).max(axis=-1, keepdims=True); return np.linalg.inv(M/sc)[..., :4, :]/np.swapaxes(sc, -1, -2)
def run(r0, wr, wz, s, ns, G=64, q=5, z0=0.0, TH=8):
    x1 = 2*np.arange(G)/G-1; R, Z = np.meshgrid(r0+wr*x1, z0+wz*x1, indexing='ij'); bg = background(R, Z); J, (g, dg, ddg), (P, dP, _), _ = bg
    b = (np.cos(np.pi*x1/2)**(2*q))[:, None]*(np.cos(np.pi*x1/2)**(2*q))[None, :]; k = np.fft.fftfreq(G, 1/G); k[G//2] = 0
    dr = lambda u: np.fft.ifft(np.fft.fft(u, axis=0)*(1j*np.pi*k/wr).reshape((G,)+(1,)*(u.ndim-1)), axis=0); dz = lambda u: np.fft.ifft(np.fft.fft(u, axis=1)*(1j*np.pi*k/wz).reshape((1, G)+(1,)*(u.ndim-2)), axis=1)
    X, sg = np.sqrt(J['X2'][0]), J['sq'][0]; cell = 4*wr*wz/G**2; kap = J['N'][0]/X+s*J['be'][0]; mu = b*b/(32*np.pi*X)*sg*2*np.pi*cell; form = np.array([(kap*mu).sum(), s*mu.sum()])
    full = lambda v: np.stack([np.stack([v[..., {(0, 0): 0, (1, 1): 1, (2, 2): 2, (0, 1): 3, (0, 2): 4, (1, 2): 5}[min(i, j), max(i, j)]] for j in range(3)], -1) for i in range(3)], -2)
    def jets(u, n): d = np.stack([dr(u), dz(u), 1j*n*u], 2); return u, d, np.stack([dr(d), dz(d), 1j*n*d], 2)
    th = 2*np.pi*np.arange(TH)/TH; ex = np.exp(1j*th)
    def parts(V, t): return [(w*ex[t]).real for w in V]
    def lin(V, t): h, dh, ddh, p, dp = parts(V, t); e = 1e-30; H, M = Phi(g+1j*e*h, dg+1j*e*dh, ddg+1j*e*ddh, P+1j*e*p, dP+1j*e*dp); return np.concatenate([H.imag[..., None], 2*M.imag], -1)/e
    def second(V, t, rho=0.05, m=8):
        out = 0; h, dh, ddh, p, dp = parts(V, t)
        for j in range(m): c = rho*np.exp(2j*np.pi*j/m); H, M = Phi(g+c*h, dg+c*dh, ddg+c*ddh, P+c*p, dP+c*dp); out = out+np.concatenate([H[..., None], M], -1)*c**-2/m
        return out.real
    def charge(V):
        F = sum(second(V, t) for t in range(TH))/TH*2*np.pi*cell; return -np.array([(J['N'][0]*F[..., 0]+2*J['be'][0]*F[..., 3]).sum()/(16*np.pi), F[..., 3].sum()/(8*np.pi)])
    for n in ns:
        h, p = np.zeros((G, G, 6), complex), np.zeros((G, G, 6), complex); h[..., 0], h[..., 1] = b*J['A1'][0]/n, -b*J['A2'][0]/n; p[..., 0], p[..., 1] = 1j*s*b*sg/(2*X*J['A1'][0]), -1j*s*b*sg/(2*X*J['A2'][0])
        pack = lambda h, p: jets(full(h), n)+jets(full(p), n)[:2]; V0 = pack(h, p); S = lin(V0, 0)-1j*lin(V0, TH//4); B = Minv(n, bg)
        # B returns F from the scaled rows (n^-2 G, n^-1 D, n^-2 dD): powers of n are applied here as in (5.11)
        BS = es('...ci,...c->...i', B, S); hc = BS[..., :6]/n**2/wt; pc = (BS[..., 6:12]/n-(dr(BS[..., 12:18])+dz(BS[..., 18:]))/n**2)/wt; V1 = pack(h-hc, p-pc)
        res = max(np.abs(lin(V1, t)).max() for t in range(0, TH, 2)); q0, q1 = charge(V0), charge(V1); e = lambda u: (u-form)/form
        print(f"n={n:>8d} |S_n|={np.abs(S).max():9.3e} |D Phi V_n|={res:8.1e}  q(V_raw)=({q0[0]:.7e},{q0[1]:.7e})  q(V_n)=({q1[0]:.7e},{q1[1]:.7e})  rel.dev. from (1): raw {e(q0)[0]:+.1e},{e(q0)[1]:+.1e}  exact {e(q1)[0]:+.2e},{e(q1)[1]:+.2e}", flush=True)
    print(f"   formula (1): ({form[0]:.7e},{form[1]:.7e}), ratio {form[0]/form[1]*s:+.6f};   background residual {max(np.abs(u).max() for u in Phi(g, dg, ddg, P, dP)):.1e};  time {time.time()-t0:.1f}", flush=True)
if __name__ == '__main__':
    case = sys.argv[1]
    if case == 'A': run(1.9, 0.08, 0.08, +1, [32, 64, 128, 256])
    if case == 'B': run(1.9, 0.08, 0.08, -1, [32, 64, 128, 256])
    if case == 'T1': run(496/275, 1e-3, 1e-3, +1, [1000, 4000, 16000, 64000])
    if case == 'T2': run(485/24, 1e-3, 1e-3, -1, [10**5, 4*10**5, 16*10**5, 64*10**5])
