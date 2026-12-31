"""All events on the GPU: features of every token computed once, then batches of packed tokens (event, tracks, clusters, pi0 and K_S candidates)
with the features of every pair and every triple of tokens.

Every number that enters the network is a function of the 395 allowed inputs of the same event. The features are invariant under
rotations about the CMS z axis and under the mirror reflection y -> -y; only the charge columns change under charge conjugation,
which `sign` = -1 applies (flip all charges; the label then swaps too).
(The only exception to exact rotation invariance: lab momenta and angles, because the boost is not parallel to the z axis, and the beam spot, which is not
at the origin. They say in which part of the detector a particle went.)"""
import math

import numpy as np
import torch

from features import BOOST, CLU, EVT, TRK

ME, MMU, MPI, MK, MP = 0.000510999, 0.1056584, 0.13957039, 0.493677, 0.93827209
MPI0, MKS = 0.1349768, 0.497611
EBEAM = 5.29                     # energy of a B in the CMS (half of the collision energy), GeV
SPOT = (0.0019, -0.0008)         # mean position of the beam spot in the transverse plane (cm), from two-track vertices of the training file
NPI0, NKS = 6, 3                 # largest numbers of pi0 and K_S candidates per event
TI, CI, EI = ({k: i for i, k in enumerate(x)} for x in (TRK, CLU, EVT))
WIDTHS = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 23, 27, 31, 40)      # numbers of tokens to which batches are padded
HYP = ((MPI, MPI), (MK, MPI), (MPI, MK), (MK, MK), (MP, MPI), (MPI, MP), (ME, ME))      # mass hypotheses of a pair (first, second)
THREE = ((MK, MPI, MPI), (MPI, MPI, MPI), (MK, MK, MPI), (MP, MK, MPI))      # hypotheses of a triple: D+ (D0 with photons), K_S pi, D_s, Lambda_c
PEAKS = ((0, 1.8697), (1, 1.8697), (2, 1.9683), (2, 1.8697), (3, 2.2865), (4, 0.1454), (4, 0.1406))   # (number of the mass, resonance); 4: the mass difference to the pair
SIGMA = (0.005, 0.012, 0.035)                                                # widths in GeV; five times smaller for the mass difference
PIDS = ("le", "lmu", "lK", "lp", "cdc_K", "top_K", "arich_K", "top_e", "arich_e", "ecl_e", "top_mu", "arich_mu", "klm_mu")
CONST, CORE = {}, {}


def const(values, like):
    """A constant tensor with the type and device of `like`; made once (a recorded step cannot copy from the CPU)."""
    values = np.asarray(values)
    key = (values.tobytes(), values.shape, like.dtype, like.device)
    if key not in CONST:
        CONST[key] = torch.tensor(values.tolist(), dtype=like.dtype, device=like.device)
    return CONST[key]


def width(longest):
    """The smallest of WIDTHS that holds the event token and the longest event."""
    return next(w for w in WIDTHS if w >= longest + 1)


def cms(P, E, b=None):
    """Lab -> CMS. The axes stay those of the lab, which differ from the CMS axes of the file by a small constant rotation about y."""
    b = const(BOOST, P) if b is None else b
    b2 = float((BOOST ** 2).sum())
    g = 1 / math.sqrt(1 - b2)
    bp = (P * b).sum(-1)
    return P + ((g - 1) * bp / b2 - g * E)[..., None] * b, g * (E - bp)


def lab(P, E):
    b = const(BOOST, P)
    b2 = float((BOOST ** 2).sum())
    g = 1 / math.sqrt(1 - b2)
    bp = (P * b).sum(-1)
    return P + ((g - 1) * bp / b2 + g * E)[..., None] * b


def ln(x):
    return torch.log(x.clamp(min=1e-3))


def dots(P):
    """Scalar products of all pairs of vectors, (B, n, 3) -> (B, n, n), in full 32-bit precision (a matrix product may run with fewer bits on the GPU)."""
    return (P[:, :, None] * P[:, None]).sum(-1)


def sigma_d0(trk, p2, ptl):
    """Resolution of the impact parameter in cm, for the pixel and strip hits of the track: a + b / (p beta sin^1.5 theta) in quadrature.
    From the spread of impact parameters in the training file."""
    p2 = p2.clamp(min=1e-6)
    s = torch.sqrt(p2 + MPI ** 2) / p2 * (torch.sqrt(p2) / ptl.clamp(min=1e-3)) ** 1.5
    pxd, svd = trk[..., TI["pxd"]] > 0, trk[..., TI["svd"]] >= 0.5
    b = torch.where(pxd, 21e-4, 75e-4)
    return torch.where(pxd | svd, torch.sqrt((b * s) ** 2 + 15e-4 ** 2), torch.full_like(s, 0.5)).clamp(max=0.5)


