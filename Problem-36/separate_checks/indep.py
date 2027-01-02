"""Evaluator's independent cross-check, written from task.md only (no code from check.py or the agent).
usage: python -I indep.py COILS_JSON TARGET_JSON OUT_JSON [mode ...]
modes: J (objective at protocol and finer grids, trapezoid and straight-segment Biot-Savart, half period and full torus),
       geom (dense geometry: lengths, curvature, MSC, separations, clearance), link (Gauss linking numbers), sens (1 mm perturbations)"""
import sys, json, time, math
import numpy as np

coils_path, target_path, out_path = sys.argv[1:4]
modes = sys.argv[4:] or ['J', 'geom', 'link']
sub = json.load(open(coils_path))
C = np.array(sub['coils'], dtype=float)          # (4, 3, 33)
I = np.array(sub['currents'], dtype=float)       # (4,)
assert C.shape == (4, 3, 33) and I.shape == (4,)
tgt = json.load(open(target_path))
MODES = np.array(tgt['modes'], dtype=float)      # rows m, n, rc, zs
K = 16
DIAG = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]], dtype=float)
SIGN = np.array([1, 1, -1, -1], dtype=float)
FLUX = 0.08385727554
R = {}


def gamma(c, t, d=0):
    """d-th derivative of the Fourier curve c (3,33) at parameters t; explicit sum over k"""
    out = np.zeros((len(t), 3))
    if d == 0:
        out += c[:, 0][None, :]
    for k in range(1, K + 1):
        s, co = c[:, 2 * k - 1], c[:, 2 * k]
        # derivatives of sin(kt), cos(kt)
        ph = k * t
        if d % 4 == 0: fs, fc = np.sin(ph), np.cos(ph)
        elif d % 4 == 1: fs, fc = np.cos(ph), -np.sin(ph)
        elif d % 4 == 2: fs, fc = -np.sin(ph), -np.cos(ph)
        else: fs, fc = -np.cos(ph), np.sin(ph)
        out += (k ** d) * (fs[:, None] * s[None, :] + fc[:, None] * co[None, :])
    return out


def all_coils(c=C, cur=I):
    """list of (c_transformed (3,33), current) for the 16 coils: transform by diagonal matrix, multiply current by sign"""
    L = []
    for g in range(4):
        for i in range(4):
            L.append((c[i] * DIAG[g][:, None], cur[i] * SIGN[g]))
    return L


def surf(phi, th):
    r = np.zeros_like(phi); z = np.zeros_like(phi); rt = np.zeros_like(phi); zt = np.zeros_like(phi); rp = np.zeros_like(phi); zp = np.zeros_like(phi)
    for m, n, rc, zs in MODES:
        a = m * th - 2 * n * phi
        r += rc * np.cos(a); z += zs * np.sin(a)
        rt += -m * rc * np.sin(a); zt += m * zs * np.cos(a)
        rp += 2 * n * rc * np.sin(a); zp += -2 * n * zs * np.cos(a)
    cp, sp = np.cos(phi), np.sin(phi)
    X = np.stack([r * cp, r * sp, z], -1)
    Xt = np.stack([rt * cp, rt * sp, zt], -1)
    Xp = np.stack([rp * cp - r * sp, rp * sp + r * cp, zp], -1)
    N = np.cross(Xp, Xt)
    return X, N


def bs_trap(P, coils, n, shift=0.0):
    """trapezoid Biot-Savart, mu0/4pi=1e-7, currents in units of 1 A times the relative current"""
    t = (np.arange(n) + shift) * 2 * np.pi / n
    B = np.zeros_like(P)
    for c, cur in coils:
        g = gamma(c, t); dg = gamma(c, t, 1) * (2 * np.pi / n) * cur
        for lo in range(0, len(P), 256):
            d = P[lo:lo + 256, None, :] - g[None]
            r3 = np.sum(d * d, -1) ** 1.5
            B[lo:lo + 256] += np.einsum('pqi->pi', np.cross(dg[None], d) / r3[..., None])
    return 1e-7 * B


def bs_seg(P, coils, m):
    """straight-segment polygon (m vertices per coil) with the exact finite-segment formula"""
    t = np.arange(m) * 2 * np.pi / m
    B = np.zeros_like(P)
    for c, cur in coils:
        a = gamma(c, t); b = np.roll(a, -1, 0); L = np.linalg.norm(b - a, axis=1); e = (b - a) / L[:, None]
        for lo in range(0, len(P), 128):
            ra = P[lo:lo + 128, None, :] - a[None]; rb = P[lo:lo + 128, None, :] - b[None]
            Ri = np.linalg.norm(ra, axis=-1); Rf = np.linalg.norm(rb, axis=-1)
            f = 2 * L[None] * (Ri + Rf) / (Ri * Rf * ((Ri + Rf) ** 2 - L[None] ** 2))
            B[lo:lo + 128] += cur * np.einsum('pq,pqi->pi', f, np.cross(e[None], ra))
    return 1e-7 * B


