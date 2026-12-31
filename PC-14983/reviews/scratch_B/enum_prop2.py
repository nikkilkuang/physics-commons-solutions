"""Independent enumeration for Proposition 2.
Near p: 3 saddles + 1 antisaddle; near q: same; thin neighbourhood of Theta: orbits go p->q along k1,k3 and q->p along k2.
Every arrow of the graph G is a walk in the 2-vertex multigraph {p,q}. For every triangle Gamma_f: n1,n2,n3.
Constraints: Gamma_f Jordan with exactly one antisaddle inside, the four triangles contain four different antisaddles
{N_p,N_q,N12,N23}. winding(N12)=-n1, winding(N23)=n3 (k1 above, k3 below, both to the right).
If Gamma_f contains N_p (N_q) it must lie in the disc at p (q).
Then: local analysis at p and q with the straight triangle (3.1), both branches, and matching of the exits -> table (3.2)."""
import itertools
V = ['M', 'S1', 'I', 'Ip', 'S2', 'Mp']
tri = {'f1': ['I', 'S1', 'M'], 'f12': ['Ip', 'I', 'S1'], 'f23': ['I', 'S2', 'Ip'], 'f2': ['Ip', 'Mp', 'S2']}
arrows = set()
for t in tri.values():
    for i in range(3): arrows.add((t[i], t[(i+1) % 3]))
arrows = sorted(arrows); assert len(arrows) == 9
def walks(a, b, maxlen=5):
    """walks in the multigraph from group a to group b, as tuples of kappas"""
    out = []
    def rec(cur, w):
        if cur == b: out.append(tuple(w))
        if len(w) == maxlen: return
        for k in ((1, 3) if cur == 'p' else (2,)): rec('q' if cur == 'p' else 'p', w+[k])
    rec(a, []); return out
sols = []
for P in itertools.combinations(V, 3):
    grp = {v: ('p' if v in P else 'q') for v in V}
    # possible content (n1,n2,n3) and enclosed antisaddle of a triangle
    opts = {ar: walks(grp[ar[0]], grp[ar[1]]) for ar in arrows}
    # backtracking over arrows with the constraint per triangle checked when complete
    def tri_ok(t, ch):
        n = {1: 0, 2: 0, 3: 0}
        for i in range(3):
            for k in ch[(t[i], t[(i+1) % 3])]: n[k] += 1
        w = (-n[1], n[3])
        if n[1] == n[2] == n[3] == 0:
            gs = {grp[v] for v in t}
            return 'Np' if gs == {'p'} else 'Nq' if gs == {'q'} else None
        if w == (-1, 0): return 'N12'
        if w == (0, 1): return 'N23'
        return None
    order = [('I', 'S1'), ('S1', 'M'), ('M', 'I'), ('Ip', 'I'), ('S1', 'Ip'), ('I', 'S2'), ('S2', 'Ip'), ('Ip', 'Mp'), ('Mp', 'S2')]
    done_after = {2: 'f1', 4: 'f12', 6: 'f23', 8: 'f2'}
    def rec(i, ch, enc):
        if i == 9:
            sols.append((P, dict(ch), dict(enc))); return
        for w in opts[order[i]]:
            ch[order[i]] = w
            if i in done_after:
                e = tri_ok(tri[done_after[i]], ch)
                if e is None or e in enc.values(): continue
                enc[done_after[i]] = e; rec(i+1, ch, enc); del enc[done_after[i]]
            else: rec(i+1, ch, enc)
        ch.pop(order[i], None)
    rec(0, {}, {})
print('number of assignments surviving:', len(sols))
for P, ch, enc in sols:
    print('near p:', P, ' long arrows:', {a: w for a, w in ch.items() if w}, ' enclosed:', enc)

# local analysis: lines 1,2,3; direction of the field on the line at infinity (to the right '+' for 1,3; '-' for 2)
sgn = {1: +1, 2: -1, 3: +1}
def local(side, branch):
    """vertices of the triangle in local coordinates with slopes: p: slope of L_i = -c_i, q: slope = +c_i; c=(-1,0,1)
       returns: for every vertex (pair of lines) incoming/outgoing line; which vertex carries which right/left ray; arrows of the triangle"""
    c = {1: -1., 2: 0., 3: 1.}
    slope = {i: (-c[i] if side == 'p' else c[i]) for i in c}
    h = {1: 0., 2: 0., 3: 0.}; h[1] = 1.0*branch      # line i: y = slope*x + h
    import numpy as np
    def inter(i, j):
        x = (h[j]-h[i])/(slope[i]-slope[j]); return (x, slope[i]*x+h[i])
    v = {frozenset(s): inter(*s) for s in ((1, 2), (1, 3), (2, 3))}
    info = {k: {} for k in v}; tri_arrows = []
    rays = {}
    for i in (1, 2, 3):
        ks = sorted([k for k in v if i in k], key=lambda k: v[k][0])     # left to right
        first, second = (ks[0], ks[1]) if sgn[i] > 0 else (ks[1], ks[0])
        info[first]['in'] = i; info[second]['out'] = i                   # first on the way: attracting along the line
        tri_arrows.append((second, first, i))
        rays[('right', i)] = ks[1]; rays[('left', i)] = ks[0]
    return info, tri_arrows, rays
for side in 'pq':
    for br in (1, -1):
        info, ta, rays = local(side, br)
        print(side, 'branch', br, ' vertices (in line,out line):', {tuple(sorted(k)): (w.get('in'), w.get('out')) for k, w in info.items()},
              ' right rays:', {i: tuple(sorted(rays[('right', i)])) for i in (1, 2, 3)}, ' left rays:', {i: tuple(sorted(rays[('left', i)])) for i in (1, 2, 3)})
print()
for P, ch, enc in sols:
    long = {a: w for a, w in ch.items() if w}
    if any(len(w) > 1 for w in long.values()): print('multi-passage', P, long); continue
    f_p = [f for f in enc if enc[f] == 'Np'][0]; f_q = [f for f in enc if enc[f] == 'Nq'][0]
    for side, f in (('p', f_p), ('q', f_q)):
        found = []
        for br in (1, -1):
            info, ta, rays = local(side, br); inner = 'right' if side == 'p' else 'left'
            # assign vertices: all bijections of the 3 saddles to the 3 vertices compatible with the triangle arrows and the long arrows
            for perm in itertools.permutations(info):
                pos = dict(zip(tri[f], perm))
                T = {(a, b) for a, b, i in ta}
                if not all((pos[tri[f][i]], pos[tri[f][(i+1) % 3]]) in T for i in range(3)): continue
                ok = True
                for (a, b), w in long.items():
                    k = w[0]; s = a if a in pos else b
                    if rays[(inner, k)] != pos[s]: ok = False
                if ok: found.append((br, {s: '%s->%s: l%d/l%d' % (info[pos[s]]['in'], info[pos[s]]['out'], info[pos[s]]['in'], info[pos[s]]['out']) for s in pos}))
        print('near p =', P, 'side', side, f, '->', found)