def vertex_fit(P, r, ok, sd, spot, prior=35e-4):
    """Robust vertex of the event from straight tracks: an adaptive fit, in which tracks more than about three resolutions away lose their weight.
    Two measurements per track: across the track in the transverse plane, and across it in the plane with the z axis, both with resolution sd.
    The transverse position is constrained to the beam spot within `prior` (B flight, beam size). P, r (B, n, 3), ok (B, n), sd (B, n), in cm.
    Returns the vertex (B, 3), the two distances of each track (B, n, 2), its weight (B, n), and the resolution of the vertex along z (B)."""
    P, r, sd, w = P.double(), r.double(), sd.double(), ok.double()
    u = P / P.norm(dim=-1).clamp(min=1e-9)[..., None]
    pt = P[..., :2].norm(dim=-1).clamp(min=1e-9)
    e1 = torch.stack([-P[..., 1] / pt, P[..., 0] / pt, torch.zeros_like(pt)], -1)
    e = torch.stack([e1, torch.linalg.cross(u, e1)], 2)                       # (B, n, 2, 3)
    m = (e * r[:, :, None]).sum(-1)                                           # the measured coordinate along each direction
    good = w.clone()
    # start: beam spot in the transverse plane; z where each track passes it, combined by the weighted median
    s0 = spot.double()
    along = ((s0[:2] - r[..., :2]) * P[..., :2]).sum(-1) / pt
    z = r[..., 2] + along * P[..., 2] / pt
    wz = good / (sd / (pt / P.norm(dim=-1).clamp(min=1e-9))) .clamp(min=1e-4)
    zs, k = torch.where(good > 0, z, 1e6).sort(1)
    cw = wz.gather(1, k).cumsum(1)
    zm = zs.gather(1, (cw < 0.5 * cw[:, -1:]).sum(1, keepdim=True).clamp(max=zs.shape[1] - 1))[:, 0]
    V = torch.cat([s0[:2].expand(len(P), 2), torch.where(good.sum(1) > 0, zm, 0)[:, None]], 1)
    I = torch.diag(torch.tensor([prior ** -2, prior ** -2, 1e-2], dtype=torch.float64, device=P.device))
    b0 = I @ torch.cat([s0[:2], s0.new_zeros(1)])
    for T in (64.0, 16.0, 4.0, 2.0, 1.0, 1.0, 1.0, 1.0):
        d = (e * V[:, None, None]).sum(-1) - m
        chi = (d ** 2).sum(-1) / sd ** 2
        w = good * torch.sigmoid((9.0 - chi) / (2 * T))
        W = (w / sd ** 2)[..., None, None]
        A = I + (W * (e.transpose(2, 3) @ e)).sum(1)
        c0 = b0 + (W[..., 0] * (e * m[..., None]).sum(2)).sum(1)
        V = torch.linalg.solve(A, c0[..., None])[..., 0]
    d = (e * V[:, None, None]).sum(-1) - m
    w = good * torch.sigmoid((9.0 - (d ** 2).sum(-1) / sd ** 2) / 2)
    return V, d * good[..., None], w, torch.linalg.inv(A)[:, 2, 2].sqrt()


