from worm2 import *
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
for T in (.70, .74, .745, .75):
    for nt, ref in ((400, 1), (800, 2)):
        r = solve(prof, T, 640, 'hom', nt=nt, ref=ref); c, mn = count(r); W, res = newton(r, 1.02*ZX/abs(ZX))
        print(f"hom n=640 T={T:.3f} nt={nt} ref={ref}: zeros of dZbar/dZ in |Z|>R (doubled plane) {c}, min on r=R {mn:.4f}, |W|={abs(W):.5f}, polar angle from the z axis {np.arctan2(abs(W.real), abs(W.imag)):.4f}", flush=True)
