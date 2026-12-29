from worm import *
import sys
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
print('R0 = %.4f R = %.4f |Z(x1)|/R0 = %.4f' % (R0, R, abs(ZX)/R0))
def rep(T, n, mode, **kw):
    t = time.time(); r = solve(prof, T, n, mode, **kw); c, mn = count(r)
    W, res = newton(r, 1.02*ZX/abs(ZX))
    print(f"{mode:4s} T={T:.2f} n={n:5d} N={r['N']:8d}: zeros of dZbar/dZ in |Z|>R (doubled plane, pairs) {c};  min|dZbar/dZ| on r=R {mn:.4f};  Newton |W|={abs(W):.5f} (res {res:.0e})  max rho_bar on r=R /(pi R) {r['U'][np.argmin(abs(r['s']-np.log(R)))].max()/np.pi/R:.4f}  ({time.time()-t:.0f} s)", flush=True)
for T, n in ((1., 40), (1., 160), (1., 640), (1., 2560), (.5, 640), (.5, 320), (2., 960), (1., 960)): rep(T, n, 'hom', nt=400, ref=1)