def token_features(trk, mt, clu, mc, evt, cfg):
    """Padded raw arrays of features.py -> features of tracks, clusters and the event, and the geometry of all tokens
    (lab momentum, point of closest approach, charge, squared mass expected from the identification, resolution of the impact parameter).
    The first column of the track and of the event features is odd under charge conjugation."""
    t = lambda k: trk[..., TI[k]]  # noqa: E731
    e = lambda k: evt[..., EI[k]]  # noqa: E731
    q, Pt, Pc = t("q"), trk[..., 1:4], clu[..., :3]
    p2 = (Pt ** 2).sum(-1)
    Epi, EK = torch.sqrt(p2 + MPI ** 2), torch.sqrt(p2 + MK ** 2)
    Ec = torch.sqrt((Pc ** 2).sum(-1))
    ids = torch.stack([t("e_id"), t("mu_id"), t("pi_id"), t("K_id"), t("p_id")], -1).clamp(0, 1)
    if cfg["no_id"]:
        ids = ids * 0 + const([0, 0, 1.0, 0, 0], ids)
    ids = ids / ids.sum(-1, keepdim=True).clamp(min=1e-6)
    mass2 = (ids * const([ME ** 2, MMU ** 2, MPI ** 2, MK ** 2, MP ** 2], ids)).sum(-1)
    Pts, Ets = cms(Pt, torch.sqrt(p2 + mass2))
    Pcs, Ecs = cms(Pc, Ec)
    _, EtK = cms(Pt, EK)
    Pp, EtP = cms(Pt, Epi)
    mtf, mcf = mt.float(), mc.float()
    Evis = (Ets * mtf).sum(1) + (Ecs * mcf).sum(1)
    Pvis = (Pts * mtf[..., None]).sum(1) + (Pcs * mcf[..., None]).sum(1)
    Q = (q * mtf).sum(1)
    z = torch.zeros_like
    pmiss, Emiss = Pvis.norm(dim=-1), EBEAM - Evis
    ps, pl, ptl, pp = Pts.norm(dim=-1), torch.sqrt(p2), Pt[..., :2].norm(dim=-1), Pp.norm(dim=-1)
    pids = [t(k) for k in PIDS]
    d0 = torch.hypot(t("x"), t("y")) if not cfg["vertex"] else ((t("x") - SPOT[0]) * Pt[..., 1] - (t("y") - SPOT[1]) * Pt[..., 0]).abs() / Pt[..., :2].norm(dim=-1).clamp(min=1e-6) * t("xy_ok")
    zc = t("z") - (t("z") * mtf).sum(1, keepdim=True) / mtf.sum(1, keepdim=True).clamp(min=1)
    ft = [q, ps, ln(ps), Pts[..., 2] / ps.clamp(min=1e-3), pl, ln(pl), ptl, ln(ptl), Pt[..., 2] / pl.clamp(min=1e-3), Ets, EtK, EtP]
    ft += [torch.asinh(x) / 2 for x in pids] + [torch.tanh(x / 4) for x in pids]
    ft += [t(k) for k in ("e_id", "mu_id", "K_id", "pi_id", "p_id", "no_top", "no_arich", "no_ecl", "no_klm", "no_cdc", "pxd", "svd")]
    ft += [t("xy_ok"), ln(d0 * 10 + 1e-3) / 2, d0.clamp(max=1) * 3, torch.asinh(t("z") * 20) / 2, torch.asinh(zc * 20) / 2, torch.asinh(t("z")),
           t("eop").clamp(max=2), t("lat")]
    sd = sigma_d0(trk, p2, ptl)
    V, fv = z(Pvis), []
    if cfg["vertex"]:           # displacement in units of its resolution; distance of each track to the robust vertex of the event
        ft += [torch.log(d0 / sd + 0.05) / 2, (d0 / sd).clamp(max=10) / 3, torch.log(sd * 100)]
        V, d, w, sz = (x.float() for x in vertex_fit(Pt, trk[..., [TI["x"], TI["y"], TI["z"]]], mt & (t("xy_ok") > 0), sd, const([*SPOT], Pt)))
        a = d.abs()
        ft += [torch.log(a[..., 0] / sd + 0.05) / 2, torch.log(a[..., 1] / sd + 0.05) / 2, torch.log(a.norm(dim=-1).clamp(1e-4, 50)) / 2, w]
        fv = [w.sum(1) / 5, (mtf - w).sum(1) / 5, torch.log(torch.hypot(V[:, 0] - SPOT[0], V[:, 1] - SPOT[1]) * 1e4 + 1) / 3, torch.log(sz.clamp(1e-4, 10)) / 3]
    ft += [pp, ln(pp), Pp[..., 2] / pp.clamp(min=1e-3)]          # the CMS momentum with the pion mass, which replaces the one with the expected mass where the identification is hidden
    fc = torch.stack([Ecs, ln(Ecs), Pcs[..., 2] / Ecs.clamp(min=1e-3), Ec, ln(Ec), Pc[..., 2] / Ec.clamp(min=1e-3), Pc[..., :2].norm(dim=-1),
                      clu[..., 3], clu[..., 4], clu[..., 5], (clu[..., 4] == 1).float()], -1)
    fe = torch.stack([Q, e("ng"), e("nt"), torch.log1p(e("nks")), e("pxdon"), e("ptroe").clamp(max=50), Q.abs(), Evis, Emiss, pmiss, Emiss - pmiss,
                      -Pvis[..., 2], (Emiss ** 2 - pmiss ** 2).clamp(-10, 30) / 5, (Ets * mtf).sum(1), (Ecs * mcf).sum(1)] + fv, -1)
    ge = torch.cat([lab(-Pvis, pmiss), V, torch.zeros(len(evt), 3, device=evt.device)], -1)      # missing momentum, massless; the vertex of the event (0 without the fit)
    gt = torch.cat([Pt, trk[..., [TI["x"], TI["y"], TI["z"]]], q[..., None], mass2[..., None], sd[..., None]], -1)
    gc = torch.cat([Pc, z(Pc), torch.zeros(*Ec.shape, 3, device=evt.device)], -1)
    return torch.stack(ft, -1), fc, fe, gt, gc, ge


