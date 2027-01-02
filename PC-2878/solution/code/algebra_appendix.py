"""Exact check (sympy) of the intermediate formulas (13.1)-(13.6) of section 13 of solution.md, of the steps between them and of the map to
the surface in arXiv:2407.19159 at the end of section 1.1 (not needed for the proof).

    python3 algebra_appendix.py          about 10 seconds; every line must end with True

The tide enters only through the values h, h_R, h_phi at a point, which are free symbols; h is eliminated by the level equation Khat = 0."""
import sympy as sp

I, Q = sp.I, sp.Rational
results = []


def zero(name, *expressions):
    good = all(sp.cancel(sp.together(sp.expand(part))) == 0 for e in expressions for part in sp.sympify(e).expand(complex=True).as_real_imag())
    results.append(good)
    print("%-100s %s" % (name, good))


# ---- the variables (Z, w) and the gradient of Khat; h is a function of R = |Z|^2 and phi = 2 arg Z
x, y, w1, w2 = sp.symbols("x y w1 w2", real=True)
k, c = sp.symbols("k c", positive=True)
hR, hf = sp.symbols("h_R h_phi", real=True)
R, J, W2 = x*x+y*y, x*w2-y*w1, w1*w1+w2*w2                # J = Im(conj(Z) w)
Gam = k**2/4-4/k
h = (4+2*R*J-2*Gam*R-W2/2)/(4*c*R)                        # from Khat = 0


def grad_Z(f, fh=0, fR=0, fphi=0):
    """gradient in Z of f(x, y) + F with dF = fh dh + fR dR + fphi dphi, where dh = h_R dR + h_phi dphi; dphi = 2(x dy - y dx)/R"""
    a, b = fh*hR+fR, fh*hf+fphi
    return sp.diff(f, x)+2*x*a-2*y/R*b + I*(sp.diff(f, y)+2*y*a+2*x/R*b)


Z, w = x+I*y, w1+I*w2
u = sp.expand((w*sp.conjugate(Z))/R+I*k)
u1, u2 = sp.re(sp.expand(w*(x-I*y)))/R, J/R+k
u = u1+I*u2
kb = k+2*R
Zdot = (w-2*R*I*Z)/4                                      # (1/4) gradient in w; the gradient of J in w is iZ
wdot = -grad_Z(W2/2+2*Gam*R-4-2*R*J, fh=4*c*R, fR=4*c*h)/4
ratio = lambda a: sp.expand(a*(x-I*y))/R                  # a/Z
B1, B2 = (u-I*kb)/4, -Gam+R*(u2-k)-I*R/2*(u-I*k)-2*c*(h+R*hR+I*hf)
zero("(13.1): XZ/Z", ratio(Zdot)-B1)
zero("(13.1): Xw/Z", ratio(wdot)-B2)
zero("(3.1)", R*(k-u2+(u1**2+u2**2)/(2*kb)+4*c*h/kb)-4/k)
Xu = B2-(u-I*k)*B1
zero("Xu before (3.1) is used", Xu-(I*k/2*u-u**2/4+4/k-R*(k-u2)-2*c*(h+R*hR+I*hf)))
ell = k/kb
H = 2*c*(R*hR+ell*h+I*hf)
zero("(3.2)", Xu-(I*k/2*u-u**2/4+R*(u1**2+u2**2)/(2*kb)-H))
dot = lambda a, b: sp.re(sp.expand(a*sp.conjugate(b)))
Zg = grad_Z(W2/2+2*Gam*R-4-2*R*J, fh=4*c*R, fR=4*c*h)
wg = w-2*R*I*Z
ew, eZ = sp.expand(w1*sp.re(sp.expand(wg))+w2*sp.im(sp.expand(wg))), x*(-4*sp.re(sp.expand(wdot)))+y*(-4*sp.im(sp.expand(wdot)))
zero("8 Lambda by Euler's relation", ew+eZ-(W2+4*Gam*R-8*R*J+8*c*R*(h+R*hR)))
zero("4 XS by Euler's relation", ew-eZ-(W2-4*Gam*R+4*R*J-8*c*R*(h+R*hR)))
Lam, XS = (ew+eZ)/8, (ew-eZ)/4
zero("(3.3)", Lam-(1+R**2*(k-u2)/2+c*R**2*hR), XS-(2-2*R*(Gam+R*(k-u2)+2*c*h)-2*c*R**2*hR))

