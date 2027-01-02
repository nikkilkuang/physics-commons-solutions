"""Exact check (sympy) of section 12 of solution.md: the formulas that theorem4.py uses in addition to those of sections 1-8.

    python3 algebra_arb.py          a few seconds; every line must end with True"""
import sympy as sp

results = []


def zero(name, expression):
    results.append(sp.simplify(sp.expand(expression)) == 0)
    print("%-95s %s" % (name, results[-1]))


I, half = sp.I, sp.Rational(1, 2)
P, c, s, r, C, S, t, t0, t1 = sp.symbols("P c s r C S t t0 t1", positive=True)

# ---- 1. Outer.neck: (6.1), (6.2) with v_1 = yC, v_2 = yS
k, R, y, q, om, be, chphi = sp.symbols("k R y q omega beta chphi", positive=True)
kbar, v1, v2 = k+2*R, y*C, y*S
n, u2 = v1**2+(kbar+v2)**2, kbar+v2
F61 = (q*((om-2*be)*R*n-2*(kbar+v2))+2*chphi*v1-v2*((om/2-2*be)*R**2*n+(k-6*R)*kbar/4-y**2/4)+R*(y**2+v2**2)+half*be*R*y**2*n)
G62 = (q*(2*(kbar+v2)+2*be*R*n)-2*chphi*v1+v2*((k-6*R)*kbar/4-y**2/4-2*be*R**2*n)-R*(y**2+v2**2)-half*be*R*y**2*n)
K = (k-6*R)*kbar/4
rest = 2*chphi*C+R*y*(1+S**2)-S*(K-y**2/4)
A, A1 = (om-2*be)*R*n-2*u2, 2*u2+2*be*R*n
zero("(12.1), first line: (6.1) divided by y", F61/y-(q/y*A-S*(om/2-2*be)*R**2*n+be*R*y*n/2+rest))
zero("(12.1), second line: (6.2) divided by y", G62/y-(q/y*A1-2*be*S*R**2*n-be*R*y*n/2-rest))
th = sp.symbols("theta", positive=True)
b = be*R*y/2
zero("Outer.neck: F is the first line with theta in place of q/y", th*A-S*(om/2-2*be)*R**2*n+be*R*y*n/2+rest-(n*(th*(om-2*be)*R-S*(om/2-2*be)*R*R+b)-2*th*u2+rest))
zero("Outer.neck: G is the second line with theta in place of q/y", th*A1-2*be*S*R**2*n-be*R*y*n/2-rest-(n*(2*be*R*(th-S*R)-b)+2*th*u2-rest))

# ---- 2. the tide for small r, the periodic solution b0 and the right-hand side G-g0
Delta = 1+2*r*C+r**2
Pi = (2*C+r)*(Delta+sp.sqrt(Delta)+1)/((sp.sqrt(Delta)+1)*Delta**sp.Rational(3, 2))
fa = -(3*C**2-2*r*C**3-(1-r*C)**2)/(sp.sqrt(Delta)*(1+(1-r*C)*sp.sqrt(Delta)))
fb, fe = -(C*Pi-Delta**-sp.Rational(3, 2)), S*Pi         # (5.9) with c = 1
N = 6
for name, f, term in (("fa", fa, lambda m: -(-r)**(m-2)*sp.legendre(m, C)), ("fb", fb, lambda m: -m*(-r)**(m-2)*sp.legendre(m, C)),
                      ("fe", fe, lambda m: S*(-r)**(m-2)*sp.diff(sp.legendre(m, C), C))):
    zero("tide_rest: %s of (5.9) = Legendre series up to r^%d" % (name, N-2), sp.series(f, r, 0, N-1).removeO()-sum(term(m) for m in range(2, N+1)))
m = sp.symbols("m", integer=True, positive=True)
tail = r**(m-1)/(1-r)
zero("tide_rest: sum of r^(n-2) over n > M", tail-r**(m-1)-tail.subs(m, m+1))                       # T(M) - first term = T(M+1)
tail2 = tail*(m+1-m*r)/(1-r)
zero("tide_rest: sum of n r^(n-2) over n > M", tail2-(m+1)*r**(m-1)-tail2.subs(m, m+1))
zero("section 12: for M = 8 the two sums are r^7/(1-r) and r^7(9-8r)/(1-r)^2", (tail.subs(m, 8)-r**7/(1-r))**2+(tail2.subs(m, 8)-r**7*(9-8*r)/(1-r)**2)**2)