def composites(trk, mt, clu, mc):
    """Candidates pi0 -> gamma gamma and K_S -> pi+ pi- of each event, with the momentum rescaled to the known mass.
    Returns features (B, 9, 12), geometry (B, 9, 9), kind (3 pi0, 4 K_S) and mask."""
    B, dev = len(trk), trk.device
    P = clu[..., :3]
    E = torch.sqrt((P * P).sum(-1))
    a, b = torch.triu_indices(20, 20, 1, device=dev)
    p, e = P[:, a] + P[:, b], E[:, a] + E[:, b]
    m = torch.sqrt((2 * (E[:, a] * E[:, b] - (P[:, a] * P[:, b]).sum(-1))).clamp(min=0))
    ok = mc[:, a] & mc[:, b] & (m > 0.115) & (m < 0.150)
    k = torch.where(ok, p.norm(dim=-1), -1.0).topk(NPI0, 1)[1]                              # those with the largest momentum
    g = lambda x: torch.take_along_dim(x, k if x.dim() == 2 else k[..., None], 1)  # noqa: E731
    ok1, m1, p1 = g(ok), g(m), g(p) * (MPI0 / g(m).clamp(min=1e-3))[..., None]
    E1 = torch.sqrt((p1 * p1).sum(-1) + MPI0 ** 2)
    lo = torch.minimum(E[:, a], E[:, b])
    s1, e1 = cms(p1, E1)
    n1 = s1.norm(dim=-1)
    bad = lambda j: g(torch.maximum(clu[:, a, j], clu[:, b, j]))  # noqa: E731
    f1 = [n1, ln(n1), s1[..., 2] / n1.clamp(min=1e-3), e1, ln(E1), p1[..., 2] / p1.norm(dim=-1).clamp(min=1e-3), (m1 - 0.134) * 60, g(lo) / g(e).clamp(min=1e-3), ln(g(lo)),
          bad(5), g(torch.minimum(clu[:, a, 4], clu[:, b, 4])), torch.ones_like(n1)]
    bits1 = (torch.ones((), dtype=torch.int64, device=dev) << (10 + a[k])) | (torch.ones((), dtype=torch.int64, device=dev) << (10 + b[k]))
    # K_S: opposite charges, mass within 10 MeV, vertex away from the beam spot
    P, q = trk[..., 1:4], trk[..., 0]
    p2 = (P * P).sum(-1)
    E = torch.sqrt(p2 + MPI ** 2)
    a, b = torch.triu_indices(10, 10, 1, device=dev)
    p, e = P[:, a] + P[:, b], E[:, a] + E[:, b]
    m = torch.sqrt((2 * MPI ** 2 + 2 * (E[:, a] * E[:, b] - (P[:, a] * P[:, b]).sum(-1))).clamp(min=0))
    r = trk[..., [TI["x"], TI["y"], TI["z"]]]
    u = P / torch.sqrt(p2).clamp(min=1e-6)[..., None]
    dr, cu = r[:, b] - r[:, a], (u[:, a] * u[:, b]).sum(-1)
    s2 = (1 - cu * cu).clamp(min=1e-5)
    di, dj = (dr * u[:, a]).sum(-1), (dr * u[:, b]).sum(-1)
    v1, v2 = r[:, a] + ((di - dj * cu) / s2)[..., None] * u[:, a], r[:, b] + ((di * cu - dj) / s2)[..., None] * u[:, b]
    v, doca = (v1 + v2) / 2, (v1 - v2).norm(dim=-1)
    rho = torch.hypot(v[..., 0] - SPOT[0], v[..., 1] - SPOT[1])
    cosp = ((v[..., 0] - SPOT[0]) * p[..., 0] + (v[..., 1] - SPOT[1]) * p[..., 1]) / (rho * p[..., :2].norm(dim=-1)).clamp(min=1e-6)
    ok = mt[:, a] & mt[:, b] & (q[:, a] * q[:, b] < 0) & ((m - MKS).abs() < 0.010) & (rho > 0.05) & (cosp > 0.5) & (doca < 1)
    k = torch.where(ok, -(m - MKS).abs(), -1.0).topk(NKS, 1)[1]
    ok2, m2, p_ = g(ok), g(m), g(p)
    p3 = p_ * torch.sqrt(((g(e) ** 2 - MKS ** 2).clamp(min=0)) / (p_ * p_).sum(-1).clamp(min=1e-9)).clamp(0.9, 1.1)[..., None]
    E3 = torch.sqrt((p3 * p3).sum(-1) + MKS ** 2)
    s3, e3 = cms(p3, E3)
    n3 = s3.norm(dim=-1)
    f3 = [n3, ln(n3), s3[..., 2] / n3.clamp(min=1e-3), e3, ln(E3), p3[..., 2] / p3.norm(dim=-1).clamp(min=1e-3), (m2 - MKS) * 100, torch.log(g(rho).clamp(1e-3, 100)) / 2,
          g(cosp), torch.log(g(doca).clamp(1e-4, 10)) / 2, -torch.ones_like(n3), torch.zeros_like(n3)]
    bits3 = (torch.ones((), dtype=torch.int64, device=dev) << a[k]) | (torch.ones((), dtype=torch.int64, device=dev) << b[k])
    f = torch.cat([torch.stack(f1, -1), torch.stack(f3, -1)], 1)
    zero = torch.zeros(B, NPI0, 3, device=dev)
    geo = torch.cat([torch.cat([p1, zero, torch.zeros(B, NPI0, 1, device=dev), torch.full((B, NPI0, 1), MPI0 ** 2, device=dev), torch.zeros(B, NPI0, 1, device=dev)], -1),
                     torch.cat([p3, g(v), torch.zeros(B, NKS, 1, device=dev), torch.full((B, NKS, 1), MKS ** 2, device=dev), torch.full((B, NKS, 1), 0.03, device=dev)], -1)], 1)
    kind = torch.cat([torch.full((B, NPI0), 3, device=dev), torch.full((B, NKS), 4, device=dev)], 1)
    ok = torch.cat([ok1, ok2], 1)
    return f * ok[..., None], geo * ok[..., None], kind, ok, torch.cat([bits1, bits3], 1) * ok


