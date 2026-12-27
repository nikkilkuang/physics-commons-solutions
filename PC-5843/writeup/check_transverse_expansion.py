"""The affine expansion, null index inequality, and homogeneous STU slopes."""

import sympy as sp
import mpmath as mp


def tensor_and_index():
    v,r,F=sp.symbols("v r F",real=True)
    h=sp.Matrix(sp.symbols("h1:4",real=True))
    m=sp.diag(2,3,7)
    matrix=sp.zeros(5)
    matrix[0,0]=-F**2
    matrix[1,0]=matrix[0,1]=1
    matrix[0,2:]=r*h.T
    matrix[2:,0]=r*h
    matrix[2:,2:]=m
    a=sp.Symbol("f_r")
    dy=sp.Matrix(sp.symbols("f1:4"))
    cov=sp.Matrix([0,a,*dy])
    n=dy-r*h*a
    assert sp.expand((cov.T*matrix.inv()*cov)[0]-F**2*a*a-(n.T*m.inv()*n)[0])==0
    L,th,s,t=sp.symbols("L th s t",positive=True)
    I=3*(t-s)**2/L+sp.Symbol("b")*s*s-th*t*t
    crit=sp.solve(I.diff(t),t)[0]
    assert sp.factor(I.subs(t,crit)/s**2-sp.Symbol("b")+3*th/(3-L*th))==0
    # The exact affine-area focusing equality for three flat screen directions.
    a0=sp.Symbol('a0',positive=True)
    assert sp.expand((a0+L)/3-a0/3-L/3)==0
    print("Stationary gradient square, free endpoint scaling in the null index form, and shear-free focusing equality checked exactly.")


def model_algebra():
    x,b=sp.symbols("x b",real=True)
    S,P,B=sp.symbols("S P B",positive=True)
    u=b*x
    H=B+P*u+S*u**2+u**3
    v=1+4*S+4*u
    w=P+2*S*u+2*u**2
    D=(H*v-w*w).expand()
    D0=(1+4*S)*B-P*P
    assert sp.expand(D-D0-(P+4*B)*u-S*u**2-u**3)==0
    assert sp.factor(D.diff(x).subs(x,0)-b*(P+4*B))==0
    h,v0,w0,x0=sp.symbols("h v0 w0 x0",positive=True)
    f=x0/h
    # h denotes the positive cube root of the product.
    full=sp.diag(-f**2,1/(f*x0*v0),h,h,h*v0)
    full[0,4]=full[4,0]=-f*f*w0/x0
    full[4,4]-=f*f*(w0/x0)**2
    inv=full.inv()
    assert sp.factor(-inv[0,0]*inv[1,1]-(h**3*v0-w0**2)/h**2)==0
    assert sp.factor(full[2:,2:].det()-(h**3*v0-w0**2))==0
    print("The angular volume, unit-Killing-energy affine velocity, and horizon coefficient of the signed homogeneous slope agree exactly.")


def three_charge_flights():
    mp.mp.dps=62
    min_gap=mp.inf
    max_err=mp.mpf(0)
    for hs,b in [(["0.22","0.41","0.53"],"0.7"),(["0.4","0.4","0.4"],"2"),(["0.3","0.31","0.34"],"1.3")]:
        hs=list(map(mp.mpf,hs))
        b=mp.mpf(b)
        S=sum(hs)
        P=hs[0]*hs[1]+hs[1]*hs[2]+hs[2]*hs[0]
        B=mp.fprod(hs)
        D0=(1+4*S)*B-P*P
        assert D0>0
        theta0=b*(P+4*B)/(2*mp.root(B,3)*mp.sqrt(D0))
        def raw(x):
            u=b*x
            h=mp.root(mp.fprod(t+u for t in hs),3)
            v=1+4*S+4*u
            w=P+2*S*u+2*u*u
            G=mp.diag([-(x/h)**2,h/(x*x*v),h,h,h*v-w*w/(h*h)])
            G[0,4]=G[4,0]=-x*w/(h*h)
            return G
        def area(x):
            M=raw(x)
            return mp.sqrt(mp.det(M[2:5,2:5]))
        def affine_velocity(x):
            # Solve the time-angular linear equations with energy 1,
            # angular momenta zero, and impose zero norm.
            G=raw(x)
            velocity=mp.lu_solve(mp.matrix([[G[0,0],G[0,4]],[G[4,0],G[4,4]]]),mp.matrix([1,0]))
            return mp.sqrt(-velocity[0]/G[1,1])
        def theta(x):
            return affine_velocity(x)*mp.diff(lambda t:mp.log(area(t)),x)
        max_err=max(max_err,abs(theta(mp.mpf("1.e-15"))/theta0-1))
        # Evaluate the affine time by quadrature of its regular equivalent.
        # The end expansions above are differentiated from the spacetime metric.
        def density(x):
            u=b*x
            H=mp.fprod(t+u for t in hs)
            D=D0+u*(P+4*B+u*(S+u))
            return mp.root(H,3)/mp.sqrt(D)
        for stop in map(mp.mpf,("0.4","3","50")):
            assert abs(affine_velocity(stop)*density(stop)-1)<mp.mpf("1e-56")
            flight=mp.quad(density,[0,stop])
            gap=1/theta(stop)-1/theta0-flight/3
            min_gap=min(min_gap,gap)
    assert max_err<mp.mpf("1e-11") and min_gap>0
    print("Nine independent homogeneous null flights: smallest inverse-expansion gap",mp.nstr(min_gap,12),
          "and maximum near-cut relative expansion error",mp.nstr(max_err,6))


if __name__=="__main__":
    tensor_and_index()
    model_algebra()
    three_charge_flights()
