from worm import *
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
for T, n in ((.75, 640), (.76, 640), (.78, 640), (1.5, 640), (2., 640), (3., 640), (5., 640), (10., 640), (1., 10240), (1., 10**6)):
    r = solve(prof, T, n, 'hom', nt=400, ref=1); c, mn = count(r); W, res = newton(r, 1.02*ZX/abs(ZX))
    print(f"hom T={T:.2f} n={n}: zeros outside {c}, min|dZbar/dZ| {mn:.4f}, |W|={abs(W):.5f} (limit for n->inf: {abs(ZX)/R0:.5f})", flush=True)
