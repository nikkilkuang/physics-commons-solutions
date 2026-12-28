# Independent pointwise check of the identity behind Theorem E(i) (null_shells.md, Sect. 3),
# written from the text only:  1/2 (N^2+|V|^2) thetab - 4/3 - div Y = <M, chib>,
# with Y = phi1 c + phi2 *c + psi *V and M as in the text; and of (1)-(5) pointwise.
import jax, jax.numpy as jnp, numpy as np
jax.config.update("jax_enable_x64", True)
eta = jnp.diag(jnp.array([-1., -1., 1., 1., 1.]))
dot = lambda a, b: a @ eta @ b
def Kmat(X):  # K = d_t + d_phi acting on X
    return jnp.array([-X[1], X[0], -X[3], X[2], 0.])
a_, b_ = 5/7, 8/15

def make_surface(prm):
    # random smooth patch in global coordinates: (u,v) -> (t, rho, th, ph)
    def X(uv):
        u, v = uv
        t = prm[0]*jnp.sin(u+prm[1]) + prm[2]*jnp.cos(2*v+prm[3])*jnp.sin(u) + prm[12]*u*v
        rho = prm[4] + prm[5]*jnp.cos(u+prm[6]) + prm[7]*jnp.sin(v+prm[8])*jnp.sin(u)**2
        th = u + prm[9]*jnp.sin(v)*jnp.sin(u)
        ph = v + prm[10]*jnp.cos(u) + prm[11]*jnp.sin(2*v)
        return jnp.array([jnp.cosh(rho)*jnp.cos(t), jnp.cosh(rho)*jnp.sin(t),
                          jnp.sinh(rho)*jnp.sin(th)*jnp.cos(ph), jnp.sinh(rho)*jnp.sin(th)*jnp.sin(ph),
                          jnp.sinh(rho)*jnp.cos(th)])
    return X

def frame(Xf, uv, which):
    X = Xf(uv); E = jax.jacfwd(Xf)(uv).T          # E[a] = d_a X
    # normal space: orthogonal (eta) to X, E0, E1
    W = jnp.stack([X, E[0], E[1]]).T              # columns span the tangent space of AdS at X plus X
    G = W.T @ eta @ W
    proj = lambda f: f - W @ jnp.linalg.solve(G, W.T @ eta @ f)
    n1 = proj(jnp.array([-X[1], X[0], 0., 0., 0.]))  # from d_t
    n2 = proj(jnp.array([0.3, -0.2, 0.7, -0.5, 0.9]))
    # null combinations n1 + lam n2
    g11, g12, g22 = dot(n1, n1), dot(n1, n2), dot(n2, n2)
    disc = jnp.sqrt(g12**2 - g11*g22)
    lams = jnp.array([(-g12 + disc)/g22, (-g12 - disc)/g22])
    K = Kmat(X)
    Ns = [n1 + l*n2 for l in lams]
    Ps = [N / dot(K, N) for N in Ns]              # K.P = 1  (both past-directed)
    rho_dir = jnp.array([X[0], X[1], 0., 0., 0.])*0 + jnp.concatenate([X[:2]*jnp.sqrt(jnp.sum(X[2:]**2))/jnp.sqrt(X[0]**2+X[1]**2), X[2:]*jnp.sqrt(X[0]**2+X[1]**2)/jnp.sqrt(jnp.sum(X[2:]**2))])
    out = [dot(P_, rho_dir) for P_ in Ps]         # radial component
    # which = 0: outward (shell side), which = 1: inward
    sel = jnp.where((out[0] > out[1]) == (which == 0), 0, 1)
    P = jnp.where(sel == 0, Ps[0], Ps[1])
    return X, E, P

def quantities(Xf, uv, which):
    X, E, P = frame(Xf, uv, which)
    h = jnp.array([[dot(E[i], E[j]) for j in range(2)] for i in range(2)])
    hi = jnp.linalg.inv(h)
    K = Kmat(X); KP = Kmat(P)
    V = hi @ jnp.array([dot(E[i], K) for i in range(2)])
    c = hi @ jnp.array([dot(E[i], KP) for i in range(2)])
    sq = jnp.sqrt(jnp.linalg.det(h))
    epsl = sq*jnp.array([[0., 1.], [-1., 0.]])    # eps_ab
    star = hi @ epsl                              # (*v)^a = h^{ac} eps_cb v^b
    return dict(X=X, E=E, P=P, h=h, hi=hi, V=V, c=c, sq=sq, star=star, z=X[4], Pz=P[4], N2=-dot(K, K))

def chib(Xf, uv, which):
    # chib_ab = -P . d_a d_b X
    X, E, P = frame(Xf, uv, which)
    H = jax.hessian(Xf)(uv)                       # H[mu, a, b]
    return -jnp.einsum('m,mn,nab->ab', P, eta, H)

def phis(z, Pz):
    p = jnp.abs(Pz)
    f1 = (4/3 + b_*p)/(1+p); f2 = Pz*(b_*Pz*z - a_)/(1+p)**2; ps = -b_*Pz*p/(1+p)
    return f1, f2, ps

