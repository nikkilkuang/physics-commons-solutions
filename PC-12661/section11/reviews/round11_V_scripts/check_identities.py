# Sanity checks for places not named in map.md:
# (1) (11.8), weak form tested with zeta^2 theta0(rho) rho, on an annulus-type half plane domain is a formal identity:
#     check <d rho, d(phi)> expansion symbolically.
# (2) the reflection rho -> Lambda^2/rho does not increase the Dirichlet integral (Sobolev step).
# (3) (N5), (N3), (N4) do not need Y <= Y_max: check with Y far above Y_max.
import sympy as sp, random, mpmath as mp
r=sp.Function('r')(sp.Symbol('x'),sp.Symbol('y')); x,y=sp.symbols('x y')
z=sp.Function('z')(x,y); th=sp.Function('theta')
phi=z**2*th(r)*r
g=lambda a,b: sp.diff(a,x)*sp.diff(b,x)+sp.diff(a,y)*sp.diff(b,y)
s=sp.Symbol('s')
lhs=g(r,phi)
rhs=z**2*sp.diff(th(s)*s,s).subs(s,r).doit()*g(r,r)+2*z*th(r)*r*g(z,r)
print("(11.8) expansion:", sp.simplify((lhs-rhs).doit())==0)
s_,L=sp.symbols('s Lambda',positive=True)
# coefficients after the substitution rho=L^2/s: u_s^2*s and u_z^2*L^4/s^3
print("reflection coefficients:", sp.simplify((s_**2/L**2)**2*(L**2/s_)*(L**2/s_**2)), sp.simplify((L**2/s_)*(L**2/s_**2)))
mp.mp.dps=40
def ctilde(y,M):  # concave, = y for y<=M, constant for y>=2M (C^1 version is enough for the test)
    if y<=M: return y
    if y>=2*M: return M*mp.mpf(3)/2
    t=(y-M)/M
    return M*(1+t-t*t/2)
def G(Y,M,ga): return mp.quad(lambda y: ga*ctilde(y,M)**(ga-1),[0,min(Y,M),min(max(Y,M),2*M),max(Y,2*M)] if Y>M else [0,Y])
def varpi(t): return mp.mpf(0) if t<=0 else (t-mp.mpf(1)/2 if t>=1 else t**3-t**4/2)
def dvarpi(t): return mp.mpf(0) if t<=0 else (mp.mpf(1) if t>=1 else 3*t**2-2*t**3)
ok=True
for i in range(300):
    M=mp.mpf(random.uniform(2,30)); d=mp.mpf(random.uniform(0.01,0.5)); ga=mp.mpf(random.randint(4,40))
    Y=mp.mpf(10)**random.uniform(-3,6)
    lam=mp.mpf(random.choice([0,0,random.uniform(0,5)]))
    GY=G(Y,M,ga); cal=d**(-ga)*mp.exp(-ga*lam)*GY
    gg=Y*ga*ctilde(Y,M)**(ga-1)/(ga*GY); w=dvarpi(cal-1)*cal/(1+varpi(cal-1))
    N=d*(1+varpi(cal-1))**(1/ga)
    ok&= 0<gg<=1+mp.mpf(10)**-20 and 0<=w<=2 and N>=d and abs(1-w*gg)<=1+mp.mpf(10)**-20
    if w>0: ok&= Y>d
    if lam==0 and 2*d<=Y<=M: ok&= abs((w-1)-1/(2*cal-1))<mp.mpf(10)**-15 and w-1<=2**(-ga)*(1+mp.mpf(10)**-15)
print("(N1 lower half), (N3), Y>delta where w>0, (N5) for Y up to 1e6 (no Y_max):", bool(ok))
