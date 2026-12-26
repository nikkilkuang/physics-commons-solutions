"""Stationary degeneracy, a physical normal geodesic, and the localized Carleman weight."""

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad


def soliton_identity():
    # Published orthotoric functions. Keep a second name for the marked point.
    s, y, t, g, a, b, c = sp.symbols("s y t g a b c", positive=True)
    p = lambda v: v**3 + b*v**2 + c*v + a
    f = lambda v: 4*a*(1-v**2)
    k = lambda v: 4*v*(v*v + (a+b)*v + c)
    assert sp.expand(f(t) + k(t) - 4*p(t)) == 0
    # At (t,t) the unnormalized normal to y=s is (-F,G).
    normal = lambda v: -f(t)*v.diff(s).subs({s:t, y:t}) + k(t)*v.diff(y).subs({s:t, y:t})
    phi = -2*(a*(1-s*s+s*y)+c*y+y*y*(y+b))/(g*p(y)**sp.Rational(2,3))
    psi = -2*y*(a+c*s+b*s*y+s*y*y)/(g*p(y)**sp.Rational(2,3))
    assert sp.factor(normal(psi-t*phi)) == 0
    # Full stationary inverse acting on dPhi+t dPsi and dPsi.
    mixed = ((t-s)/f(s) - (y-t)/k(y))*g*g/p(y)**sp.Rational(1,3)
    assert sp.factor(normal(mixed)) == 0
    ratio = g*g*(f(t)+k(t))/p(t)
    assert sp.factor(ratio-4*g*g) == 0
    print("The orthotoric soliton has exact normal electric slope squared 4g² "
          "and zero normal tilt of the contact plane.")


def soliton_metric_shooting():
    # Use Gaussian proper distance for the radial two-metric, then independently
    # assemble and invert the unreduced Lorentzian angle/time block.
    mp.mp.dps = 62
    a, b, c, g = map(mp.mpf, ("1.2", "0.7", "1.4", "1.3"))
    t = mp.mpf("0.34")
    p = lambda y: y**3+b*y*y+c*y+a
    f = lambda s: 4*a*(1-s*s)
    k = lambda y: 4*y*(y*y+(a+b)*y+c)
    fp = lambda s: -8*a*s
    kp = lambda y: 4*(3*y*y+2*(a+b)*y+c)
    lc = lambda y: (3*y*y+2*b*y+c)/(3*p(y))
    n = g/(p(t)**(mp.mpf(1)/6)*mp.sqrt(f(t)+k(t)))
    theta = mp.matrix([0, -2*p(t)**(mp.mpf(1)/3)/g, -2*t*p(t)**(mp.mpf(1)/3)/g])
    eta = mp.matrix([0, 0, 1])

    def rhs(_, state):
        s, y, u, v = state
        return [u, v, fp(s)*u*u/(2*f(s))-lc(y)*u*v,
                k(y)*lc(y)*u*u/(2*f(s))+(kp(y)/k(y)-lc(y))*v*v/2]

    ratios = []
    for sign in (-1, 1):
        curve = mp.odefun(rhs, 0, [t,t,-sign*n*f(t),sign*n*k(t)],degree=18,tol=mp.mpf("1e-43"))
        for dist in map(mp.mpf, ("0.00001", "0.0000001")):
            s, y, u, v = curve(dist)
            lapse = (y-s)/mp.root(p(y),3)
            speed = mp.root(p(y),3)/g**2*(u*u/f(s)+v*v/k(y))
            assert abs(speed-1) < mp.mpf("1e-40")
            omega = mp.matrix([1, 2*(a*(1-s*s+s*y)+c*y+y*y*(y+b))/(g*(y-s)**2),
                               2*y*(a+c*s+b*s*y+s*y*y)/(g*(y-s)**2)])
            ax, ay = mp.matrix([0,1,y]), mp.matrix([0,1,s])
            block = -lapse*lapse*omega*omega.T
            block += (f(s)*ax*ax.T+k(y)*ay*ay.T)/(g*g*(y-s)*lapse)
            inv = block**-1
            diagonal = (theta.T*inv*theta)[0]/dist**2
            mixed = (theta.T*inv*eta)[0]/dist**2
            assert abs(diagonal-4*g*g) < 100*dist
            ratios.append((float(diagonal),float(mixed)))
    assert max(abs(v) for _,v in ratios) < 15
    assert abs(ratios[1][1]-ratios[-1][1]) < 1e-4
    print("Signed normal geodesics at distance 1e-7 give the rescaled diagonal "
          f"{ratios[1][0]:.9f}, {ratios[-1][0]:.9f}, and mixed entries "
          f"{ratios[1][1]:.9f}, {ratios[-1][1]:.9f}.")


