"""Theorem 1(b) for every size, (1e), and the remark on other horizons: half of the fixed loops l_+ and l_- of the proof, for horizon curvature k=1,0,-1.
mpmath with 30 digits; uses no other file of this directory. The square root in the measure is followed continuously along each loop.
Per point: the two loops agree in AdS; the difference of their values in dS against the closed contour around n=0; the sign of the root after the circle.
Measures: Gaussian n^{-1}(1-n/n_p)^{-1/2}, and that of arXiv:2112.00919, (1+u n^2) n^{-2}(1-n/n_p)^{-3/2}."""
import time
import mpmath as mp
t0 = time.time(); mp.mp.dps = 30; I = mp.mpc(0, 1); pi = mp.pi
def gauss_legendre(m):
    X, W = [], []
    for i in range(1, m+1):
        x = mp.cos(pi*(i-mp.mpf(1)/4)/(m+mp.mpf(1)/2))
        for _ in range(6):
            p0, p1 = mp.mpf(1), x
            for j in range(2, m+1): p0, p1 = p1, ((2*j-1)*x*p1-(j-1)*p0)/j
            dp = m*(x*p1-p0)/(x*x-1); x -= p1/dp
        X.append(x); W.append(2/((1-x*x)*dp*dp))
    return X, W
GL = sorted(zip(*gauss_legendre(16)))
class Lapse:
    def __init__(self, u, b, k, K, paper): self.u, self.b, self.k, self.kappa, self.paper = u, b, k, K*abs(u)/8, paper
    def __call__(self, n, root):                            # integrand at n; `root` is the value of sqrt(1-n/n_p) at the previous point
        u, b, k = self.u, self.b, self.k; z = mp.sqrt(1-n*u*b/(2*pi*I)); z = -z if abs(z-root) > abs(z+root) else z
        F = I*b*((3*u+4*k)*u*b*n**4-8*pi*I*(u+k)*n**3-6*u*b*n**2+8*pi*I*n-b)/(n**2*(u*b*n-2*pi*I))
        return mp.exp(self.kappa*F)*((1+u*n*n)/n**2/z**3 if self.paper else 1/n/z), z
def piece(f, p, q, root, N=48):                             # straight line in (r, angle)
    total = mp.mpc(0)
    for j in range(N):
        for x, w in GL:
            t = (j+(1+x)/2)/N; r, a = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t; e = mp.expj(a)
            y, root = f(r*e, root); total += y*((q[0]-p[0])+I*r*(q[1]-p[1]))*e*w/(2*N)
    return total, f(q[0]*mp.expj(q[1]), root)[1]             # the root at the end point
def half_loop(f, side):                                     # leg at -pi/2+0.6*side plus half of the circle |n|=2|n_p|
    R = 2*pi/(abs(f.u)*f.b); s = -pi/2+mp.mpf('0.6')*side; leg, root = mp.mpc(0), mp.mpf(1); path = [(R*mp.mpf('1e-6'), -pi/2), (R/12, -pi/2), (R/6, -pi/2), (R/6, s), (2*R, s)]
    for p, q in zip(path[:-1], path[1:]): v, root = piece(f, p, q, root); leg += v
    v, last = piece(f, (2*R, s), (2*R, s+2*pi), root); return leg+v/2, abs(last/root+1)
def closed(f): R = pi/(abs(f.u)*f.b); return piece(f, (R, -pi/2), (R, 3*pi/2), mp.sqrt(1+R*f.u*f.b/(2*pi)))[0]
worst = [0, 0, 0]; n = 0
for k, U, b, K in ((1, .5, 3, 1), (0, .5, 3, 1), (-1, .7, 3, 2), (-1, 1.2, 5, 1)):
    for paper in (False, True):
        U = mp.mpf(U); a = [half_loop(Lapse(U, b, k, K, paper), s) for s in (1, -1)]; d = [half_loop(Lapse(-U, b, k, K, paper), s) for s in (1, -1)]; c = closed(Lapse(-U, b, k, K, paper))
        e = [abs(a[0][0]/a[1][0]-1), abs((d[0][0]-d[1][0])/c-1), max(x[1] for x in a+d)]; worst = [max(x, y) for x, y in zip(worst, e)]; n += 1
        print(f'k={k} |u|={float(U):g} b={b} K={K} {"measure of arXiv:2112.00919" if paper else "Gaussian measure"}: two loops in AdS agree to {float(e[0]):.1e}; difference of the two paths against the closed contour: {float(e[1]):.1e}; root after the circle = -(root before) to {float(e[2]):.1e}', flush=True)
print(f'SUMMARY half loops: {n} of 8 cases (k=1,0,-1, |u|<4/3, two measures); loops in AdS {float(worst[0]):.1e}, difference against the closed contour around n=0 {float(worst[1]):.1e}, sign of the root {float(worst[2]):.1e}  [{time.time()-t0:.0f}s]')
