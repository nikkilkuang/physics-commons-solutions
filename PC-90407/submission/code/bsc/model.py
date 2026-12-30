"""The beam-spot coefficient c(eta, pt, relPtErr, dxyErr) and its maximum-likelihood fit.

A track fit without a vertex constraint has correlated errors on the curvature k = q/pt and on the transverse impact parameter
d (`dxybs`). Prompt muons start inside the luminous region (about 10 um wide), so the measured d is itself a measurement of the
d error, and the best estimate of the curvature is

    k' = k + c d,      c = -Cov(k, d) / (sigma_d^2 + sigma_BS^2) .

With sigma_k = relPtErr / pt this is written as

    c = [relPtErr / pt] * dxyErr / (K2 dxyErr^2 + SB^2) * g(|eta|, ln pt, r) * (1 + h(eta)),      r = ln relPtErr - ln relPtErr_ref(|eta|, pt),

K2 dxyErr^2 stands for the variance of the d error. The width of dxybs of prompt muons gives K2 = 0.73-0.86 on average, but at fixed (|eta|, pt)
the ratio grows with dxyErr, and the covariance in the numerator grows with it; one constant, K2 = 0.5, describes the net dependence
best (chosen on held-out train runs with the likelihood of the Z peak; 0.4 to 0.6 are equally good). SB^2 is twice the variance of the vertex
position: the masses fitted here belong to back-to-back muon pairs, whose common vertex displacement enters the mass twice (the luminous region
measured from d1 * d2 of Z pairs is 8.4 um x 7.8 um wide, so SB should be 11.5 um; the fit does not distinguish 10 from 12 um).

g is (up to sign and calibration factors) the correlation coefficient of the two errors. It depends on the detector
region, on pt (multiple scattering versus hit resolution) and on how much worse than usual the track is measured (r: lost outer
hits shorten the lever arm). g is a trilinear tensor spline with second-difference penalties; its node values are fitted
parameters. h is a small correction for the difference between the two ends of the detector (and for structure in eta that is finer than the
knots of g), piecewise linear in the signed eta, with a Gaussian prior around zero. All of this multiplies d: a muon with d = 0 is never changed by
this term, whatever its pt or relPtErr.

Where on the pt axis does a muon constrain g (`ZFit.place`)? Not at its measured pt: at a given measured pt the average error depends on the slope of the momentum spectrum, and so does the
coefficient that makes the peak narrowest. Near the end of the Z spectrum at 45 GeV it comes out too small, above it too large (by 4 % each with the smoothing used here, by more with a weaker one), a
pull towards the usual momenta that has nothing to do with the measurement of this muon. In the fit every muon is therefore placed at its own pt after the correction of the round before. If c is
right, the error left in this pt hardly depends on d; muons of the same corrected pt are then not sorted by d, and the spectrum enters only in second order (at most 0.5 % of c in simulations). Only the pt
in g is replaced: relPtErr / pt is the curvature error itself, and r compares relPtErr with its median at the measured pt. The table evaluates g at the measured pt of the muon; the difference is of
second order, too.

Mean of charge * d: d has a small mean offset with opposite signs for the two charges (0.5 % of its width in the barrel, 4 % in the endcaps). Through it c d would also act as a small momentum scale
that depends on pt, and the fit would use that. In the fit d is taken relative to the mean for its charge and |eta| bin. Simulated pairs (common vertex, offset and mass tails as in the data)
give the same coefficient as a fit at the generated pt, within 0.5 % from 25 to 85 GeV. (Both are larger than the coefficient that is best for back-to-back pairs, by 2 % at 25 GeV and 16 % at 70-85 GeV: pairs
with a muon of high pt are not back-to-back, and their mass depends less on the common vertex. Both are 5 to 15 % smaller than the best coefficient for a single muon.)

The partner muon is used only for the mass of the pair, with its expected resolution and background fraction (see below), and for the choice of the pairs (both muons within
`fit_max_pull` expected widths of the beam line).

Fitted together with g and h: one additive curvature constant b per eta bin of the Rochester table (k' = k + b(eta) + c d), with a Gaussian prior of
width `b_eta_sd` around zero. It re-derives the average charge-antisymmetric curvature bias of the Rochester constants on the
declared runs; it is the same for all muons of an eta bin, for both charges and any pt.

Mean of dxybs: residual misalignment shifts d by about 1 um on average in some (eta, phi) regions. The Rochester constants were derived without the
term c d, so they already remove the average curvature bias of every (eta, phi) cell; the average of c d must therefore not be added again. `mean_offset`
measures the mean d in every cell (no mass enters), and -(average c) * (mean d) goes into the additive constant of the cell.

Noise model of the likelihood (`ZFit.resolution`): the momentum error of a muon is k(|eta|) * relPtErr, times a factor that grows with |d| / s_d,
s_d^2 = K2 dxyErr^2 + SB^2; the fraction of pairs that do not belong to the peak grows with the larger |d| / s_d of the pair. All of them are
fitted. Without this, muons with a large |d|, which have the largest leverage on c, get too much weight.
"""
import numpy as np
import scipy.linalg as sl
import scipy.sparse as sp
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import minimize