# ---- section 1.1: mu = kappa^3, c = 1-kappa^3, q = z^2 = kappa Z^2, P = w/(2 conj z), Q = q+c, P~ = P+ic, 1/|1+q| = 1-Re q-kappa^2 h
ka = sp.symbols("kappa", positive=True)
hs, Gs = sp.symbols("h Gamma", real=True)                  # free symbols: Khat is not put equal to 0 here
cj, mu, cc = sp.conjugate, ka**3, 1-ka**3
z, wz, q0, P0 = sp.sqrt(ka)*Z, ka**Q(3, 2)*w, ka*Z**2, ka*w*Z/(2*R)
inv, C0 = 1-sp.re(sp.expand(q0))-ka**2*hs, cc**2+2*cc+ka**2*Gs      # 1/|1+q| and C
Khat = W2/2+2*Gs*R-4-2*R*J+4*cc*R*hs
kin = lambda q, P: dot(P, P)/2-sp.im(sp.expand(cj(q)*P))
zero("section 1.1: |P~|^2/2 - Im(conj(Q) P~)", kin(q0+cc, P0+I*cc)-(kin(q0, P0)-cc*sp.re(sp.expand(q0))-cc**2/2))
zero("section 1.1: H+C/2 = kappa^2 Khat/(4R)", kin(q0+cc, P0+I*cc)-ka**2/R-cc*inv+C0/2-ka**2*Khat/(4*R))
# Hamilton's equations of H: q' = P~-iQ, P' = -iP~-mu q/|q|^3+c grad(1/|1+q|) with grad(1/|1+q|) = -1-kappa exp(i phi)(h_R+(i/R)h_phi)
Xq, XP = 2*ka*Z*Zdot, ka*wdot.subs(c, cc)*Z/(2*R)-ka*w*cj(Zdot)*Z**2/(2*R**2)
zero("section 1.1: on Khat = 0, X is the lift of R times the Hamiltonian field of H", Xq-R*(P0+I*cc-I*(q0+cc)),
     XP-R*(-I*(P0+I*cc)-ka*Z**2/R**3-cc-cc*ka*Z**2/R*(hR+I/R*hf)))
zp, wp = I*cj(z)/sp.sqrt(2), I*cj(wz)/(2*sp.sqrt(2))+cc*z/sp.sqrt(2)
parts = lambda a: sp.expand(a).as_real_imag()
(a1, a2), (b1_, b2_), m2 = parts(zp), parts(wp), dot(zp, zp)
Kprime = dot(wp, wp)/2+C0/2*m2-(1-cc)/2+2*m2*(a1*b2_-a2*b1_)-cc*(a1*b2_+a2*b1_)-cc*m2*inv        # |2z'^2-1| = |1+q|
zero("section 1.1: K of arXiv:2407.19159 = (mu/8) Khat", Kprime-mu/8*Khat, 2*zp**2-1+cj(1+q0))
d1, d2, d3, d4 = sp.symbols("d1 d2 d3 d4", real=True)
dz, dw = d1+I*d2, d3+I*d4
lin = lambda a, b: (I*cj(a)/sp.sqrt(2), I*cj(b)/(2*sp.sqrt(2))+cc*a/sp.sqrt(2))
zero("section 1.1: lambda' = lambda/4", (dot(wp, lin(dz, dw)[0])-dot(zp, lin(dz, dw)[1]))/2-(dot(wz, dz)-dot(z, dw))/8)

