"""descriptors of a design: linking numbers between coil copies and with the magnetic axis, lengths, currents, positions"""
import numpy as np
import coilbase as cb


def linking(a, b):
    """Gauss linking number of closed polygons a[n,3], b[m,3] (exact solid-angle formula)."""
    a1 = np.roll(a, -1, 0); b1 = np.roll(b, -1, 0)
    r13 = b[None] - a[:, None]; r14 = b1[None] - a[:, None]
    r23 = b[None] - a1[:, None]; r24 = b1[None] - a1[:, None]
    n1 = np.cross(r13, r14); n2 = np.cross(r14, r24); n3 = np.cross(r24, r23); n4 = np.cross(r23, r13)
    def nz(v):
        return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-300)
    n1, n2, n3, n4 = map(nz, (n1, n2, n3, n4))
    asin = lambda u, v: np.arcsin(np.clip(np.sum(u * v, -1), -1, 1))
    om = asin(n1, n2) + asin(n2, n3) + asin(n3, n4) + asin(n4, n1)
    sg = np.sign(np.sum(np.cross(b1 - b, (a1 - a)[:, None]) * r13, -1))
    return float(np.sum(om * sg) / (4 * np.pi))


B96 = cb.basis(96)[0]
_t = np.linspace(0, 2 * np.pi, 200, endpoint=False)
_r, _z = (np.zeros(200), np.zeros(200))
for m, n, rc, zs in cb.MODES:
    if m == 0:
        _r += rc * np.cos(-2 * n * _t); _z += zs * np.sin(-2 * n * _t)
AXIS = np.stack([_r * np.cos(_t), _r * np.sin(_t), _z], 1)


def describe(c, cur):
    g = np.einsum('iak,qk->iqa', c, B96)
    b1 = cb.basis(96)[1]
    v = np.einsum('iak,qk->iqa', c, b1)
    L = np.linalg.norm(v, axis=-1).mean(1) * 2 * np.pi
    la = [int(round(linking(g[i], AXIS))) for i in range(4)]
    lk = {}
    for i in range(4):
        for grp in range(4):
            for j in range(4):
                if grp == 0 and j <= i: continue
                if j < i: continue
                l = int(round(linking(g[i], g[j] * cb.T_GROUP[grp])))
                if l != 0:
                    lk['%d-%d.%d' % (i, j, grp)] = l
    # mean toroidal angle of the crossing side: circular mean of position angle of centroid
    cen = c[:, :, 0]
    ph = np.degrees(np.arctan2(cen[:, 1], cen[:, 0]))
    out = g[np.arange(4), np.argmax(np.hypot(g[..., 0], g[..., 1]), 1)]
    inn = g[np.arange(4), np.argmin(np.hypot(g[..., 0], g[..., 1]), 1)]
    pho = np.degrees(np.arctan2(out[:, 1], out[:, 0])); phi = np.degrees(np.arctan2(inn[:, 1], inn[:, 0]))
    return dict(L=np.round(L, 2), cur=np.round(cur, 2), axis=la, links=lk, phi_c=np.round(ph, 0),
                phi_out=np.round(pho, 0), phi_in=np.round(phi, 0), Rin=np.round(np.hypot(inn[:, 0], inn[:, 1]), 2),
                Rout=np.round(np.hypot(out[:, 0], out[:, 1]), 2), zmax=np.round(np.abs(g[..., 2]).max(1), 2))
