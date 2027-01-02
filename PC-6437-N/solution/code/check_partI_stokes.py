# Part I, proof of Lemma I3: orientation in Stokes' theorem, integral of d((alpha-u kappa)^d rho) over a shell
# against the integral over the sphere |x|=1 (random polynomial fields that vanish near the outer sphere).
import sympy as sp, numpy as np, random
rng = random.Random(3)
x = sp.symbols('x1:4'); N = range(3)
def poly(scale=1):
    return scale*sum(sp.Rational(rng.randint(-9,9),20)*m for m in
        rng.sample([x[0],x[1],x[2],x[0]*x[1],x[1]*x[2],x[0]*x[2],x[0]**2,x[1]**2,x[2]**2],3)+[1])
# (4) orientation: flat shell 1<|x|<2, functions vanishing near |x|=2 up to order 2
xs = x; rr = xs[0]**2+xs[1]**2+xs[2]**2; cut = (4-rr)**3/27
u4 = 1+poly(); rho4 = poly(); W = [[cut*poly() for _ in N] for _ in range(2)]
k4 = [sp.Rational(1,2)*sum(sp.diff(W[0][k],xs[i])*W[1][k]-sp.diff(W[1][k],xs[i])*W[0][k] for k in N) for i in N]
cr = lambda A,B: [A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]]
gu4 = [sp.diff(u4,v) for v in xs]; gr4 = [sp.diff(rho4,v) for v in xs]; Z4 = cr(W[0],W[1]); a4 = cr(gu4,Z4)
beta = [a4[i]-u4*k4[i] for i in N]
# d(beta ^ d rho) = (curl beta).(grad rho) dvol
curl = [sp.diff(beta[2],xs[1])-sp.diff(beta[1],xs[2]),sp.diff(beta[0],xs[2])-sp.diff(beta[2],xs[0]),sp.diff(beta[1],xs[0])-sp.diff(beta[0],xs[1])]
fv = sp.lambdify(xs, sum(curl[i]*gr4[i] for i in N),'numpy')
bn = sp.lambdify(xs, beta,'numpy'); gn4 = sp.lambdify(xs, gr4,'numpy')
mu,wm = np.polynomial.legendre.leggauss(24); ph = np.arange(48)*2*np.pi/48; s,ws = np.polynomial.legendre.leggauss(24); s = 1.5+.5*s; ws = .5*ws
M,P = np.meshgrid(mu,ph,indexing='ij'); q_ = np.sqrt(1-M**2); nu = np.array([q_*np.cos(P),q_*np.sin(P),M]); w2 = wm[:,None]*(2*np.pi/48)
vol = sum(ws[i]*s[i]**2*np.sum(w2*fv(*(s[i]*nu))) for i in range(24))
b = np.array([np.broadcast_to(c,M.shape) for c in bn(*nu)]); gg = np.array([np.broadcast_to(c,M.shape) for c in gn4(*nu)])
gs = gg - np.sum(gg*nu,0)*nu; tt = np.cross(nu,gs,axis=0)
bd = np.sum(w2*np.sum(b*tt,0))
print('(4) integral of d((alpha-u kappa)^d rho) over the exterior shell', vol, ' integral of (alpha-u kappa)(nu x grad rho) over the sphere', bd)
assert abs(vol-bd) < 1e-8*(1+abs(vol))
print('all checks passed')
