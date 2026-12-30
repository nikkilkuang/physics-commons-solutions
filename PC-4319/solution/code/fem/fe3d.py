"""Compact isoparametric Lagrange finite elements of order p on tetrahedra (numpy).
Mesh: octant of the ball |x| <= 2 minus balls of radius rb around the hole centres from Netgen (nodes on the spheres are
moved onto the spheres and blended into the elements), then layers of prisms, each cut into three tetrahedra, from the
sphere of radius rb down to the horizon sphere, with radii in geometric progression. In the layers the nodes are
q + exp(l) w/|w| with (l, w) affine on each tetrahedron, so the mesh quality does not depend on the hole radius."""
import math, itertools
import numpy as np
from scipy.special import roots_jacobi

def tet_rule(n):
    """collapsed Gauss-Jacobi rule with n^3 points on the reference tetrahedron, exact for degree 2n-1"""
    a = [roots_jacobi(n, k, 0) for k in (0, 1, 2)]; P, W = [], []
    for (u, wu), (v, wv), (w, ww) in itertools.product(*[list(zip((1+x)/2, y/2**(k+1))) for k, (x, y) in enumerate(a)]):
        P.append((u*(1-v)*(1-w), v*(1-w), w)); W.append(wu*wv*ww)
    return np.array(P), np.array(W)
def tri_rule(n):
    a = [roots_jacobi(n, k, 0) for k in (0, 1)]; P, W = [], []
    for (u, wu), (v, wv) in itertools.product(*[list(zip((1+x)/2, y/2**(k+1))) for k, (x, y) in enumerate(a)]): P.append((u*(1-v), v)); W.append(wu*wv)
    return np.array(P), np.array(W)

class Lagrange:
    """nodal basis on the reference simplex of dimension d with equispaced nodes; tabulates values and gradients"""
    def __init__(self, p, d):
        self.p, self.d = p, d; self.exp = np.array([e for e in itertools.product(range(p+1), repeat=d) if sum(e) <= p])
        self.idx = np.array([(p - sum(e),) + tuple(e) for e in self.exp]); self.nodes = self.exp/p        # integer barycentric numerators
        self.Vi = np.linalg.inv(self.mono(self.nodes))
    def mono(self, X): return np.prod(X[:, None, :]**self.exp[None], axis=2)
    def values(self, X): return self.mono(X) @ self.Vi
    def grads(self, X):
        out = []
        for i in range(self.d):
            e = self.exp.copy(); c = e[:, i].astype(float); e[:, i] = np.maximum(e[:, i]-1, 0); out.append((np.prod(X[:, None, :]**e[None], axis=2)*c) @ self.Vi)
        return np.stack(out, axis=1)                                                                        # (points, d, nodes)

def netgen_mesh(centres, radius, hhole, grading, maxh, router=2.0):
    from netgen.occ import Sphere, Box, OCCGeometry, Pnt
    dom = Sphere(Pnt(0, 0, 0), router)*Box(Pnt(0, 0, 0), Pnt(3, 3, 3))
    for q in centres: dom = dom - Sphere(Pnt(*q), radius)
    for fc in dom.faces:
        v = (fc.center.x, fc.center.y, fc.center.z)
        if min(abs(t) for t in v) > 1e-10 and any(math.dist(v, q) < 1.6*radius for q in centres): fc.maxh = hhole*radius
    ng = OCCGeometry(dom).GenerateMesh(maxh=maxh, grading=grading)
    P = np.array(ng.Coordinates()); T = np.array([[v.nr-1 for v in e.vertices] for e in ng.Elements3D()]); S = np.array([[v.nr-1 for v in e.vertices] for e in ng.Elements2D()])
    return P, T, S

