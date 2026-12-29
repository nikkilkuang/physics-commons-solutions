"""Test of the verifier against independently computed solutions.  For random (p,xi) in the parameter cube the ORIGINAL first-order system (k1,k2,k3,Y,f1,f2,e1,e2,u,w,Z as functions of
the proper distance s) is integrated with 60-digit Taylor steps from the axis; at every grid point of the certificate the true values are compared with the enclosures polynomial +- bound.
usage: cap_test.py finite q=8/5 a=5 ah=.15 n=4 | large q=8/5 cell=83,86 n=3 [x1=.96 xM=29 r=3e-8]"""
import sys, os, random
from fractions import Fraction as Fr
import cap_hp as hp
from cap_cand import *
from cap_verify import *
def rhs_s(s, v, q):
    k1, k2, k3, Y, f1, f2, e1, e2, u, w, Z = v; K = k1+k2+k3; ff = f1*f1+f2*f2; uu = u*u; E1 = (1+q*q*uu)*(ff*Y); E2 = e1*e1+e2*e2; B = w*(w*Y); k23 = k2+k3
    return (3-Y+E1+E2+B-K*k1, 3-Y+E1-E2-B-K*k2, 3-E1-E2+B-K*k3, -2*(k2*Y), e1-k1*f1, e2-k1*f2, q*q*(uu*(Y*f1))+q*(u*(Y*f2))-k23*e1, q*q*(uu*(Y*f2))-q*(u*(Y*f1))-k23*e2, w, (k2-k1-k3)*w-q*q*(u*ff), 2*((k3-k2)*Z))
def ev(v, p, xi):
    W = Dom.W; r = arb(0)
    for i, c in enumerate(v.c):
        if c is None: continue
        t = arb(0)
        for x in reversed(c.coeffs()[:W]): t = t*p+arb(x)*ULP
        r += t*(1 if i == 0 else xi[i-1])
    return r
def advance(v, s, s1, q, N=44):
    """Taylor steps of the original system from s to s1; step <= .25*s (regular singular point at s=0) and <= .1"""
    while s < s1:
        h = min(float(s)*.2, .06); h = arb(h) if s+arb(h) < s1 else s1-s; c = hp.step(v, s, -h, q, N, rhs_s); v = [hp.mid(sum(x, acb(0))) for x in c]; s = (s+h).mid() if s+h < s1 else s1
    return v
def original(v, y, d, sh):
    """region-C variables (Yh,phi1,phi2,e1,e2,u,w,Z,kap,tau) at y from the original ones; d=delta (1 for finite a)"""
    k1, k2, k3, Y, f1, f2, e1, e2, u, w, Z = [x.real for x in v]; Yh = Y/(y*y*d*d); return [Yh, f1/y, f2/y, e1/y**2, e2/y**2, u*d, w*d/y, Z, (k1+k2+k3-3)/y**2, ((k3-1)/y**2-d*d*Yh/2)/y]