def bins(x, e):
    return np.clip(np.searchsorted(e, x, side="right") - 1, 0, len(e) - 2)


def hat(x, kn):
    """piecewise-linear basis: value = (1 - f) c[j] + f c[j + 1]; constant beyond the outer knots"""
    x = np.clip(x, kn[0], kn[-1] - 1e-9)
    j = np.clip(np.searchsorted(kn, x, side="right") - 1, 0, len(kn) - 2)
    return j, (x - kn[j]) / (kn[j + 1] - kn[j])


def second_difference(k):
    h = np.diff(k) / np.mean(np.diff(k))
    M = np.zeros((len(k) - 2, len(k)))
    for i in range(len(k) - 2):
        M[i, i], M[i, i + 1], M[i, i + 2] = 1 / h[i], -1 / h[i] - 1 / h[i + 1], 1 / h[i + 1]
    return M


class Reference:
    """median relPtErr of the declared-run Z muons versus (|eta|, pt), bilinear in (|eta|, ln pt)"""

    def __init__(self, z, cfg):
        ea, ep = np.array(cfg["ref_abseta_edges"]), np.array(cfg["ref_pt_edges"])
        ia, ip = bins(np.abs(z["eta"]), ea).ravel(), bins(z["rpt"], ep).ravel()
        rel = z["relPtErr"].ravel()
        self.med = np.array([[np.median(rel[(ia == a) & (ip == p)]) for p in range(len(ep) - 1)] for a in range(len(ea) - 1)])
        self.setup(cfg)

    def setup(self, cfg):
        ea = np.array(cfg["ref_abseta_edges"])
        self.edges = ea
        self.ec, self.lp = 0.5 * (ea[1:] + ea[:-1]), np.log(np.array(cfg["ref_pt_nodes"]))
        self.f = RegularGridInterpolator((self.ec, self.lp), np.log(self.med), bounds_error=False, fill_value=None)

    def r(self, ae, pt, rel):
        a, l = np.clip(ae, self.ec[0], self.ec[-1]), np.clip(np.log(pt), self.lp[0] - 0.3, self.lp[-1] + 0.5)
        return np.log(rel) - self.f(np.stack([a, l], -1))


