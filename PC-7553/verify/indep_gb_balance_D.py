"""Independent referee check (not using the author's geom.py) of the off-shell identity behind (9.2), D=5.

Setup: generic 5D metric in Gaussian null form around H={u=0} (mu, beta, alpha depend on all of v,u,x; no symmetry, no field eq.),
x in T^3.  Cut Sigma_s: v = psi(x) + s f(x), u = 0.  k = d_v (affine on H), l the other null normal with k.l = -1.
F_GB[Sigma, V k] = int [ (1 + 2 lam Rq)/4 - V Theta_GB ] dA,  Theta_GB = theta/4 - lam G^AB K_AB - lam W^AB Kb_AB  (V transported unchanged).
Claim tested:  dF/ds|_0 = int f Theta_GB dA + int f V { E_kk/4 + (K.K - th^2)/4 + lam W^AB [ (Kb - DcDc V)/V - Z ]_AB } dA
with E_kk = R_kk + lam H_kk (Lanczos tensor), Z_AB = R_{k(A|l|B)}, Dc = D + omega on V,  omega_A = -l . nabla_A k.
At Theta_GB = 0 this is (9.2) for p = 3.
Also: (B.3) on bent cuts of a random Killing horizon (mu, beta, alpha functions of (uv, x)), and E_ab = 0 for Boulware-Deser (tests H_ab).
usage: python indep_gb_balance.py balance N1,N2,..   |  killing N  |  bd
"""
import os, sys, itertools
os.environ.setdefault("XLA_FLAGS", "--xla_backend_optimization_level=0 --xla_cpu_multi_thread_eigen=false")
import numpy as np
import jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)

LAM = 0.27
PD = int(os.environ.get("PD", "3"))
DIM = PD + 2


# ---------------- spacetime geometry (my own implementation) ----------------
def chris(g, X):
    G = g(X)
    Gi = jnp.linalg.inv(G)
    dg = jax.jacfwd(g)(X)  # dg[i,j,k] = d_k g_ij
    # Gamma^a_bc = 1/2 g^ad (d_b g_dc + d_c g_db - d_d g_bc)
    T = 0.5 * (jnp.einsum("dcb->dbc", dg) + dg - jnp.einsum("bcd->dbc", dg))
    return jnp.einsum("ad,dbc->abc", Gi, T)


def riem_up(g, X):
    Gm = chris(g, X)
    dGm = jax.jacfwd(lambda Y: chris(g, Y))(X)  # dGm[a,b,c,d] = d_d Gamma^a_bc
    # R^a_bcd = d_c Gamma^a_db - d_d Gamma^a_cb + Gamma^a_ce Gamma^e_db - Gamma^a_de Gamma^e_cb
    t1 = jnp.einsum("adbc->abcd", dGm)
    t2 = jnp.einsum("acbd->abcd", dGm)
    return t1 - t2 + jnp.einsum("ace,edb->abcd", Gm, Gm) - jnp.einsum("ade,ecb->abcd", Gm, Gm)


def curvature(g, X):
    G = g(X)
    Gi = jnp.linalg.inv(G)
    Ru = riem_up(g, X)
    Rl = jnp.einsum("ae,ebcd->abcd", G, Ru)
    Ric = jnp.einsum("abad->bd", Ru)
    Rs = jnp.einsum("ab,ab->", Gi, Ric)
    return G, Gi, Rl, Ric, Rs


