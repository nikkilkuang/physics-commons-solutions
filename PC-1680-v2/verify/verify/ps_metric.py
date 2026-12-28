"""Pomeransky-Sen'kov metric (hep-th/0612005, Eqs. (1)-(3)), flipped to mostly-plus signature, as exact sympy
expressions in x, y, u, w with t = w^2, lambda = u(1+t), nu = u^2 t, sqrt(nu) = u w.
The square root s = sqrt((1+nu)^2-lambda^2) = sqrt((1-u^2)(1-u^2 t^2)) is kept as a symbol with s^2 replaced.
Orbit basis order: (T, d_phi, d_psi), phi = ring angle, psi = polar angle.  Scale k = 1."""
import sympy as sp
x, y, u, w, s = sp.symbols('x y u w s')
t = w**2
lam = u*(1+t); nu = u**2*t; rnu = u*w
S2 = (1-u**2)*(1-u**2*t**2)
def Hf(a, b):
    return (1+lam**2-nu**2+2*lam*nu*(1-a**2)*b+2*a*lam*(1-b**2*nu**2)+a**2*b**2*nu*(1-lam**2-nu**2))
def Gf(a):
    return (1-a**2)*(1+lam*a+nu*a**2)
def Jnum(a, b):   # J = 2 k^2 Jnum /((a-b)(1-nu)^2)
    return (1-a**2)*(1-b**2)*lam*rnu*(1+lam**2-nu**2+2*(a+b)*lam*nu-a*b*nu*(1-lam**2-nu**2))
def Fnum(a, b):   # F = 2 k^2 Fnum /((a-b)^2 (1-nu)^2)
    return (Gf(a)*(1-b**2)*(((1-nu)**2-lam**2)*(1+nu)+b*lam*(1-lam**2+2*nu-3*nu**2))
            + Gf(b)*(2*lam**2+a*lam*((1-nu)**2+lam**2)+a**2*((1-nu)**2-lam**2)*(1+nu)
                     + a**3*lam*(1-lam**2-3*nu**2+2*nu**3)-a**4*(1-nu)*nu*(-1+lam**2+nu**2)))
# one-form Omega = -(2 lam s/H(y,x)) * (o_psi dpsi + o_phi dphi)
o_psi = (1-x**2)*y*rnu
o_phi = (1+y)*(1+lam-nu+x**2*y*nu*(1-lam-nu)+2*nu*x*(1-y))   # divided by (1-lam+nu)
den_phi = 1-lam+nu
