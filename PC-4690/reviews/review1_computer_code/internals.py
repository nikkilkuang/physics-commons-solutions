"""Does certify_curve.py compute exactly the quantities named in the text?  An instrumented copy returns its local variables; the referee recomputes them from the
formulas of the text with explicit derivatives (no power series) in 200-bit Arb arithmetic, using the program's matrix A_N, and compares."""
import sys, json
from flint import arb, acb, acb_mat, ctx
src = open('scratch/review_v1/B/solution/code/certify_curve.py').read()
a = "    result.update(rho=float(rho),"
assert src.count(a) == 1
src = src.replace(a, "    global LOCALS; LOCALS = dict(locals())\n"+a).replace("if __name__ == '__main__':", "if False:")
open('scratch/review_v1/B/work/mut/instrumented.py', 'w').write(src)
sys.path.insert(0, 'scratch/review_v1/B/work/mut'); import instrumented as P
nodes, Ns = P.load('scratch/review_v1/B/solution/data/centers.json')
I = acb(0, 1); Z_ = acb(0)
def rel(x, y): return float(abs(x-y).mid())/max(1e-300, abs(float(y.mid())))
def compare(i):
    ctx.prec = 80; P.ctx.cap = 3; na, nb = nodes[i], nodes[i+1]; res, E = P.cell(na, nb, Ns[i], last=(i == 347), seed=i); L = P.LOCALS; ctx.prec = 200
    n, N, J, A = L['n'], L['N'], L['J'], L['A_N']; pad = lambda z: [z.get(k, Z_) for k in range(-n, n+1)]; za, zb = pad(na[3]), pad(nb[3]); dz = [q-p for p, q in zip(za, zb)]
    oa, ob = na[0], (arb.pi()/2 if i == 347 else nb[0]); d = ob-oa; dt, ds = nb[1]-na[1], nb[2]-na[2]; ph = lambda j, om: (-I*j*om).exp(); K = range(-n, n+1)
    odd = lambda k: k % 2 != 0
    def val(t):
        tau, s, z, om = na[1]+t*dt, na[2]+t*ds, [p+t*q for p, q in zip(za, dz)], oa+t*d; e = {j: ph(j, om) for j in range(-J-n, J+n+1)}
        p0 = [e[j]*z[j+n] for j in K]; p1 = [e[j]*(dz[j+n]-I*j*d*z[j+n]) for j in K]; p2 = [e[j]*(-2*I*j*d*dz[j+n]-j*j*d*d*z[j+n]) for j in K]; return tau, s, z, e, p0, p1, p2
    def cv(a, b, k, oo): return sum((a[j+n]*b[k-j+n] for j in range(max(-n, k-n), min(n, k+n)+1) if (odd(j) and odd(k-j)) == oo), Z_)
    def h012(t):
        tau, s, z, e, p0, p1, p2 = val(t); H0, H1, H2 = {}, {}, {}
        for k in range(-2*n, 2*n+1):
            if k == 0: continue
            g = lambda v: v[k+n] if abs(k) <= n else Z_
            r0, r1, r2 = cv(p0, z, k, False), cv(p1, z, k, False)+cv(p0, dz, k, False), cv(p2, z, k, False)+2*cv(p1, dz, k, False)
            H0[k] = I*k*tau*g(z)+g(p0)+cv(p0, z, k, True)+s*r0
            H1[k] = I*k*(dt*g(z)+tau*g(dz))+g(p1)+cv(p1, z, k, True)+cv(p0, dz, k, True)+ds*r0+s*r1
            H2[k] = 2*I*k*dt*g(dz)+g(p2)+cv(p2, z, k, True)+2*cv(p1, dz, k, True)+2*ds*r1+s*r2
        return H0, H1, H2
    rows = ['tau', 's']+[j for j in range(-N, N+1) if abs(j) >= 2]; ks = [k for k in range(-N, N+1) if k]; wt = [16, 8]+[abs(j) for j in rows[2:]]; taum = (na[1]+nb[1])/2
    def An(vs, ident=None):
        low = A*acb_mat(2*N, len(vs), [v.get(k, Z_) for k in ks for v in vs]); out = []
        for q, v in enumerate(vs):
            c = None if ident is None else ident[q]; t = arb(0)
            for r, name in enumerate(rows): t += wt[r]*abs(low[r, q]-(1 if name == c else 0))
            for k, x in v.items():
                if abs(k) > N: t += abs(k)*abs(x/(I*k*taum)-(1 if k == c else 0))
            out.append(t)
        return out
    def Dcol(t, c, der):
        tau, s, z, e, p0, p1, p2 = val(t)
        if c == 'tau': return {k: I*k*(z if der == 0 else dz)[k+n] for k in K if k}
        if c == 's': return {k: (cv(p0, z, k, False) if der == 0 else cv(p1, z, k, False)+cv(p0, dz, k, False)) for k in range(-2*n, 2*n+1) if k}
        D = {}
        for l in K:
            if l == 0 or c+l == 0: continue
            oo = odd(c) and odd(l); f = e[c]+e[l]; f1 = -I*d*(c*e[c]+l*e[l])
            D[c+l] = (acb(1) if oo else acb(s))*f*z[l+n] if der == 0 else (Z_ if oo else ds*f*z[l+n])+(acb(1) if oo else acb(s))*(f1*z[l+n]+f*dz[l+n])
        D[c] = I*c*tau+e[c] if der == 0 else I*c*dt-I*c*d*e[c]
        return D
    cols = ['tau', 's']+list(range(2, J+1)); out = {}
    h_a, h_b, h_m = h012(arb(0)), h012(arb(1)), h012(arb(1)/2)
    x = An([h_a[0], h_b[0], h_m[1]]); out['|Ah(0)|'] = rel(L['at_a'], x[0]); out['|Ah(1)|'] = rel(L['at_b'], x[1]); out["|Ah'(1/2)|"] = rel(L['first'], x[2])
    samp = [h012(arb(q)/8)[2] for q in range(9)]; lower = max(float(v.mid()) for v in An(samp)); out["sup|Ah''|: sampled/program"] = lower/float(L['second'].upper())
    out['order: program >= sample'] = bool(float(L['second'].upper()) >= lower)
    u = arb(arb(1)/2, arb(1)/2); mine = An([h012(u)[2]])[0]; out["|Ah''([0,1])| own interval/program"] = float(mine.upper())/float(L['second'].upper())
    df = An([Dcol(arb(1)/2, c, 0) for c in cols], cols); out['defect columns, max rel. difference'] = max(rel(sum((P.w(k)*abs(v) for k, v in uu.items()), arb(0)), y) if float(y.mid()) > 1e-9 else float(abs(sum((P.w(k)*abs(v) for k, v in uu.items()), arb(0))-y).mid()) for uu, y in zip(L['defect'], df))
    prog = [float(sum((P.w(k)*abs(v) for k, v in uu.items()), arb(0)).upper()) for uu in L['drift']]
    smp = [[float(v.mid()) for v in An([Dcol(arb(q)/4, c, 1) for c in cols])] for q in range(5)]; true = [max(r[m] for r in smp) for m in range(len(cols))]
    out['drift columns, max sampled/program'] = max(t/p for t, p in zip(true, prog)); w = lambda c: 16 if c == 'tau' else 8 if c == 's' else c
    own_col = max((float(f.mid())+p/2)/w(c) for f, p, c in zip(df, prog, cols)); out['max of the columns (ii)'] = rel(P.largest(L['column']), arb(own_col))
    sm = lambda f, v: sum((f(k)*abs(v[k+n]) for k in K), arb(0)); mx = lambda p, q: p if float(p.mid()) >= float(q.mid()) else q; one = lambda k: 1
    z0, z1 = mx(sm(one, za), sm(one, zb)), mx(sm(abs, za), sm(abs, zb)); V0, V1 = sm(one, dz)/d, sm(abs, dz)/d
    for nm, y in (('zeta0', z0), ('zeta1', z1), ('V0', V0), ('V1', V1), ('S', mx(abs(na[2]), abs(nb[2]))), ('vtau', abs(dt)/d), ('vs', abs(ds)/d), ('tau_m', taum)): out[nm] = rel(L[nm], y)
    Mown = max([float((1/taum).mid())]+[float(sum((wt[r]*abs(A[r, q]) for r in range(2*N)), arb(0)).mid()) for q in range(2*N)]); out['M'] = abs(float(L['M'].mid())-Mown)/Mown
    tail = (abs(dt)/2+(1+2*z0)/(J+1))/taum; Z0 = max(own_col, float(tail.mid())); out['Z0'] = abs(Z0-float(L['Z0'].mid()))/Z0
    Y0 = max(float(x[0].mid()), float(x[1].mid()))+float(L['second'].upper())/8; out['Y0'] = abs(Y0-float(L['Y0'].mid()))/Y0; Eo = 1.25*Y0/(1-Z0); out['E'] = abs(Eo-float(L['E'].mid()))/Eo
    f = lambda v: float(v.mid()); K_ = max(.5, (f(z0)+Eo/4)/8); Zo = Z0+Mown*K_*Eo; out['Z'] = abs(Zo-f(L['Z']))/Zo
    Ro = Eo*max(f(V1)/16, 1+f(z0)+f(z1)/2+Eo/2+f(abs(dt)/d)+f(V0)+f(abs(ds)/d)*(f(z0)+Eo/4), (f(z0)*f(z1)+2*f(V0)*f(z0))/8); out['R'] = abs(Ro-f(L['R']))/Ro
    ro = ((f(x[2])+float(L['second'].upper())/2)/f(d)+Mown*Ro)/(1-Zo); out['rho'] = abs(ro-f(L['rho']))/ro; ctx.prec = 80; return out
if __name__ == '__main__':
    for i in [int(q) for q in sys.argv[1:]]:
        r = compare(i); print('cell', i); print('   relative differences:', {k: float('%.1e' % v) for k, v in r.items() if 'ampl' not in k and 'own' not in k}); print('   quotients:', {k: (round(v, 4) if not isinstance(v, bool) else v) for k, v in r.items() if 'ampl' in k or 'own' in k}, flush=True)