def lanczos(G, Gi, Rl, Ric, Rs):
    """H_ab = 2(R R_ab - 2 R_ac R^c_b - 2 R_acbd R^cd + R_a^cde R_bcde) - 1/2 g_ab GB"""
    Ricu = Gi @ Ric @ Gi
    Rall_up = jnp.einsum("abcd,ae,bf,cg,dh->efgh", Rl, Gi, Gi, Gi, Gi)
    GB = jnp.einsum("abcd,abcd->", Rl, Rall_up) - 4 * jnp.einsum("ab,ab->", Ric, Ricu) + Rs**2
    t2 = Ric @ Gi @ Ric
    t3 = jnp.einsum("acbd,cd->ab", Rl, Ricu)
    Rmix = jnp.einsum("acde,cf,dg,eh->afgh", Rl, Gi, Gi, Gi)  # R_a^{cde}
    t4 = jnp.einsum("afgh,bfgh->ab", Rmix, Rl)
    return 2 * (Rs * Ric - 2 * t2 - 2 * t3 + t4) - 0.5 * G * GB


# ---------------- random metrics ----------------
def rand_metric(seed, killing=False, amp=0.12, cs=0.8):
    r = np.random.default_rng(seed)
    nm = 6
    nx = r.integers(-1, 2, (nm, PD)).astype(float)
    nx[np.abs(nx).sum(1) == 0, 0] = 1.0
    cvu = r.uniform(-cs, cs, (nm, 2))
    ph = r.uniform(0, 6.28, nm)
    Mm = r.uniform(-1, 1, (nm, PD, PD)); Mm = Mm + np.transpose(Mm, (0, 2, 1))
    Bm = r.uniform(-1, 1, (nm, PD))
    Am = r.uniform(-1, 1, nm)
    nx, cvu, ph, Mm, Bm, Am = map(jnp.array, (nx, cvu, ph, Mm, Bm, Am))

    def g(X):
        v, u, x = X[0], X[1], X[2:]
        if killing:
            arg = cvu[:, 0] * (u * v) + nx @ x + ph
        else:
            arg = cvu[:, 0] * v + cvu[:, 1] * u + nx @ x + ph
        s = jnp.sin(arg)
        Bq = jnp.eye(PD) + 0.5 * amp * jnp.tensordot(s, Mm, 1)
        mu = (Bq @ Bq.T + 0.5 * jnp.eye(PD)) / 1.5  # uniformly positive definite
        be = 0.5 * jnp.tensordot(jnp.cos(arg), Bm, 1)
        al = 0.7 + 0.4 * jnp.dot(jnp.cos(arg), Am)
        top = jnp.array([[-u * u * al, -1.0], [-1.0, 0.0]])
        off = jnp.stack([-u * be, jnp.zeros(PD)])
        return jnp.block([[top, off], [off.T, mu]])
    return g


def per_fun(seed, a0, a1, nmod=3):
    r = np.random.default_rng(seed)
    n = r.integers(-1, 2, (nmod, PD)).astype(float)
    n[np.abs(n).sum(1) == 0, 1] = 1.0
    c = r.uniform(-1, 1, nmod); ph = r.uniform(0, 6.28, nmod)
    n, c, ph = map(jnp.array, (n, c, ph))
    return lambda x: a0 + a1 * jnp.dot(c, jnp.sin(n @ x + ph))


