"""Independent check of step (iii).
A. exact inequalities (sympy): (1+h)^2-rho^2 < (1-rho^2/8)^2; mean curvature of the level sets of phi = y3+|y'|^2/8.
B. random C^2 surfaces over the disc |y'| <= rho inside the shell 1<|y|<1+h (graphs and also multi-sheeted pieces): the maximum of phi over Sigma' is interior,
   exceeds 1, and H_Sigma(z) >= H_level(z) > 0.49 there (normal = upward), flat metric; then the same with metric delta + r^2 (random quadratic) and r = 0.05: H > 2/5.
C. sign test: the opposite side (Sigma in {phi >= phi(z)}) gives H_Sigma <= H_level, so the side matters and is the right one.
D. sanity: how large h may be for the barrier (largest h/rho^2)."""
import numpy as np, sympy as sp, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
q = sp.symbols('q', positive=True)
d = sp.expand((1-q/8)**2-((1+q/4)**2-q)); print('A: (1-rho^2/8)^2-((1+h)^2-rho^2) =', d, '; minimum over (0,1/16] positive:', all(float(d.subs(q, k/sp.Integer(16*50))) > 0 for k in range(1,51)))
W = sp.sqrt(1+q/16); Hl = sp.simplify(sp.Rational(1,2)/W-(q/64)/W**3)      # Delta phi/|grad phi| - Hess phi(nu,nu)/|grad phi|
print('A: H_level at |y\'|=0, 1/4:', float(Hl.subs(q,0)), float(Hl.subs(q,sp.Rational(1,16))), ' dH/dq<0:', all(float(sp.diff(Hl,q).subs(q,sp.Rational(k,16*20)))<0 for k in range(21)))

def surf(rho, h, N):
    """random graph w over the disc, 1<|(y',w)|<1+h: w = sqrt(R(y')^2-|y'|^2), R = 1+h*sigmoid(random trigonometric polynomial)"""
    k = rng.normal(size=(6,2))*rng.choice([1,3,8])/rho; a = rng.normal(size=6)*1.5; p = rng.uniform(0,6.28,6)
    def R(x, y):
        z = sum(a[i]*np.sin(k[i,0]*x+k[i,1]*y+p[i]) for i in range(6)); return 1+h/(1+np.exp(-z))
    return lambda x, y: np.sqrt(R(x,y)**2-x*x-y*y)

def Hgraph(w, x, y, metric=None, e=None):
    """mean curvature (div nu, nu upward) of the graph y3 = w(y') at (x,y); via the level function G = y3-w in a general metric"""
    e = e or 1e-4
    def G(P): return P[2]-w(P[0], P[1])
    return Hlevel(G, np.array([x,y,w(x,y)]), metric, e)
def Hlevel(G, P, metric=None, e=1e-4):
    """div(grad G/|grad G|) in the metric, by central differences of the unit normal density"""
    gF = metric or (lambda P: np.eye(3))
    def flux(P):
        dG = np.array([(G(P+e*E)-G(P-e*E))/(2*e) for E in np.eye(3)]); g = gF(P); gi = np.linalg.inv(g); v = gi@dG
        return np.sqrt(np.linalg.det(g))*v/np.sqrt(dG@v)
    return sum((flux(P+e*E)[i]-flux(P-e*E)[i])/(2*e) for i, E in enumerate(np.eye(3)))/np.sqrt(np.linalg.det(gF(P)))
def metr(r):
    A = rng.normal(size=(3,3,3,3))*0.3; A = (A+A.transpose(1,0,2,3))/2
    return lambda P: np.eye(3)+r*r*np.einsum('ijkl,k,l->ij', A, P, P)
phi = lambda P: P[2]+(P[0]**2+P[1]**2)/8
cnt = bad = 0; mn = 9; mng = 9; mnd = 9; mxb = -9
from scipy.optimize import minimize
for trial in range(400):
    rho = rng.choice([0.25, 0.1, 0.03]); h = rho**2/4
    sheets = [surf(rho, h, 1) for _ in range(rng.integers(1,4))]           # several sheets = several components (their union is Sigma')
    best = None
    t = np.linspace(-rho, rho, 161); Xg, Yg = np.meshgrid(t, t); ins = Xg**2+Yg**2 <= rho**2
    th = np.linspace(0, 2*np.pi, 721)
    for w in sheets:
        F = np.where(ins, w(Xg,Yg)+(Xg**2+Yg**2)/8, -9); j = np.unravel_index(np.argmax(F), F.shape)
        mxb = max(mxb, np.max(w(rho*np.cos(th), rho*np.sin(th))+rho**2/8))
        if best is None or F[j] > best[0]: best = (F[j], Xg[j], Yg[j], w)
    _, x, y, w = best
    o = minimize(lambda v: -(w(v[0]*rho, v[1]*rho)+(v@v)*rho**2/8-1)/h, [x/rho, y/rho], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-13))
    x, y = o.x*rho
    interior = x*x+y*y < rho**2*(1-1e-9) and -o.fun > 0
    e = rho*2e-4
    Hs = Hgraph(w, x, y, e=e); Hl_ = float(0.5/np.sqrt(1+(x*x+y*y)/16)-((x*x+y*y)/64)/(1+(x*x+y*y)/16)**1.5)
    cnt += 1; bad += not (interior and Hs >= Hl_-2e-3 and Hl_ > 0.49)
    mn = min(mn, Hs); mnd = min(mnd, Hs-Hl_)
    g = metr(0.05); P = np.array([x, y, w(x,y)]); mng = min(mng, Hlevel(phi, P, g, 1e-4))
print(f'B: {cnt} random unions of sheets: failures {bad}; min H_Sigma(z) = {mn:.4f}, min (H_Sigma-H_level) = {mnd:.2e}; max of phi on |y\'|=rho: 1-{1-mxb:.2e}; min H_level for the perturbed metrics {mng:.4f} > 0.4')
# C: at a point where Sigma touches from the other side
w = lambda x, y: 1.001-(x*x+y*y)/8+2*(x*x+3*y*y)                            # phi(w) has a minimum at 0
print('C: touching from {phi >= phi(z)}: H_Sigma =', round(Hgraph(w, 0., 0.), 4), '(would not be bounded below); from {phi <= phi(z)}: H_Sigma =', round(Hgraph(lambda x,y: 1.001-(x*x+y*y)/8-2*(x*x+3*y*y), 0., 0.), 4))
# D: optimal paraboloid coefficient c: phi = y3 + c|y'|^2; need sqrt((1+h)^2-rho^2)+c rho^2 < 1  => h < (1/2-c) rho^2 + ...; H_level = 4c
print('D: with coefficient c the barrier needs h/rho^2 < 1/2-c (leading order) and has H = 4c; the text has c = 1/8, h/rho^2 = 1/4 < 3/8: margin is fine')
