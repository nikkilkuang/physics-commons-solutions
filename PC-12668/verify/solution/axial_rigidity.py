"""Global axial vacuum-detuning identity on S^3 and independent angular shootings."""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra():
    x,t,z,v,w,b = sp.symbols("x t z v w b",real=True)
    r=1-x*x+3*t*t
    # v=b² exp(-3u), w=b² exp(-4u). Dot=b d/dell.
    axis_rows=sp.Matrix([-4*v+3*w-3*t*t,-x*t-4*(v-w),
                         (2*x-6*t)*v-(2*x-8*t)*w])
    rows=sp.simplify(axis_rows.subs({v:r-3*z,w:r-4*z}))
    target=sp.Matrix([x*x-1-6*t*t,-x*t-4*z,2*x*z+2*t*r-14*t*z])
    assert all(sp.expand(a)==0 for a in rows-target)
    derivative=lambda h: sum(sp.diff(h,c)*f for c,f in zip((x,t,z),rows))
    J=(4*x*x-1)*t+4*x*z-2*t**3-7*x*t*t
    factor=7+42*t*t-20*x*t
    assert sp.expand(derivative(J)+x*J-t*t*factor)==0
    k=sp.Rational(9,8)
    # z=(r-v)/3: the exact boundary derivative.
    barrier=sp.factor(derivative(x-k*t).subs(z,(r-v)/3).subs(x,1+k*t))
    assert sp.simplify(barrier+sp.Rational(111,128)*t*t+sp.Rational(3,2)*v)==0
    lower=sp.expand(factor.subs(x,1+k*t))
    minimum=sp.simplify(lower.subs(t,sp.solve(lower.diff(t),t)[0]))
    assert minimum==sp.Rational(73,39)
    print("Polynomial evolution, weighted identity and pole barrier verified;",
          "global bracket lower bound",minimum)


def north_to_equator(up, rtol):
    # Integrate the original proper-distance Ricci/scalar equations. Rescaling
    # the units by a constant at the pole keeps steep potentials conditioned.
    init_terms=np.array([-8*np.exp(-3*up),6*np.exp(-4*up)])
    unit=1/np.sqrt(max(abs(init_terms)))
    powers=np.array([-3.,-4.])
    scaled=init_terms*unit**2
    def potential(u):
        terms=scaled*np.exp(powers*(u-up))
        return terms.sum(),terms@powers
    U,Up=potential(up)
    a=3.e-6
    init=[a+U*a**3/12,1+U*a**2/4,up-Up*a*a/18,-Up*a/9,0.]
    def rhs(q,Y):
        b,x,u,w,integral=Y
        U,Up=potential(u)
        t=b*w/2
        return (x,b*(U/2-.75*w*w),w,-Up/3-2*x*w/b,
                t*t*(7+42*t*t-20*x*t))
    def equator(q,Y):
        return Y[1]
    equator.terminal=True
    equator.direction=-1
    sol=solve_ivp(rhs,(a,1.e5),init,events=equator,method="DOP853",
                  rtol=rtol,atol=rtol*.002,max_step=np.inf)
    assert sol.success and len(sol.t_events[0])==1
    b,x,u,w,integral=sol.y[:,-1]; t=b*w/2
    lhs= -b*t*(1+2*t*t)
    norm=abs(lhs-integral)/(1+abs(integral))
    # Original Hamiltonian constraint, checked independently on the sampled IVP.
    bs,xs,us,ws,_=sol.y
    Us=sum(scaled[i]*np.exp(powers[i]*(us-up)) for i in range(2))
    ham=xs*xs-1-bs*bs*(Us/2+.75*ws*ws)
    err=max(abs(ham)/(1+xs*xs+bs*bs*(abs(Us)/2+.75*ws*ws)))
    return t, norm,err, max(xs)


if __name__=='__main__':
    algebra()
    for up in (-3.,-1.,-.45,-.2,.2,.8,2.5):
        loose=north_to_equator(up,2.e-10)
        fine=north_to_equator(up,4.e-13)
        print(f"Pole u={up:g}, first equator t={fine[0]:.10f}, maximum b'="
              f"{fine[3]:.7f}, integrated identity/constraint errors "
              f"{fine[1]:.3g}/{fine[2]:.3g}, refinement {abs(loose[0]-fine[0]):.3g}.")
        assert fine[0]<0 and fine[1]<3.e-10 and fine[2]<3.e-11
        assert abs(loose[0]-fine[0])<1.e-7
