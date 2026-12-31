# Independent check of table 2 of 6.4 (no author code imported): only the nine stored coefficients (hp_*.json, 60 digits) are taken over.
# Own right hand side (product form), own integrator (modified midpoint rule with Richardson extrapolation), own start on the separatrices.
# usage: own_pair.py file.json [bits] [levels]
import sys, json, time, gmpy2
from gmpy2 import mpfr
J = json.load(open(sys.argv[1])); bits = int(sys.argv[2]) if len(sys.argv) > 2 else 230; K = int(sys.argv[3]) if len(sys.argv) > 3 else 20
gmpy2.get_context().precision = bits
p = [mpfr(s) for s in J['p']]; l = [mpfr(v) for v in J['l']]; eta = J['eta']; t0 = time.time()   # l: the binary doubles, as in the author's program (1.7 is not exactly 17/10)
# three parabolas: g1=0, g2=x(x-3), g3=2x^2-10x+10=g2+(x-2)(x-5)
def rhs(x, y):
    f1 = y; f2 = y-x*(x-3); f3 = f2-(x-2)*(x-5); x2 = x*x
    a = l[0]*f2*f3; b = l[1]*f1*f3; c = l[2]*f1*f2
    return a+b+c, b*(2*x-3)+c*(4*x-10)+p[0]+x*(p[1]+x*(p[2]+x*(p[3]+x*p[4])))+y*(p[5]+p[6]*x+p[7]*x2+p[8]*y)
