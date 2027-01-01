"""T2: Step 1, (E1), (E2).
 For random t in U_+ (also very close to the real axis, close to -1/2, close to |tau|=1/2):
  * winding number of F along [-R,R] and the half circle  -> number of zeros of N_I with Im s>0
  * winding number of N_A along the same contour (normalised) -> number of zeros of N_A with Im s>=0 (E1: must be 0)
  * |G| Im t <= 1 on sampled s with Im s>=0 (E1);  (E2) inequalities on s<=0.
"""
import random, cmath, math, sys
from flint import acb, arb, ctx
from nz import NA, NB, NI
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
ctx.prec = 200
def c(z): return complex(z)
def ev(s, t):
    S = acb(s.real, s.imag); T = acb(t.real, t.imag)
    a = NA(S, T); b = NB(S, T)
    G = b / a
    F = (S + 0.5) * (T + 0.5) + 1 + G
    # N_A times Gamma(1-w) = 2F1(-s,-t;1-w;1/4); 1/Gamma(1-w) has no zeros in Im s >= 0, so the
    # zeros in Im s >= 0 are the same, and this function tends to (3/4)^t at infinity
    aa = a * (1 - S - T).gamma()
    return c(F), c(aa), c(G)
def winding(points, f, maxdepth=26):
    """total change of arg f along polyline with adaptive refinement"""
    tot = 0.0
    n = 0
    vals = [f(p) for p in points]
    stack = [(points[i], vals[i], points[i+1], vals[i+1], 0) for i in range(len(points)-1)]
    worst = 0
    for (p, fp, q, fq, d) in stack:
        st = [(p, fp, q, fq, 0)]
        while st:
            p_, fp_, q_, fq_, d_ = st.pop()
            m = 0.5*(p_+q_)
            fm = f(m); n += 1
            a1 = cmath.phase(fm/fp_); a2 = cmath.phase(fq_/fm)
            if (abs(a1) > 0.6 or abs(a2) > 0.6) and d_ < maxdepth:
                st.append((p_, fp_, m, fm, d_+1)); st.append((m, fm, q_, fq_, d_+1))
            else:
                if d_ >= maxdepth: worst += 1
                tot += a1 + a2
    return tot, n, worst
res = {}
viol = 0; maxGt = 0; minF = 1e9
for it in range(24):
    mode = it % 4
    if mode == 0: r, th = random.uniform(0.05, 0.499), random.uniform(0.02, math.pi - 0.02)
    elif mode == 1: r, th = random.uniform(0.05, 0.2), math.pi - 10**random.uniform(-3, -1)
    elif mode == 2: r, th = random.uniform(0.02, 0.06), random.uniform(0.05, math.pi - 0.05)
    else: r, th = random.uniform(0.4, 0.4999), 10**random.uniform(-2, 0)
    tau = cmath.rect(r, th); t = tau - 0.5
    R = max(12.0, 3.0/r) + 0.37
    fF = lambda s: ev(s, t)[0]
    fA = lambda s: ev(s, t)[1]
    line = [complex(-R + 2*R*i/60.0, 0) for i in range(61)]
    arc = [cmath.rect(R, math.pi*i/24) for i in range(25)]
    w1, n1, b1 = winding(line, fF); w2, n2, b2 = winding(arc, fF)
    v1, m1, c1 = winding(line, fA); v2, m2, c2 = winding(arc, fA)
    nF = (w1+w2)/(2*math.pi); nA = (v1+v2)/(2*math.pi)
    for j in range(20):
        s = complex(random.uniform(-R, R), abs(random.gauss(0, 1))**3 * 0.5)
        G = ev(s, t)[2]
        maxGt = max(maxGt, abs(G)*t.imag)
        if G.imag <= 0: viol += 1
    print(f"tau={tau:.5f} R={R:.1f}: arg change on real line/pi={w1/math.pi:.4f}, zeros of N_I in Im s>0: {nF:.5f}, zeros of N_A: {nA:.5f}  (unresolved {b1+b2+c1+c2})")
print('max |G| Im t =', maxGt, '(E1 claims <=1);  Im G<=0 cases:', viol)
# (E2)
mxG = 0; mn = 1e9
for it in range(300):
    t = complex(-random.uniform(0, 3)**1.0, random.gauss(0, 1)); s = -random.uniform(0, 1)*10**random.uniform(-2, 1.7)
    G = ev(complex(s, 0), t)[2]
    mxG = max(mxG, abs(G)*(1+abs(s)/3)); mn = min(mn, G.real)
print('(E2): max |G|(1+|s|/3) =', mxG, ' min Re G =', mn)
