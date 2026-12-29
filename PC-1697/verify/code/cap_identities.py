"""sympy check of the identities used in the large-amplitude lemma (core region) and of the curvature formula."""
import sympy as sp
q = sp.symbols('q', positive=True); k1, k2, k3, Y, f1, f2, e1, e2, w, u, z = sp.symbols('k1 k2 k3 Y f1 f2 e1 e2 w u z'); s = sp.symbols('s', positive=True)
K = k1+k2+k3; A = f1**2+f2**2; E1 = (1+q**2*u**2)*A*Y; E2 = e1**2+e2**2; B = w**2*Y
F = {k1: -K*k1-Y+3+E1+E2+B, k2: -K*k2-Y+3+E1-E2-B, k3: -K*k3+3-E1-E2+B, Y: -2*k2*Y, f1: e1-k1*f1, f2: e2-k1*f2, e1: -(k2+k3)*e1+Y*(q**2*u**2*f1+q*u*f2), e2: -(k2+k3)*e2+Y*(q**2*u**2*f2-q*u*f1), u: w, w: (k2-k1-k3)*w-q**2*u*A, z: -k2*z}
D = lambda x: sum(sp.diff(x, v)*F[v] for v in F)
H = k1*k2+k1*k3+k2*k3+Y-3-E1+E2-B; G = q*(f1*e2-f2*e1)-w*Y; M = k1-k2-2*((f1*e1+f2*e2)+q*u*(f1*e2-f2*e1))
rho = (f1*e1+f2*e2)/A; I = -(f1*e2-f2*e1)/A; J = rho-q*u*I; mu = 2*A*J; w_ = -q*A*I/z**2; Q = q*u
# solution set of the constraints: w from G, k1=k2+mu from M, k3 from H; Y=z^2
def red(x):
    x = x.subs(Y, z**2).subs(w, w_).subs(k1, k2+mu); h = sp.together(H.subs(Y, z**2).subs(w, w_).subs(k1, k2+mu)); return sp.simplify(sp.together(x.subs(k3, sp.solve(h, k3)[0])))
print("G, M vanish:", red(G), red(M))
Sig2 = (E1-E2)/2-sp.Rational(3, 2)*B-mu*(k2-k3)/2; SigH = E1-E2+B
print("k2' = z^2... :", red(F[k2]-(sp.Rational(3, 2)-Y/2-sp.Rational(3, 2)*k2**2+Sig2)))
print("k3 (2k2+mu) =:", red(k3*(2*k2+mu)-(3-Y-k2**2+SigH-mu*k2)))
C = (k2**2-1)/z**3+1/z; print("C' = 2 z^-3 k2 Sig2:", red(D(C)-2*k2*Sig2/z**3))
print("k2'+k2k3 = 3-z^2-2k2^2-mu k2+E1-E2-B:", red(F[k2]+k2*k3-(3-Y-2*k2**2-mu*k2+E1-E2-B)))
print("(ln E)' = (2B-mu k3)/k2, E=eps z/k2:", red(k3-k2-F[k2]/k2-(2*B-mu*k3)/k2))
print("k2k3-k2^2-k2' = 2B-mu k3:", red(k2*k3-k2**2-F[k2]-2*B+mu*k3))
print("rho', I':", red(D(rho)-(-(rho**2-I**2)-(k3-mu)*rho+Q**2*z**2)), red(D(I)-(-(2*rho+k3-mu)*I+Q*z**2)))
print("A' = 2A(rho-k1):", red(D(A)-2*A*(rho-k1)))
print("J':", red(D(J)-(-(k3-mu)*J-rho**2+I**2+2*Q*rho*I-q*w*I)))
print("|R|' <= : R.R'-part", red(rho*D(rho)+I*D(I)-(-(rho+k3-mu)*(rho**2+I**2)+z**2*(Q**2*rho+Q*I))))
# equation for W=(t-1)/(t+1), t=R/(nu z), nu^2=q^2u^2-i q u
nu, nup = sp.symbols('nu nup'); R = rho-sp.I*I; t = sp.symbols('t'); Rs = nu*z*t; dR = -Rs**2-(k3-mu)*Rs+nu**2*z**2; dt = sp.simplify((dR/(nu*z)-t*(nup/nu-k2))); W = (t-1)/(t+1); print("w equation:", sp.simplify(dt*2/(t+1)**2-(-2*nu*z*W-sp.Rational(1, 2)*(k3-k2-mu+nup/nu)*(1-W**2))))
# curvature: metric -al(s)^2 dt^2/r^2+be(s)^2 dr^2/r^2+ds^2+ep(s)^2 dph^2
T, r, ph = sp.symbols('T r ph', positive=True); al, be, ep = [sp.Function(n)(s) for n in ('al', 'be', 'ep')]; x = (T, r, s, ph); g = sp.diag(-al**2/r**2, be**2/r**2, 1, ep**2); gi = g.inv()
Ga = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c])+sp.diff(g[d, c], x[b])-sp.diff(g[b, c], x[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Rm = lambda a, b, c, d: sp.diff(Ga[a][b][d], x[c])-sp.diff(Ga[a][b][c], x[d])+sum(Ga[a][c][e]*Ga[e][b][d]-Ga[a][d][e]*Ga[e][b][c] for e in range(4))
Kr = 0
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4): v = sp.simplify(Rm(a, b, c, d)); Kr += v*v*g[a, a]*gi[b, b]*gi[c, c]*gi[d, d]
a1, b1, c1 = al.diff(s)/al, be.diff(s)/be, ep.diff(s)/ep; Yb = 1/be**2; f = lambda k: k.diff(s)+k**2
print("Kretschmann:", sp.simplify(sp.expand(Kr-(4*(f(a1)**2+f(b1)**2+f(c1)**2+(Yb+a1*b1)**2+(a1*c1)**2+(b1*c1)**2)+8*Yb*(a1-b1)**2))))