class Store:
    """The events of one file in GPU memory."""

    def __init__(self, arrays, device, cfg, chunk=65536):
        self.device = device
        get = lambda k, d: torch.from_numpy(np.ascontiguousarray(arrays[k])).to(d)  # noqa: E731
        self.nt, self.nc = get("nt", torch.int64).to(device), get("nc", torch.int64).to(device)
        self.t0, self.c0 = torch.cumsum(self.nt, 0) - self.nt, torch.cumsum(self.nc, 0) - self.nc
        self.n = len(self.nt)
        self.y = get("y", torch.float32).to(device) if arrays.get("y") is not None else None
        rt, rc, re = arrays["trk"], arrays["clu"], arrays["evt"]
        parts, extra, count = [[] for _ in range(6)], [[], [], [], []], []
        self.comp = cfg["comp"]
        at, ac = torch.arange(10, device=device), torch.arange(20, device=device)
        for i in range(0, self.n, chunk):
            j = min(i + chunk, self.n)
            nt, nc = self.nt[i:j], self.nc[i:j]
            a, b = int(self.t0[i]), int(self.t0[j - 1] + self.nt[j - 1])
            c, d = int(self.c0[i]), int(self.c0[j - 1] + self.nc[j - 1])
            mt, mc = at < nt[:, None], ac < nc[:, None]
            trk, clu = torch.zeros(j - i, 10, len(TRK), device=device), torch.zeros(j - i, 20, len(CLU), device=device)
            trk[mt] = torch.from_numpy(rt[a:b]).to(device)
            clu[mc] = torch.from_numpy(rc[c:d]).to(device)
            ft, fc, fe, gt, gc, ge = token_features(trk, mt, clu, mc, torch.from_numpy(re[i:j]).to(device), cfg)
            for p, x in zip(parts, (ft[mt].half(), fc[mc].half(), fe.half(), gt[mt], gc[mc], ge)):
                p.append(x)
            if self.comp:
                fx, gx, kx, ok, bits = composites(trk, mt, clu, mc)
                for p, x in zip(extra, (fx[ok].half(), gx[ok], kx[ok].to(torch.int8), bits[ok])):
                    p.append(x)
                count.append(ok.sum(1))
        some = lambda x: x if len(x) else x.new_zeros(1, *x.shape[1:])  # noqa: E731  a file without any cluster or candidate: one empty row, which no event uses
        if self.comp:
            self.fx, self.gx, self.kx, self.bx = (some(torch.cat(p)) for p in extra)
            self.nx = torch.cat(count)
            self.x0 = torch.cumsum(self.nx, 0) - self.nx
        self.ft, self.fc, self.fe, self.gt, self.gc, self.ge = (some(torch.cat(p)) for p in parts)
        self.dims = (self.fe.shape[1], self.ft.shape[1], self.fc.shape[1])
        self.length = self.nt + self.nc + (self.nx if self.comp else 0)          # tokens of each event without the event token

    def batch(self, idx, n, sign=None):
        """Packed tokens of the events idx: features (B, n, F), kind (0 event, 1 track, 2 cluster, 3 pi0, 4 K_S candidate), mask, geometry (B, n, 9),
        and for candidates the set of daughters as bits (None without candidates)."""
        nt, nc = self.nt[idx][:, None], self.nc[idx][:, None]
        a = torch.arange(n, device=self.device)[None]
        it, ic = (a >= 1) & (a <= nt), (a > nt) & (a <= nt + nc)
        first = (a == 0).expand(len(idx), n)
        rt = torch.where(it, self.t0[idx][:, None] + a - 1, 0)
        rc = torch.where(ic, self.c0[idx][:, None] + a - 1 - nt, 0)
        xt, xc = self.ft[rt] * it[..., None], self.fc[rc] * ic[..., None]
        xe = self.fe[idx][:, None] * first[..., None]
        g = self.gt[rt] * it[..., None] + self.gc[rc] * ic[..., None] + self.ge[idx][:, None] * first[..., None]
        kind = it.long() + 2 * ic.long()
        if sign is not None:
            xt[..., 0] *= sign[:, None]
            xe[..., 0] *= sign[:, None]
        if not self.comp:
            return torch.cat([xe, xt, xc, torch.stack([first, it, ic], -1).half()], -1), kind, a <= nt + nc, g, None
        nx = self.nx[idx][:, None]
        ix = (a > nt + nc) & (a <= nt + nc + nx)
        rx = torch.where(ix, self.x0[idx][:, None] + a - 1 - nt - nc, 0)
        xx = self.fx[rx] * ix[..., None]
        kind = kind + self.kx[rx].long() * ix
        g = g + self.gx[rx] * ix[..., None]
        bit = torch.ones((), dtype=torch.int64, device=self.device)
        bits = torch.where(it, bit << (a - 1).clamp(0, 40), 0) + torch.where(ic, bit << (10 + a - 1 - nt).clamp(0, 40), 0) + self.bx[rx] * ix
        return torch.cat([xe, xt, xc, xx, torch.stack([first, it, ic, kind == 3, kind == 4], -1).half()], -1), kind, a <= nt + nc + nx, g, bits


