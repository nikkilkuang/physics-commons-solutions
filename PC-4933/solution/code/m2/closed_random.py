"""Second program for the random test A, with closed formulas instead of the general algorithm of random_tests.m2.

S = R_n/(F,H),  F = prod_i (1-u_i),  H = prod_j (1-v_j),  u_i = e_i g_i,  v_j = f_j h_j,  no g_i parallel to any h_j.  The orientations are the planes
a = span(g_i,h_j).  F_a = product of the factors of F with g_i in a,  H_a likewise,  F^a = F/F_a,  H^a = H/H_a.  Then (proof in ../README.md)
    S_a = F^a H^a S,   K_a = (F_a,H_a) S,   so   W_1 = R_n/(F, H, F^a H^a : a),   C = coker(R_n -> sum_a R_n/(F_a,H_a)).
The groups do not depend on the basis of the translation group; a basis with small exponents is chosen (entries -1,0,1), which makes the Groebner bases small.

usage: closed_random.py OUTDIR A_n_s_i.m2 [...]      reads the input files of random test A, writes OUTDIR/A_n_s_i.m2
"""
import itertools, re, sys


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


VEC = [v for v in itertools.product((-1, 0, 1), repeat=3) if v != (0, 0, 0)]
BASES = [(a, b, c) for a in VEC for b in VEC for c in VEC if dot(a, cross(b, c)) == 1]


def best_basis(vs):
    def cost(m):
        w = [tuple(dot(r, v) for r in m) for v in vs]
        return (sum(max(sum(x for x in u if x > 0), -sum(x for x in u if x < 0)) for u in w), sum(abs(x) for u in w for x in u), m)
    return min(BASES, key=cost)


def factors(s):
    return [(int(e), tuple(map(int, v.split(',')))) for e, v in re.findall(r'\(1-\((-?\d+)\)\*m \{(-?\d+,-?\d+,-?\d+)\}\)', s)]


def element(fs):
    return '*'.join(['1_R'] + ['(1-(%d)*m {%d,%d,%d})' % ((e,) + v) for e, v in fs])


def script(text, name):
    n = int(re.search(r'n = (\d+);', text).group(1))
    fa, ha, rest = re.search(r'testA\(n, (.*?), (\(1-.*?), \{\{\{(.*)', text).groups()
    f, h = factors(fa), factors(ha)
    given = [cross(*[tuple(map(int, v.split(','))) for v in re.findall(r'\{(-?\d+,-?\d+,-?\d+)\}', p)])
             for p in re.findall(r'\{\{?(\{[^{}]*\},\{[^{}]*\})\}', '{{{' + rest)]
    m = best_basis([v for _, v in f + h])
    normals = []                                     # one normal vector for each plane span(g_i,h_j)
    for _, g in f:
        for _, k in h:
            c = cross(g, k)
            assert c != (0, 0, 0)
            if all(cross(c, d) != (0, 0, 0) for d in normals):
                normals.append(c)
    assert len(given) == len(normals) and all(any(cross(c, d) == (0, 0, 0) for d in normals) for c in given), name
    tr = lambda fs: [(e, tuple(dot(r, v) for r in m)) for e, v in fs]
    parts = []
    for c in normals:
        split = [[x for x in fs if (dot(x[1], c) == 0) == inside] for fs in (f, h) for inside in (True, False)]
        parts.append((element(tr(split[0])), element(tr(split[2])), element(tr(split[1] + split[3]))))
    k = len(parts)
    return '\n'.join([
        'load "safe.m2"',
        'n = %d; R = laurent n; use R; m = v -> mono(R, v); t0 = cpuTime();' % n,
        'W = matrix{{%s}};' % ', '.join([element(tr(f)), element(tr(h))] + [p[2] for p in parts]),
        'C = hc(dsum {%s}, onTop toList(%d : Id(R, 1)));' % (', '.join('matrix{{%s, %s}}' % p[:2] for p in parts), k),
        'gW = groupTypeP(F0 W, n); gC = groupTypeP(C, n);',
        '<< "%s planes=%d C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW) << " [" << round(1, cpuTime() - t0) << " s]" << endl << flush;' % (name, k), ''])


for fn in sys.argv[2:]:
    case = re.search(r'(A_\d+_\d+_\d+)\.m2$', fn).group(1)
    open('%s/%s.m2' % (sys.argv[1], case), 'w').write(script(open(fn).read(), case))
