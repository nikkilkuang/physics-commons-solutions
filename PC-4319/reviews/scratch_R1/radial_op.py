"""Referee R1.  Mode reduction of   L k = DEin(k) - 1/2 L_{div k} g + c0 k
on a general static spherical background  g = N(r)^2 dtau^2 + V(r)^2 dr^2 + S(r)^2 dOmega^2.
Basis (no smoothness built in):
 even: k_tt = N^2 a1 Y, k_rr = V^2 a2 Y, k_r. = V S a3 dY, k_ang = S^2 (a4 Y Om + a5 Hess Y)
 odd : k_r. = V S a6 *dY, k_ang = S^2 a7 L_{*dY}Om
The result of L is expanded in the same basis.  Output: python file with lambdified coefficient matrices
(M2, M1, M0) as functions of (N,N1,N2,V,V1,V2,S,S1,S2,L).
The theta dependence is removed by evaluating at a rational point of the circle; two different points are used as a check.
"""
import sympy as sp, sys, time, pickle
sys.path.insert(0, 'reviews/scratch_R1')
from lin_ein import *
t0 = time.time()
L = sp.Symbol('L')
N, V, S = [sp.Function(n)(r) for n in 'NVS']
g = sp.diag(N**2, V**2, S**2, S**2*sp.sin(th)**2)
geo = Geometry(g, simp=lambda e: sp.cancel(sp.expand(e)) if e != 0 else sp.Integer(0))
Y = sp.Function('Y')(th)
sth, cth = sp.sin(th), sp.cos(th)
Yp = Y.diff(th)
a = [sp.Function('a%d' % i)(r) for i in range(1, 8)]
Om = sp.diag(1, sth**2)
HY = sp.diag(Y.diff(th, 2), sth*cth*Yp)
sdY = sth*Yp
Ls12 = sth*Y.diff(th, 2) - cth*Yp       # (L_{*dY}Om)_{theta phi} = d_theta w_phi - 2 cot w_phi , w_phi = sin Y'
k = sp.zeros(4, 4)
k[0, 0] = N**2*a[0]*Y
k[1, 1] = V**2*a[1]*Y
k[1, 2] = k[2, 1] = V*S*a[2]*Yp
k[1, 3] = k[3, 1] = V*S*a[5]*sdY
k[2, 2] = S**2*(a[3]*Y + a[4]*HY[0, 0])
k[3, 3] = S**2*(a[3]*Y*sth**2 + a[4]*HY[1, 1])
k[2, 3] = k[3, 2] = S**2*a[6]*Ls12
# zonal harmonic ODE
y0, y1, s, c = sp.symbols('y0 y1 s c')
Y2 = -cth/sth*Yp - L*Y
Y3 = Y2.diff(th).subs(Y.diff(th, 2), Y2)
Y4 = Y3.diff(th).subs(Y.diff(th, 2), Y2)
def thred(e):
    e = e.subs(Y.diff(th, 4), Y4).subs(Y.diff(th, 3), Y3).subs(Y.diff(th, 2), Y2)
    e = e.subs(Yp, y1).subs(Y, y0).subs(sp.cot(th), c/s).subs(sp.tan(th), s/c).subs(sth, s).subs(cth, c)
    return e
DE = geo.DEin(k)
print('DEin done', time.time()-t0, flush=True)
w = geo.div2(k)
Lw = geo.lie(w)
print('gauge term done', time.time()-t0, flush=True)
def run(DEpart, Lpart, tag):
    E = DEpart - Lpart/2
    pts = [(sp.Rational(3, 5), sp.Rational(4, 5), sp.Rational(7, 3), sp.Rational(-2, 5)), (sp.Rational(5, 13), sp.Rational(-12, 13), sp.Rational(1, 7), sp.Rational(9, 4))]
    res = []
    for (s0, c0, Y0, Y1) in pts:
        sub = {s: s0, c: c0, y0: Y0, y1: Y1}
        Y2v = -c0/s0*Y1 - L*Y0
        def ev(e): return thred(e).subs(sub)
        b1 = ev(E[0, 0])/(N**2*Y0)
        b2 = ev(E[1, 1])/(V**2*Y0)
        b3 = ev(E[1, 2])/(V*S*Y1)
        b6 = ev(E[1, 3])/(V*S*s0*Y1)
        # angular: E_thth/S^2 = b4 Y + b5 Y'' ; E_phph/(S^2 sin^2) = b4 Y + b5 cot Y'
        e22 = ev(E[2, 2])/S**2; e33 = ev(E[3, 3])/(S**2*s0**2)
        b5 = (e22 - e33)/(Y2v - c0/s0*Y1)
        b4 = (e33 - b5*c0/s0*Y1)/Y0
        b7 = ev(E[2, 3])/S**2/(s0*Y2v - c0*Y1)
        res.append([b1, b2, b3, b4, b5, b6, b7])
    # symbols for background jets
    names = 'N0 N1 N2 N3 V0 V1 V2 V3 S0 S1 S2 S3'.split()
    sy = dict((n, sp.Symbol(n)) for n in names)
    rep = []
    for F, nm in ((N, 'N'), (V, 'V'), (S, 'S')):
        for q in (3, 2, 1):
            rep.append((F.diff(r, q), sy[nm+str(q)]))
        rep.append((F, sy[nm+'0']))
    asym = [[sp.Symbol('A%d_%d' % (i+1, q)) for q in range(4)] for i in range(7)]
    arep = []
    for i in range(7):
        for q in (3, 2, 1):
            arep.append((a[i].diff(r, q), asym[i][q]))
        arep.append((a[i], asym[i][0]))
    mats = []
    for R in res:
        MM = [sp.zeros(7, 7) for _ in range(3)]
        for i, e in enumerate(R):
            e = e.subs(arep).subs(rep)
            for j in range(7):
                for q in range(3):
                    MM[q][i, j] = sp.cancel(sp.diff(e, asym[j][q]))
                assert sp.cancel(sp.diff(e, asym[j][3])) == 0
        mats.append(MM)
        print(tag, 'point done', time.time()-t0, flush=True)
    for q in range(3):
        dif = (mats[0][q]-mats[1][q]).applyfunc(sp.cancel)
        assert dif == sp.zeros(7, 7), (q, dif)
    print(tag, 'theta-independence of the reduced operator confirmed', time.time()-t0, flush=True)
    return mats[0], [sy[n] for n in names]
MM, syms = run(DE, Lw, 'L')
for q in range(3):
    # parity decoupling
    assert MM[q][:5, 5:] == sp.zeros(5, 2) and MM[q][5:, :5] == sp.zeros(2, 5)
print('parity decoupling confirmed')
MG, _ = run(DE, sp.zeros(4, 4), 'DEin')
pickle.dump(dict(L=MM, DEin=MG, syms=syms, ell=L), open('reviews/scratch_R1/radial_op.pkl', 'wb'))
print('principal part M2 (N0=V0=S0=1):'); print(MM[2].subs({x: 1 for x in syms}))
print('time', time.time()-t0)