class Coefficient:
    """c(|eta|, pt, relPtErr, dxyErr); `design` gives the 8 (node index, weight) pairs of every muon, `value` evaluates c"""

    def __init__(self, ref, cfg):
        self.ref, self.k2, self.sb2 = ref, cfg["k2"], cfg["sb_cm"] ** 2
        self.ek, self.pk, self.rk = np.array(cfg["knots_abseta"]), np.log(np.array(cfg["knots_pt"])), np.array(cfg["knots_r"])
        ne, np_, nr = len(self.ek), len(self.pk), len(self.rk)
        self.shape, self.n = (ne, np_, nr), ne * np_ * nr
        I, P = [np.eye(k) for k in self.shape], cfg["ridge"] * np.eye(self.n)
        for ax, (lam, kn) in enumerate(zip(cfg["lambda"], (self.ek, self.pk, self.rk))):
            f = [second_difference(kn) if i == ax else I[i] for i in range(3)]
            M = np.kron(np.kron(f[0], f[1]), f[2])
            P += lam * M.T @ M
        self.penalty, self.theta = P, None
        self.fk = np.array(cfg["knots_eta_factor"], float)
        self.h, self.h_sd = np.zeros(len(self.fk)), cfg["eta_factor_sd"]
        self.uk = np.array(cfg["knots_pull"], float)
        self.lw, self.lf = np.zeros(len(self.uk)), np.full(len(self.uk), np.log(0.03))

    def scale(self, pt, rel, dxe):
        return rel / pt * dxe / (self.k2 * dxe ** 2 + self.sb2)

    def d_error(self, dxe):
        """expected spread s_d of dxybs for prompt muons (the denominator of the coefficient is s_d^2)"""
        return np.sqrt(self.k2 * dxe ** 2 + self.sb2)

    def widening(self, ad, dxe):
        """how much larger than k(|eta|) relPtErr the momentum error is, after the correction, for a muon with this |dxybs| (`ZFit.resolution`): the correction is
        less certain the larger it is. Constant above the last knot"""
        j, f = hat(ad / self.d_error(dxe), self.uk)
        return np.exp((1 - f) * self.lw[j] + f * self.lw[j + 1])

    def prompt(self, ad, dxe):
        """fraction of real Z pairs among the pairs with a muon of this |dxybs| (`ZFit.resolution`); beyond the last knot it falls to 10 % at 8 expected widths"""
        return 1 - np.interp(ad / self.d_error(dxe), np.r_[self.uk, 8.0], np.r_[np.exp(self.lf), 0.9])

    def design(self, eta, pt, rel, dxe, at=None):
        """`at`: momentum at which the pt dependence of g is evaluated (default: pt itself, as in the table; for the fit see `ZFit.place`)"""
        ae, s = np.abs(eta), self.scale(pt, rel, dxe)
        (je, fe), (jp, fp), (jr, fr) = hat(ae, self.ek), hat(np.log(pt if at is None else at), self.pk), hat(self.ref.r(ae, pt, rel), self.rk)
        out = []
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    w = (fe if a else 1 - fe) * (fp if b else 1 - fp) * (fr if c else 1 - fr)
                    out.append((((je + a) * self.shape[1] + jp + b) * self.shape[2] + jr + c, w * s))
        return out

    def factor(self, eta):
        j, f = hat(eta, self.fk)
        return 1.0 + (1 - f) * self.h[j] + f * self.h[j + 1]

    def value(self, eta, pt, rel, dxe, at=None):
        """c for the signed eta"""
        return sum(self.theta[i] * w for i, w in self.design(eta, pt, rel, dxe, at)) * self.factor(eta)


def mean_offset(z, coef, eta_edges, phi_edges, cut=4.0):
    """weighted mean of dxybs (cm) of the prompt muons in the (eta, phi) cells of the first table; |dxybs| above `cut` expected widths is left out"""
    s, d = coef.d_error(z["dxyErr"]), z["dxybs"]
    w = ((np.abs(d) < cut * s) / s ** 2).ravel()
    i, n = bins(z["eta"], np.asarray(eta_edges)) * (len(phi_edges) - 1) + bins(z["phi"], np.asarray(phi_edges)), (len(eta_edges) - 1) * (len(phi_edges) - 1)
    return i, (np.bincount(i.ravel(), w * d.ravel(), minlength=n) / np.bincount(i.ravel(), w, minlength=n))


