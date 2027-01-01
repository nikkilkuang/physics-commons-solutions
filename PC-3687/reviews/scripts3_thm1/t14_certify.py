"""T14: ball-arithmetic certificate (Krawczyk test, flint/Arb) that near the points found in T3 there is exactly one real solution
 (s*,t*) of N_I = dN_I/ds = 0, and that N_ss != 0, N_t != 0 there (so t* is a square-root branch point of two real zeros, and by
 Step 1 - only one zero with Im s>0 - one of the two local branches is f_+).
 The series of nz.py is truncated at n=nmax; the tail is bounded rigorously: on the polydisc |ds|,|dt|<=0.1 around the box
 |T_{n+1}/T_n| <= q<1/2 for n>=nmax, so |tail| <= 2|T_nmax|, and by Cauchy its derivatives of order <=2 are <= 2|T_nmax|*2/0.05^2."""
import sys
from flint import acb, arb, acb_series, ctx
import nz
from nz import nmax_for
from t03_branch import branch
half = arb(1)/2

def ball(m, r): return arb(m, r)

def tail_bound(a, b, c, nmax):
    """a,b,c acb balls (enlarged): bound for |sum_{n>nmax} (a)_n(b)_n/(n!4^n Gamma(c+n))|"""
    # ratio T_{n+1}/T_n = (a+n)(b+n)/(4(n+1)(c+n)), n>=nmax
    n = nmax
    A = abs(a).upper(); B = abs(b).upper(); C = abs(c).upper()
    assert C < n
    q = (1 + A/n)*(1 + B/n)/(4*(1 - C/n))
    assert q < 0.5, q
    # T_nmax with balls: product form in absolute values
    logt = arb(0)
    t = arb(1)
    for j in range(n):
        t = t*(abs(a + j).upper())*(abs(b + j).upper())/(4*(j + 1))
        t = t.upper() if hasattr(t, 'upper') else t
    g = abs((c + n).rgamma()).upper()
    return (2*t*g).upper()

def jets_rig(s, t):
    """enclosures of N_I and its derivatives up to order 2 on the ball box (s,t)"""
    nmax = nmax_for(complex(s))
    j = nz.jets(lambda x, y: nz.NI(x, y, nmax), s, t)
    e = arb(0, 0.1)
    S = s + acb(e, e); T = t + acb(e, e)
    tA = tail_bound(-S, -T, 1 - S - T, nmax); tB = tail_bound(1 - S, 1 - T, 2 - S - T, nmax)
    pref = abs((S + half)*(T + half) + 1).upper()
    eps = (pref*tA + tB).upper()
    pad = (eps*2/arb('0.0025')).upper()
    P = arb(0, 1)*pad
    return [x + acb(P, P) for x in j], eps

def certify(k):
    res, *_ = branch(k)
    ctx.prec = 200 + 8*k
    out = []
    gap = abs(res[1][1] - res[0][1])
    for (ss, ts, *_r) in res:
        # scale factor: pi/Gamma(w0), constant
        w0 = (ss + ts).mid()
        sc = arb.pi()*w0.rgamma()
        rs = (gap.sqrt()*arb(10)**(-6)).upper(); rt = (gap*arb(10)**(-6)).upper()
        # box
        s_box = acb(ss + arb(0, 1)*rs); t_box = acb(ts + arb(0, 1)*rt)
        jb, eps = jets_rig(s_box, t_box)
        jm, _ = jets_rig(acb(ss), acb(ts))
        jb = [(x*sc).real for x in jb]; jm = [(x*sc).real for x in jm]
        # Phi=(N,N_s), J=[[N_s,N_t],[N_ss,N_st]]
        J = [[jb[1], jb[2]], [jb[3], jb[4]]]
        Jm = [[jm[1].mid(), jm[2].mid()], [jm[3].mid(), jm[4].mid()]]
        det = Jm[0][0]*Jm[1][1] - Jm[0][1]*Jm[1][0]
        Y = [[(Jm[1][1]/det).mid(), (-Jm[0][1]/det).mid()], [(-Jm[1][0]/det).mid(), (Jm[0][0]/det).mid()]]
        D = [arb(0, 1)*rs, arb(0, 1)*rt]
        Phi = [jm[0], jm[1]]
        K = []
        for i in range(2):
            v = -(Y[i][0]*Phi[0] + Y[i][1]*Phi[1])
            for l in range(2):
                m = (1 if i == l else 0) - (Y[i][0]*J[0][l] + Y[i][1]*J[1][l])
                v = v + m*D[l]
            K.append(v)
        inside = bool(abs(K[0]) < rs) and bool(abs(K[1]) < rt)
        nz_ = (not jb[3].contains(0)) and (not jb[2].contains(0))
        out.append((inside, nz_, float(ts), float(ss), float(rs), float(rt), float(eps*sc)))
    # the two boxes are disjoint
    dis = bool(abs(res[1][1] - res[0][1]) > 2*rt)
    return out, dis
if __name__ == '__main__':
    ks = [int(x) for x in sys.argv[1:]] or [7, 8, 9, 10, 12, 14, 16, 18, 20, 24, 28]
    for k in ks:
        out, dis = certify(k)
        for o in out:
            print(f"k={k}: unique real double zero in box: {o[0]}, N_ss!=0 and N_t!=0 on the box: {o[1]};  t*={o[2]:.13f} s*={o[3]:.10f}  box radii s:{o[4]:.1e} t:{o[5]:.1e}  tail bound {o[6]:.0e}", flush=True)
        print(f"      boxes disjoint: {dis}")