# ---------------- cut geometry ----------------
def cut_geometry(g, psi, x, need_curv=True):
    """Geometry of the cut v = psi(x), u = 0 of a metric in Gaussian null form."""
    P = lambda y: jnp.concatenate([jnp.array([psi(y), 0.0]), y])
    X = P(x)
    E = jax.jacfwd(P)(x)  # E[a,A]
    G, Gi, Rl, Ric, Rs = curvature(g, X)
    Gm = chris(g, X)
    k = jnp.zeros(DIM).at[0].set(1.0)

    def ell(y):
        Gy = g(P(y))
        mu = Gy[2:, 2:]
        dpsi = jax.grad(psi)(y)
        mui = jnp.linalg.inv(mu)
        up = mui @ dpsi
        return jnp.concatenate([jnp.array([0.5 * dpsi @ up, 1.0]), up])

    l = ell(x)
    dl = jax.jacfwd(ell)(x)  # dl[a,B] = d_B l^a
    q = E.T @ G @ E
    qi = jnp.linalg.inv(q)
    sq = jnp.sqrt(jnp.linalg.det(q))
    Nk = jnp.einsum("bcd,cB,d->bB", Gm, E, k)              # (nabla_{e_B} k)^b
    Nl = dl + jnp.einsum("bcd,cB,d->bB", Gm, E, l)         # (nabla_{e_B} l)^b
    K = E.T @ G @ Nk
    Kb = E.T @ G @ Nl
    om = -(l @ G @ Nk)
    Z = jnp.einsum("abcd,a,bA,c,dB->AB", Rl, k, E, l, E)
    Z = 0.5 * (Z + Z.T)
    Ekk = k @ Ric @ k + LAM * (k @ lanczos(G, Gi, Rl, Ric, Rs) @ k)
    checks = jnp.array([l @ G @ l, l @ G @ k + 1.0, jnp.max(jnp.abs(l @ G @ E)), jnp.max(jnp.abs(Kb - Kb.T)), jnp.max(jnp.abs(K - K.T))])
    out = dict(q=q, qi=qi, sq=sq, K=K, Kb=Kb, om=om, Z=Z, Ekk=Ekk, checks=checks)
    if need_curv:
        qf = lambda y: (lambda Ey, Gy: Ey.T @ Gy @ Ey)(jax.jacfwd(P)(y), g(P(y)))
        out.update(intrinsic(qf, x))

        def omf(y):
            Xy = P(y); Ey = jax.jacfwd(P)(y); Gy = g(Xy); Gmy = chris(g, Xy)
            return -(ell(y) @ Gy @ jnp.einsum("bcd,cB,d->bB", Gmy, Ey, k))
        out["omf"] = omf
    return out


def intrinsic(qf, x):
    def gam(y):
        Q = qf(y); Qi = jnp.linalg.inv(Q); dQ = jax.jacfwd(qf)(y)  # dQ[A,B,C] = d_C q_AB
        T = 0.5 * (jnp.einsum("DCB->DBC", dQ) + dQ - jnp.einsum("BCD->DBC", dQ))
        return jnp.einsum("AD,DBC->ABC", Qi, T)
    Gm = gam(x)
    dG = jax.jacfwd(gam)(x)
    Ru = jnp.einsum("adbc->abcd", dG) - jnp.einsum("acbd->abcd", dG) + jnp.einsum("ace,edb->abcd", Gm, Gm) - jnp.einsum("ade,ecb->abcd", Gm, Gm)
    Ric = jnp.einsum("abad->bd", Ru)
    Q = qf(x); Qi = jnp.linalg.inv(Q)
    Rq = jnp.einsum("ab,ab->", Qi, Ric)
    Gup = Qi @ Ric @ Qi - 0.5 * Rq * Qi
    return dict(gam3=Gm, Rq=Rq, Gup=Gup, Riem3=Ru)


def Wup(qi, K):
    Ku = qi @ K @ qi
    KK = jnp.sum(Ku * K)
    th = jnp.sum(qi * K)
    return 0.5 * (KK - th**2) * qi - Ku @ K @ qi + th * Ku, KK, th


def DcDc(Vf, omf, gam3, x):
    """symmetrised (D+om)_A (D+om)_B V, with D the Levi-Civita derivative of q"""
    def DV(y):
        return jax.grad(Vf)(y) + omf(y) * Vf(y)
    J = jax.jacfwd(DV)(x)  # J[B,A] = d_A (DV)_B
    dv = DV(x)
    H = J.T - jnp.einsum("CAB,C->AB", gam3, dv) + jnp.outer(omf(x), dv)
    return 0.5 * (H + H.T)



def levi(n):
    import itertools as it
    E = np.zeros((n,) * n)
    for perm in it.permutations(range(n)):
        sgn = np.linalg.det(np.eye(n)[list(perm)])
        E[perm] = sgn
    return jnp.array(E)


