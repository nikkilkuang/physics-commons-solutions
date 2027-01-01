"""Threshold of Lemma 8.  At z=iX, X=T^.55/2, real t: |u_3 b| = X |Gamma(t/2+iX)/Gamma(t/2)| |b/Gamma(1+iX)| ~ X exp(-X^2/T) (sharp); the text uses X exp(-X^2/(2T)) on the arc.
Lemma 8 needs this <= exp(-T^.09)."""
import mpmath as mp
mp.mp.dps = 30
for c, name in ((4, 'sharp size X e^{-X^2/T}'), (8, 'estimate in the text X e^{-X^2/2T}')):
    f = lambda L: mp.e**(L/10)/c-mp.e**(mp.mpf(9)*L/100)-(mp.mpf('0.55')*L-mp.log(2)); L0 = 100*mp.log(c); L = mp.findroot(f, (L0, L0+mp.mpf('.2')), solver='anderson'); print('%s: needs T >= %s  (%d^100 = %s)' % (name, mp.nstr(mp.e**L, 5), c, mp.nstr(mp.mpf(c)**100, 5)))
import sys; sys.argv = ['x', 'none', '1e4']
exec(open('pie_lem8.py').read().split("mode, T =")[0])
for T in (1e3, 1e4, 1e5, 1e6):
    ctx.prec = 3000; X = .5*T**.55; z = acb(0, X); t = acb(T); print('T=%.0e: log|u_3 b| at z=iX: %.4f;  log X - X^2/T = %.4f' % (T, logu(3, z, t)+logabs_b(z, t), math.log(X)-X*X/T))
