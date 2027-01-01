"""T5: (d).  Base point t0=-1/2+r0.  For each k: go through U_+ to t*_{k,i}, once around t*_{k,i}, back the same way.
   Result: the real zero f_n(t0) at which f_0 arrives.  Different k -> different n -> infinitely many branches.
   T6: circles of Remark 2.3: number of turns that restore f_0, for several r (f_+(-1/2-r) real / not real)."""
import sys, math, cmath, time
from fast import follow, arc, seg, f0_real, real_zeros, Lost, H
BP = {7: (-0.60168689216305, -0.59737226623645), 8: (-0.59337750907742, -0.59113240292326), 9: (-0.58602691243484, -0.58492673992774),
      10: (-0.57963306459589, -0.57910591516251), 11: (-0.57406121173335, -0.57381087188074), 12: (-0.56917728707068, -0.56905877895782),
      13: (-0.56486867841088, -0.56481260806100), 14: (-0.56104404929457, -0.56101750119481), 15: (-0.55762952104618, -0.55761693428392),
      16: (-0.55456496454418, -0.55455898732893)}
ALL = [b for pr in BP.values() for b in pr] + [-0.6032033730]
which = sys.argv[1] if len(sys.argv) > 1 else 'all'
T0 = time.time()
if which in ('all', 'd'):
    r0 = 0.05; t0 = -0.5 + r0
    zs = real_zeros(t0, 20.0)
    print('real zeros at t0=%.3f:' % t0, ['%.4f' % z for z in zs])
    s0 = f0_real(t0)
    reached = {}
    for k, pair in BP.items():
        if k > 15: continue
        for i, ts in enumerate(pair):
            gap = pair[1] - pair[0]
            r = -0.5 - ts
            eta = gap/6
            ang = math.pi - math.asin(min(0.9, 4*gap/r))
            a = arc(-0.5, r, 0, ang)
            pts = [seg(complex(t0), complex(-0.5 + r)), a, seg(a(1.0), complex(ts, eta))]
            s = complex(s0)
            for p in pts: s = follow(p, s, bps=ALL)
            s = follow(arc(ts, eta, math.pi/2, math.pi/2 + 2*math.pi), s, bps=ALL)
            for p in reversed(pts): s = follow(lambda x, p=p: p(1.0 - x), s, bps=ALL)
            n = min(range(len(zs)), key=lambda j: abs(zs[j] - s))
            reached[(k, i+1)] = n
            print(f"  loop around t*_{k},{i+1}: f_0 -> {s.real:.8f}{s.imag:+.1e}i = f_{n}(t0) (dist {abs(zs[n]-s):.1e})", flush=True)
    print('  distinct branches at t0 reached with one loop each:', sorted(set(reached.values())), f'[{time.time()-T0:.1f}s]')
if which in ('all', 'c'):
    T0 = time.time()
    tests = []
    for k in (8, 9, 10, 11, 12, 13):
        a, b = BP[k]; c = BP[k+1][0]
        tests.append((k, 'between the pair', -0.5 - 0.5*(a+b)))
        tests.append((k, 'between pairs k,k+1', -0.5 - 0.5*(b+c)))
    for k, what, r in tests:
        s0 = complex(f0_real(-0.5 + r)); s = s0
        a_ = follow(arc(-0.5, r, 0, math.pi), s, bps=ALL)
        turns = 0; vals = []
        for n in range(1, 5):
            s = follow(arc(-0.5, r, 0, 2*math.pi), s, bps=ALL)
            vals.append(s)
            if abs(s - s0) < 1e-7: turns = n; break
        print(f"  r={r:.9f} (k={k}, {what}): f_+(-1/2-r)={a_.real:.6f}{a_.imag:+.2e}i; turns to restore f_0: {turns}; values after each turn: {[f'{v.real:.6f}{v.imag:+.0e}i' for v in vals]}", flush=True)
    print(f'[{time.time()-T0:.1f}s]')