def localized_symbol():
    # A contact chart with [H1,H2]=T. Use nonconstant coefficients and nonzero
    # O(x²) mixed entries. Columns of E are the scaled differential directions.
    x,u,w,t=sp.symbols("x u w t",real=True)
    coords=(x,u,w,t)
    E=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,u,x]])
    p0=sp.Matrix([[1,0,0,0], [0,2+x*w,x/3,x*(1+t)/4],
                  [0,x/3,1+x*u,-x*(1+w)/5], [0,x*(1+t)/4,-x*(1+w)/5,2+u/2+x*t]])
    p=E*p0*E.T
    psi=1-u*u-w*w-t*t
    phi=sp.log(psi)-sp.log(x)
    inv_frame=E.inv()
    fun=sp.lambdify(coords,(p,E,inv_frame),'numpy',cse=True)
    dfun=sp.lambdify(coords,[p.diff(q) for q in coords],'numpy',cse=True)
    gradfun=sp.lambdify(coords,(sp.Matrix([phi.diff(q) for q in coords]),sp.hessian(phi,coords)),
                       'numpy',cse=True)
    rng=np.random.default_rng(5843)
    worst_grad=100
    worst_mass=100
    samples=0
    for size in (0.85,0.1,1e-2,1e-5,1e-8):
        for relative in (1/1024,1/49152):
            for _ in range(9):
                y=rng.normal(size=3)
                y*=np.sqrt(1-size)/np.linalg.norm(y)
                pos=(relative*size,*y)
                mat,basis,inverse=fun(*pos)
                grad,hes=gradfun(*pos)
                grad=grad.ravel()
                deriv=dfun(*pos)
                z=mat@grad
                dz=np.column_stack([d@grad for d in deriv])+mat@hes
                zp=sum(z[i]*d for i,d in enumerate(deriv))
                # Evaluate in the moving frame directly to avoid subtracting
                # O(1/x²) horizontal entries in the tiny vertical diagonal.
                xx=pos[0]
                uu,ww,tt=y
                coeff=np.array([[1,0,0,0],[0,2+xx*ww,xx/3,xx*(1+tt)/4],
                                [0,xx/3,1+xx*uu,-xx*(1+ww)/5],
                                [0,xx*(1+tt)/4,-xx*(1+ww)/5,2+uu/2+xx*tt]])
                dc=np.array([[0,0,0,0],
                             [0,z[0]*ww+xx*z[2],z[0]/3,(z[0]*(1+tt)+xx*z[3])/4],
                             [0,z[0]/3,z[0]*uu+xx*z[1],-(z[0]*(1+ww)+xx*z[2])/5],
                             [0,(z[0]*(1+tt)+xx*z[3])/4,-(z[0]*(1+ww)+xx*z[2])/5,z[1]/2+z[0]*tt+xx*z[3]]])
                frame_der=np.zeros((4,4))
                frame_der[3,2]=z[1]
                frame_der[3,3]=z[0]
                bracket=inverse@(frame_der-dz@basis)
                tensor=dc+bracket@coeff+coeff@bracket.T
                normalized=-2*xx**2*tensor+0.25*coeff
                worst_grad=min(worst_grad,np.linalg.eigvalsh(normalized)[0])
                mass=2*xx**4*(grad@zp@grad+2*z@hes@z)
                worst_mass=min(worst_mass,mass)
                if size==0.85 and relative==1/1024:
                    raw=zp-dz@mat-mat@dz.T
                    assert np.allclose(normalized,-2*xx**2*inverse@raw@inverse.T+0.25*coeff,
                                       rtol=3e-8,atol=3e-8)
                samples+=1
    assert worst_grad>0.20 and worst_mass>3.8
    print(f"Localized commutator on {samples} contact-chart inputs down to psi=1e-8: "
          f"minimum corrected gradient eigenvalue {worst_grad:.9f}, "
          f"minimum rescaled mass {worst_mass:.9f}.")


