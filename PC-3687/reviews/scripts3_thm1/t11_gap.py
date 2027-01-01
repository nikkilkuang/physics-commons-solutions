"""T11: size of the pole of G at sigma_k and distance of the two branch points of the k-th passage.
 my asymptotics (from the n>=k terms of the series in the proof of (2.4), t=-1/2):  r_k = (9/pi) k 4^{-k}(1+O(1/k)),
 gap_k = 4 sqrt(r_k |tau|^3)(1+o(1)) = (12/sqrt(pi)) 2^{-k}/k (1+O(1/k)).   sigma_k - (k-t) = -(3/(2 pi)) k 4^{-k}(1+..)."""
import math
from flint import acb, arb, ctx
from nz import NA, NB, NI, jets, mid
from t03_branch import branch, newton_s
for k in (20, 40, 80, 160, 320):
    ctx.prec = 200 + 6*k
    t = arb(-1)/2
    s = newton_s(NA, acb(k) - t, acb(t))
    a = jets(NA, s, acb(t)); b = NB(s, acb(t))
    r = (-b/a[1]).real
    d = (s.real - (k - t))
    print(f"k={k}: r_k 4^k/k = {float(r*arb(4)**k/k):.5f} (9/pi={9/math.pi:.5f});  (sigma_k-k+t) 4^k/k = {float(d*arb(4)**k/k):.5f} (-3/(2pi)={-3/(2*math.pi):.5f})", flush=True)
for k in (20, 40, 60, 80):
    res, r, s, t = branch(k)
    gap = res[1][1] - res[0][1]
    print(f"k={k}: gap*2^k*k = {float(gap*arb(2)**k*k):.4f}  (12/sqrt(pi)={12/math.sqrt(math.pi):.4f}), gap*2^k={float(gap*arb(2)**k):.4f}", flush=True)