def four_index(c):
    """delta^{ABCD}_{EFGH} K^E_A K^F_B (Rq^{GH}_CD + 2 K^G_C Kb^H_D)  for p = 4 (0 for p = 3)"""
    if PD == 3:
        return 0.0
    assert PD == 4
    qi = c["qi"]
    Km = qi @ c["K"]          # K^E_A  (first index up)
    Kbm = qi @ c["Kb"]
    Rup = c["Riem3"]          # Rq^G_{H C D} (first up)
    R2 = jnp.einsum("ghcd,hi->gicd", Rup, qi)  # Rq^{G I}_{C D}
    T = R2 + 2 * jnp.einsum("gc,hd->ghcd", Km, Kbm)
    e = levi(4)
    # delta^{ABCD}_{EFGH} = e^{ABCD} e_{EFGH} (Levi-Civita symbols), all mixed tensors
    return jnp.einsum("abcd,efgh,ea,fb,ghcd->", e, e, Km, Km, T)

# ---------------- tests ----------------
def run_balance(ns, seed=3, amp=0.12, cs=0.8):
    g = rand_metric(seed, amp=amp, cs=cs)
    psi0 = per_fun(41, 1.3, 0.25)
    f = per_fun(42, 1.0, 0.4)
    Vf = (lambda h: (lambda y: jnp.exp(h(y))))(per_fun(43, 0.1, 0.3))

    def density(s, x):
        psi = lambda y: psi0(y) + s * f(y)
        c = cut_geometry(g, psi, x)
        W, KK, th = Wup(c["qi"], c["K"])
        Th = 0.25 * th - LAM * jnp.sum(c["Gup"] * c["K"]) - LAM * jnp.sum(W * c["Kb"])
        return (0.25 * (1 + 2 * LAM * c["Rq"]) - Vf(x) * Th) * c["sq"]

    def pieces(x):
        c = cut_geometry(g, psi0, x)
        W, KK, th = Wup(c["qi"], c["K"])
        Th = 0.25 * th - LAM * jnp.sum(c["Gup"] * c["K"]) - LAM * jnp.sum(W * c["Kb"])
        V = Vf(x)
        four = four_index(c)
        DD = DcDc(Vf, c["omf"], c["gam3"], x)
        DDwrong = DcDc(Vf, lambda y: -c["omf"](y), c["gam3"], x)
        fx, sq = f(x), c["sq"]
        lhs = jax.jvp(lambda s: density(s, x), (0.0,), (1.0,))[1]
        terms = jnp.array([
            fx * Th,
            fx * V * 0.25 * c["Ekk"],
            fx * V * 0.25 * (KK - th**2),
            LAM * fx * jnp.sum(W * (c["Kb"] - DD)),
            -LAM * fx * V * jnp.sum(W * c["Z"]),
            -0.25 * LAM * fx * V * four,
        ]) * sq
        ctrl = jnp.array([LAM * fx * jnp.sum(W * (DD - DDwrong)), LAM * fx * jnp.sum(W * c["Kb"])]) * sq
        return jnp.concatenate([jnp.array([lhs]), terms, ctrl, c["checks"]])

    F = jax.jit(jax.vmap(pieces))
    for n in ns:
        t = np.arange(n) * 2 * np.pi / n
        Y = np.array(list(itertools.product(*([t] * PD))))
        acc = np.zeros(14); mx = np.zeros(5)
        for b in np.array_split(Y, max(1, len(Y) // 256)):
            o = np.array(F(jnp.array(b)))
            acc[:9] += o[:, :9].sum(0)
            mx = np.maximum(mx, np.abs(o[:, 9:]).max(0))
        I = acc[:9] * (2 * np.pi / n) ** PD
        rhs = I[1:7].sum()
        I = np.concatenate([I[:6], I[7:9], I[6:7]])  # keep old index layout, 4-index term last
        print("N=%2d  dF/ds = %.12f   rhs = %.12f   diff = %+.2e" % (n, I[0], rhs, I[0] - rhs))
        print("      terms: fTheta %.6f  E_kk %.6f  (KK-th^2) %.6f  W.(Kb-DDV) %.6f  -W.Z V %.6f" % tuple(I[1:6]))
        print("      sizes of single terms: W.Kb %.2e  W.DcDcV %.2e  W.Z V %.2e  omega-part of DcDc %.2e" % (I[7], I[7] - I[4], -I[5], I[6] / 2))
        print("      4-index term %.6e (control: diff without it %+.2e)" % (I[8], I[0] - rhs + I[8]))
        print("      controls: diff if Z dropped %+.2e ; if 2W.Z used %+.2e ; if omega sign flipped in DcDc %+.2e ; if W.Kb/V term dropped %+.2e"
              % (I[0] - rhs + I[5], I[0] - rhs - I[5], I[0] - rhs - I[6], I[0] - rhs + I[7]))
        print("      frame checks (max abs): l.l %.1e, l.k+1 %.1e, l.e %.1e, Kb asym %.1e, K asym %.1e" % tuple(mx), flush=True)


def run_killing(n, seed=7):
    g = rand_metric(seed, killing=True)
    psi = per_fun(51, 1.4, 0.35)

    def pieces(x):
        c = cut_geometry(g, psi, x)
        DD = DcDc(psi, c["omf"], c["gam3"], x)
        E = c["Kb"] - DD + c["Z"] * psi(x)
        return jnp.array([jnp.max(jnp.abs(E)), jnp.max(jnp.abs(c["Kb"])), jnp.max(jnp.abs(c["Z"] * psi(x))),
                          jnp.max(jnp.abs(c["K"])), jnp.max(jnp.abs(c["Kb"] - DD - c["Z"] * psi(x)))])
    F = jax.jit(jax.vmap(pieces))
    t = np.arange(n) * 2 * np.pi / n
    Y = np.array(list(itertools.product(t, t, t)))
    o = np.array(F(jnp.array(Y))).max(0)
    print("Killing horizon, bent cut, %d points: max|Kb - DcDc psi + Z psi| = %.2e  (sizes |Kb| %.3f, |Z psi| %.3f; |K| = %.1e; control with +Z: %.3f)" % (len(Y), *o))


def run_bd():
    """E_ab = 0 for 5D Boulware-Deser, 16 pi L = R + lam GB, f = 1 - r^2 chi, chi + 2 lam chi^2 = mu/r^4"""
    mu = 2.3

    def g(X):
        v, r, a, b, c = X
        chi = (-1 + jnp.sqrt(1 + 8 * LAM * mu / r**4)) / (4 * LAM)
        f = 1 - r * r * chi
        return jnp.array([[-f, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0, 0, r * r, 0, 0],
                          [0, 0, 0, r * r * jnp.sin(a) ** 2, 0], [0, 0, 0, 0, r * r * jnp.sin(a) ** 2 * jnp.sin(b) ** 2]])
    for X in ([0.3, 1.7, 1.1, 0.8, 0.2], [1.0, 2.9, 0.6, 2.0, 1.0]):
        G, Gi, Rl, Ric, Rs = curvature(g, jnp.array(X))
        Ein = Ric - 0.5 * Rs * G
        H = lanczos(G, Gi, Rl, Ric, Rs)
        print("BD at r=%.2f: max|G_ab + lam H_ab| = %.2e   (max|G_ab| = %.3f, max|lam H_ab| = %.3f; with -lam H: %.3f)"
              % (X[1], jnp.max(jnp.abs(Ein + LAM * H)), jnp.max(jnp.abs(Ein)), jnp.max(jnp.abs(LAM * H)), jnp.max(jnp.abs(Ein - LAM * H))))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "balance":
        run_balance([int(a) for a in sys.argv[2].split(",")], *[float(a) if i else int(a) for i, a in enumerate(sys.argv[3:])])
    elif mode == "killing":
        run_killing(int(sys.argv[2]))
    elif mode == "bd":
        run_bd()
