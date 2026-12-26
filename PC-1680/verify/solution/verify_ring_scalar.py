"""Exact separated stationary wave operator, boundary conditions and throat bound."""
import sympy as s


z, x, y, u, v, a, b = s.symbols("z x y u v a b", real=True)
lam, n = s.symbols("lam n", real=True)
root_n = s.symbols("root_n", nonnegative=True)


def G(z):
    return (1-z**2)*(1+lam*z+n*z**2)


def polys(z):
    alpha = n*(1-z**2)*(-(1+lam**2)-n*(1-n)+lam*z*(2-3*n)-(1-lam**2)*z**2)
    beta = (1+lam**2+lam*z*(1+(1-n)**2)-n*z**2*(2*lam**2+n*(1-n))
            -lam*n**2*z**3*(3-2*n)-n**2*z**4*(1-lam**2+n*(1-n)))
    gamma = lam*root_n*(1-z**2)*(lam-(1-n**2)*z-lam*n*z**2)
    return alpha, beta, gamma


def angular_numerators(z, a, b):
    alpha, beta, gamma = polys(z)
    return beta*a**2+2*gamma*a*b-alpha*b**2, alpha*a**2-2*gamma*a*b-beta*b**2


def wave_separation():
    # Eq. (3) of the metric with both positive common factors removed.
    ax, bx, cx = polys(x)
    ay, by, cy = polys(y)
    F = (G(x)*(1-y**2)*(((1-n)**2-lam**2)*(1+n)+y*lam*(1-lam**2+2*n-3*n**2))
         +G(y)*(2*lam**2+x*lam*((1-n)**2+lam**2)+x**2*((1-n)**2-lam**2)*(1+n)
                +x**3*lam*(1-lam**2-3*n**2+2*n**3)-x**4*(1-n)*n*(-1+lam**2+n**2)))
    J = ((1-x**2)*(1-y**2)*lam*root_n*(x-y)
         *(1+lam**2-n**2+2*(x+y)*lam*n-x*y*n*(1-lam**2-n**2)))
    assert s.expand(F-G(x)*ay-G(y)*bx) == 0
    assert s.expand(J-G(x)*cy+G(y)*cx) == 0
    # Conjugate the entire meridional divergence, retaining a general two-variable amplitude.
    W = s.Function("W")(x,y)
    d = x-y
    def op(t):
        return d**2*(s.diff(G(x)*s.diff(t,x)/d**2,x)-s.diff(G(y)*s.diff(t,y)/d**2,y))
    S = lambda w: -lam*w-2*n*w**2
    expected = s.diff(G(x)*s.diff(W,x),x)-s.diff(G(y)*s.diff(W,y),y)+(S(x)-S(y))*W
    assert s.simplify(op(d*W)/d-expected) == 0
    print("PASS  metric angular separation and full wave-amplitude conjugation")


def boundaries():
    Bx, By = angular_numerators(z, a, b)
    for axis in (-1,1):
        P = 1+axis*lam+n
        assert s.factor(Bx.subs(z,axis)-(1-n)**2*P**2*a**2) == 0
    assert s.factor(By.subs(z,-1)+(1-n)**2*(1-lam+n)**2*b**2) == 0
    sub = {lam:u*(1+v*v),n:u*u*v*v,root_n:u*v}
    D = a*v*(1+u*u)+b*u*(1+v*v)
    residue = (1-u*u)*(1-u*u*v**4)*D**2/u**2
    assert s.factor(By.subs(sub).subs(z,-1/u)-residue) == 0
    rho = s.symbols("rho")
    ym = -1/u+rho
    gap_value = (1-v**2)/(u*v**2)
    assert s.factor(-G(z).subs(sub).subs(z,ym)-u*u*v*v*(ym**2-1)*rho*(rho+gap_value)) == 0
    print("PASS  both polar rods, the ring rod, synchronized horizon and throat scale")