def flux_grid(nr, nt):
    th = np.arange(nt) * 2 * np.pi / nt
    X, _ = surf(np.zeros(nt), th)
    Rb, Zb = X[:, 0], X[:, 2]
    # derivatives from the modes at phi=0
    rt = np.zeros(nt); zt = np.zeros(nt)
    for m, n, rc, zs in MODES:
        rt += -m * rc * np.sin(m * th); zt += m * zs * np.cos(m * th)
    Rc = sum(rc for m, n, rc, zs in MODES if m == 0)
    x, w = np.polynomial.legendre.leggauss(nr); s = (x + 1) / 2; ws = w / 2
    S, TH = np.meshgrid(s, np.arange(nt), indexing='ij')
    pts = np.stack([Rc + s[:, None] * (Rb - Rc)[None], np.zeros((nr, nt)), s[:, None] * Zb[None]], -1).reshape(-1, 3)
    jac = (Rb - Rc) * zt - Zb * rt
    wt = (s[:, None] * ws[:, None] * jac[None] * 2 * np.pi / nt).ravel()
    return pts, wt


def objective(field, nphi, nth, phase_phi, phase_th, full=False, nr=32, ntf=128):
    pts, wt = flux_grid(nr, ntf)
    Bf = field(pts)
    raw = -np.sum(Bf[:, 1] * wt)
    fac = FLUX / raw
    span = 2 * np.pi if full else np.pi / 2
    ph = (np.arange(nphi) + phase_phi) * span / nphi
    th = (np.arange(nth) + phase_th) * 2 * np.pi / nth
    PH, TH = np.meshgrid(ph, th, indexing='ij'); PH, TH = PH.ravel(), TH.ravel()
    X, N = surf(PH, TH)
    w = np.linalg.norm(N, axis=1); n = N / w[:, None]
    B = field(X) * fac
    Bn2 = np.sum(B * n, 1) ** 2; B2 = np.sum(B * B, 1)
    J = float(np.sum(w * Bn2 / B2) / np.sum(w))
    return dict(J=J, raw_flux_perA=float(raw), factor_A=float(fac), Bmin=float(np.sqrt(B2.min())), Bmax=float(np.sqrt(B2.max())),
                max_rel_normal=float(np.sqrt(np.max(Bn2 / B2))), minus_By_min=float(np.min(-Bf[:, 1] * fac)))


coils16 = all_coils()
t0 = time.time()
if 'J' in modes:
    tr = lambda n, sh: (lambda P: bs_trap(P, coils16, n, sh))
    res = {}
    # protocol grids (coarse: 256 coil nodes phase 0, 32x64 surface phi-midpoint/theta-phase0, flux 16x64; fine: 512 half-step, 64x128 with theta half-step, flux 32x128)
    res['coarse_protocol'] = objective(tr(256, 0.0), 32, 64, 0.5, 0.0, nr=16, ntf=64)
    res['fine_protocol'] = objective(tr(512, 0.5), 64, 128, 0.5, 0.5, nr=32, ntf=128)
    print('protocol', res['coarse_protocol']['J'], res['fine_protocol']['J'], round(time.time() - t0), flush=True)
    res['trap2048_surf96x192'] = objective(tr(2048, 0.25), 96, 192, 0.31, 0.17, nr=48, ntf=192)
    print('trap2048', res['trap2048_surf96x192']['J'], round(time.time() - t0), flush=True)
    res['trap1024_fulltorus_256x128'] = objective(tr(1024, 0.37), 256, 128, 0.123, 0.61, full=True, nr=32, ntf=128)
    print('full torus', res['trap1024_fulltorus_256x128']['J'], round(time.time() - t0), flush=True)
    for m in (4096, 8192):
        res['seg%d_surf32x64' % m] = objective(lambda P, m=m: bs_seg(P, coils16, m), 32, 64, 0.5, 0.0, nr=16, ntf=64)
        print('seg', m, res['seg%d_surf32x64' % m]['J'], round(time.time() - t0), flush=True)
    # Richardson on the field: (4 B_2m - B_m)/3
    rich = lambda P: (4 * bs_seg(P, coils16, 8192) - bs_seg(P, coils16, 4096)) / 3
    res['seg_richardson_4096_8192_surf32x64'] = objective(rich, 32, 64, 0.5, 0.0, nr=16, ntf=64)
    print('rich', res['seg_richardson_4096_8192_surf32x64']['J'], round(time.time() - t0), flush=True)
    R['J'] = res

