from worm2 import *
import sys
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
def rep(T, n, mode, **kw):
    t = time.time(); r = solve(prof, T, n, mode, **kw); c, mn = count(r)
    W, res = newton(r, 1.02*ZX/abs(ZX))
    print(f"{mode:4s} T={T:.2f} n={n:5d} nt={kw.get('nt')} ref={kw.get('ref',1)} N={r['N']:8d}: zeros in |Z|>R (pairs) {c};  min|dZbar/dZ| on r=R {mn:.4f};  Newton |W|={abs(W):.5f} (res {res:.0e})  (a_in {r["ain"]:.4f}, {time.time()-t:.0f} s)", flush=True)
a = sys.argv[1:]
rep(float(a[0]), int(a[1]), 'full', nt=int(a[2]), ref=int(a[3]))
