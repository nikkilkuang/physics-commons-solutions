"""Exact polynomial algebra (fmpz_mpoly, variables x,y,u,w=sqrt(t)); la=u(1+w^2), nu=u^2w^2, sqrt(nu)=u w.
Removes the apparent pole 1/H(y,x) of the PS metric and the trivial factors 1+y, 1-x^2, 1+u y.
Every division below is checked to be exact.  Writes nothing; import and call build()."""
import time
from flint import fmpz_mpoly_ctx, Ordering

def exdiv(p, q, what):
    a, r = divmod(p, q)
    if not r.is_zero():
        raise ArithmeticError('division not exact: '+what)
    assert a*q == p
    return a

def build():
    C = fmpz_mpoly_ctx.get(('x', 'y', 'u', 'w'), Ordering.lex)
    x, y, u, w = C.gens()
    one = x**0
    t = w*w
    la = u*(1+t); nu = u*u*t; sq = u*w
    sm = (1-u)*(1-u*t); sp = (1+u)*(1+u*t)
    assert sm == 1+nu-la and sp == 1+nu+la
    def G(z): return (1-z*z)*(1+la*z+nu*z*z)
    def H(x, y): return 1+la**2-nu**2+2*la*nu*(1-x**2)*y+2*x*la*(1-y**2*nu**2)+x**2*y**2*nu*(1-la**2-nu**2)
    def Fh(x, y):
        return (G(x)*(1-y**2)*(((1-nu)**2-la**2)*(1+nu)+y*la*(1-la**2+2*nu-3*nu**2))
                + G(y)*(2*la**2+x*la*((1-nu)**2+la**2)+x**2*((1-nu)**2-la**2)*(1+nu)
                        + x**3*la*(1-la**2-3*nu**2+2*nu**3)-x**4*(1-nu)*nu*(-1+la**2+nu**2)))
    R = x-y
    A = H(x, y); B = H(y, x)
    F1 = Fh(x, y); F2 = Fh(y, x)
    J = (1-x**2)*(1-y**2)*la*sq*(1+la**2-nu**2+2*(x+y)*la*nu-x*y*nu*(1-la**2-nu**2))
    of = (1+y)*(1+la-nu+x**2*y*nu*(1-la-nu)+2*nu*x*(1-y))
    os = (1-x**2)*y
    ax = 1-x**2; ay = 1+y
    q2 = (1-nu)**2*R**2
    P1 = exdiv(2*la**2*sp*q2*of**2+sm*A*F1, B*ay, 'P1')
    P3 = exdiv(2*la**2*sp*sq*q2*of*os+R*A*J, B*ay*ax, 'P3')
    P2 = exdiv(-2*la**2*sm*sp*nu*q2*os**2+A*F2, B*ax, 'P2')
    E = exdiv(P1*P2+sm*ay*ax*P3**2, A, 'E')
    WF = exdiv(F2*of+sm*sq*R*J*os, B*ay*ax, 'WF')
    WS = exdiv(R*J*of-sm*sq*F1*os, B*ay*ax, 'WS')
    PP = 4*F2-4*R*J-F1
    # identity F(x,y)F(y,x)+J^2 = -rho^2 H(x,y)H(y,x), i.e. F1 F2 + R^2 J^2 = (1-nu)^2 ... G(x)G(y) A B
    lhs = F1*F2+R**2*J**2
    fac = exdiv(lhs, G(x)*G(y)*A*B, 'det')
    # horizon: R^2 WF/E at y=-1/u does not depend on x
    out = dict(A=A, B=B, P1=P1, P2=P2, P3=P3, E=E, WF=WF, WS=WS, PP=PP, detfac=fac)
    for nm, W in (('YF', WF), ('YS', WS)):
        num = R**2*W
        def athor(p):
            """u^dy p(x,-1/u)"""
            dy = p.degrees()[1]
            s = 0*one
            for m, c in p.terms():
                s += C.from_dict({(m[0], 0, m[2]+dy-m[1], m[3]): c*(-1)**m[1]})
            return s, dy
        n1, d1 = athor(num); n2, d2 = athor(E)
        # n1/u^d1 : n2/u^d2 = const(u,w):  use the coefficient of x^0
        def x0(p):
            return C.from_dict({m: c for m, c in p.terms() if m[0] == 0})
        a0, b0 = x0(n1), x0(n2)
        assert n1*b0 == n2*a0, 'horizon not rigid'
        num_c = a0*u**d2; den_c = b0*u**d1
        g = num_c.gcd(den_c)
        num_c = exdiv(num_c, g, 'g'); den_c = exdiv(den_c, g, 'g')
        out[nm] = exdiv(den_c*num-num_c*E, 1+u*y, nm)
        out[nm+'n'] = num_c; out[nm+'d'] = den_c
    return C, out

if __name__ == '__main__':
    t0 = time.time()
    C, o = build()
    print('all divisions exact, %.2f s' % (time.time()-t0))
    for k, p in o.items():
        print('%-7s degrees (x,y,u,w)=%s, %d terms' % (k, p.degrees(), len(p)))
    print('detfac =', o['detfac'].factor())
    for k in ('YFn', 'YFd', 'YSn', 'YSd'): print(k, o[k].factor())
    for k in ('P1', 'P2', 'P3', 'E', 'WF', 'WS', 'YF', 'YS'):
        c, f = o[k].factor()
        print(k, c, [(str(g)[:60], e) for g, e in f])