def compile_features():
    if not CORE:
        CORE.update(triple=torch.compile(triple_core, dynamic=False), pair=torch.compile(pair_core, dynamic=False))


def triple_features(g, kind):
    return CORE.get("triple", triple_core)(g, kind, const(THREE, g), const([c for _, c in PEAKS], g), const([[s / (5 if w == 4 else 1) for w, _ in PEAKS] for s in SIGMA], g),
                                           const([w for w, _ in PEAKS], kind))


def pair_features(g, kind, cfg, bits=None):
    """(B, n, n, P) continuous features and (B, n, n, 7) invariant masses. Charge products are even, so no sign is needed."""
    return CORE.get("pair", pair_core)(g, kind, bits, const(HYP, g), const(BOOST, g), const([*SPOT, 0.0], g), cfg["vertex"])


def triple_core(g, kind, H, centre, width, which):
    """(B, n, n, n, 33): peak functions of the invariant masses of tokens i, j, k for the hypotheses of THREE, and of m(K pi pi) - m(K pi)
    of (i, j, k) and (i, j), which is 0.1454 GeV for D*+ -> D0 pi+. Clusters are massless. Triples with repeated tokens are masked later."""
    P = g[..., :3]
    tf = (kind == 1).float()
    p2 = (P * P).sum(-1)
    mm = [tf[..., None] * H[:, i] ** 2 + ((kind > 2) * g[..., 7])[..., None] for i in range(3)]
    E = [torch.sqrt(p2[..., None] + x) for x in mm]
    dot = dots(P)
    ij = 2 * (E[0][:, :, None] * E[1][:, None] - dot[..., None]) + mm[0][:, :, None] + mm[1][:, None]       # m^2 of (i, j)
    ik = 2 * (E[0][:, :, None] * E[2][:, None] - dot[..., None]) + mm[2][:, None]                           # cross term (i, k) + m_k^2
    jk = 2 * (E[1][:, :, None] * E[2][:, None] - dot[..., None])                                            # cross term (j, k)
    m = torch.sqrt((ij[:, :, :, None] + ik[:, :, None] + jk[:, None]).clamp_(min=0))                        # (B, i, j, k, 4)
    m = torch.cat([m, m[..., :1] - torch.sqrt(ij[..., :1].clamp(min=0))[:, :, :, None]], -1)
    u = m[..., which] - centre
    return torch.cat([torch.exp(-0.5 * (u / width[i]) ** 2).half() for i in range(3)] + [torch.tanh(u / width[1]).half(), (m / 3).half()], -1)


