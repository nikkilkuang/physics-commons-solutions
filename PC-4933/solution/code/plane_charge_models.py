"""C and W_1 from plane-charge (constraint) maps. Program 1.

Constraint maps: arXiv:2412.14320 Sec. V (anisotropic, X-cube, checkerboard, 4-planar
X-cube, FCC) and arXiv:2612.19382, FCC appendix (A_7, B_7, C_5, C_8).
"""
import sys
from zn_lattice import PlaneCharge, fmt, order

A7 = [[1] * 7]
B7 = [[1 if i == j else 0 for j in range(6)] + [1] for i in range(6)]
C5 = [[1,0,0,1,0,0,1,0,0,0,1,0,1],
      [0,1,0,0,1,0,0,1,0,0,0,1,1],
      [0,0,1,0,0,0,0,0,0,1,1,1,1],
      [0,0,0,0,0,1,0,0,0,1,1,1,1],
      [0,0,0,0,0,0,0,0,1,1,1,1,1]]
C8 = [[1,0,0,1,0,0,1,0,0,0,0,0,1],
      [0,1,0,0,0,0,0,0,0,0,1,0,1],
      [0,0,1,0,0,0,0,0,0,0,0,1,1],
      [0,0,0,0,1,0,0,0,0,0,1,0,1],
      [0,0,0,0,0,1,0,0,0,0,0,1,1],
      [0,0,0,0,0,0,0,1,0,0,1,0,1],
      [0,0,0,0,0,0,0,0,1,0,0,1,1],
      [0,0,0,0,0,0,0,0,0,1,1,1,1]]
B13 = list("xxxyyyzzz0123")


def two(MZ, MX, bZ, bX):
    """Direct sum of two sectors; columns keep their orientation labels."""
    return ([r + [0] * len(bX) for r in MZ] + [[0] * len(bZ) + r for r in MX], bZ + bX)


def fcc_sector(n):
    """omega(t^k q_{mu alpha}), omega(t^k s_alpha), 0 <= k < L = 2n; Eqs. for omega^Z."""
    L, mus, idx = 2 * n, "xyz", {}
    for m in range(3):
        for al in range(4):
            idx[("q", m, al)] = 4 * m + al
    for al in range(4):
        idx[("d", al)] = 12 + al
        idx[("s", al)] = 16 + al
    # labels alpha: (0,1,2,3) = (z+, x+, y+, 3)
    perm = {0: [2, 3, 0, 1], 1: [1, 0, 3, 2], 2: [3, 2, 1, 0]}   # alpha^x, alpha^y, alpha^z
    plus = {0: 1, 1: 2, 2: 0}                                      # mu^+
    cols, lab = [], []

    def vec(terms):
        v = [0] * 20
        for key, c in terms:
            v[idx[key]] += c
        return v

    qa = lambda al: [(("q", m, al), 1) for m in range(3)]
    qq = [(("q", m, al), 1) for m in range(3) for al in range(4)]
    dd = [(("d", al), 1) for al in range(4)]
    ss = [(("s", al), 1) for al in range(4)]
    sc = lambda terms, c: [(k, c * v) for k, v in terms]
    for m in range(3):
        for al in range(4):
            eps = -1 if al in (plus[m], 3) else 1
            for k in range(L):
                cols.append(vec([(("q", m, al), 1), (("d", perm[m][al]), -k * eps)]))
                lab.append(mus[m])
    for al in range(4):
        for k in range(L):
            if k % 2 == 0:
                r = k // 2
                t = [(("s", al), 1)] + sc(ss, -k) + sc(qq + dd, -r) + [(("d", al), r)]
            else:
                r = (k - 1) // 2
                t = [(("s", al), -1)] + sc(ss, k) + qa(al) + sc(qq, r) + [(("d", al), r)]
            cols.append(vec(t))
            lab.append(str(al))
    M = [[cols[j][i] for j in range(len(cols))] for i in range(20)]
    return M, lab


def models(n):
    out = {}
    aZ, aX = [[1, 1]], [[1, -1]]
    out["anisotropic Z"] = (aZ, list("xy")); out["anisotropic X"] = (aX, list("xy"))
    out["anisotropic"] = two(aZ, aX, list("xy"), list("xy"))
    lin, fra = [[1, 1, 1]], [[1, 0, -1], [0, 1, -1]]
    out["X-cube lineon (Z)"] = (lin, list("xyz")); out["X-cube fracton (X)"] = (fra, list("xyz"))
    out["X-cube"] = two(lin, fra, list("xyz"), list("xyz"))
    chk = [[0, 1, -1, 0, 1, 0], [1, 0, 0, 1, -1, 0], [-1, 0, 1, 0, 0, 1]]
    out["checkerboard Z"] = (chk, list("xxyyzz"))
    out["checkerboard"] = two(chk, chk, list("xxyyzz"), list("xxyyzz"))
    l4, f4 = [[1] * 4], [[1, 0, 0, -1], [0, 1, 0, -1], [0, 0, 1, -1]]
    out["4-planar X-cube lineon"] = (l4, list("xyzw")); out["4-planar X-cube fracton"] = (f4, list("xyzw"))
    out["4-planar X-cube"] = two(l4, f4, list("xyzw"), list("xyzw"))
    return out


def run(name, M, lab, n):
    p = PlaneCharge(M, lab, n)
    C, W, D = p.C(), p.W1(), p.D()
    assert order(C) * order(W) == order(D)
    print(f"n={n:<3d} {name:28s} C = {fmt(C):22s} W1 = {fmt(W):22s} iso: {C == W}", flush=True)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    ns = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [2, 3, 4, 6]
    for n in ns:
        if which in ("small", "all"):
            for name, (M, lab) in models(n).items():
                run(name, M, lab, n)
        if which in ("seven", "all") and n == 2:
            for nm, M, lab in [("7Xc sector Q0(A)=ker A7", A7, list("xyz0123")),
                               ("7Xc sector Q0(B)=ker B7", B7, list("xyz0123")),
                               ("7PT sector Q0(5)=ker C5", C5, B13), ("7PT sector Q0(8)=ker C8", C8, B13)]:
                run(nm, M, lab, n)
            run("7Xc", *two(A7, B7, list("xyz0123"), list("xyz0123")), n)
            run("7PT", *two(C5, C8, B13, B13), n)
        if which in ("fcc", "all"):
            M, lab = fcc_sector(n)
            run("FCC Z sector", M, lab, n)
            run("FCC", *two(M, M, lab, lab), n)