def trapped_ray():
    U, V = s.Rational(1,5), s.Rational(99,100)
    ratio = s.factor(V*(1+U**2)/(U*(1+V**2)))
    assert ratio == s.Rational(51480,19801)
    sub = {lam:U*(1+V**2), n:U**2*V**2, root_n:U*V}
    Bx, By = angular_numerators(z,-1,ratio)
    Vx, Vy = (s.factor((B/(G(z)*(1-n)**2)).subs(sub)) for B in (Bx,By))
    cx = Vx.subs(z,0)
    py2 = s.factor((-cx-Vy.subs(z,-4))/(-G(z).subs(sub).subs(z,-4)))
    assert py2==s.Rational(1019272768507408,8568430360572603)
    px = s.Poly(s.cancel(Vx-cx).as_numer_denom()[0], z)
    py = s.Poly(s.cancel(Vy+cx).as_numer_denom()[0], z)
    assert px.count_roots(-1,1)==2 and px.eval(0)==0
    assert px.count_roots(s.Rational(-384,1000),s.Rational(-383,1000))==1
    assert py.count_roots(-5,-1)==2
    for lo,hi in ((-4566,-4565),(-3003,-3002)):
        assert py.count_roots(s.Rational(lo,1000),s.Rational(hi,1000))==1
    assert (Vx-cx).subs(z,-s.Rational(1,10))<0 and (Vy+cx).subs(z,-4)<0
    print("PASS  exact trapped exterior null orbit, meridional turning-point counts and momenta")


def throat():
    C = 1-u*u
    sub = {lam:2*u,n:u*u,root_n:u}
    polar, ring = -1,(1+u*u)/(2*u)
    Bx, By = angular_numerators(x, polar,ring)
    Ge = G(x).subs(sub)
    Vx = s.factor(Bx.subs(sub)/(Ge*C**2))
    Vy = s.factor(By.subs(sub)/(Ge*C**2))
    D = 1-u*z
    coord = (z-u)/D
    J = s.diff(coord,z)
    assert s.factor(J-C/D**2)==0
    assert s.factor(-Ge.diff(x,2).subs(x,-1/u)/2-C)==0
    Fx = D*s.Function("A")(z)
    tx = -s.diff(Ge.subs(x,coord)*s.diff(Fx,z)/J,z)/J+(2*u*coord+2*u*u*coord**2)*Fx
    assert s.simplify(tx/(D*C)+s.diff((1-z*z)*s.diff(s.Function("A")(z),z),z)) == 0
    V = 1/(1-z*z)+z*z/4-s.Rational(5,4)
    assert s.factor((Vx.subs(x,coord)+Vy.subs(x,-1/u))/C-V)==0
    m=s.symbols("m", positive=True)
    F=(1-z*z)**(m/2)
    delta = -s.diff((1-z*z)*F.diff(z),z)+m*m*F/(1-z*z)-m*(m+1)*F
    assert s.factor(delta/F)==0
    # Integrating this derivative proves the moment identity for every positive m.
    w = s.symbols("w", positive=True)
    test = (w**(m+1)-2*z*s.diff(z*w**(m+1),w))/w**m
    assert s.expand(s.simplify(test).subs(w,1-z*z)-(1-(2*m+3)*z*z))==0
    upper = -m*m/4+m+s.Rational(1,4)+m*m/(4*(2*m+3))
    k=s.symbols("k")
    shifted = s.Poly(s.cancel((-4*(2*m+3)*upper).subs(m,5+k)),k)
    assert all(c>0 for c in shifted.all_coeffs())
    lower = -m*m/4+m+s.Rational(1,4)
    assert all(lower.subs(m,M)>0 for M in range(5))
    print("PASS  universal throat angular operator; polar 5 upper bound", upper.subs(m,5))
    print("PASS  throat sign changes between polar weights 4 and 5")


if __name__ == "__main__":
    wave_separation()
    boundaries()
    trapped_ray()
    throat()
