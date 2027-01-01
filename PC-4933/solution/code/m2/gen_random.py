"""Random test A (one Macaulay2 script per case): S = R_n/(a,b), a = prod(1 - e_i g_i), b = prod(1 - f_j h_j).
Each such S is a sector of a Lagrangian CSS code (two qudits per cell, sigma_X = (a,b)^T, sigma_Z = (-bbar, abar)^T) and is
isomorphic to its statistical dual.  Prediction: C(S) = W_1(S).  The subgroups T_a written here fix the planons only up to finite index if several
pairs (g_i,h_j) span the same plane; testA takes this into account (UNI in its output).
usage: gen_random.py n seed count outdir
"""
import random, sys
from math import gcd

def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])

def primitive(v):
    g = gcd(gcd(abs(v[0]), abs(v[1])), abs(v[2]))
    w = tuple(c//g for c in v)
    for c in w:
        if c:
            return (w, g) if c > 0 else (tuple(-c for c in w), g)

def plane_basis(nv):
    """basis of the primitive rank-2 lattice orthogonal to nv (brute force over small vectors)"""
    vs = [(i, j, k) for i in range(-4, 5) for j in range(-4, 5) for k in range(-4, 5)
          if (i, j, k) != (0, 0, 0) and i*nv[0]+j*nv[1]+k*nv[2] == 0]
    vs.sort(key=lambda v: sum(c*c for c in v))
    for a in range(len(vs)):
        for b in range(a):
            c = cross(vs[a], vs[b])
            if c in (nv, tuple(-t for t in nv)):
                return vs[b], vs[a]
    return None

def lcm(a, b):
    return a*b//gcd(a, b)

VEC = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if (i, j, k) > (0, 0, 0)]
VEC2 = [v for v in VEC] + [tuple(2*c for c in v) for v in VEC[:6]] + [(1, 2, 0), (2, 1, 1), (1, -2, 0), (1, 1, 2)]

def lst(v):
    return "{" + ",".join(map(str, v)) + "}"

def case_A(rng, n):
    while True:
        ka, kb = rng.randint(1, 3), rng.randint(1, 2)
        g = [rng.choice(VEC2) for _ in range(ka)]
        h = [rng.choice(VEC2) for _ in range(kb)]
        units = [u for u in range(1, n) if gcd(u, n) == 1 and (u*u) % n == 1]
        eg = [rng.choice(units) if rng.random() < .4 else 1 for _ in g]
        eh = [rng.choice(units) if rng.random() < .4 else 1 for _ in h]
        planes, ok = {}, True
        for u in g:
            for v in h:
                c = cross(u, v)
                if c == (0, 0, 0):
                    ok = False
                    break
                nv, idx = primitive(c)
                planes[nv] = lcm(planes.get(nv, 1), 2*idx)
        if not ok or len(planes) < 2 or len(planes) > 5:
            continue
        pl = []
        for nv, m in planes.items():
            b = plane_basis(nv)
            if b is None:
                ok = False
                break
            pl.append("{" + ",".join(lst([m*c for c in w]) for w in b) + "}")
        if not ok:
            continue
        a = "*".join(f"(1-({e})*m {lst(u)})" for e, u in zip(eg, g))
        b = "*".join(f"(1-({e})*m {lst(u)})" for e, u in zip(eh, h))
        return a, b, "{" + ",".join(pl) + "}"

def main():
    n, seed, count, outdir = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(1000*n + seed)
    for c in range(count):
        a, b, pl = case_A(rng, n)
        with open(f"{outdir}/A_{n}_{seed}_{c}.m2", "w") as f:
            f.write('load "random_tests.m2"\n' f"n = {n}; R = laurent n; use R; m = v -> mono(R, v);\n"
                    f'testA(n, {a}, {b}, {pl}, "seed={seed} case={c}");\n')


main()