def pair_core(g, kind, bits, H, boost, spot3, vertex):
    P, r, q, mass2 = g[..., :3], g[..., 3:6], g[..., 6], g[..., 7]
    tf = (kind == 1).float()
    p2 = (P * P).sum(-1)
    m1, m2 = (tf[..., None] * H[:, i] ** 2 + ((kind > 2) * mass2)[..., None] for i in (0, 1))
    E1, E2 = torch.sqrt(p2[..., None] + m1), torch.sqrt(p2[..., None] + m2)
    dot = dots(P)
    other = 1 - torch.eye(P.shape[1], device=P.device)                 # a particle with itself: exact constants instead of rounding noise
    M = torch.sqrt((m1[:, :, None] + m2[:, None] + 2 * (E1[:, :, None] * E2[:, None] - dot[..., None])).clamp_(min=0)) * other[..., None]
    S, _ = cms(P, torch.sqrt(p2 + mass2), boost)
    ss = torch.sqrt((S * S).sum(-1)).clamp(min=1e-4)
    U = S / ss[..., None]
    cos = dots(U).clamp(-1, 1)
    a, b = ss[:, :, None], ss[:, None]
    ang = torch.sqrt((2 - 2 * cos).clamp(min=0)) * other
    lo = torch.minimum(a, b)
    fp = [cos, ang, torch.log(ang.clamp(min=1e-3)), torch.sqrt((a * a + b * b + 2 * a * b * cos).clamp(min=0)), torch.log(lo.clamp(min=1e-3)).expand_as(cos),
          (torch.log(a) - torch.log(b)).clamp(-5, 5).expand_as(cos), torch.log((lo * ang).clamp(min=1e-4)), q[:, :, None] * q[:, None]]
    if bits is not None:             # the two tokens share a daughter
        fp.append(((bits[:, :, None] & bits[:, None]) != 0).float())
    if not vertex:
        return torch.stack(fp, -1), M
    # straight-line vertex of two tracks (a K_S candidate counts as a neutral track from its vertex)
    r = r - spot3
    track = (kind == 1) | (kind == 4)
    n = P.shape[1]
    u = P / torch.sqrt(p2).clamp(min=1e-6)[..., None] * track.float()[..., None]
    cu = dots(u)
    s2 = (1 - cu * cu).clamp(min=1e-5)
    dr = r[:, None] - r[:, :, None]                                   # from the first to the second track
    di, dj = (dr * u[:, :, None]).sum(-1), (dr * u[:, None]).sum(-1)
    si, sj = (di - dj * cu) / s2, (di * cu - dj) / s2                 # path from the closest approach to the crossing, along each track
    root = torch.sqrt(s2)
    # |dr . (u_i x u_j)|: the triple product is antisymmetrised with one cross product per ordered pair
    cr = torch.linalg.cross(u[:, :, None].expand(-1, -1, n, -1), u[:, None].expand(-1, n, -1, -1))
    doca = (dr * cr).sum(-1).abs() / root
    vx = 0.5 * (r[:, :, None, :2] + si[..., None] * u[:, :, None, :2] + r[:, None, :, :2] + sj[..., None] * u[:, None, :, :2])
    rho = torch.sqrt((vx * vx).sum(-1))
    pp = P[:, :, None, :2] + P[:, None, :, :2]
    point = (vx * pp).sum(-1) / (rho * torch.sqrt((pp * pp).sum(-1))).clamp(min=1e-6)
    tt = (track[:, :, None] & track[:, None] & ~torch.eye(n, dtype=torch.bool, device=P.device)).float()
    sp = torch.sqrt((g[..., 8] ** 2)[:, :, None] + (g[..., 8] ** 2)[:, None]).clamp(min=1e-4)       # resolution of the distance
    sd = doca / sp
    # flight of the pair from the vertex of the event: along its momentum, across it, and both in units of the resolution
    V = g[:, 0, 3:6] - spot3
    c = r[:, :, None] + si[..., None] * u[:, :, None]                 # points of closest approach on the first track
    W = 0.5 * (c + c.transpose(1, 2)) - V[:, None, None]
    ph = P[:, :, None] + P[:, None]
    ph = ph / torch.sqrt((ph * ph).sum(-1)).clamp(min=1e-6)[..., None]
    fl = (W * ph).sum(-1)
    pe = torch.sqrt(((W - fl[..., None] * ph) ** 2).sum(-1))
    vf = torch.stack([torch.log(doca.clamp(1e-4, 10)) / 2, torch.asinh(doca * 100) / 3, torch.asinh(si * 50) / 3, torch.asinh(sj * 50) / 3,
                      torch.log(rho.clamp(1e-4, 50)) / 2, point, torch.asinh(dr[..., 2] * 50) / 3, root,
                      torch.log(sd + 0.05) / 2, sd.clamp(max=10) / 3, torch.tanh(si * root / sp / 3), torch.tanh(sj * root / sp / 3),
                      torch.asinh(fl * 100) / 3, torch.tanh(fl * root / sp / 2), torch.asinh(fl * root / sp) / 3, torch.log(pe.clamp(1e-4, 50)) / 2, torch.log(pe * root / sp + 0.05) / 2], -1)
    return torch.cat([torch.stack(fp, -1), vf * tt[..., None]], -1), M


