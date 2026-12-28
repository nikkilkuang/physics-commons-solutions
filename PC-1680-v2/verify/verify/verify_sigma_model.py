"""Exact test over F_p of the reduction used in Part 2, on the CHT family (random points):
 (1) rho^2 = -det G = c^2 Gx Gy' /(x-y)^4 with Gx = G(x), Gy' = -G(y), c = 2/(1-mn), so rho = sqrt(Gx Gy') R, R = c/(x-y)^2;
 (2) d chi_A = (tau/rho) f_AB * d a^B is closed;
 (3) d_x(Gx R Phi^-1 d_x Phi)+d_y(Gy' R Phi^-1 d_y Phi) = 0 for the 3x3 matrix Phi(f, chi) (at a point where chi is normalised to 0);
 (4) the formula tr U^2 = (taudot/tau)^2 + 2 tau^-1 f^AB chidot_A chidot_B + tr (f^-1 fdot)^2 (symbolic).
Run: python3 verify_sigma_model.py"""
import random, time, sympy as sp
from fpjets import *
t0 = time.time(); rnd = random.Random(5); done = 0; h2 = iv(2)
while done < 12:
    x0, y0, m, n, l = [rnd.randrange(p) for _ in range(5)]; g = metric(x0, y0, m, n, l, scaled=False)
    if g is None: continue
    X, Y = J(x0, 1), J(y0, 0, 1); G = [r[:3] for r in g[:3]]
    det = lambda M: M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    Gx = (1-X*X)*(1+m*X)*(1+n*X); Gy = -((1-Y*Y)*(1+m*Y)*(1+n*Y)); R = (X-Y).inv()**2*(2*iv(1-m*n))
    assert (det(G)+Gx*Gy*R*R).c == (0,)*6                                                    # (1), as a 2-jet
    f = [r[1:] for r in G[1:]]; tau = f[0][0]*f[1][1]-f[0][1]*f[1][0]; fi = minv(f)
    a = [fi[A][0]*G[0][1]+fi[A][1]*G[0][2] for A in range(2)]
    # rho^-1 *dx = dy/(Gy R), rho^-1 *dy = -dx/(Gx R):  chi_{A,y} = tau f_AB a^B_x/(Gy R), chi_{A,x} = -tau f_AB a^B_y/(Gx R)
    cy = [tau*(f[A][0]*a[0].dx()+f[A][1]*a[1].dx())*(Gy*R).inv() for A in range(2)]          # 1-jets
    cx = [-tau*(f[A][0]*a[0].dy()+f[A][1]*a[1].dy())*(Gx*R).inv() for A in range(2)]
    for A in range(2): assert cy[A].dx().c[0] == cx[A].dy().c[0]                              # (2)
    chi = [J(0, cx[A].c[0], cy[A].c[0], cx[A].c[1]*h2, cx[A].c[2], cy[A].c[2]*h2) for A in range(2)]
    ti = tau.inv(); Ph = [[ti, -ti*chi[0], -ti*chi[1]], [-ti*chi[0], f[0][0]+ti*chi[0]*chi[0], f[0][1]+ti*chi[0]*chi[1]], [-ti*chi[1], f[0][1]+ti*chi[0]*chi[1], f[1][1]+ti*chi[1]*chi[1]]]
    Pi = minv(Ph); Sx = mmul(Pi, [[e.dx() for e in r] for r in Ph]); Sy = mmul(Pi, [[e.dy() for e in r] for r in Ph])
    for i in range(3):
        for k in range(3): assert ((Gx*R*Sx[i][k]).dx()+(Gy*R*Sy[i][k]).dy()).c[0] == 0       # (3)
    assert (det(Ph)-1).c == (0,)*6; done += 1
print("(1)-(3) hold exactly at %d random points of F_p^5  (%.1f s)" % (done, time.time()-t0))
f11, f12, f22, d11, d12, d22, c1, c2 = sp.symbols('f11 f12 f22 d11 d12 d22 c1 c2'); e = sp.symbols('e')
def Phm(f_, c_):
    T_ = f_.det(); c_ = sp.Matrix(c_); return sp.Matrix(sp.BlockMatrix([[sp.Matrix([[1/T_]]), -c_.T/T_], [-c_/T_, f_+c_*c_.T/T_]]).as_explicit())
f_ = sp.Matrix([[f11, f12], [f12, f22]]); d_ = sp.Matrix([[d11, d12], [d12, d22]])
P0 = Phm(f_, [0, 0]); P1 = Phm(f_+e*d_, [e*c1, e*c2]).diff(e).subs(e, 0); U_ = P0.inv()*P1
T_ = f_.det(); W_ = f_.inv()*d_; rhs = W_.trace()**2+2*(sp.Matrix([[c1, c2]])*f_.inv()*sp.Matrix([c1, c2]))[0]/T_+(W_*W_).trace()
assert sp.simplify((U_*U_).trace()-rhs) == 0; print("(4) tr U^2 formula verified  (%.1f s)" % (time.time()-t0))
