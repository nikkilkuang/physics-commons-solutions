"""Referee R1: exact check, at rational points, of the reduced operators (DEin and L=DEin-1/2 L_div) of radial_op.pkl, hence of (4.6),
on NON-axisymmetric harmonics, for arbitrary rational test profiles on Schwarzschild (M=1)."""
import sympy as sp, pickle, sys, time
sys.path.insert(0, 'reviews/scratch_R1')
from lin_ein import *
D = pickle.load(open('reviews/scratch_R1/radial_op.pkl', 'rb'))
t0 = time.time()
f = 1-2/r
geo = Geometry(sp.diag(f, 1/f, r**2, r**2*sp.sin(th)**2), simp=lambda e: sp.cancel(e) if e != 0 else sp.Integer(0))
sth, cth = sp.sin(th), sp.cos(th)
harm = {(1, 1): sth*sp.cos(ph), (2, 1): sth*cth*sp.cos(ph), (2, 2): sth**2*sp.sin(2*ph), (3, 2): sth**2*cth*sp.cos(2*ph), (4, 3): sth**3*cth*sp.sin(3*ph)}
prof = [1/r**2+3/r**3, 2/r-1/r**2, 1-5/r**2, 1/r**3+7/r, -2/r**2+1/r**4, 3+1/r-2/r**2, 5/r**2-1/r**3]   # A,B,I,J,G,P,Q
for (l, mm), Y in harm.items():
    L = l*(l+1)
    x2 = (th, ph)
    G2 = lambda c, i, j: {(0, 1, 1): -sth*cth, (1, 0, 1): cth/sth, (1, 1, 0): cth/sth}.get((c, i, j), 0)
    lap = sp.simplify(Y.diff(th, 2)+cth/sth*Y.diff(th)+Y.diff(ph, 2)/sth**2+L*Y); assert lap == 0
    H = sp.Matrix(2, 2, lambda i, j: Y.diff(x2[i], x2[j])-sum(G2(c, i, j)*Y.diff(x2[c]) for c in range(2)))
    star = [-Y.diff(ph)/sth, sth*Y.diff(th)]        # *dY
    Dst = sp.Matrix(2, 2, lambda i, j: sp.diff(star[j], x2[i])-sum(G2(c, i, j)*star[c] for c in range(2)))
    LS = Dst+Dst.T
    Om = sp.diag(1, sth**2)
    A, B, I, J, G, P, Q = prof
    if l == 1: G = sp.Integer(0); Q = sp.Integer(0)
    k = sp.zeros(4, 4)
    k[0, 0] = 2*A*Y*f; k[1, 1] = B*Y/f
    for i in range(2):
        k[1, 2+i] = k[2+i, 1] = I*Y.diff(x2[i])+P*star[i]
        for j in range(2): k[2+i, 2+j] = r**2*(J*Y*Om[i, j]+G*H[i, j]+Q*LS[i, j])
    E = geo.DEin(k, Ric=sp.zeros(4, 4)); EL = E-geo.lie(geo.div2(k))/2
    # evaluate at an exact point
    th0 = {sth: sp.Rational(3, 5), cth: sp.Rational(4, 5)}
    s, c, sp_, cp_ = sp.Rational(3, 5), sp.Rational(4, 5), sp.Rational(5, 13), sp.Rational(12, 13)
    r0 = sp.Rational(7, 2)
    def ev(e):
        e = sp.expand_trig(sp.sympify(e)).subs({sp.tan(th): s/c}).subs({sth: s, cth: c, sp.sin(ph): sp_, sp.cos(ph): cp_}).subs(r, r0)
        return sp.simplify(e)
    # prediction from the radial operator
    Nf, Vf, Sf = sp.sqrt(f), 1/sp.sqrt(f), r
    jets = lambda F: [F.diff(r, q) if q else F for q in range(4)]
    sub = dict(zip(D['syms'], [z.subs(r, r0) for z in jets(Nf)+jets(Vf)+jets(Sf)]))
    a = [2*A, B, I*sp.sqrt(f)/r, J, G, P*sp.sqrt(f)/r, Q]
    ok = {}
    for which, EE in (('DEin', E), ('L', EL)):
        M = [m.subs(D['ell'], L).subs(sub) for m in D[which]]
        b = sum((M[q]*sp.Matrix([sp.sympify(z).diff(r, q).subs(r, r0) if q else sp.sympify(z).subs(r, r0) for z in a]) for q in range(3)), sp.zeros(7, 1))
        f0 = f.subs(r, r0)
        pred = sp.zeros(4, 4)
        Yv, dY, st = ev(Y), [ev(Y.diff(z)) for z in x2], [ev(z) for z in star]
        pred[0, 0] = f0*b[0]*Yv; pred[1, 1] = b[1]*Yv/f0
        for i in range(2):
            pred[1, 2+i] = pred[2+i, 1] = r0/sp.sqrt(f0)*(b[2]*dY[i]+b[5]*st[i])
            for j in range(2):
                pred[2+i, 2+j] = r0**2*(b[3]*Yv*ev(Om[i, j])+b[4]*ev(H[i, j])+(b[6]*ev(LS[i, j]) if l > 1 else 0))
        dif = [sp.simplify(ev(EE[i, j])-pred[i, j]) for i in range(4) for j in range(i, 4)]
        ok[which] = all(z == 0 for z in dif)
        if not ok[which]: print(dif)
    print((l, mm), 'all 10 components agree exactly:', ok, 'time %.0f' % (time.time()-t0), flush=True)
