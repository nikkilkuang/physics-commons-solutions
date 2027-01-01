"""T9: tau*f_+(t) -> -1 uniformly on the closed half disc U_+ (the divergence of f_0 at -1/2 is of the form (t+1/2)^{-1},
   and (t+1/2) f_0 is bounded there).  max |tau f_+ + 1| on half circles |tau| = r (including the end point on the cut)."""
import math, cmath
from fast import follow, arc, f0_real
for r in (0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625):
    m = [0, 0]
    def rec(t, s):
        v = abs((t + 0.5)*s + 1)
        if v > m[0]: m[0] = v; m[1] = cmath.phase(t + 0.5)
    s0 = f0_real(-0.5 + r)
    rec(-0.5 + r, s0)
    s = follow(arc(-0.5, r, 0, math.pi*(1 - 1e-6)), complex(s0), rec=rec)
    print(f"r={r}: max|tau f_+ + 1| = {m[0]:.5f} (at arg tau={m[1]:.3f}), /r = {m[0]/r:.3f};  f_+ at the end: {s:.6f}, 1/r={1/r:.1f}")
