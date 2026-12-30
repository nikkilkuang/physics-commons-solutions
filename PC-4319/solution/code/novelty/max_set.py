"""Where is the lapse N maximal, to leading order?

On the scale D = (sigma m)^(1/3) the approximate solution has the lapse N = 1 - D^2 W(y) + o(D^2), y = x/D, with
    W(y) = |y|^2/2 + (1/sigma) * sum_b 1/|y - p_b| ,
p_b = unit vectors (vertices), sigma = sum_{b != a} 1/(2|p_a - p_b|) as defined before Lemma 1.1; by symmetry
sum_{b != a} (p_a - p_b)/|p_a - p_b|^3 = sigma p_a.
So N is maximal where W is minimal.  This script finds all minimisers of W numerically (Newton iteration from many starting
points, exact gradient and Hessian) and prints their number, their positions and the eigenvalues of the Hessian.
It supports one remark in novelty.md only; nothing in the proof depends on it.
usage: python3 max_set.py
"""
import itertools, math
import numpy as np

phi = (1 + math.sqrt(5)) / 2

def polygon(n):
    return np.array([[math.cos(2*math.pi*k/n), math.sin(2*math.pi*k/n), 0.0] for k in range(n)])

def solids():
    pm = (1, -1)
    tet = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    octa = [tuple(s if i == j else 0 for j in range(3)) for i in range(3) for s in pm]
    cube = list(itertools.product(pm, repeat=3))
    ico = [t for a in pm for b in pm for t in ((0, a, b*phi), (a, b*phi, 0), (b*phi, 0, a))]
    dod = cube + [t for a in pm for b in pm for t in ((0, a/phi, b*phi), (a/phi, b*phi, 0), (b*phi, 0, a/phi))]
    out = {}
    for name, v in (('tetrahedron', tet), ('octahedron', octa), ('cube', cube), ('icosahedron', ico), ('dodecahedron', dod)):
        v = np.array(v, float)
        out[name] = v / np.linalg.norm(v, axis=1)[:, None]
    return out

def sigma_of(p):
    s = []
    for a in range(len(p)):
        d = p[a] - np.delete(p, a, axis=0)
        f = (d / np.linalg.norm(d, axis=1)[:, None]**3).sum(axis=0)
        s.append(f @ p[a]); assert np.linalg.norm(f - s[-1]*p[a]) < 1e-12
    assert max(s) - min(s) < 1e-12
    return s[0]

def W_grad_hess(y, p, sig):
    d = y - p; r = np.linalg.norm(d, axis=1)
    w = 0.5*y@y + (1/r).sum()/sig
    g = y - (d / r[:, None]**3).sum(axis=0)/sig
    h = np.eye(3) + (3*np.einsum('ai,aj,a->ij', d, d, r**-5) - np.eye(3)*(r**-3).sum())/sig
    return w, g, h

def minimisers(p, sig, starts=4000, seed=1):
    rng = np.random.default_rng(seed); found = []
    for _ in range(starts):
        y = rng.normal(size=3); y *= 1.8*rng.random()**(1/3)/np.linalg.norm(y)
        w, g, h = W_grad_hess(y, p, sig)
        for _ in range(200):                                  # damped Newton descent
            ev, V = np.linalg.eigh(h)
            step = -V @ ((V.T @ g)/np.maximum(np.abs(ev), 1e-3)); t = 1.0
            while t > 1e-14:
                w2, g2, h2 = W_grad_hess(y + t*step, p, sig)
                if w2 <= w: break
                t /= 2
            if t <= 1e-14: break
            y = y + t*step; done = np.linalg.norm(g2) < 1e-13; w, g, h = w2, g2, h2
            if done: break
        if np.linalg.norm(g) < 1e-9 and np.linalg.eigvalsh(h)[0] > -1e-9:
            if not any(np.linalg.norm(y - z[1]) < 1e-5 for z in found): found.append((w, y))
    found.sort(key=lambda z: z[0]); wmin = found[0][0]
    return [z for z in found if z[0] < wmin + 1e-9], [z for z in found if z[0] >= wmin + 1e-9]

if __name__ == '__main__':
    cases = [('%d-gon' % n, polygon(n)) for n in range(3, 9)] + list(solids().items())
    two = np.array([[0, 0, 1.0], [0, 0, -1.0]])
    s2 = sigma_of(two); mins, _ = minimisers(two, s2, starts=300)
    rad = [math.hypot(z[1][0], z[1][1]) for z in mins]
    print('control, two holes: sigma = %.6f, minimisers found: %d, all at height |z| < %.1e and at radius %.6f to %.6f (a circle)'
          % (s2, len(mins), max(abs(z[1][2]) for z in mins) + 1e-16, min(rad), max(rad)))
    for name, p in cases:
        sig = sigma_of(p); mins, others = minimisers(p, sig)
        ev = np.linalg.eigvalsh(W_grad_hess(mins[0][1], p, sig)[2])
        print('%-13s sigma = %.6f  min W = %.9f  number of minimisers: %d, |y| = %.6f, Hessian eigenvalues %s, other local minima: %d'
              % (name, sig, mins[0][0], len(mins), np.linalg.norm(mins[0][1]), np.array2string(ev, precision=4), len(others)))
        if len(mins) <= 2:
            print('              positions:', [np.round(z[1], 6).tolist() for z in mins])
