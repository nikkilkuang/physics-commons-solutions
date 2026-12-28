"""2-jets in (dx,dy) over F_p, p = 2^61-1, and the CHT metric evaluated on them (exact arithmetic, no rounding)."""
import sympy as sp
import cht_metric as C
p = 2**61-1
iv = lambda a: pow(a % p, p-2, p)
def sqrtp(a):
    a %= p; r = pow(a, (p+1)//4, p); return r if r*r % p == a else None
class J:                                     # Taylor coefficients c00,c10,c01,c20,c11,c02
    __slots__ = 'c'
    def __init__(s, *c): s.c = tuple(v % p for v in c)+(0,)*(6-len(c))
    def __add__(s, o):
        o = o if isinstance(o, J) else J(o); return J(*[a+b for a, b in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return J(*[-a for a in s.c])
    def __sub__(s, o): return s+(-o if isinstance(o, J) else J(-o))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, J): return J(*[a*o for a in s.c])
        a, b = s.c, o.c
        return J(a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+a[2]*b[0], a[0]*b[3]+a[1]*b[1]+a[3]*b[0], a[0]*b[4]+a[1]*b[2]+a[2]*b[1]+a[4]*b[0], a[0]*b[5]+a[2]*b[2]+a[5]*b[0])
    __rmul__ = __mul__
    def __pow__(s, k):
        r = J(1)
        for _ in range(k): r = r*s
        return r
    def inv(s):
        i = iv(s.c[0]); e = J(1)-s*i            # 1/s = i (1+e+e^2)
        return (J(1)+e+e*e)*i
    def dx(s): return J(s.c[1], 2*s.c[3], s.c[4])   # valid to first order
    def dy(s): return J(s.c[2], s.c[4], 2*s.c[5])
Z = J(0)
V = (C.x, C.y, C.m, C.n, C.l)
_f = {k: sp.lambdify(V, e, 'math') for k, e in dict(Hxy=C.Hf(C.x, C.y), Hyx=C.Hf(C.y, C.x), Fxy=C.Fnum(C.x, C.y), Fyx=C.Fnum(C.y, C.x),
     o=C.o_ring, jj=C.jj, Ph=C.Ph, Gx=C.Gf(C.x), Gy=C.Gf(C.y)).items()}
_q = {k: [sp.lambdify(V[2:], z, 'math') for z in sp.fraction(sp.together(e))] for k, e in dict(R1=C.R1sq, R2=C.R2sq, R3=C.R3sq, r12=C.r12, La=C.Lampref).items()}
def const(k, m, n, l): return _q[k][0](m, n, l) % p*iv(_q[k][1](m, n, l)) % p
def metric(x0, y0, m, n, l, scaled=True, wrong=0):
    """5x5 metric (T, ring angle, polar angle, x, y).  scaled: ring/polar angle multiplied by r1/r2 (then everything is rational);
    otherwise the roots r1, r2 are taken in F_p (returns None if they do not exist)."""
    X, Y = J(x0, 1), J(y0, 0, 1); v = {k: g(X, Y, m, n, l) for k, g in _f.items()}; v = {k: (z if isinstance(z, J) else J(z)) for k, z in v.items()}
    c = {k: const(k, m, n, l) for k in _q}
    s1 = s2 = 1
    if not scaled:
        s1, s3 = sqrtp(c['R1']), sqrtp(c['R3'])
        if s1 is None or s3 is None: return None
        s2 = c['r12']*s3*iv(s1) % p; assert s2*s2 % p == c['R2']
    iH, iE, ixy = v['Hxy'].inv(), v['Hyx'].inv(), (X-Y).inv()
    w1 = (1+Y)*v['o']*iE*((m+n)*s1); w2 = (1-X*X)*Y*iE*((m+n)*s2)
    pre = 2*iv(m*n*(1-m*n)*v['Ph'].c[0]); a = -v['Hyx']*iH
    F1, F2 = v['Fxy']*ixy*ixy*(pre*iv(c['R1'])*s1*s1), v['Fyx']*ixy*ixy*(pre*iv(c['R2'])*s2*s2)
    Jh = (1-X*X)*(1-Y*Y)*v['jj']*ixy*((2*(m+n)*iv((1-m*n)*v['Ph'].c[0]*c['r12'])+wrong)*s1*s2)
    g = [[Z]*5 for _ in range(5)]; Om = [J(1), -w1, -w2]
    for i in range(3):
        for k in range(3): g[i][k] = a*Om[i]*Om[k]
    g[1][1] = g[1][1]-F1*iE; g[2][2] = g[2][2]+F2*iE; g[1][2] = g[2][1] = g[1][2]-Jh*iE
    La = v['Hxy']*ixy*ixy*c['La']; g[3][3] = La*v['Gx'].inv(); g[4][4] = -La*v['Gy'].inv()
    return g
def minv(g):
    d = len(g); A = [list(r)+[J(int(i == k)) for k in range(d)] for i, r in enumerate(g)]
    for i in range(d):
        piv = next(r for r in range(i, d) if A[r][i].c[0]); A[i], A[piv] = A[piv], A[i]; z = A[i][i].inv(); A[i] = [e*z for e in A[i]]
        for r in range(d):
            if r != i: h = A[r][i]; A[r] = [e-h*b for e, b in zip(A[r], A[i])]
    return [r[d:] for r in A]
def mmul(A, B): return [[sum((a*b for a, b in zip(r, c)), Z) for c in zip(*B)] for r in A]
def ricci(g):
    gi = minv(g); h2 = iv(2); D = lambda i, z: z.dx() if i == 3 else z.dy() if i == 4 else Z; r5 = range(5)
    dg = [[[D(i, g[a][b]) for b in r5] for a in r5] for i in r5]
    Gam = [[[sum((gi[c][d]*(dg[a][d][b]+dg[b][d][a]-dg[d][a][b]) for d in r5), Z)*h2 for b in r5] for a in r5] for c in r5]
    R = []
    for i in r5:
        for k in range(i, 5):
            z = sum((D(c, Gam[c][i][k])-D(k, Gam[c][i][c]) for c in r5), Z)
            z = z+sum((Gam[c][c][d]*Gam[d][i][k]-Gam[c][k][d]*Gam[d][i][c] for c in r5 for d in r5), Z)
            R.append(z.c[0])
    return R