if __name__ == "__main__":
    o = dict(z.split('=', 1) for z in sys.argv[2:]); q = Fr(o['q']); qq = (q.numerator, q.denominator); n = int(o.get('n', 4)); random.seed(int(o.get('seed', 1))); ctx.prec = 260; qa = arb(q.numerator)/q.denominator; worst = [0.0]*10; bad = 0; tot = 0; tr = []
    ctx.prec = SB+20; set_degrees(40, 15, 20, 8)
    if sys.argv[1] == 'finite':
        A = float(o['a']); ah = float(o['ah']); r = 1e-12; s0 = .125 if A < 4 else (1/16 if A < 12 else (1/32 if A < 24 else 1/64)); cd, X, err = candidate(A, ah, qq, guess_from(np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cap_start_q%g.txt' % float(q)))), r, s0=s0, prec=SB); print("verify:", verify(A, ah, qq, cd, r, trace=tr)); par = [cand([c if c is None else c[:1] for c in cd['A'][i]]) for i in (9, 6, 8)]
    else:
        n0, n1 = map(int, o['cell'].split(',')); xM = float(o.get('xM', 29)); rb = float(o.get('r', 3e-8)); dc, dh = (n0+n1)/8192, (n1-n0)/8192; x1 = int(min(float(o.get('x1', .96))*4096/n1, xM+28)*64)/64; cd, X, err = candidate_la(dc, dh, qq, lambda d: guess_la(float(q), d, xM), rb, xM, x1, n0=max(6, int((x1-xM)/1.2)), prec=SB)
        print("verify:", verify_la(dc, dh, qq, cd, rb, trace=tr)); par = [cand(c) for c in cd['par'][:2]]+[cand(cd['c0'])]; tab = np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cap_start_q%g.txt' % float(q)))
    ctx.prec = 260
    for k in range(n):
        corner = k % 2 == 0; rr = (lambda: arb(random.choice([-1, 1]))) if corner else (lambda: arb(random.uniform(-1, 1))); p = rr(); xi = [rr() for _ in range(3)]
        def axis_start(Xt, s0): sa = arb(s0); t0 = sa*sa; K1, K2, K3, e1, e2, w, f1, f2, u, Y, Z = [hp.mid(sum((c*t0**m for m, c in enumerate(x)), acb(0))) for x in hp.axis(Xt, qa, 60)]; return sa, [sa*K1, sa*K2, 1/sa+sa*K3, Y, f1, f2, sa*e1, sa*e2, u, sa*w, t0*Z]
        if sys.argv[1] == 'finite': s, v = axis_start([acb(ev(x, p, xi).mid()) for x in par], s0); d = y0 = arb(1); sr = s
        else:
            # axis data with 1/sqrt(Y_c)=b0, u_c=U/delta and f_c such that |phi|/|1-w| at x=xM equals c0; global U(1) rotation such that phi/(1-w)>0
            d = arb(dc)+arb(dh)*p; b0, U, c0 = [ev(x, p, xi).mid() for x in par]; aa = 1/float(d); fc = arb(np.exp(np.interp(aa, tab[:, 3], tab[:, 2])+max(0, aa-tab[-1, 3])*(tab[-1, 2]-tab[-3, 2])/(tab[-1, 3]-tab[-3, 3]))); y0 = arb(xM)
            for it in range(6):
                s, v = axis_start([acb((1/(b0*b0)).mid()), acb(fc.mid()), acb((U/d).mid())], 1/64); zM = d*y0
                while v[3].real.sqrt() > zM*arb(1.08): v = advance(v, s, s+arb(1)/32, qa); s = s+arb(1)/32
                for _ in range(9): h = ((v[3].real.sqrt()-zM)/(v[1].real*zM)).mid(); c = hp.step(v, s, -h, qa, 44, rhs_s); v = [hp.mid(sum(x, acb(0))) for x in c]; s = s+h
                f = v[4]+acb(0, 1)*v[5]; e_ = v[6]+acb(0, 1)*v[7]; u = v[8]; nu = (qa*qa*u*u-acb(0, 1)*qa*u).sqrt(); t = e_/f/(nu*zM); w_ = (t-1)/(t+1); cx = f/y0/(1-w_); rat = (c0/abs(cx)).mid(); fc = (fc*rat).mid()
                if abs(rat-1) < arb(1e-45): break
            ph = (abs(cx)/cx); f, e_ = f*ph, e_*ph; v = [v[0], v[1], v[2], v[3], acb(f.real.mid()), acb(f.imag.mid()), acb(e_.real.mid()), acb(e_.imag.mid())]+v[8:]; sr = s
        for (y, vb, e) in tr:
            if y == 0: continue
            s1 = (sr-(arb(y)/y0).log()).mid(); v = advance(v, s, s1, qa) if s1 > s else v; s = max(s, s1) if s1 > s else s; true = original(v, y0*(sr-s1).exp(), d, None)
            for i in range(10):
                dif = abs(true[i]-ev(vb[i], p, xi)); tot += 1; rat = float(dif.mid())/max(float(e[i])+float(vb[i].e), 1e-60); worst[i] = max(worst[i], rat); bad += rat > 1
        print("sample %d (%s): largest |true-polynomial|/bound so far, per component:" % (k, "corner" if corner else "interior"), " ".join("%.1e" % x for x in worst), "| violations %d of %d" % (bad, tot), flush=True)
