import sympy as sp
tau = sp.Symbol('tau')
def roots(a, b, mu, r, y):
    S = a**2 + b**2; c = a*b
    Y = (a**2 - y**2)*(y**2 - b**2)/y**2
    Xi = sp.diag(2, -2, 1, -1, 0)
    M0 = sp.Matrix([[0,0,2,0,0],[0,0,0,2,0],[-1,0,0,0,sp.Rational(3,2)],[0,-1,0,0,sp.Rational(3,2)],[0,0,-2,-2,0]])
    al1 = sp.sqrt(Y/2)*M0
    def sigF(xT, xr, xy, xP, xw):
        om, kP, kw = -xT, xP, xw
        Wy = -om*y**2 - kP + c*kw/y**2
        return sp.I*xy*al1 + (kw/y)*Xi + (Wy/Y)*(Xi*al1 - al1*Xi)
    # covector xi0 + tau dt, dt = dT + S dP + c dw
    out = {}
    for name, xi0 in {'latitude dy': (0,0,1,0,0), 'radial dr': (0,1,0,0,0), 'mixed dy+dP/3+dr/2': (0,sp.Rational(1,2),1,sp.Rational(1,3),0)}.items():
        xi = [xi0[0]+tau, xi0[1], xi0[2], xi0[3]+S*tau, xi0[4]+c*tau]
        Gs = sigF(*xi) + 3*sp.I*xi[4]/r*sp.eye(5)   # sigma(G) = sigma(F) - 3 k_w/x, x = i r
        P = sp.Poly(sp.expand(Gs.det()), tau)
        import mpmath; mpmath.mp.dps=40; cf=[complex(sp.N(cc,40)) for cc in P.all_coeffs()]; rts=[complex(z) for z in mpmath.polyroots(cf, maxsteps=500, extraprec=200)]
        out[name] = (P.degree(), rts)
    return out
for pars in [(3,1,20,5,2), (2,1,12,4,sp.Rational(3,2))]:
    print('a,b,mu,r,y =', pars)
    for k, (deg, rts) in roots(*[sp.Rational(v) for v in pars]).items():
        print('  ', k, 'deg', deg, 'roots', [f'{z.real:+.4f}{z.imag:+.4f}i' for z in rts])
# skewness test of sigma1(F) on a real covector: eigenvalues of -i*sigma(F)
