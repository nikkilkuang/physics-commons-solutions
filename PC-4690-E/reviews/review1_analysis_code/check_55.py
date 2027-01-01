import numpy as np
from dde import *
for a in [3., 4., 5., 6., 7., 8., 9.]:
    x, P, z, e = orbit(a, M=60, iters=30); xp = lambda s: x(np.where(np.asarray(s) < -a, np.asarray(s)+P, s))
    s = np.concatenate([np.linspace(0, 3*a, 600001), np.linspace(P-2*a, P, 300001)]); f = np.maximum(abs(xp(s)), abs(xp(s-a))); i = f.argmin()
    s2 = np.linspace(3*a, P-a, 200001); g = (-x(s2)).min()
    print('a=%g  min max(|x(s)|,|x(s-a)|) = %.5f at s/a = %.4f;  log a = %.5f;  min |x| on [3a,P-a] = %.4f (>= a-0.07 = %.2f)' % (a, f[i], s[i]/a, np.log(a), g, a-.07))
