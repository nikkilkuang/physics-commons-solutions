"""(B2.2): |dZbar/dZ - 1| <= 4 R^2/(|Z|^2 - R^2) for |Z| > R; hence every critical point of rho_bar has r < sqrt(5) R, and Zbar is injective on
{|Z| > 2.7 R}.  The steps of the proof, and the constant of Lemma B.4.  Then the second proof (B2.3): identity for the boundary term, sums, constants,
and the smaller constants compared with the lists of random cases (check_random_surfaces_*.csv).

G holomorphic in the unit disc with |Re G| <= pi R: tan(G/4R) maps into the disc, and the Schwarz-Pick inequality gives
|G'(W)| <= 4R cos(2 Re(G/4R))/(1 - |W|^2) <= 4R/(1 - |W|^2).  With W = R/Z the bound follows.
(The bound is also tested on random orbit surfaces, in check_random_surfaces.py, column "B2.2".)
Run: python3 check_b2_bound.py     (3 s)
"""
import csv, glob, os, numpy as np, sympy as sp, mpmath as mp
ok = []
def chk(n, x): ok.append(bool(x)); print(("PASS " if x else "FAIL ")+n)
g = np.random.default_rng(1); pts = [(mp.mpf(a), mp.mpf(b)) for a, b in zip(g.uniform(-.78, .78, 40), g.uniform(-2, 2, 40))]
chk("tan maps {|Re w| < pi/4} into the unit disc (40 random points)", all(abs(mp.tan(mp.mpc(a, b))) < 1 for a, b in pts))
chk("|cos w|^2 - |sin w|^2 = cos(2 Re w)", all(abs(abs(mp.cos(mp.mpc(a, b)))**2-abs(mp.sin(mp.mpc(a, b)))**2-mp.cos(2*a)) < 1e-12*mp.cosh(2*b) for a, b in pts))
chk("so (1 - |tan w|^2) |cos w|^2 = cos(2 Re w) <= 1", all(abs((1-abs(mp.tan(mp.mpc(a, b)))**2)*abs(mp.cos(mp.mpc(a, b)))**2-mp.cos(2*a)) < 1e-12*mp.cosh(2*b) for a, b in pts))
worst = 0                                                   # the resulting bound for random G = 4R arctan(Blaschke product), R = 1
for _ in range(200):
    a = [complex(*(g.uniform(-.7, .7, 2))) for _ in range(3)]; ph = np.exp(1j*g.uniform(0, 7))
    F = lambda W: ph*np.prod([(W-c)/(1-np.conj(c)*W) for c in a]); W = complex(*(g.uniform(-.65, .65, 2))); h = 1e-5; d = 4*(np.arctan(F(W+h))-np.arctan(F(W-h)))/(2*h); worst = max(worst, abs(d)*(1-abs(W)**2)/4)
chk(f"|G'(W)| (1-|W|^2)/(4R) <= 1 for 200 random G; largest value {worst:.4f}", worst <= 1+1e-6)
t = sp.sqrt(5); chk("4/(t^2-1) = 1 at t = sqrt 5; 4/(t^2-1) = 2/pi at t = sqrt(1+2 pi) = %.4f < 2.7" % float(sp.sqrt(1+2*sp.pi)), sp.simplify(4/(t**2-1)-1) == 0 and sp.simplify(4/((1+2*sp.pi)-1)-2/sp.pi) == 0 and float(sp.sqrt(1+2*sp.pi)) < 2.7)
x = np.linspace(1e-6, np.pi/2, 1000); chk("arc/chord <= pi/2 for arcs up to half a circle", (x/np.sin(x)).max() <= np.pi/2+1e-12)
t = mp.mpf(1)/2; I = mp.quad(lambda a: t*abs(mp.sin(a))/(1-2*t*mp.cos(a)+t*t), [-mp.pi, 0, mp.pi])/mp.pi
chk("Lemma B.4: kernel integral at t = 1/2 is (2/pi) log 3, and 2 + 2 log 3 = %.4f < 4.2" % float(2+2*mp.log(3)), abs(I-2/mp.pi*mp.log(3)) < 1e-12 and 2+2*mp.log(3) < 4.2)
# (B2.3)
r, th, x = sp.symbols('r theta x', positive=True); R = sp.symbols('R', positive=True); b = sp.symbols('b1:7', real=True)
rho = r*sp.sin(th)+sum(b[n-1]*r**(-n)*sp.sin(n*th) for n in range(1, 7)); I = sp.integrate(sp.expand(rho*sp.diff(rho, r)*r), (th, 0, sp.pi))
chk("(B2.3): int rho_bar d_r rho_bar r dtheta = (pi/2) [r^2 - sum n b_n^2 r^(-2n)] (six coefficients)", sp.simplify(I-sp.pi/2*(r**2-sum(n*b[n-1]**2*r**(-2*n) for n in range(1, 7)))) == 0)
chk("sum n x^n = x/(1-x)^2 and sum x^n/n = -log(1-x) (first 11 terms)", all(sp.expand(sp.series(f, x, 0, 12).removeO()-sum(c(k)*x**k for k in range(1, 12))) == 0 for f, c in ((x/(1-x)**2, lambda k: k), (-sp.log(1-x), lambda k: sp.Rational(1, k)))))
X = R**2/r**2; chk("(R/r) (x/(1-x)^2)^(1/2) = R^2/(r^2-R^2) for x = R^2/r^2, and this is 1 at r = sqrt(2) R", sp.simplify((R/r)**2*X/(1-X)**2-(R**2/(r**2-R**2))**2) == 0 and sp.simplify((R**2/(r**2-R**2)).subs(r, sp.sqrt(2)*R)-1) == 0)
c1, c2 = 2+mp.sqrt(mp.log(mp.mpf(4)/3)), mp.mpf(7)/5+mp.sqrt(mp.log(mp.mpf(49)/24)); chk("constants: 2 + (log 4/3)^(1/2) = %.4f < 2.54 and 7/5 + (log 49/24)^(1/2) = %.4f < 2.25" % (c1, c2), c1 < 2.54 and c2 < 2.25)
L = [q for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_random_surfaces_*.csv'))) for q in csv.DictReader(open(f))]
if L:
    m = [max(float(q[k]) for q in L) for k in ('max/(pi R)', 'zbar^e/R', 'B2.2')]; m[0] *= np.pi
    chk("%d random cases: max rho_bar/R = %.3f < 2.25, max |zbar^e|/R on r = 2R = %.3f < 2.54, max |dZbar/dZ - 1| (r^2-R^2)/R^2 = %.3f <= 1" % (len(L), *m), m[0] < 2.25 and m[1] < 2.54 and m[2] <= 1)
print("ALL PASS" if all(ok) else "SOME FAILED")