# ---- scaled variables: rho = k^2 R, P = k^-3, ch = R^2 a, cR h_R = R^2 b, c h_phi = R^2 e, u = k(U1 + i U2); a from (5.4)
rho, p = sp.symbols("rho p", positive=True)
U1, U2, a, b, e = sp.symbols("U1 U2 a b e", real=True)
P, K, r = p**3, 1/p, rho*p**2
l, n, de = 1/(1+2*rho*P), U1**2+U2**2, 24*P**2
a54 = (4/rho-(1-U2+l*n/2))/(4*P**2*rho**2*l)              # (5.4) solved for a
sub = lambda f: sp.together(f.subs(a, a54))
G0, kbar = K**2/4-4/K, K+2*r
Lam2 = 1+r**2*(K-K*U2)/2+r**3*b
XS2 = 2-2*r*(G0+r*(K-K*U2))-4*r**3*a-2*r**3*b
L13, S13 = 1+2*rho*P-P*rho**2*l*n/4-2*P**3*rho**4*l*a+P**2*rho**3*b, 2-rho/2+P*rho**2*l*n+8*P**3*rho**4*l*a-2*P**2*rho**3*(2*a+b)
zero("(13.2): Lambda", sub(Lam2-L13))
zero("(13.2): XS", sub(XS2-S13))
gcom = 1+2*rho*P-16*P-8*rho**2*P**2*l*n-64*P**4*rho**4*l*a+16*P**3*rho**3*(2*a+b)
com = Q(1, 2)-rho**2*l*n*((1-de)/128-P/4)-3*P/4-3*P**2*rho/2+(1-de)*P*rho**3*b/32-P**2*rho**3*(2*a+b)/2-(1-de)*P**2*rho**4*l*a/16+2*P**3*rho**4*l*a
zero("gcom = 1-2 rho P-8P XS and com = ((1-delta) Lambda-gcom)/(32P)", gcom-(1-2*rho*P-8*P*S13), com-((1-de)*L13-gcom)/(32*P))
Hh = b+l*a+I*e
U = U1+I*U2
zero("(5.7): the terms of (3.4) and N/(ku)", 4/K*r*K*U2/(2*kbar)-2*P*rho*l*U2, 4/K*2*r**2*Hh/(K*U)-8*P**2*rho**2*Hh*(U1-I*U2)/n,
     (I*K/2-K*U/4+r*K*(U1-I*U2)/(2*kbar)-2*r**2*Hh/(K*U))/K-(I/2-U/4+rho*P*l*(U1-I*U2)/2-2*P**2*rho**2*Hh*(U1-I*U2)/n))

# ---- outer form: u_2 = kbar + y sin(psi), Y = sqrt(R) y, x = k sqrt(R) (here X), S = sin(psi)
X, Y = sp.symbols("X Y", positive=True)
S = sp.symbols("S", real=True)
rX = X**2*p**2
kX, lX, v2 = K+2*rX, 1/(1+2*X**2*P), Y*S/(X*p)            # v_2 = y sin(psi)
Lo, So = 1+rX**2*(-2*rX-v2)/2+rX**3*b, 2-2*rX*(G0+rX*(-2*rX-v2))-4*rX**3*a-2*rX**3*b
Lt, St = 1-X**6*P**2*(1-b)-X**3*P*Y*S/2, 2-X**2/2+8*X**2*P+4*X**6*P**2-2*X**6*P**2*(2*a+b)+2*X**3*P*Y*S
zero("(13.4)", Lo-Lt, So-St)
tau = sp.symbols("tau", real=True)                        # Im(fh conj U)/|U|^2 with U = sqrt(R) u, so Im(H/u) = 2R^2 sqrt(R) tau
A5 = 4/K*((K-2*rX)/4-rX*(kX+v2)/(2*kX)-2*rX**2*X*p*tau)
At = 1-4*X**2*P-2*X*P*lX*Y*S-8*X**5*P**2*tau
zero("(13.5)", A5-At)
G53 = 1-16*P-64*P**2*X**2-32*X**6*P**3*(1-(b+2*a)/2)-2*X*P*Y*S*(lX+8*X**2*P)-8*X**5*P**2*tau
F52 = Q(1, 2)+X*Y*S*(lX/16-(1-de)*X**2/64+X**2*P/2)+P*(2*X**2-(1-de)*X**6*(1-b)/32+X**6*P*(1-(b+2*a)/2))+X**5*P/4*tau-3*P/4
zero("(5.3) and (5.2) from (13.3)-(13.5)", At-8*P*St-G53, ((1-de)*Lt-G53)/(32*P)-F52)

