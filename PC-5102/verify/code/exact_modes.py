"""Exact homogeneous solutions of the harmonic-chart-gauge equations on the grid of a Mode object (solution.md, Secs. 3 and 4).

    dM, da          derivatives of the Kerr metric with respect to M and a at fixed harmonic coordinates         (m=0, even)
    trans,  boost   L_X g for X = d_- = (d_X + i d_Y)/2  and  X = K_- = T d_- + (X^+/2) d_T                       (m=1, even)
    transZ, boostZ  the same for d_Z and K_Z = T d_Z + Z d_T                                                     (m=0, odd under Z -> -Z)
    tilt            L_X g for the rotation that mixes Z and X+iY                                                 (m=1, odd)
exact(mode, kind) returns (u0, u1): the channel vector of h is u0 + tau*u1."""

import numpy as np
from coeffs import CLD, COMP, EV, IDX, VARS, geometry
from discretize import bary
from jets import JetSpace

LD = np.longdouble


def exact(mode, kind):
    tab = mode.tab
    M, a = tab.M, tab.a
    x = np.concatenate(tab.xs)  # sampling nodes (x>0); the result is interpolated to the collocation grid
    R, C = np.meshgrid(1 / np.asarray(x, LD), tab.ct, indexing="ij")
    ge = geometry(R, C, M, a)
    st = np.sqrt(1 - C * C)
    X = np.array([0 * R, (R - M) * st, a * st, (R - M) * C])
    g, dg = ge["g"], ge["dg"]
    h1 = np.zeros((4, 4) + R.shape, CLD)

    def lie_const(v):
        return np.einsum("c,abc...->ab...", v, dg)

    def lie(xi, dxi):  # L_xi g with dxi[b,a] = d_b xi^a
        return (
            np.einsum("c...,abc...->ab...", xi, dg)
            + np.einsum("ac...,cb...->ab...", g, np.swapaxes(dxi, 0, 1))
            + np.einsum("cb...,ca...->ab...", g, np.swapaxes(dxi, 0, 1))
        )

    if kind in ("dM", "da"):  # complex-step derivative of the closed-form metric at fixed X^a
        from kerr_harmonic import harmonic_metric

        e = 1e-25
        S1 = JetSpace(3, 1)
        G = harmonic_metric(
            S1,
            [v.astype(CLD) for v in X],
            CLD(M + (1j * e if kind == "dM" else 0)),
            CLD(a + (1j * e if kind == "da" else 0)),
            vars_=VARS,
        )
        h0 = np.array([[G["g"][i][j].v for j in range(4)] for i in range(4)]).imag / e
    else:
        v = np.array([0, 0, 0, 1] if kind.endswith("Z") else [0, 0.5, 0.5j, 0], CLD)
        F = np.einsum("a,a...->...", v, X)
        xi = np.zeros((4,) + R.shape, CLD)
        dxi = np.zeros((4, 4) + R.shape, CLD)
        if kind in ("trans", "transZ"):
            h0 = lie_const(v)
        elif kind in ("boost", "boostZ"):  # xi^i = T v^i, xi^T = v_i X^i, with T = tau + r + 2M ln r
            h1 = lie_const(v)
            T0 = R + 2 * M * np.log(R)
            for i in range(1, 4):
                xi[i] = T0 * v[i]
                dxi[0, i] = v[i]
                dxi[i, 0] = v[i]
            xi[0] = F
            h0 = lie(xi, dxi)
        elif kind == "tilt":
            for i in range(1, 4):
                xi[i] = v[i] * X[3]
                dxi[3, i] += v[i]
                dxi[i, 3] -= v[i]
            xi[3] = -F
            h0 = lie(xi, dxi)
        else:
            raise ValueError(kind)

    return to_channels(mode, h0, R), to_channels(mode, h1, R)


def to_channels(mode, h, R):
    """components h_ab at the sampling nodes (r, theta) = (R, tab.ct) and phi = 0 -> channel vector of r h on the collocation grid"""
    tab = mode.tab
    H = np.einsum("Aa,Bb,ab...->AB...", EV, EV, h) * R
    f = np.array([H[IDX[A], IDX[B]] for A, B in COMP], complex)
    st = np.concatenate([[0], np.cumsum([len(v) for v in tab.xs])])
    parts = [np.einsum("xc,Ac...->Ax...", bary(tab.xs[d], mode.x[mode.dom == d]), f[:, st[d] : st[d + 1]]) for d in range(len(tab.xs))]
    return mode.project(np.concatenate(parts, axis=1))
