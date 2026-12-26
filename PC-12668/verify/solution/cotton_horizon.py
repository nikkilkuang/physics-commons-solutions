"""Checks for the Cotton condition and the constant-curvature leaf equations."""
import numpy as np
import sympy as sp


def conformal_and_toric():
    x = sp.symbols("x", positive=True)
    # For g=A dx^2+B dphi^2+C dpsi^2, use its three sectional curvatures
    # in proper distance, then form Cotton_{x i i} from the Schouten tensor.
    def cotton(A, B, C):
        def radial(F):
            return -(F.diff(x, 2)/2-F.diff(x)**2/(4*F)
                     -A.diff(x)*F.diff(x)/(4*A))/(A*F)
        k1, k2 = radial(B), radial(C)
        k3 = -B.diff(x)*C.diff(x)/(4*A*B*C)
        P = [(k1+k2-k3)/2, (k1+k3-k2)/2, (k2+k3-k1)/2]
        return [sp.factor(F*P[i].diff(x)-F.diff(x)*(P[0]-P[i])/2)
                for i,F in enumerate((B,C),1)]
    # A three-metric conformal to the round sphere in Hopf coordinates.
    f=(1+x+x*x)**2
    assert cotton(f/(4*x*(1-x)),f*x,f*(1-x)) == [0,0]
    p=sp.Rational(1,2)*(1-x)+2*x
    g=(p*p/(4*x*(1-x)),x/(8*p),8*(1-x)/p)
    C=cotton(*g)
    assert cotton(*(f*entry for entry in g)) == C
    vals=[sp.factor(c.subs(x,sp.Rational(1,2))) for c in C]
    assert all(v != 0 for v in vals)
    print("Nonaxial electric two-circle metric at k=2, x=1/2, "
          "two intrinsic Cotton components:", *vals)
    return np.array(vals,dtype=float)


def coordinate_check(reference):
    # Full coordinate Christoffels, off the diagonal latitude in the actual
    # two-circle example. Differentiate the connection by complex steps and
    # differentiate the real Schouten by a fourth-order stencil.
    def G(x):
        p=(1-x)/2+2*x
        return np.diag([p*p/(4*x*(1-x)),x/(8*p),8*(1-x)/p])
    def connection(x):
        dx=3.e-5
        dg=(-G(x+2*dx)+8*G(x+dx)-8*G(x-dx)+G(x-2*dx))/(12*dx)
        d=np.zeros((3,3,3),dtype=np.result_type(x,float))
        d[0]=dg
        return np.einsum('ad,bcd->abc',np.linalg.inv(G(x)),
                         (d+d.swapaxes(0,1)-np.moveaxis(d,0,2))/2)
    def schouten(x):
        ga=connection(x)
        d0=np.imag(connection(x+1.e-15j))/1.e-15
        Ric=(d0[0].copy()+np.einsum('aad,dbc->bc',ga,ga)
             -np.einsum('acd,dba->bc',ga,ga))
        Ric[:,0]-=np.einsum('aba->b',d0)
        return Ric-G(x)*np.trace(np.linalg.solve(G(x),Ric))/4
    x=.5
    eps=.002
    derivative=(-schouten(x+2*eps)+8*schouten(x+eps)-8*schouten(x-eps)
                +schouten(x-2*eps))/(12*eps)
    ga=connection(x)
    sch=schouten(x)
    cov=-np.einsum('dij,dk->ijk',ga,sch)-np.einsum('dik,jd->ijk',ga,sch)
    cov[0]+=derivative
    calc=np.array([cov[0,i,i]-cov[i,0,i] for i in (1,2)])
    error=max(abs(calc-reference)/(1+abs(reference)))
    print(f"Independent full-coordinate Cotton discrepancy {error:.3g}.")
    assert error<2.e-6


def leaf_equations():
    l=sp.symbols("l")
    u,b=sp.Function("u")(l),sp.Function("b")(l)
    k=sp.symbols("k",real=True)
    U=-8*sp.exp(-3*u)+6*sp.exp(-4*u)
    # Physical radial derivative, external warp and physical orbit radius.
    A=sp.exp(u/2)/2
    B=b*sp.exp(-u)
    D=lambda f:sp.exp(u)*f.diff(l)
    rhs=A**2*k-sp.Rational(1,8)*B**2/A**2  # (2/3) E^2 = 1/8 at r=1
    residual=D(A**2*B*D(B))-rhs
    residual=residual.subs({
        b.diff(l,2):b*(U/2-3*u.diff(l)**2/4),
        u.diff(l,2):-2*b.diff(l)*u.diff(l)/b-sp.diff(U,u)/3})
    constraint=k+b**2*(U/2+3*u.diff(l)**2/4)
    assert sp.simplify(residual.expand().subs(b.diff(l)**2,constraint))==0
    assert sp.simplify(sp.log(b).diff(l,2).subs(b.diff(l,2),b*(U/2-3*u.diff(l)**2/4))
                       .subs(b.diff(l)**2,constraint)+k/b**2+3*u.diff(l)**2/2)==0
    print("The physical angular Einstein identity and the logarithmic concavity identity "
          "hold for arbitrary leaf curvature.")


if __name__=='__main__':
    coordinate_check(conformal_and_toric())
    leaf_equations()