# ---- section 6: q = 1/R - R^2 + cR h_R, v = u - i kbar = v1 + i v2, y^2 = |v|^2, Gamma from (1.3)
v1, V2, rr, q, ch, chf = sp.symbols("v1 v2 R q ch ch_phi", real=True)
y2 = v1**2+V2**2
Gy, chR = 2/rr+rr**2-2*ch-y2/4, q-1/rr+rr**2              # chR = cR h_R
k2 = k+2*rr
u_, v = v1+I*(k2+V2), v1+I*V2
B2y = -Gy+rr*(2*rr+V2)-I*rr/2*(v+2*I*rr)-2*(ch+chR+I*chf)
W6 = -2*q+y2/4+rr*V2-2*I*chf+I/4*(k-2*rr)*v
zero("(13.6)", B2y+I*k*v/4-W6)
im = sp.expand(sp.im(sp.expand(W6*(v1-I*(k2+V2)))))
zero("|u|^2 X arg(Zu), two forms", im-((2*q-y2/4-rr*V2)*(k2+V2)-2*chf*v1+(k-2*rr)*(y2+k2*V2)/4),
     im-(2*q*(k2+V2)-2*chf*v1+V2*((k-6*rr)*k2/4-y2/4)-rr*(y2+V2**2)))
zero("Lambda = R(q-R v_2/2) and XS = 2R(-q+R v_2+y^2/4)", 1+rr**2*(-2*rr-V2)/2+rr*chR-rr*(q-rr*V2/2),
     2-2*rr*(Gy+rr*(-2*rr-V2)+2*ch)-2*rr*chR-2*rr*(-q+rr*V2+y2/4))

# ---- section 7: u = kPb, Omega = (k/4)(1+2 rho P-P b_2), nu = 2/(1+8P)
b1, b2 = sp.symbols("b1 b2", real=True)
nu, Om, bb = 2/(1+8*P), K/4*(1+2*rho*P-P*b2), b1+I*b2
zero("k/2-nu Omega", K/2-nu*Om+K*P*nu/4*(2*(rho-4)-b2))
N = I*K/2*K*P*bb-(K*P*bb)**2/4+r*K**2*P**2*(b1**2+b2**2)/(2*kbar)-2*r**2*Hh
zero("N-i nu Omega u", N-I*nu*Om*K*P*bb-K**2*P**2*(-I*nu/4*bb*(2*(rho-4)-b2)-bb**2/4+rho*P*l*(b1**2+b2**2)/2-2*rho**2*Hh))
du = sp.symbols("du", real=True)
zero("(7.3): k/4 times the bracket", K/4*(r*K**2*n/(2*kbar)+4*r**3*a/kbar+(r-4/K**2)*K*du/2)-(rho*l*n/8+P**2*rho**3*l*a+(rho-4)*du/8))

# ---- (5.8): derivatives with respect to rho; a_rho = (b-2a)/rho etc. because ch = R^2 a and R d/dR(ch) = R^2 b
ar = (b-2*a)/rho
lr = sp.diff(l, rho)
zero("(5.8): (rho l)' = l^2 and the derivative L of (5.4)", sp.diff(rho*l, rho)-l**2, (1-U2+l*n/2+4*P**2*rho**2*l*a)+rho*(lr*n/2+4*P**2*(2*rho*l*a+rho**2*lr*a+rho**2*l*ar))
     - (1-U2+l**2*n/2+4*P**2*rho**2*l*(a+b-2*rho*P*l*a)))
zero("(5.8): k kbar L = 2R(kbar-u_2)-4R b'(R)", sub(K*kbar*(1-U2+l**2*n/2+4*P**2*rho**2*l*(a+b-2*rho*P*l*a))-2*r*(kbar-K*U2)-4*(1/r-r**2+r**2*b)))
D = sp.symbols("D", positive=True)
ND = 1-2*D+D**2+2*D**3-D**4
zero("(1.5) from (1-c)/(1-D)^3 = 1+c(1+D)/D^2", (1-D**3*(3-3*D+D**2)/ND)/(1-D)**3-1-D*(3-3*D+D**2)/ND*(1+D))
rt, C = sp.symbols("r C", real=True)
zero("(5.9): (1-rC)^2 Delta-1", (1-rt*C)**2*(1+2*rt*C+rt**2)-1-rt**2*((1-rt*C)**2-3*C**2+2*rt*C**3))
print("all true:", all(results), len(results))
raise SystemExit(not all(results))