if 'Jhi' in modes:
    # half period needs a phi grid symmetric about 0 and pi/2 (midpoints); theta phase is free (periodic)
    res = {}
    res['trap2048_surf96x192_phimid_th0.17'] = objective(lambda P: bs_trap(P, coils16, 2048, 0.25), 96, 192, 0.5, 0.17, nr=48, ntf=192)
    print('trap2048 mid', res['trap2048_surf96x192_phimid_th0.17']['J'], round(time.time() - t0), flush=True)
    res['trap768_fulltorus_384x160_phase0.29_0.83'] = objective(lambda P: bs_trap(P, coils16, 768, 0.61), 384, 160, 0.29, 0.83, full=True, nr=40, ntf=160)
    print('full torus 2', res['trap768_fulltorus_384x160_phase0.29_0.83']['J'], round(time.time() - t0), flush=True)
    R['Jhi'] = res

if 'geom' in modes:
    from scipy.optimize import minimize
    G = {}
    n = 1 << 16; t = np.arange(n) * 2 * np.pi / n
    per = []
    for i in range(4):
        d1, d2, d3 = gamma(C[i], t, 1), gamma(C[i], t, 2), gamma(C[i], t, 3)
        sp = np.linalg.norm(d1, axis=1); kap = np.linalg.norm(np.cross(d1, d2), axis=1) / sp ** 3
        L = 2 * np.pi * sp.mean(); msc = 2 * np.pi * np.mean(kap ** 2 * sp) / L
        # refine curvature max
        j = int(np.argmax(kap))
        f = lambda u: -float(np.linalg.norm(np.cross(gamma(C[i], u, 1), gamma(C[i], u, 2))) / np.linalg.norm(gamma(C[i], u, 1)) ** 3)
        r = minimize(f, [t[j]], method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15))
        d4 = sum(k ** 4 * (np.linalg.norm(C[i][:, 2 * k - 1]) + np.linalg.norm(C[i][:, 2 * k])) for k in range(1, K + 1))
        per.append(dict(length=L, kappa_max=max(float(kap.max()), -r.fun), msc=msc, speed_min=float(sp.min()), speed_max=float(sp.max()), d4_noguard=float(d4),
                        coef_absmax=float(np.abs(C[i]).max())))
    G['coils'] = per; G['total_length'] = sum(p['length'] for p in per)
    # separations: 16 coils, representatives (group 0 coil i) vs (group g coil j), excluding the same curve
    m = 4096; tt = np.arange(m) * 2 * np.pi / m
    pts = [[gamma(C[i] * DIAG[g][:, None], tt) for i in range(4)] for g in range(4)]
    best = []
    for g in range(4):
        for i in range(4):
            for j in range(4):
                if g == 0 and j <= i: continue
                A, Bp = pts[0][i], pts[g][j]
                D = np.sqrt(((A[:, None, :] - Bp[None]) ** 2).sum(-1)); k = np.unravel_index(np.argmin(D), D.shape)
                ci, cj = C[i], C[j] * DIAG[g][:, None]
                f = lambda u: float(np.linalg.norm(gamma(ci, u[:1]) - gamma(cj, u[1:])))
                r = minimize(f, [tt[k[0]], tt[k[1]]], method='Nelder-Mead', options=dict(xatol=1e-13, fatol=1e-16, maxiter=4000))
                best.append((min(float(D.min()), r.fun), g, i, j))
    best.sort()
    G['min_separations'] = [dict(dist=b[0], group=b[1], i=b[2], j=b[3]) for b in best[:8]]
    # self-distance: nonlocal minimum (|s-t| > window chosen as 0.6 rad)
    selfd = []
    for i in range(4):
        A = pts[0][i]; D = np.sqrt(((A[:, None, :] - A[None]) ** 2).sum(-1))
        idx = np.arange(m); gap = np.abs(idx[:, None] - idx[None]); gap = np.minimum(gap, m - gap) * 2 * np.pi / m
        D[gap < 0.6] = np.inf
        selfd.append(float(D.min()))
    G['self_min_distance_gap_gt_0.6rad'] = selfd
    # coil-surface clearance, full torus, dense then refined
    ph = np.arange(512) * 2 * np.pi / 512; th = np.arange(256) * 2 * np.pi / 256
    PH, TH = np.meshgrid(ph, th, indexing='ij'); X, _ = surf(PH.ravel(), TH.ravel())
    cl = []
    for i in range(4):
        A = gamma(C[i], np.arange(2048) * 2 * np.pi / 2048)
        dmin, arg = np.inf, None
        for lo in range(0, len(X), 2048):
            D = np.sqrt(((X[lo:lo + 2048, None, :] - A[None]) ** 2).sum(-1)); k = np.unravel_index(np.argmin(D), D.shape)
            if D[k] < dmin: dmin, arg = float(D[k]), (lo + k[0], k[1])
        p0 = [PH.ravel()[arg[0]], TH.ravel()[arg[0]], arg[1] * 2 * np.pi / 2048]
        f = lambda u: float(np.linalg.norm(surf(np.array([u[0]]), np.array([u[1]]))[0][0] - gamma(C[i], u[2:3])[0]))
        r = minimize(f, p0, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15, maxiter=6000))
        cl.append(min(dmin, r.fun))
    G['coil_surface_min'] = cl  # group-0 coils vs the full torus = all 16 coils vs the full torus by symmetry of the surface
    R['geom'] = G
    print('geom', round(time.time() - t0), flush=True)

