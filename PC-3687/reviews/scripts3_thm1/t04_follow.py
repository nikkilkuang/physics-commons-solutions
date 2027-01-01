"""T4: f_0 is followed from t0=-1/2+r inside U_+ to a point next to the branch points found in T3.
   checks: Im s>0 on the way; arrival at s*; local square-root law; one turn around t* exchanges two zeros, two restore;
   f_+(hat t_k) = hat s_k real.   (double precision path following, refinement with 160+6k bit Newton)"""
import sys, math, cmath, time
from flint import acb, arb, ctx
import nz
from nz import NI, jets
import track
from fast import follow, arc, seg, f0_real, Lost
from t03_branch import branch, that
def refine(s, t):
    return track.newton(NI, acb(s.real, s.imag) if isinstance(s, complex) else s, t)[0]
for k in [int(x) for x in sys.argv[1:]] or [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20]:
    T0 = time.time()
    res, r_, s_, t_ = branch(k)
    ctx.prec = 160 + 6*k
    line = f"k={k}:"
    gap = float(res[1][1] - res[0][1])
    for i, (ss, ts, c, *_ ) in enumerate(res):
        r = -float(ts) - 0.5
        s0 = f0_real(-0.5 + r)
        mi = [1e9]
        def rec(t, s): mi[0] = min(mi[0], s.imag/t.imag if t.imag > 0 else 1e9)
        eta = gap/50
        # half circle down to height 4*gap, then segment to ts + i eta
        ang = math.pi - math.asin(min(0.9, 4*gap/r))
        p1 = arc(-0.5, r, 0, ang)
        s1 = follow(p1, complex(s0), rec=rec)
        s2 = follow(seg(p1(1.0), complex(float(ts), eta)), s1, rec=rec)
        # high precision from here
        E = arb(eta)
        base = acb(ts, E)
        s2 = refine(s2, base)
        pred = (acb(0, 1)*E*c).sqrt()
        if pred.imag < 0: pred = -pred
        err = abs(s2 - ss - pred)/abs(pred)
        pi = arb.pi()
        circ = track.arc(ts, E, pi/2, pi/2 + 2*pi)
        s3 = track.follow(circ, s2, frac=0.2, h0=0.05)
        s4 = track.follow(circ, s3, frac=0.2, h0=0.05)
        line += (f"\n   #{i+1} t*={float(ts):.12f}: |f_+(t*+i eta)-s*|={float(abs(s2-ss)):.2e}, sqrt law rel.err {float(err):.0e}, min(Im s/Im t) on the way {mi[0]:.2f},"
                 f" 1 turn: moves {float(abs(s3-s2)):.2e} (2|s-s*|={2*float(abs(pred)):.2e}), 2 turns: {float(abs(s4-s2)):.0e}")
    th = float(that(k)); r = -th
    s0 = f0_real(-0.5 + r)
    try:
        s1 = follow(arc(-0.5, r, 0, math.pi), complex(s0))
        S = k + 1 - th
        line += f"\n   f_+(hat t_{k}) = {s1.real:.8f}{s1.imag:+.1e}i,  S={S:.6f}, f_+-S={s1.real-S:+.5f}"
    except Lost as e: line += '\n   hat t: ' + repr(e)
    print(line, f" [{time.time()-T0:.1f}s]", flush=True)