def check(Xf, uv, which):
    q = quantities(Xf, uv, which)
    h, hi, V, c, star, z, Pz = q['h'], q['hi'], q['V'], q['c'], q['star'], q['z'], q['Pz']
    ch = chib(Xf, uv, which); thb = jnp.trace(hi @ ch)
    ip = lambda x, y: x @ h @ y
    # w = Dz - Pz V ; Dz^a = h^{ab} d_b z
    dz = jax.grad(lambda w: Xf(w)[4])(uv)
    w = hi @ dz - Pz*V
    sc = star @ c
    # determine orientation sigma: w = -z c + sigma *c
    r_plus = jnp.linalg.norm(w - (-z*c + sc)); r_minus = jnp.linalg.norm(w - (-z*c - sc))
    sigma = jnp.where(r_plus < r_minus, 1., -1.)
    resid4a = jnp.minimum(r_plus, r_minus)
    # Y with *-> sigma *
    def Yvec(w2):
        qq = quantities(Xf, w2, which)
        f1, f2, ps = phis(qq['z'], qq['Pz'])
        st = sigma*qq['star']
        return qq['sq']*(f1*qq['c'] + f2*(st @ qq['c']) + ps*(st @ qq['V']))
    J = jax.jacfwd(Yvec)(uv)
    divY = jnp.trace(J)/q['sq']
    # identity (3): div c = -(1+Pz^2) + z Pz thb + <cof chib c, V>
    cof = thb*h - ch   # lower-index cof: (thb g - chib)_ab
    Jc = jax.jacfwd(lambda w2: quantities(Xf, w2, which)['sq']*quantities(Xf, w2, which)['c'])(uv)
    divc = jnp.trace(Jc)/q['sq']
    r3 = divc - (-(1+Pz**2) + z*Pz*thb + c @ cof @ V)
    # (5): div *c = -Pz thb + <cof chib V, *c>  ;  div *V = 2(V.*c - Pz)
    st = sigma*star
    Jsc = jax.jacfwd(lambda w2: (lambda qq: qq['sq']*(sigma*qq['star'] @ qq['c']))(quantities(Xf, w2, which)))(uv)
    JsV = jax.jacfwd(lambda w2: (lambda qq: qq['sq']*(sigma*qq['star'] @ qq['V']))(quantities(Xf, w2, which)))(uv)
    r5a = jnp.trace(Jsc)/q['sq'] - (-Pz*thb + V @ cof @ (st @ c))
    r5b = jnp.trace(JsV)/q['sq'] - 2*(ip(V, st @ c) - Pz)
    # (4b): DPz = chib w + Pz c   (vector, upper index)
    dPz = jax.grad(lambda w2: frame(Xf, w2, which)[2][4])(uv)
    r4b = jnp.linalg.norm(hi @ dPz - (hi @ ch @ w + Pz*c))
    # |c|^2 = 1 - Pz^2
    rc = ip(c, c) - (1 - Pz**2)
    # the main identity
    f1, f2, ps = phis(z, Pz)
    d = jax.grad(lambda P_: jnp.array(phis(z, P_)), argnums=0) if False else None
    jac = jax.jacfwd(lambda P_: jnp.stack(phis(z, P_)))(Pz)
    f1p, f2p, psp = jac[0], jac[1], jac[2]
    lo = lambda v: h @ v      # lower index
    sV, scv = st @ V, st @ c
    const = 0.5*(1 + z**2 + ip(V, V)) - Pz*(z*f1 - f2)
    A1 = lo(sV); B1 = lo(f1*scv - f2*c + psp*w)
    A2 = lo(w);  B2 = lo(f1p*c + f2p*scv)
    Mab = const*h - 0.5*(jnp.outer(A1, B1) + jnp.outer(B1, A1)) - 0.5*(jnp.outer(A2, B2) + jnp.outer(B2, A2))
    Mchi = jnp.trace(hi @ Mab @ hi @ ch)
    lhs = 0.5*(q['N2'] + ip(V, V))*thb - 4/3 - divY
    return dict(main=lhs - Mchi, scale=jnp.abs(lhs) + jnp.abs(Mchi), r3=r3, r4a=resid4a, r4b=r4b, r5a=r5a, r5b=r5b, rc=rc,
                sigma=sigma, Pz=Pz, z=z, thb=thb, eigs=jnp.linalg.eigvalsh(hi @ ch), Meig=jnp.linalg.eigvalsh(hi @ Mab))

rng = np.random.default_rng(12345)
worst = {}
sig = {}
for trial in range(60):
    prm = rng.normal(size=13)*np.array([.3, 3, .3, 3, 0, .3, 3, .3, 3, .3, .3, .2, .2])
    prm[4] = rng.uniform(0.2, 2.0)
    Xf = make_surface(jnp.array(prm))
    which = trial % 2
    sig[trial] = []
    for k in range(6):
        uv = jnp.array([rng.uniform(0.4, 2.7), rng.uniform(0, 6.28)])
        # require spacelike surface
        E = jax.jacfwd(Xf)(uv).T
        h = np.array([[float(dot(E[i], E[j])) for j in range(2)] for i in range(2)])
        if np.linalg.eigvalsh(h).min() <= 1e-3: continue
        r = check(Xf, uv, which)
        if not np.isfinite(float(r['main'])): continue
        sig[trial].append(float(r['sigma']))
        for key in ['main', 'r3', 'r4a', 'r4b', 'r5a', 'r5b', 'rc']:
            val = abs(float(r[key])) / (1 + float(r['scale']))
            worst[key] = max(worst.get(key, 0), val)
            if val > 1e-6: print('  large', key, val, 'trial', trial, 'which', which, 'Pz %.3f z %.3f thb %.3g scale %.3g' % (float(r['Pz']), float(r['z']), float(r['thb']), float(r['scale'])))
print('pointwise residuals (max over random points of random spacelike patches, both null normals):')
for k, v in worst.items(): print('  %-5s %.2e' % (k, v))
print('orientation sigma constant along each patch:', all(len(set(v)) <= 1 for v in sig.values()))
print({k: v for k, v in sig.items() if len(set(v)) > 1})
