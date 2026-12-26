"""Exact algebra for the spin-one radial estimates, with M=a=1."""
import sympy as sp


def check():
    m, w, x = sp.symbols('m w x', positive=True)
    ell2, z = sp.symbols('L2 z', real=True)
    eta = w*(m-2*w)
    b = 2*w
    kx = w*x+b-(m-2*w)/x

    def dy(expr):
        return x*sp.diff(expr, x)

    assert sp.simplify(dy(dy(kx))-kx+b) == 0
    assert sp.simplify(dy(kx)**2-(kx-b)**2-4*eta) == 0
    assert sp.simplify(4*w*(1+x)-2*kx-2*dy(kx)) == 0
    for s in (-1, 1):
        bare = (m+s*z)**2/(1-z**2)-w**2*z**2+2*w*s*z-s
        shifted = bare+w**2-2*m*w+(s+sp.Rational(1,2))**2
        square = (m+s*z-w*(1-z**2))**2/(1-z**2)+4*w*s*z+s**2+sp.Rational(1,4)
        assert sp.factor(shifted-square) == 0
        u = sp.Function('u')(x)
        raw = x**(-s-sp.Rational(1,2))*u
        lam = ell2-(s+sp.Rational(1,2))**2
        radial = (x**(-2*s)*sp.diff(x**(2*s+2)*sp.diff(raw,x),x)
                  +(kx**2-2*sp.I*s*kx+4*sp.I*s*w*(1+x)-lam)*raw)
        assert sp.simplify(x**(s+sp.Rational(1,2))*radial-dy(dy(u))
                           -(kx**2-ell2+2*sp.I*s*dy(kx))*u) == 0

        k, p, shift = sp.symbols('k p b',real=True)
        def derivative(expr):
            return sp.diff(expr,k)*p+sp.diff(expr,p)*(k-shift)

        a0 = ell2-sp.Rational(1,4)-2*k**2
        form = sp.Matrix([
            [k*(k*k-ell2)+(k-shift)/2, (-p+sp.I*s*a0)/2],
            [(-p-sp.I*s*a0)/2, k],
        ])
        evolution = sp.Matrix([[0,1],[ell2-k*k-2*sp.I*s*p,0]])
        deriv = form.applyfunc(derivative)+evolution.H*form+form*evolution
        assert deriv.applyfunc(sp.expand) == sp.zeros(2)
        det = sp.expand(form.det()).subs(p*p,(k-shift)**2+4*eta)
        assert sp.factor(4*det+(ell2-sp.Rational(1,4))**2+shift**2+4*eta) == 0

        reversal = sp.Matrix([[a0-sp.I*s*p,2*sp.I*s*k],
                              [-sp.I*s*(k-shift+2*k*(k*k-ell2)),a0+sp.I*s*p]])
        identity = reversal.applyfunc(derivative)+reversal*evolution-evolution.conjugate()*reversal
        assert identity.applyfunc(sp.expand) == sp.zeros(2)

    t, inv, offset, gamma, n = sp.symbols('t eta offset gamma n',real=True,positive=True)
    coeff = sp.symbols('sigma',real=True)
    q = t+offset-inv/t
    p = t+inv/t
    sub = (gamma-n)**2-ell2-2*sp.I*coeff*n*q+2*sp.I*coeff*gamma*(q-p)
    three = (-2*sp.I*coeff*n*t
             + (gamma-n)**2-ell2+2*sp.I*coeff*offset*(gamma-n)
             + 2*sp.I*coeff*inv*(n-2*gamma)/t)
    assert sp.expand(sub-three) == 0
    print('Angular square, separated radial equation, spin reversal, current and determinant: exact.')
    print('Both end expansions satisfy the three-term recurrence exactly.')


if __name__ == '__main__':
    check()