class Space:
    def __init__(self, centres, radius, p, hhole=0.7, grading=0.4, maxh=0.7, nq=None, router=2.0, rb=None, ratio=1.7):
        for trial in range(8):                                  # Netgen sometimes gives an element that is inverted after curving: slightly different mesh size
            try: self.build(centres, radius, p, hhole, grading, maxh*0.96**trial, nq, router, rb or 8*radius, ratio); break
            except (AssertionError, RuntimeError) as e: print(f'   mesh attempt {trial+1} rejected: {e}', flush=True)
        else: raise RuntimeError('no valid mesh found')
    def build(self, centres, radius, p, hhole, grading, maxh, nq, router, rb, ratio):
        self.rb = rb
        self.p = p; P, T, S = netgen_mesh(centres, rb, hhole, grading, maxh, router); self.spheres = [(np.zeros(3), router)] + [(np.array(q, float), rb) for q in centres]
        d = np.einsum('ei,ei->e', np.cross(P[T[:, 1]]-P[T[:, 0]], P[T[:, 2]]-P[T[:, 0]]), P[T[:, 3]]-P[T[:, 0]]); T[d < 0] = T[d < 0][:, [0, 2, 1, 3]]
        for i in range(3): P[np.abs(P[:, i]) < 1e-11, i] = 0
        el = Lagrange(p, 3); self.el = el; nn = len(el.idx); lam = el.idx/p; X = np.einsum('nk,eki->eni', lam, P[T])
        self.blend(P, T, S, lam, X)
        P, T, X = self.layers(P, T, X, lam, radius, ratio); self.P, self.T = P, T; ne = len(T)
        # global node numbers from sorted (vertex, numerator) keys
        key = np.where(el.idx[None] > 0, T[:, None, :]*(p+1) + el.idx[None] + 1, 0); key = np.sort(key, axis=2).reshape(-1, 4)
        _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); self.conn = inv.reshape(ne, nn); self.nnode = len(first)
        self.Xel = X; self.Xnode = X.reshape(-1, 3)[first]; chk = np.abs(self.Xnode[self.conn] - X).max(); assert chk < 1e-12, chk
        self.nq = nq or p + 2; self.xi, self.w = tet_rule(self.nq); self.phi, self.dphi = el.values(self.xi), el.grads(self.xi)
        J = np.einsum('qan,eni->eqia', self.dphi, X); self.det = np.linalg.det(J); assert self.det.min() > 0, 'inverted element'
        Ji = np.linalg.inv(J); self.Xq = np.einsum('qn,eni->eqi', self.phi, X); self.wq = self.det*self.w[None]
        self.G = np.concatenate([np.broadcast_to(self.phi[None, :, None, :], (ne, len(self.w), 1, nn)), np.einsum('eqai,qan->eqin', Ji, self.dphi)], axis=2)   # value and gradient
    def blend(self, P, T, S, lam, X):
        """move the nodes on the spheres of the Netgen mesh onto the spheres; list the boundary faces"""
        self.faces = {}
        for k, (q, rad) in enumerate(self.spheres):
            on = np.abs(np.linalg.norm(P - q, axis=1) - rad) < 1e-7*rad; P[on] = q + (P[on] - q)*(rad/np.linalg.norm(P[on] - q, axis=1))[:, None]
            tri = S[on[S].all(axis=1)]; tset = {tuple(sorted(t)) for t in tri}; eset = {tuple(sorted(e)) for t in tri for e in itertools.combinations(t, 2)}; self.faces[k] = []
            for e in np.nonzero(on[T].sum(axis=1) >= 2)[0]:
                loc = [i for i in range(4) if on[T[e, i]]]; subs = [f for f in itertools.combinations(loc, 3) if tuple(sorted(T[e, list(f)])) in tset]
                for f in subs: self.faces[k].append((e, f))
                if len(subs) > 1: raise RuntimeError('element with two faces on one sphere; change the mesh parameters')
                if not subs: subs = [f for f in itertools.combinations(loc, 2) if tuple(sorted(T[e, list(f)])) in eset]
                if len(subs) > 1: raise RuntimeError('element with two edges but no face on one sphere')
                for f in subs:
                    sm = lam[:, list(f)].sum(axis=1); ok = (sm > 0) & (lam[:, list(f)].max(axis=1) < 1); xs = (lam[:, list(f)] @ P[T[e, list(f)]])[ok]/sm[ok, None]
                    pr = q + (xs - q)*(rad/np.linalg.norm(xs - q, axis=1))[:, None]; X[e, ok] += (sm[ok]**2)[:, None]*(pr - xs)
    def layers(self, P, T, X, lam, radius, ratio):
        """add the layers between the radii rb and radius at every hole and update the boundary faces"""
        P, T, X = [P], [T], [X]; nv = len(P[0]); ne = len(T[0])
        for k in range(1, len(self.spheres)):
            q, rb = self.spheres[k]; tri = np.array([sorted(T[0][e, list(f)]) for e, f in self.faces[k]]); vs, inv = np.unique(tri, return_inverse=True); tri = inv.reshape(-1, 3)
            w = (P[0][vs] - q)/np.linalg.norm(P[0][vs] - q, axis=1)[:, None]; L = max(1, round(math.log(rb/radius)/math.log(ratio))); ell = np.log(rb) + np.arange(L+1)*(math.log(radius/rb)/L)
            num = np.concatenate([vs[None], nv + np.arange(L*len(vs)).reshape(L, -1)]); nv += L*len(vs); P.append((q + np.exp(ell[1:, None, None])*w[None]).reshape(-1, 3)); self.faces[k] = []
            for j in range(L):
                for t in tri:                                     # vertices sorted by global number: neighbouring prisms get the same diagonals
                    for c in (((0, 0), (0, 1), (0, 2), (1, 2)), ((0, 0), (0, 1), (1, 1), (1, 2)), ((0, 0), (1, 0), (1, 1), (1, 2))):
                        c = list(c); om = np.array([w[t[i]] for _, i in c]); le = np.array([ell[j+u] for u, _ in c]); V = np.exp(le)[:, None]*om
                        if np.linalg.det(V[1:] - V[0]) < 0: c[0], c[1] = c[1], c[0]; om = om[[1, 0, 2, 3]]; le = le[[1, 0, 2, 3]]
                        o = lam @ om; T.append(np.array([[num[j+u, t[i]] for u, i in c]])); X.append((q + np.exp(lam @ le)[:, None]*(o/np.linalg.norm(o, axis=1)[:, None]))[None])
                        up = tuple(i for i in range(4) if c[i][0] == 1)
                        if j == L-1 and len(up) == 3: self.faces[k].append((ne, up))
                        ne += 1
            self.spheres[k] = (q, radius)
        return np.concatenate(P), np.concatenate(T), np.concatenate(X)
    def surface(self, k, n=None):
        """quadrature on sphere k: element numbers, G there, points, outward unit normals of the domain, Euclidean area weights"""
        n = n or self.nq; xi2, w2 = tri_rule(n); E, GG, XX, NN, WW = [], [], [], [], []
        V = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1.]])
        for e, f in self.faces[k]:
            a, b, c = V[list(f)]; xi = a + xi2[:, :1]*(b-a) + xi2[:, 1:]*(c-a); dph = self.el.grads(xi); ph = self.el.values(xi); J = np.einsum('qan,ni->qia', dph, self.Xel[e]); Ji = np.linalg.inv(J)
            t1, t2 = J @ (b-a), J @ (c-a); nv = np.cross(t1, t2); ar = np.linalg.norm(nv, axis=1); X = ph @ self.Xel[e]; o = X - self.spheres[k][0]; sg = np.sign(np.einsum('qi,qi->q', nv, o))*(1 if k == 0 else -1)
            E.append(np.full(len(w2), e)); GG.append(np.concatenate([ph[:, None, :], np.einsum('qai,qan->qin', Ji, dph)], axis=1)); XX.append(X); NN.append(nv/ar[:, None]*sg[:, None]); WW.append(ar*w2)
        return np.concatenate(E), np.concatenate(GG), np.concatenate(XX), np.concatenate(NN), np.concatenate(WW)
if __name__ == '__main__':      # geometric self-test: volume and areas of the octant
    for rad in (0.02, 5e-6):
        for p in (2, 3, 4):
            for hh, gr, mh in ((1.0, 0.5, 0.7), (0.7, 0.4, 0.5)):
                s = Space([(0.3, 0, 0), (0, 0.3, 0)], rad, p, hh, gr, mh, rb=0.12); vol = s.wq.sum(); ex = (4/3*math.pi*8)/8 - 2*(4/3*math.pi*rad**3)/4
                ar = [s.surface(k)[4].sum() for k in range(3)]; n = [len(s.faces[k]) for k in range(3)]; print(f'hole radius {rad:g} p={p} ne={len(s.T)} nodes={s.nnode} faces {n} vol err {vol/ex-1:+.1e} areas {ar[0]/(math.pi*2)-1:+.1e} {ar[1]/(math.pi*rad**2)-1:+.1e} {ar[2]/(math.pi*rad**2)-1:+.1e}')