def integrated_commutator():
    x=sp.symbols("x",positive=True)
    v=(x-1)**5*(2-x)**5*(1+x)
    tau,k,lam=sp.symbols("tau k L",real=True)
    S=v.diff(x,2)+(tau**2/x**2-k**2*x**2-lam)*v
    A=tau*(2*v.diff(x)/x-v/x**2)
    rhs=4*tau*(v.diff(x)**2/x**2+k**2*v**2)+(4*tau**3-6*tau)*v**2/x**4
    # Pointwise difference is a total derivative, independently of angular energy.
    primitive=2*tau*v.diff(x)**2/x-2*tau*v*v.diff(x)/x**2-2*tau*v**2/x**3
    primitive+=2*tau*(tau**2/x**2-k*k*x**2-lam)*v*v/x
    assert sp.factor(2*S*A-rhs-primitive.diff(x))==0
    left=sp.lambdify((x,tau,k,lam),2*S*A,'numpy')
    right=sp.lambdify((x,tau,k,lam),rhs,'numpy')
    errors=[]
    for args in ((9,1,12),(7,94,93),(21,590,100)):
        a=quad(lambda q:left(q,*args),1,2,epsabs=1e-12)[0]
        b=quad(lambda q:right(q,*args),1,2,epsabs=1e-12)[0]
        errors.append(abs(a/b-1))
    assert max(errors)<1e-12
    print(f"Exact integrated scalar identity. Largest independent quadrature "
          f"discrepancy at the three vertical frequencies: {max(errors):.3g}.")


def removable_subbundle():
    # Two parallel, non-orthonormal columns, with nonzero curvature on the
    # complementary line. The projector equation uses a Euclidean transpose
    # even when the ambient connection does not preserve that Euclidean metric.
    u, w = sp.symbols("u w", real=True)
    chart = sp.Matrix([[1, u, 0], [0, 1, 0], [w, u*w+w*w, 1]])
    section = chart[:, :2]
    proj = sp.simplify(section*(section.T*section).inv()*section.T)
    curvature = []
    for coordinate, diag in ((u, 0), (w, u)):
        gamma = (chart*sp.diag(0, 0, diag)-chart.diff(coordinate))*chart.inv()
        assert (section.diff(coordinate)+gamma*section).applyfunc(sp.factor) == sp.zeros(3, 2)
        rhs = -(sp.eye(3)-proj)*gamma*proj-proj*gamma.T*(sp.eye(3)-proj)
        assert (proj.diff(coordinate)-rhs).applyfunc(sp.factor) == sp.zeros(3)
        curvature.append(gamma)
    gu, gw = curvature
    form = gw.diff(u)-gu.diff(w)+gu*gw-gw*gu
    assert form != sp.zeros(3) and (form*section).applyfunc(sp.factor) == sp.zeros(3, 2)
    print("The removable-subbundle projector equation holds for a nonmetric, "
          "curved connection whose rank-two restriction is flat.")


if __name__=="__main__":
    soliton_identity()
    soliton_metric_shooting()
    localized_symbol()
    integrated_commutator()
    removable_subbundle()
