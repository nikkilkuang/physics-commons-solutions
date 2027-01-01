"""T10: [GJ, Sec. 7.2] call [1/2,1] a "natural boundary" of f_1 (the zero is "stuck at infinity").  Test: continue f_1 from a real
 t<1/2 around t=1/2 (half circle, above or below) to a real t in (1/2,1) and then along the real axis inside (1/2,1)."""
import mpmath as mp
from t07_core import E, follow
mp.mp.dps = 20
for r in (mp.mpf('0.17'), mp.mpf('0.12'), mp.mpf('0.0871')):
    t0 = mp.mpf(1)/2 - r
    s0 = mp.findroot(lambda S: E(S, t0)[0], -1/(4*mp.pi*r**2))
    for sg in (1, -1):
        s1 = follow(lambda x: mp.mpf(1)/2 + r*mp.expjpi(sg*(1 - x)), s0)
        a = follow(lambda x: mp.mpf(1)/2 + r + ((mp.mpf('0.52')) - (mp.mpf(1)/2 + r))*x, s1)
        b = follow(lambda x: mp.mpf(1)/2 + r + ((mp.mpf('0.97')) - (mp.mpf(1)/2 + r))*x, s1)
        print(f"r={mp.nstr(r,4)} side={'upper' if sg>0 else 'lower'}: f_1({mp.nstr(t0,4)})={mp.nstr(s0,7)} -> f_1({mp.nstr(mp.mpf(1)/2+r,4)})={mp.nstr(mp.chop(s1,1e-12),9)}; along the real axis: at 0.52: {mp.nstr(mp.chop(a,1e-12),9)}, at 0.97: {mp.nstr(mp.chop(b,1e-12),9)}", flush=True)
