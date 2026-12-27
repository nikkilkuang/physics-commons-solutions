"""Torus symmetry at a null orbit: radial graph identities and a gauged soliton."""

import mpmath as mp
import sympy as sp


def graph_polynomial():
    x,y,z=sp.symbols("x y z",real=True)
    labels=(x,y,z)
    # Let the rotation with horizontal value d/dz generate translations.
    # The leading contact contraction is minus i_K(*dP), the harmonic conjugate.
    for m in range(1,9):
        w=(x+sp.I*y)**m
        harmonic=sp.re(w).expand()
        conjugate=sp.im(w).expand()
        grad=sp.Matrix([harmonic.diff(a) for a in labels])
        star=sp.Matrix(3,3,lambda i,j:sum(sp.LeviCivita(i,j,k)*grad[k] for k in range(3)))
        db=-star[2,:].T
        assert (db-sp.Matrix([conjugate.diff(a) for a in labels])).applyfunc(sp.expand)==sp.zeros(3,1)
        # An extra independent horizontal translation or rotation about this
        # line obstructs every higher homogeneous harmonic.
        V=sp.Poly(harmonic.diff(y),x,y)
        assert m==1 or not V.is_zero
        axis=(-y*harmonic.diff(x)+x*harmonic.diff(y)).expand()
        assert axis!=0
        radial=(x*x+y*y)**m
        assert sp.factor(radial.diff(x,2)+radial.diff(y,2)-4*m*m*(x*x+y*y)**(m-1))==0
    print("Eight leading harmonic/conjugate pairs, horizontal translations and the axis rotation test checked exactly.")


def soliton_area():
    x,y,g=sp.symbols("x y g", nonzero=True)
    F,G,phi,psi,lapse=sp.symbols("F G w1 w2 f", nonzero=True)
    eta=sp.Matrix([1,phi,psi])
    ax,ay=sp.Matrix([0,1,y]),sp.Matrix([0,1,x])
    block=-lapse**2*eta*eta.T+(F*ax*ax.T+G*ay*ay.T)/(lapse*g**2*(y-x))
    assert sp.factor(block.det()+F*G/g**4)==0
    # Independently approach the actual sheet in the full metric with its
    # physical singular stationary potential; cancellations need high precision.
    mp.mp.dps=90
    a,b,c,g0=map(mp.mpf,("1.2","0.7","1.4","1.3"))
    def point(s,t):
        p=t**3+b*t*t+c*t+a
        f=4*a*(1-s*s)
        h=4*t*(t*t+(a+b)*t+c)
        lapse=(t-s)/mp.root(p,3)
        op=2*(a*(1-s*s+s*t)+c*t+t*t*(t+b))/(g0*(t-s)**2)
        os=2*t*(a+c*s+b*s*t+s*t*t)/(g0*(t-s)**2)
        eta=mp.matrix([1,op,os])
        u,v=mp.matrix([0,1,t]),mp.matrix([0,1,s])
        mat=-lapse**2*eta*eta.T+(f*u*u.T+h*v*v.T)/(g0*g0*(t-s)*lapse)
        return mat,f*h/g0**4
    err=mp.mpf(0)
    for x0 in map(mp.mpf,("0.1","0.44","0.88")):
        for step in map(mp.mpf,("-0.000001","1e-9")):
            mat,area=point(x0,x0+step)
            err=max(err,abs(mp.det(mat)/area+1))
            assert area>0
    # At each end of the sheet just one angular generator survives.
    for s in (mp.mpf(0),mp.mpf(1)):
        t=s+mp.mpf("1e-10")
        mat,_=point(s,t)
        reduced=-(mat[0,0]*mat[1,1]-mat[0,1]**2)
        expected=4*mp.root(s**3+b*s*s+c*s+a,3)**2/g0**2
        assert abs(reduced/expected-1)<mp.mpf("1e-8")
    assert err<mp.mpf("1e-60")
    print("Full soliton orbit determinant through both signs, maximum relative discrepancy",
          mp.nstr(err,5),"; both one-axis limits positive.")


if __name__=="__main__":
    graph_polynomial()
    soliton_area()
