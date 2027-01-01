"""T12: boundary values of f_+ on the real segment (-1,-1/2): where are they real?  (follow half circles |tau|=r to angle pi)
   Compare with the list of branch points: real exactly on (t*_6, t*_{7,1}), (t*_{7,2}, t*_{8,1}), ...; complex elsewhere."""
import math, cmath
from fast import follow, arc, f0_real, Lost
B = [-0.6032033730, -0.60168689216305, -0.59737226623645, -0.59337750907742, -0.59113240292326, -0.58602691243484, -0.58492673992774,
     -0.57963306459589, -0.57910591516251, -0.57406121173335, -0.57381087188074]
def fplus(r):
    s0 = complex(f0_real(-0.5 + r))
    return follow(arc(-0.5, r, 0, math.pi), s0, bps=B, q=0.2)
rs = [0.49, 0.47, 0.44, 0.41, 0.38, 0.35, 0.32, 0.29, 0.26, 0.23, 0.2, 0.18, 0.16, 0.145, 0.13, 0.12, 0.112, 0.107, 0.1045, 0.1034, 0.1030, 0.1025, 0.1019, 0.1012, 0.0995, 0.0978,
      0.0965, 0.095, 0.0937, 0.0930, 0.0920, 0.0914, 0.0908, 0.0885, 0.0862, 0.0855, 0.0847, 0.0820]
bad = 0
for r in rs:
    s = fplus(r); t = -0.5 - r
    nleft = sum(1 for b in B if b < t)      # number of branch points left of t
    expect_real = (nleft % 2 == 1)
    is_real = abs(s.imag) < 1e-9
    bad += (is_real != expect_real)
    print(f"t={t:.4f}: f_+ = {s.real:9.5f} {s.imag:+.2e}i  {'real' if is_real else 'complex'}  (expected {'real' if expect_real else 'complex'})")
print('mismatches:', bad)