nu, l0 = 2/(1+8*P), 1/(1+8*P)
A0, Ap, Am = 16*c*P*(2+l0), 24*nu*c*P*(4+l0)/(4-nu), 24*nu*c*P*l0/(4+nu)
b0 = (Ap+Am)*sp.sin(4*s)+I*(A0-(Ap-Am)*sp.cos(4*s))
Cs, Ss = sp.cos(2*s), -sp.sin(2*s)                       # phi = -2s
a0s, e0s = -c*(3*Cs**2-1)/2, 3*c*Ss*Cs
g0 = -64*nu*((2+l0)*a0s+I*e0s)
zero("(12.2): b0' = i nu b0 + P g0", sp.expand_trig(sp.diff(b0, s)-I*nu*b0-P*g0))
zero("(12.2): e0 = -(3/2) c sin 4s, a0 = -(c/2)(3 cos^2 2s-1)", sp.expand_trig(e0s+3*c*sp.sin(4*s)/2)+a0s+c*(3*sp.cos(2*s)**2-1)/2)
zero("(12.2): b0(0) and b0(pi/2) are imaginary", sp.re(b0.subs(s, 0))+sp.Abs(sp.re(b0.subs(s, sp.pi/2))))
b1, b2, a0, e0, da, db, de, rho1 = sp.symbols("b1 b2 a0 e0 da db de rho1", real=True)
rho = 4+P*rho1
ell = 1/(1+2*P*rho)
fh = (2*a0+db)+ell*(a0+da)+I*(e0+de)
bb = b1**2+b2**2
G71 = (-I*nu/4*(b1+I*b2)*(2*(rho-4)-b2)-(b1+I*b2)**2/4+half*rho*P*ell*bb-2*rho**2*fh)/((1+2*rho*P-P*b2)/4)          # (7.1)
d = 1/(1+2*rho*P-P*b2)
f0, v = 8*rho**2*d, nu*(2*P*rho1-b2)
f1 = P*d*(8*rho1*(8+P*rho1)-64*nu*(2*P*rho1-b2))
g0sym = -64*nu*((2+l0)*a0+I*e0)
zero("(12.3): f1 = f0 - 64 nu", sp.together(f1-f0+64*nu))
zero("(12.3): g0 is the right side of (7.1) for rho = 4, r = 0, b = 0", G71.subs({rho1: 0, b1: 0, b2: 0, da: 0, db: 0, de: 0})-g0sym)
bc = b1+I*b2
text = d*(-I*nu*bc*(2*P*rho1-b2)-bc**2+2*rho*P*ell*bb)-f0*(db+ell*da+I*de)-a0*(f0*(ell-l0)+(2+l0)*f1)-I*e0*f1
zero("(12.3): G - g0", sp.together(G71-g0sym-text))
G1 = d*(b2*v-b1**2+b2**2+2*rho*P*ell*bb)-f0*(db+ell*da)-a0*(f0*(ell-l0)+(2+l0)*f1)
G2 = -d*b1*(v+2*b2)-f0*de-e0*f1
zero("field: G1 + i G2 is the right side of (12.3)", sp.together(text-G1-I*G2))
W = ell*P*bb/2+4*P*rho**2*ell*(a0+da)
den = 1-P*b2+P*W
zero("field: rho1 = 4(b2-w)/(1-P b2+P w) is (5.4) for rho = 4+P rho1", sp.together((4*(b2-W)/den-rho1)*den-(4-rho*den)/P))
al, I1, I2 = sp.symbols("alpha I1 I2", real=True)
eta = 8*sp.pi*P/(1+8*P)
value = sp.exp(I*(sp.pi-eta))*(I*al+P*(I1+I*I2))
zero("shoot: nu pi/2 = pi - eta", nu*sp.pi/2-sp.pi+eta)
zero("shoot: Re e^{i nu pi/2}(i alpha+P I) = -P f(alpha), (7.2)",
     sp.re(sp.expand(value.rewrite(sp.cos)))+P*(al*sp.sin(eta)/P+I1*sp.cos(eta)+I2*sp.sin(eta)))
x1, x2, g1, g2 = sp.symbols("x1 x2 g1 g2", real=True)
zero("shoot: b' = b0' + i nu(b-b0) + P(G-g0)", 4*(Ap+Am)*sp.cos(4*s)+P*g1-nu*x2+I*(4*(Ap-Am)*sp.sin(4*s)+P*g2+nu*x1)
     - (sp.diff(b0, s)+I*nu*(x1+I*x2)+P*(g1+I*g2)))

# ---- 3. ray
M, dbar = sp.symbols("M dbar", real=True)
zero("(12.4) for t = t'' (here t' = t0, t'' = t1): the mean as in ray", (t0/t*M+(1-t0/t)*dbar).subs(t, t1)-(t0*M+(t1-t0)*dbar)/t1)
chi, h1, h2 = sp.symbols("chi h1 h2", real=True)
cc, ss = sp.cos(chi), sp.sin(chi)
U = x1+I*x2+t*(cc+I*ss)
along, xx = x1*cc+x2*ss, x1**2+x2**2
zero("ray: |u/k|^2 = t^2+2t along+xx", sp.expand_complex(U*sp.conjugate(U))-(t**2+2*t*along+xx))
w = 1/(t+2*along+xx/t)
ratio = sp.expand_complex((h1+I*h2)*sp.conjugate(U))/(t**2+2*t*along+xx)
zero("ray: fh conj(u/k)/|u/k|^2 = re + i im", sp.together(ratio-w*((h1*cc+h2*ss+(h1*x1+h2*x2)/t)+I*(h2*cc-h1*ss+(h2*x1-h1*x2)/t))))
print("all true:", all(results), len(results))
raise SystemExit(not all(results))
