"""The Pomeransky-Sen'kov metric, typed in from hep-th/0612005, eqs. (1)-(3) (paper.tex),
with the sign flipped to mostly plus.  Generic in the number type (Jets or numbers).
Parameters: la, nu, sqnu = sqrt(nu), k, C = sqrt((1+nu)^2-la^2).
Coordinate order used in all my code:  (X^0, phi, psi, x, y or j)."""

def Gf(z, la, nu):
    return (1-z*z)*(1+la*z+nu*z*z)

def Hf(x, y, la, nu):
    return (1+la**2-nu**2) + 2*la*nu*(1-x*x)*y + 2*la*x*(1-y*y*nu**2) + (x*x)*(y*y)*(nu*(1-la**2-nu**2))

def Jf(x, y, la, nu, sqnu, k):
    pre = 2*k**2*la*sqnu/(1-nu)**2
    return (1-x*x)*(1-y*y)*pre/(x-y) * ((1+la**2-nu**2) + 2*(x+y)*la*nu - x*y*(nu*(1-la**2-nu**2)))

def Ff(x, y, la, nu, k):
    pre = 2*k**2/(1-nu)**2
    A = Gf(x, la, nu)*(1-y*y)*(((1-nu)**2-la**2)*(1+nu) + y*la*(1-la**2+2*nu-3*nu**2))
    x2 = x*x
    P = (2*la**2 + x*la*((1-nu)**2+la**2) + x2*(((1-nu)**2-la**2)*(1+nu))
         + x2*x*(la*(1-la**2-3*nu**2+2*nu**3)) - x2*x2*((1-nu)*nu*(-1+la**2+nu**2)))
    d = x-y
    return (A + Gf(y, la, nu)*P)*pre/(d*d)

def Omega_num(x, y, la, nu, sqnu, k, C):
    """Omega = (Op dphi + Os dpsi)/H(y,x);  returns (Op, Os)"""
    pre = -2*k*la*C
    Os = (1-x*x)*y*(pre*sqnu)
    Op = (1+y)*((1+la-nu) + (x*x)*y*(nu*(1-la-nu)) + 2*nu*x*(1-y))*(pre/(1-la+nu))
    return Op, Os

def raw_metric(x, y, la, nu, sqnu, k, C):
    """mostly plus.  returns the orbit matrix G[I][J] (I,J = X^0,phi,psi), g_xx, g_yy"""
    A = Hf(x, y, la, nu)      # H(x,y)
    B = Hf(y, x, la, nu)      # H(y,x)
    F1 = Ff(x, y, la, nu, k)
    F2 = Ff(y, x, la, nu, k)
    J = Jf(x, y, la, nu, sqnu, k)
    Op, Os = Omega_num(x, y, la, nu, sqnu, k, C)
    iA = 1/A
    iB = 1/B
    iAB = iA*iB
    # (B/A)(dt+O/B)^2 = (B/A) dt^2 + 2 (O/A) dt + O^2/(AB)
    g00 = -(B*iA)
    g01 = -(Op*iA)
    g02 = -(Os*iA)
    g11 = -(Op*Op*iAB) - F1*iB
    g12 = -(Op*Os*iAB) - J*iB
    g22 = -(Os*Os*iAB) + F2*iB
    d = x-y
    Lam = A*(2*k**2/(1-nu)**2)/(d*d)
    gxx = Lam/Gf(x, la, nu)
    gyy = -(Lam/Gf(y, la, nu))
    return [[g00, g01, g02], [g01, g11, g12], [g02, g12, g22]], gxx, gyy

def params(t, sqrt):
    """u, la, nu, sqnu, C, c, w for given t (sqrt(t)(1+u^2)=2u(1+t), smaller root)"""
    w = sqrt(t)
    b = (1+t)/w
    # u + 1/u = 2 b  ->  u = b - sqrt(b^2-1) = 1/(b+sqrt(b^2-1))
    u = 1/(b + sqrt(b*b-1))
    la = u*(1+t)
    nu = u*u*t
    sqnu = u*w
    C = sqrt((1-u*u)*(1-u*u*t*t))
    c = (1-u)/u
    return dict(t=t, w=w, u=u, la=la, nu=nu, sqnu=sqnu, C=C, c=c, k=1/u)