class ZFit:
    """damped Gauss-Newton maximisation of the penalised likelihood of the Z line shape over (nodes of g, b(eta) in units of 1e-5 / GeV, nodes of h)"""

    def __init__(self, D, z, shape, coef, eta_edges, b_sd):
        self.D, self.z, self.sh, self.coef = D, z, shape, coef
        self.nb, self.nh = len(eta_edges) - 1, len(coef.fk)
        self.ib = bins(z["eta"], np.asarray(eta_edges))
        j, f = hat(z["eta"], coef.fk)
        self.hats = [(j, 1 - f), (j + 1, f)]
        self.n = coef.n + self.nb + self.nh
        self.penalty = np.zeros((self.n, self.n))
        self.penalty[:coef.n, :coef.n] = coef.penalty
        sd = np.r_[np.full(self.nb, b_sd / 1e-5), np.full(self.nh, coef.h_sd)]
        self.penalty[range(coef.n, self.n), range(coef.n, self.n)] = 1 / sd ** 2
        self.k0, self.q = z["charge"] / z["rpt"], z["charge"]
        self.f = np.full(z["rpt"].shape[1], 0.03)                            # background fraction of every pair (`resolution`)
        self.place()

    def place(self, th=None):
        """design of c d for the next round of the fit. Every muon is placed at its own pt, corrected with the parameters `th` of the round before (at the start: as measured). Its dxybs is taken relative
        to the mean for its charge and |eta| bin, weighted with its influence on the momentum, so that c d cannot be used to move the momentum scale of the bin"""
        z, coef, q = self.z, self.coef, self.q
        pt = z["rpt"] if th is None else self.corrected(th)
        s, i, n = coef.d_error(z["dxyErr"]), bins(np.abs(z["eta"]), coef.ref.edges), len(coef.ref.edges) - 1
        v = coef.scale(z["rpt"], z["relPtErr"], z["dxyErr"]) * pt
        self.odd = np.bincount(i.ravel(), (v * q * z["dxybs"]).ravel(), minlength=n) / np.bincount(i.ravel(), (v * s).ravel(), minlength=n)
        self.nodes = [(j, w * (z["dxybs"] - q * s * self.odd[i])) for j, w in coef.design(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"], pt)]

    def split(self, th):
        return np.split(th, [self.coef.n, self.coef.n + self.nb])

    def parts(self, th):
        """g part of c d, and the factor 1 + h"""
        g, _, h = self.split(th)
        return sum(g[i] * w for i, w in self.nodes), 1 + sum(h[i] * w for i, w in self.hats)

    def derivatives(self, th):
        """(parameter index, dk / d parameter) for every muon"""
        gd, fac = self.parts(th)
        n1 = self.coef.n
        return ([(i, w * fac) for i, w in self.nodes] + [(n1 + self.ib, np.full(gd.shape, 1e-5))]
                + [(n1 + self.nb + i, w * gd) for i, w in self.hats])

    def mass(self, pt):
        z = self.z
        return self.D.pair_mass(pt[0], z["eta"][0], z["phi"][0], pt[1], z["eta"][1], z["phi"][1])

    def corrected(self, th):
        gd, fac = self.parts(th)
        k = self.k0 + self.split(th)[1][self.ib] * 1e-5 + gd * fac
        return None if np.any(k * self.q <= 0) else self.q / k

    def objective(self, th, su):
        pt = self.corrected(th)
        if pt is None:
            return np.inf, None, None
        m = self.mass(pt)
        return -2 * (self.sh.mix(m, su * m, self.f)[0] + np.log(m)).sum() + th @ self.penalty @ th, m, pt

    def fit(self, su, th=None, max_iter=60, tol=1e-3, log=print):
        n, N, P = self.n, self.k0.shape[1], self.penalty
        th = np.zeros(n) if th is None else th.copy()
        rows, lam, dL = np.arange(N), 0.0, 0.0                                # dL stays 0 if the start is already the optimum
        L, m, pt = self.objective(th, su)
        for it in range(max_iter):
            s = su * m
            g1 = m * self.sh.mix(m, s, self.f)[1] + 1.0                      # d ln p(ln m) / d ln m
            I = self.sh.info(s) * m ** 2 * (1 - self.f)
            inside = (m > 60) & (m < 130)
            g1, I = np.where(inside, g1, 0), np.where(inside, I, 0)
            # observed (redescending) score as weight, bounded below by 2 % of the Fisher information: fast convergence with outliers
            r = (m - 91.0) / 91.0
            far = np.abs(r) > 0.02
            w = np.where(far, np.clip(-g1 / np.where(far, r, 1.0), 0.02 * I, I), I)
            dat, ci = [], []
            for i, mu in self.derivatives(th):
                for j in (0, 1):
                    dat.append(-0.5 * self.q[j] * pt[j] * mu[j])
                    ci.append(i[j])
            J = sp.csr_matrix((np.concatenate(dat), (np.tile(rows, len(dat)), np.concatenate(ci))), shape=(N, n))
            A = (J.T @ J.multiply(w[:, None])).toarray() + P
            g = J.T @ g1 - P @ th
            for _ in range(8):
                dx = sl.solve(A + lam * np.diag(np.diag(A)) + 1e-9 * np.eye(n), g, assume_a="pos")
                L2, m2, pt2 = self.objective(th + dx, su)
                if L2 < L:
                    break
                lam = max(3 * lam, 0.3)
            else:
                break
            dL, th, L, m, pt = L - L2, th + dx, L2, m2, pt2
            lam = lam / 3 if lam > 0.05 else 0.0
            if dL < tol:
                break
        self.p_eff = float(np.trace(np.linalg.solve(A + 1e-9 * np.eye(n), A - P)))
        log(f"  effective number of parameters {self.p_eff:.0f}")
        log(f"  Gauss-Newton: {it + 1} iterations, -2 ln L + penalty = {L:.2f}, last step {dL:.1e}")
        return th, m

    def mean_coefficient(self, m, su):
        """average of c over the muons of every eta bin of the first table, weighted with the information of each muon on the position of the Z peak"""
        z = self.z
        w = (self.sh.info(np.clip(su * m, 0.26, 8.9)) * (m * z["rpt"]) ** 2).ravel()
        c = self.coef.value(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"]).ravel()
        return np.bincount(self.ib.ravel(), w * c, minlength=self.nb) / np.bincount(self.ib.ravel(), w, minlength=self.nb)

    def resolution(self, m, edges, start=0.1, largest=10.0):
        """relative mass resolution per pair, 0.5 * sqrt(sum_i (k_i w_i relPtErr_i)^2), and background fraction f of the pair, from the likelihood of the masses m:
        k depends on |eta|, the widening w on |dxybs| / expected width (w = 1 at zero, ln w piecewise linear), f on the larger |dxybs| / expected width
        of the two muons (ln f piecewise linear). Sets coef.lw, coef.lf and self.f; returns the resolution and k"""
        z, coef = self.z, self.coef
        ie, n, nk = bins(np.abs(z["eta"]), edges), len(edges) - 1, len(coef.uk) - 1
        pull = np.abs(z["dxybs"]) / coef.d_error(z["dxyErr"])
        rel, (j, f), (jm, fm) = z["relPtErr"], hat(pull, coef.uk), hat(pull.max(0), coef.uk)

        def parts(x):
            y = np.r_[0.0, x[n:n + nk]]
            v = (np.exp(x[:n][ie] + (1 - f) * y[j] + f * y[j + 1]) * rel) ** 2
            return v, 0.5 * np.sqrt(v.sum(0))

        def fraction(x):
            y = x[n + nk:]
            return np.exp((1 - fm) * y[jm] + fm * y[jm + 1])

        def fun(x):
            v, s = parts(x)
            fr = fraction(x)
            lnp, _, dS, df = self.sh.mix(m, s * m, fr)
            t = v / v.sum(0) * dS
            g = np.bincount(ie.ravel(), t.ravel(), minlength=n)
            gy = np.bincount(j.ravel(), (t * (1 - f)).ravel(), minlength=len(coef.uk)) + np.bincount(j.ravel() + 1, (t * f).ravel(), minlength=len(coef.uk))
            gf = np.bincount(jm, df * fr * (1 - fm), minlength=len(coef.uk)) + np.bincount(jm + 1, df * fr * fm, minlength=len(coef.uk))
            return -lnp.mean(), -np.r_[g, gy[1:], gf] / len(m)

        r = minimize(fun, np.r_[np.full(n, start), np.zeros(nk), np.full(nk + 1, np.log(0.03))], jac=True, method="L-BFGS-B",
                     bounds=[(-1, 1)] * n + [(-0.5, np.log(largest))] * nk + [(np.log(1e-3), np.log(0.9))] * (nk + 1), options=dict(maxiter=150))
        coef.lw, coef.lf, self.f = np.r_[0.0, r.x[n:n + nk]], r.x[n + nk:], fraction(r.x)
        return parts(r.x)[1], np.exp(r.x[:n])