def jac(x, y):
    h = mpfr(2)**(-bits//3); r = []
    for dx, dy in ((h, 0), (0, h)):
        u = rhs(x+dx, y+dy); v = rhs(x-dx, y-dy); r.append(((u[0]-v[0])/(2*h), (u[1]-v[1])/(2*h)))
    return r[0][0], r[1][0], r[0][1], r[1][1]                       # Px Py Qx Qy, error O(h^2)=2^(-2 bits/3)
r5 = gmpy2.sqrt(mpfr(5)); XV = {'M': mpfr(0), 'S1': (5-r5)/2, 'I': mpfr(2), "I'": mpfr(3), 'S2': (5+r5)/2, "M'": mpfr(5)}
par = [lambda x: mpfr(0)*x, lambda x: x*(x-3), lambda x: 2*x*x-10*x+10]; ON = {'M': 0, 'S1': 0, 'I': 1, "I'": 0, 'S2': 0, "M'": 1}
V = {}
for v in XV:
    x = XV[v]; y = par[ON[v]](x)
    for _ in range(200):
        a, b = rhs(x, y); A, B, C, D = jac(x, y); d = A*D-B*C; dx = (D*a-B*b)/d; dy = (A*b-C*a)/d; x -= dx; y -= dy
        if abs(dx)+abs(dy) < mpfr(2)**(-bits+12): break
    V[v] = (x, y)
def start(v, kind, side, h=mpfr(10)**-33):                            # point at distance h on the eigenline; transversal error O(h^2), decreasing along the orbit
    x, y = V[v]; A, B, C, D = jac(x, y); T = A+D; R = gmpy2.sqrt(T*T/4-(A*D-B*C)); la = T/2+R if kind == 'u' else T/2-R
    s = (la-A)/B; return x+side*h, y+side*h*s                          # slope of the eigendirection from the first row
SQ = [2*k for k in range(1, K+1)]
def bigstep(x, y, H):
    Tx = []; Ty = []
    for m, n in enumerate(SQ):
        h = H/n; a, b = rhs(x, y); x0, y0 = x, y; x1, y1 = x+h*a, y+h*b
        for _ in range(n-1):
            a, b = rhs(x1, y1); x0, y0, x1, y1 = x1, y1, x0+2*h*a, y0+2*h*b
        a, b = rhs(x1, y1); Tx.append((x0+x1+h*a)/2); Ty.append((y0+y1+h*b)/2)
        for k in range(m-1, -1, -1):
            q = mpfr(n*n)/(SQ[k]*SQ[k])-1; Tx[k] = Tx[k+1]+(Tx[k+1]-Tx[k])/q; Ty[k] = Ty[k+1]+(Ty[k+1]-Ty[k])/q
        if m == len(SQ)-2: e = (Tx[0], Ty[0])
    return Tx[0], Ty[0], abs(Tx[0]-e[0])+abs(Ty[0]-e[1])
EDGE = {"S1M": ('S1', 'M', 0), "S1I'": ('S1', "I'", 0), "S2I'": ('S2', "I'", 0), "MI": ('M', 'I', 1), "I'I": ("I'", 'I', 1), "I'M'": ("I'", "M'", 1), "IS1": ('I', 'S1', 2), "IS2": ('I', 'S2', 2), "M'S2": ("M'", 'S2', 2)}
SEC = {}
for e, (a, b, i) in EDGE.items():
    xm = (XV[a]+XV[b])/2; ym = par[i](xm); w = min(abs(par[k](xm)-ym) for k in range(3) if k != i)/2; SEC[e] = (xm, ym-w, ym+w)
TOL = mpfr(10)**-58; steps = 0
def orbit(x, y, sg, nmax, dt=mpfr('0.02')):
    """follows the orbit, returns the list of sections crossed (name, y)"""
    global steps
    out = []; H = sg*dt
    while len(out) < nmax:
        X, Y, err = bigstep(x, y, H); steps += 1
        if err > TOL or abs(X-x) > 0.2 or abs(Y-y) > 0.6: H = H/2; continue
        hit = [e for e, (xm, lo, hi) in SEC.items() if (x-xm)*(X-xm) < 0 and lo < (y+Y)/2 < hi]
        for e in hit:
            xm, lo, hi = SEC[e]; h = H*(xm-x)/(X-x)
            for _ in range(60):
                a, b, _e = bigstep(x, y, h); d = (a-xm)/rhs(a, b)[0]; h -= d
                if abs(d) < mpfr(10)**-57: break
            a, b, _e = bigstep(x, y, h)
            if lo < b < hi: out.append((e, b))
        x, y = X, Y
        if abs(x) > 60 or abs(y) > 300: out.append(('exit', y)); break
        if err < TOL/10**6 and abs(H) < 2: H = H*mpfr('1.3')
    return out
ref = {e: {} for e in SEC}
for e, (a, b, i) in EDGE.items():                                     # stable separatrix of the end saddle on every section
    side = 1 if XV[a] > XV[b] else -1; r = orbit(*start(b, 's', side), -1, 1); assert r[0][0] == e, (e, r); ref[e]['s'] = r[0][1]
def add(name, v, side, n):
    r = orbit(*start(v, 'u', side), 1, n); print('  %-3s from %-2s visits %s' % (name, v, [q[0] for q in r]))
    for e, yy in r: ref[e][name] = yy
print('l=', J['l'], 'eta=', eta, 'bits', bits, 'levels', K)
add('E', 'S2', -1, 3); add('E1', 'S1', -1, 1); add('E2', 'M', 1, 2); add('E3', 'S1', 1, 2); add('E4', "M'", -1, 1)
def show(tag, seq):
    s = ''
    for e, yy in seq:
        if e == 'exit': s += ' exit'; continue
        n = min(ref[e], key=lambda k: abs(yy-ref[e][k])); d = yy-ref[e][n]; s += ' %s:%s%se^%.1f' % (e, n, '+' if d > 0 else '-', float(gmpy2.log(abs(d))) if d != 0 else float('-inf'))
    print(tag, s, flush=True)
show('u(I) towards S1 :', orbit(*start('I', 'u', -1), 1, 6)); show('u(I) towards S2 :', orbit(*start('I', 'u', 1), 1, 6))
show("s(I') from S1, backward:", orbit(*start("I'", 's', -1), -1, 6)); show("s(I') from S2, backward:", orbit(*start("I'", 's', 1), -1, 6))
g = {}                                                                 # gaps of the four plain connections and of E at S1
for e, n in (("IS1", 'E'), ("S1M", 'E1'), ("IS2", 'E2'), ("I'M'", 'E3'), ("M'S2", 'E4')): d = abs(ref[e][n]-ref[e]['s']); g[e] = float(gmpy2.log10(d)) if d else float('-inf')
print('  log10 of the gaps of the five connections E,E1,E2,E3,E4 at their end saddles:', {k: round(v, 1) for k, v in g.items()})
print('  steps', steps, ' time %.0f s' % (time.time()-t0))
# the four prescribed distances of the proof of Prop. 5: E at S2->I' (x_1), E at I'->I (x_2), E_2 at M->I (y_1), E_3 at S1->I' (z_1), measured from the incoming separatrix of the next saddle
ex = lambda t: gmpy2.exp(-mpfr(t)); et = mpfr(eta)
for e, n, want, txt in (("S2I'", 'E', ex(et/l[0]), 'x_1=e^(-eta/l1)'), ("I'I", 'E', ex(et/l[1]), 'x_2=e^(-eta/l2)'), ("MI", 'E2', ex(et/(2*l[1])), 'y_1=e^(-eta/2l2)'), ("S1I'", 'E3', ex(et/(2*l[0])), 'z_1=e^(-eta/2l1)')):
    d = ref[e][n]-ref[e]['s']; r = abs(abs(d)-want); print('  %-16s |%s-s| at %-4s = %.6e, prescribed %.6e, difference 10^%.1f' % (txt, n, e, float(abs(d)), float(want), float(gmpy2.log10(r)) if r else float('-inf')))