if 'link' in modes:
    m = 2048; tt = np.arange(m) * 2 * np.pi / m
    curves = []
    for c, cur in coils16:
        curves.append((gamma(c, tt), gamma(c, tt, 1) * 2 * np.pi / m))

    def gauss(a, b):
        (x, dx), (y, dy) = a, b
        d = x[:, None, :] - y[None]
        r3 = np.sum(d * d, -1) ** 1.5
        return float(np.einsum('pqi,pqi->', np.cross(dx[:, None, :], dy[None]), d / r3[..., None]) / (4 * np.pi))
    Lk = np.zeros((16, 16))
    for a in range(16):
        for b in range(a + 1, 16):
            Lk[a, b] = Lk[b, a] = gauss(curves[a], curves[b])
    # inner curve of the plasma (m=0 modes) and the z axis (long straight line approximated by a huge circle is avoided: use winding number)
    ph = np.arange(m) * 2 * np.pi / m
    R0 = np.zeros(m); Z0 = np.zeros(m)
    for mm, n, rc, zs in MODES:
        if mm == 0: R0 += rc * np.cos(-2 * n * ph); Z0 += zs * np.sin(-2 * n * ph)
    ax = np.stack([R0 * np.cos(ph), R0 * np.sin(ph), Z0], -1); dax = np.roll(ax, -1, 0) - ax
    ax_curve = ((ax + np.roll(ax, -1, 0)) / 2, dax)
    lk_axis = [gauss(cv, ax_curve) for cv in curves]
    wind_z = []
    for c, cur in coils16:
        g = gamma(c, tt); a = np.arctan2(g[:, 1], g[:, 0]); da = np.diff(np.r_[a, a[0]]); da = (da + np.pi) % (2 * np.pi) - np.pi; wind_z.append(float(da.sum() / (2 * np.pi)))
    R['link'] = dict(Lk=Lk.round(4).tolist(), Lk_rounded=np.rint(Lk).astype(int).tolist(), max_dev_from_integer=float(np.abs(Lk - np.rint(Lk)).max()),
                     linked_with_plasma_inner_curve=np.round(lk_axis, 4).tolist(), winding_about_z=np.round(wind_z, 4).tolist())
    print('link', round(time.time() - t0), flush=True)

if 'sens' in modes:
    rng = np.random.default_rng(20270102)
    base = objective(lambda P: bs_trap(P, coils16, 256, 0.0), 32, 64, 0.5, 0.0, nr=16, ntf=64)['J']
    out = []
    for rep in range(6):
        dC = np.zeros_like(C)
        for i in range(4):
            for ax in range(3):
                for k in range(0, 5):
                    amp = 1.0 / (1 + k)
                    if k == 0: dC[i, ax, 0] = rng.normal() * amp
                    else: dC[i, ax, 2 * k - 1] = rng.normal() * amp; dC[i, ax, 2 * k] = rng.normal() * amp
            tt = np.arange(4096) * 2 * np.pi / 4096
            rms = np.sqrt(np.mean(np.sum(gamma(dC[i], tt) ** 2, 1)))
            dC[i] *= 1e-3 / rms
        Jp = objective(lambda P: bs_trap(P, all_coils(C + dC), 256, 0.0), 32, 64, 0.5, 0.0, nr=16, ntf=64)['J']
        out.append(Jp)
    R['sens'] = dict(J0=base, J_pert_1mm=out, median=float(np.median(out)))
    print('sens', round(time.time() - t0), flush=True)

R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open(out_path, 'w'), indent=1)
print(json.dumps(R)[:3000])
