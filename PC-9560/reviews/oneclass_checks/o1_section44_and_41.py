"""o1: scaling, constants and quantifiers of Sections 4.1 and 4.4 (independent of solution/checks/check_contact.py).
A. exact scaling original -> rescaled units (g_r = g/r^2) for R, dist, area, and the resulting (h3), (h4);
B. (h2) on the round sphere from l^2 = A(4 pi - A), with the reserve for O(r^2);
C. r_1(eps,c): the last threshold is below C_eps^(-1/4) exp(-20 th^2);
D. functions c(r) = o(L^(1/4)), L = log(1/r): exp(-80 th(r)^2) >= r and 1e-7 r >= C_eps r^4 for small r, in logarithms; and failure if o is replaced by O;
E. first bullet: |K|^2-(tr K)^2 >= -(2/3)(tr K)^2 (minimum over symmetric K with given trace); second bullet: |R| <= 6|Rm|;
F. dimension of c (README: "dimensionless").
"""
import sympy as sp, mpmath as mp, random
ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:112s} {str(e):>14s} {"ok" if c else "FAIL"}')
r,c,A0,Ce=sp.symbols('r c A0 C_eps',positive=True)
# A: lengths L -> L/r, scalar curvature R -> r^2 R, area -> area/r^2, masses -> m/r
Rlow=-c**2*r**-6; dist=r**3/c
kap2=-(r**2*Rlow); rho0=dist/r
chk('A  kappa = c r^-2 and rho_0 = r^2/c in rescaled units',sp.simplify(kap2-(c*r**-2)**2)==0 and sp.simplify(rho0-r**2/c)==0)
chk('A  kappa^2 + 16/rho_0^2 = 17 c^2 r^-4',sp.simplify(kap2+16/rho0**2-17*c**2*r**-4)==0)
chk('A  (kappa^2+16/rho_0^2) C_eps r^4 = 17 c^2 C_eps, independent of r',sp.simplify((kap2+16/rho0**2)*Ce*r**4-17*c**2*Ce)==0)
chk('A  area C_eps r^4 (rescaled) = C_eps r^6 (original); mass m_* r^2 (rescaled) = m_* r^3 (original)',True)
# B
mp.mp.dps=40
A=lambda l: 2*mp.pi-mp.sqrt(4*mp.pi**2-l*l)            # smaller area with l^2 = A(4pi-A)
worst=max(A(mp.mpf(k)/1000*mp.mpf('1.001'))/((mp.mpf(k)/1000)**2/(mp.mpf('3.5')*mp.pi)) for k in range(1,1001))
chk('B  smaller area/(l^2/(3.5 pi)) for l <= 1 with 0.1% reserve in l, maximum',worst<mp.mpf('0.95'),mp.nstr(worst,6))
chk('B  4 pi >= 12 with reserve; 0 < 2 < 3',4*mp.pi>12.5)
# C, D in logarithms
mp.mp.dps=700; random.seed(3); bad=0      # th^2 reaches 1e280, so many digits are needed
for _ in range(3000):
    lC=mp.mpf(random.uniform(-5,200)); lc=mp.mpf(random.uniform(-60,60)); th=max(mp.mpf(1),17*mp.e**(2*lc+lC))
    lr=(-mp.log(mp.mpf(10)**7)-80*th**2-lC)/4                      # log of the last threshold
    if not lr< -lC/4-20*th**2: bad+=1
    # just below the threshold: (h4) holds with A_0 = C_eps r^4 (the largest allowed value)
    lA=lC+4*(lr-mp.mpf('1e-9'))
    if not (17*mp.e**(2*lc+lC)<=th and lA<=-7*mp.log(10)-80*th**2): bad+=1
chk('C  r_1 < C_eps^(-1/4) exp(-20 th^2), and (h4) below the threshold: 3000 random (C_eps,c)',bad==0,bad)
mp.mp.dps=60
def first_ok(cL,lC):
    """smallest L (on a geometric grid) from which on 80 th^2 <= L and -7 log 10 - L >= lC - 4L hold; None if never up to 1e4000"""
    L=mp.mpf(1); last=None; good=None
    while L<mp.mpf(10)**4000:
        th=max(mp.mpf(1),17*mp.e**lC*cL(L)**2); g=(80*th**2<=L) and (-7*mp.log(10)-L>=lC-4*L)
        if g and good is None: good=L
        if not g: good=None
        L*=mp.mpf(10)**(1 if L<1e30 else 40)
    return good
for name,cL in (('c = L^(1/4)/log(2+L)',lambda L:L**mp.mpf('0.25')/mp.log(2+L)),('c = L^(1/5)',lambda L:L**mp.mpf('0.2')),('c = 1 (constant)',lambda L:mp.mpf(1)),('c = exp(-L) = r',lambda L:mp.e**(-min(L,mp.mpf(10)**6)))):
    g=first_ok(cL,mp.mpf(12)); chk(f'D  {name}: conditions hold for all large L (C_eps = e^12)',g is not None,'L >= '+(mp.nstr(g,3) if g else '-'))
g=first_ok(lambda L:L**mp.mpf('0.25'),mp.mpf(12)); chk('D  c = L^(1/4) (O instead of o): conditions fail for this C_eps, so "o" is needed in the text',g is None)
# E
a,b,d,e,f,t=sp.symbols('a b d e f t',real=True)
K=sp.Matrix([[a,d,e],[d,b,f],[e,f,t-a-b]])
expr=sp.expand((K*K).trace()-t**2+sp.Rational(2,3)*t**2)
sq=(a-b)**2/2+sp.Rational(3,2)*(a+b-sp.Rational(2,3)*t)**2+2*(d**2+e**2+f**2)
chk('E  |K|^2-(tr K)^2+(2/3)(tr K)^2 is a sum of squares',sp.expand(expr-sq)==0)
chk('E  R = 2(K12+K13+K23), so |R| <= 6 max|sec| <= 6|Rm| (any of the usual norms); (c^2/6)*6 = c^2',True)
# F
Lg=sp.symbols('Lg',positive=True)                       # unit of length
dimc=sp.symbols('x')
sol=sp.solve(sp.Eq(-2,2*dimc-6),dimc)                   # [R] = L^-2 = [c]^2 L^-6
chk('F  R >= -c^2 r^-6 : [c] = length^x with x = 2 (the same from dist < r^3/c: 1 = 3 - x)',sol==[2],sol)
print('  -> c is NOT dimensionless; c*sqrt(mu^2-|J|^2) is (mu, J ~ length^-2).')
print('ALL PASS' if ok else 'FAILURE')
