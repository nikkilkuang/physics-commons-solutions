"""Exact test over F_p (p = 2^61-1) that the CHT metric is Ricci-flat: the Ricci tensor of the rational (rescaled) metric is
evaluated from 2-jets at random points (x,y,m,n,l) of F_p^5.  A nonzero numerator of total degree d would vanish at a random
point with probability <= d/p (Schwartz-Zippel), so 25 zeros exclude it beyond any reasonable doubt.  The balanced PS rings are the
special case l = 2m/(1+m^2).  A control with one wrong coefficient must fail.   Run: python3 verify_cht_ricci_modp.py"""
import random, time
from fpjets import *
t0 = time.time(); rnd = random.Random(20261227); pts = [[rnd.randrange(p) for _ in range(5)] for _ in range(25)]
assert any(ricci(metric(*pts[0], wrong=1))), "control failed"
assert all(not any(ricci(metric(*a))) for a in pts)
print("Ric(CHT) = 0 at 25 random points of F_p^5, p = 2^61-1; the control with a wrong coefficient fails as it should.  %.1f s" % (time.time()-t0))
