"""AdS side (u>0): saddle content of the two DHL contours C_R, C_L (start at n=0 from -i, pass n_p on the right/left, end at +i oo).
kappa is given a tiny phase of either sign to step off the Stokes line that is always present for real black holes on the imaginary axis."""
import numpy as np
from pl import *
class Rot(Model):                                     # F -> e^{i d} F (phase of 1/G)
    def __init__(self, u, b, d): super().__init__(u, b); self.ph = np.exp(1j*d)
    def F(self, n): return self.ph*super().F(n)
    def dF(self, n): return self.ph*super().dF(n)
print(' u    b   | r_+/l : (C_R,C_L) for phase +2e-3 ; for phase -2e-3   (thimble orientation arbitrary, so only |coefficient| and equal/opposite signs matter)')
for u in (3., 10., 100.):
    for b in (1.0, 2.5, 5.0):
        CR, CL = dhl_contours(u, b, 0.0); o = {}
        for d in (2e-3, -2e-3):
            m = Rot(u, b, d)
            for s in m.saddles:
                t = thimbles(m, s); r = m.horizon(s)*np.sqrt(u); key = min(o, key=lambda k: abs(k-r)) if o and min(abs(k-r) for k in o) < 1e-6*max(1, abs(r)) else r
                o.setdefault(key, []).append((intersect(CR, t['K']), intersect(CL, t['K'])))
        F0 = Model(u, b)
        print('%4g %4g  | ' % (u, b) + ' ; '.join('%.3f%+.3fi: %s %s' % (r.real, r.imag, *v) for r, v in sorted(o.items(), key=lambda x: (abs(x[0])))), flush=True)