PID0, PID1, IDS = 12, 48, 38     # columns of the track features that come from the identification; the five probabilities e, mu, K, pi, p start at IDS


def hide(x, g, kind, dims, rate):
    """Training only. Half of the events hide something from the network, which it must predict from the rest of the event; this needs the decay structure.
    Hidden, each with its own random choice and probability `rate`: the identification of a track, and the charge of a track.
    dims: numbers of event, track and cluster features. Returns the changed x and g and the targets."""
    B, n = kind.shape
    track = kind == 1
    rnd = lambda *s: torch.rand(*s, device=x.device)  # noqa: E731
    some = rnd(B, 1) < 0.5
    hp, hq = some & track & (rnd(B, n) < rate), some & track & (rnd(B, n) < rate)
    f, c = dims[0], dims[0] + dims[1]
    ids, q = x[..., f + IDS:f + IDS + 5].float(), g[..., 6]
    P, p2 = g[..., :3], (g[..., :3] ** 2).sum(-1)
    target = (hp, ids / ids.sum(-1, keepdim=True).clamp(min=1e-3), hq, q)
    x = x.clone()
    x[..., f + PID0:f + PID1] *= (~hp)[..., None]
    for a, b in ((f + 9, f + 11), (f + 1, c - 3), (f + 2, c - 2), (f + 3, c - 1)):   # everything computed with the expected mass: now with the pion mass
        x[..., a] = torch.where(hp, x[..., b], x[..., a])
    # the same for the energy and momentum sums of the event
    (S1, E1), (S2, E2) = cms(P, torch.sqrt(p2 + g[..., 7])), cms(P, torch.sqrt(p2 + MPI ** 2))
    dE, dP = (E2 - E1) * hp, ((S2 - S1) * hp[..., None]).sum(1)
    miss = cms(P[:, 0], P[:, 0].norm(dim=-1))[0] - dP
    pm, ev = miss.norm(dim=-1), x[:, 0, 7].float() + dE.sum(1)
    em = EBEAM - ev
    new = torch.stack([ev, em, pm, em - pm, miss[:, 2], (em ** 2 - pm ** 2).clamp(-10, 30) / 5, x[:, 0, 13].float() + dE.sum(1), x[:, 0, 14].float()], -1)
    ch = hp.any(1)
    x[:, 0, 7:15] = torch.where(ch[:, None], new.to(x.dtype), x[:, 0, 7:15])
    P = torch.cat([torch.where(ch[:, None], lab(miss, pm), P[:, 0])[:, None], P[:, 1:]], 1)
    return x, torch.cat([P, g[..., 3:6], (q * ~hq)[..., None], torch.where(hp, MPI ** 2, g[..., 7])[..., None], g[..., 8:9]], -1), target
