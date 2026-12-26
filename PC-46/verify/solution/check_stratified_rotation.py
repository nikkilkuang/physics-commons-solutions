"""Tidal response and rotational mass moments on stratified weak TOV stars."""

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def identities():
    r = sp.symbols("r",positive=True)
    g,f = (sp.Function(name)(r) for name in ("g","f"))
    potential = ((r**2*g.diff(r)).diff(r)-2*g)/g
    Y=g*f
    comparison=g*((r**2*Y.diff(r)).diff(r)-(6+potential)*Y)
    assert sp.simplify(comparison-((r**2*g**2*f.diff(r)).diff(r)-4*g**2*f))==0
    assert 2*(8*sp.pi/15)*3/(4*sp.pi)==sp.Rational(4,5)
    print("derivative-free tidal comparison and 4/5 layer factor exact")


class Star:
    def __init__(self,compactness,profile):
        self.C=C=compactness
        # Each polynomial is strictly decreasing. The last vacuum transition
        # has a much larger density derivative at fixed central concentration.
        terms={"self-bound": [(0,1.),(2,-.6)],
               "vacuum": [(0,1.),(2,-1.)],
               "thin vacuum layer": [(0,1.),(2,-.14),(160,-.86)]}[profile]
        self.terms=terms
        self.mass_integral=sum(a/(i+3) for i,a in terms)
        self.scale=C/(4*np.pi*self.mass_integral)
        def tov(r,state):
            p,logN=state
            rho,drho,t,dt=self.base(r)
            grad=(t+4*np.pi*p)*r/(1-2*t*r*r)
            return [-(rho+p)*grad,grad]
        sol=solve_ivp(tov,(1.,0.),[0.,np.log1p(-2*C)/2],method="DOP853",
                      rtol=2e-13,atol=[3e-17*C*C,1e-15],dense_output=True)
        assert sol.success
        self.tov=sol.sol

    def base(self,r):
        rho=self.scale*sum(a*r**i for i,a in self.terms)
        drho=self.scale*sum(i*a*r**(i-1) for i,a in self.terms if i)
        t=4*np.pi*self.scale*sum(a*r**i/(i+3) for i,a in self.terms)
        dt=4*np.pi*self.scale*sum(i*a*r**(i-1)/(i+3) for i,a in self.terms if i)
        return rho,drho,t,dt

    def data(self,r):
        rho,drho,t,dt=self.base(r)
        p,logN=self.tov(r)
        b=1-2*t*r*r
        bp=-4*r*t-2*r*r*dt
        nu=(t+4*np.pi*p)*r/b
        return rho,drho,t,p,np.exp(logN),b,bp,nu

    def exterior(self):
        C=self.C
        I1,I2=[30*quad(lambda x:x*x*(1-x)**2/(1-2*C*x)**n,0,1,
                       epsabs=2e-15)[0] for n in [1,2]]
        A=I1/(1-2*C)
        T=-I2/(2*(1-2*C))
        return A,T

    def tide(self,kind,start):
        C=self.C
        def coefficients(r):
            rho,drho,t,p,N,b,bp,nu=self.data(r)
            if kind=="gravity":
                dt=self.base(r)[3]
                # z=f/r and g=m/(C r^2), so Y=g*r*z.
                return 2*dt/t,-2*dt/(t*r)
            if kind=="Newton":
                return 0.,4*np.pi*drho/(r*t)
            therm=-drho/nu+3*(rho+p)
            alpha=bp/(2*b)+nu
            potential=(12*t/b+4*nu*nu-(8*np.pi*(rho+3*p)+4*np.pi*therm)/b
                       -2*alpha/r)
            return alpha,potential
        central=(C/self.base(0.)[2] if kind=="gravity" else 1.)
        _,pot=coefficients(start)
        def rhs(r,state):
            alpha,potential=coefficients(r)
            return [state[1],potential*state[0]-(6/r+alpha)*state[1]]
        sol=solve_ivp(rhs,(start,1.),central*np.array([1+pot*start**2/14,pot*start/7]),
                      method="DOP853",rtol=2e-12,atol=2e-14,dense_output=True)
        assert sol.success
        z,dz=sol.y[:,-1]
        if kind=="gravity":
            t,dt=self.base(1.)[2:]
            z,dz=t/C*z,(dt*z+t*dz)/C
        ys,yp=z,2*z+dz-4*np.pi*self.base(1.)[0]*z/C
        if kind=="relativistic":
            A,T=self.exterior()
            b=1-2*C
            # d[r^-3 A(C/r)]/dr at r=1 from the homogeneous vacuum system.
            slope=(-2-2*C/b)*A+2*T
            incident=b*(A*yp-slope*ys)/5
        else:
            incident=(yp+3*ys)/5
        assert incident>0
        def y(r):
            value=sol.sol(np.maximum(r,start))[0]
            if kind=="gravity":
                value=value*self.base(r)[2]/C
            return r*r*value/incident
        return y

    def weight(self,kind,Y,start):
        C=self.C
        density=self.base(1.)[0]
        end=density*Y(1.)/(2*C)
        if kind=="relativistic":
            end*=1-2*C
        def rhs(r,state):
            rho,drho,t,p,N,b,bp,nu=self.data(r)
            if kind=="relativistic":
                return [-N*Y(r)*(-drho/nu+3*(rho+p))/(2*np.sqrt(b)*r)]
            return [Y(r)*drho/(2*t*r*r)]
        sol=solve_ivp(rhs,(1.,start),[end],method="DOP853",rtol=2e-12,
                      atol=2e-14,dense_output=True)
        assert sol.success
        return lambda r:sol.sol(np.maximum(start,r))[0]

    def hartle(self,start):
        # Separate first- and second-order rigid equations (24)--(25), without
        # the stationary-quotient tidal or kinetic identities being tested.
        C=self.C
        def drag(r,jet):
            rho,_,t,p,N,b,bp,nu=self.data(r)
            return [jet[1],16*np.pi*(rho+p)*jet[0]/b-
                    (4/r+bp/(2*b)-nu)*jet[1]]
        rho,_,t,p,N,b,_,_=self.data(0.)
        second=16*np.pi*(rho+p)/5
        odd=solve_ivp(drag,(start,1.),[1+second*start**2/2,second*start],
                      method="DOP853",rtol=3e-12,atol=2e-15,dense_output=True)
        assert odd.success
        norm=odd.y[0,-1]+odd.y[1,-1]/3
        J=odd.y[1,-1]/(6*norm)
        def rhs(z,amps):
            r=np.exp(z)
            rho,_,t,p,N,b,bp,nu=self.data(r)
            c=t*r*r
            d=c+4*np.pi*r*r*p
            matter=4*np.pi*r*r*(rho+p)
            w,wp=odd.sol(r)/norm
            K=(r*r*np.sqrt(b)*wp/(6*N))**2
            S=6*K+(8*np.pi/3)*r**4*(rho+p)*w*w/(N*N)
            gamma=-2*d/b+(matter-2*c)/d
            out=[]
            for i,source in [(0,0.),(2,1.)]:
                h,v=r*r*amps[i],r**4*amps[i+1]
                dh=gamma*h+2*v/d+source*(d*S/b+(S-12*K)/(2*d))
                dv=2*d*h/b-source*(1+d/b)*S
                out.extend([(dh-2*h)/r**2,(dv-4*v)/r**4])
            return out
        d2=t+4*np.pi*p
        S4=(8*np.pi/3)*(rho+p)/(norm*N)**2
        shape=solve_ivp(rhs,(np.log(start),0.),[1.,d2/2,0.,-S4/4],
                        method="DOP853",first_step=.008,rtol=3e-12,atol=2e-14)
        assert shape.success
        h,v,hp,vp=shape.y[:,-1]
        A,T=self.exterior()
        _,excess=np.linalg.solve([[h,-A],[v,-C*T]],[(1+1/C)*J**2-hp,J**2-vp])
        return J**2/C+excess


def comparisons():
    for profile in ["self-bound","vacuum","thin vacuum layer"]:
        errors=[]
        for C in [.012,.003,.00075]:
            star=Star(C,profile)
            start=2e-5
            Y=star.tide("Newton",start)
            other=star.tide("gravity",start/2)
            gr=star.tide("relativistic",start)
            W=star.weight("Newton",Y,start)
            WG=star.weight("relativistic",gr,start)
            grid=np.linspace(.0001,.9999,701)
            alternative=np.max(abs(other(grid)/Y(grid)-1))
            assert alternative<2e-9 and np.min(Y(grid)/grid**2)>.99999
            ratio=np.max(abs(WG(grid)/W(grid)-1))
            pred=(8*np.pi/3)*quad(lambda r:W(r)*r**4/np.exp(2*star.tov(r)[1]),0.,1.,
                                  epsabs=3e-12,epsrel=3e-11,limit=120)[0]
            true=star.hartle(6e-5)
            diff=abs(true/pred-1)
            errors.append((diff,ratio))
        for a,b in zip(errors,errors[1:]):
            assert b[0]<.35*a[0] and b[1]<.35*a[1]
        print(f"{profile}: at C=.00075 independent Newtonian tide discrepancy "
              f"{alternative:.3g}, max |W_GR/W_Newton-1|={ratio:.6g}, "
              f"-Q2={true:.11g}, Newtonian-weight kinetic prediction={pred:.11g}, "
              f"relative discrepancy={diff:.6g}")



def extremal_tide():
    from scipy.optimize import minimize_scalar
    alpha=(1+np.sqrt(17.))/2
    tidal=(4-alpha)/(1+alpha)
    optimum=(4*tidal)**(-.2)
    improved=25/16*(4*tidal)**.2
    assert 0<optimum<1
    result=minimize_scalar(lambda x:-x/(1+tidal*x**5),bounds=(0,1),method="bounded",
                           options={"xatol":1e-14})
    assert abs(improved+5/(4*result.fun))<3e-14
    r,Power=sp.symbols("r A",positive=True)
    assert sp.factor(sp.diff(r**Power,r,2)*r*r/r**Power-4-(Power**2-Power-4))==0
    # A nonsingular homogeneous core joined to rho proportional to r^-2.
    # Integrating the logarithmic slope of Y/g is independent of the power
    # matching used for the analytic comparison.
    for eps in [.3,.07,.012]:
        def radau(logr,state):
            y=state[0]
            return [4+y-y*y]
        run=solve_ivp(radau,(np.log(eps),0.),[1.],rtol=2e-13,atol=2e-15,method="DOP853")
        assert run.success
        response=5/(1+run.y[0,-1])-1
        amp=(alpha-1)/alpha*eps**(2*alpha-1)
        slope=(alpha+(1-alpha)*amp)/(1+amp)
        assert abs(response-(5/(1+slope)-1))<4e-13 and response>tidal
        print(f"regular-core radius {eps:g}: exterior Newtonian tidal coefficient={response:.12g}")
    ell=sp.symbols("ell",integer=True,positive=True)
    T=sp.Function("T")(r)
    trial=r**(ell-1)
    diff=(r**4*T**2*trial.diff(r)).diff(r)-(ell-1)*(ell+2)*r**2*T**2*trial
    assert sp.factor(diff-2*(ell-1)*r**(ell+2)*T*T.diff(r))==0
    for degree in [2,3,5,8]:
        angular=(degree-1)*(degree+2)
        power=(1+np.sqrt(1+4*angular))/2
        eps=.42
        from_core=solve_ivp(lambda _,v:[angular+v[0]-v[0]**2],(np.log(eps),0.),
                            [degree-1.],rtol=3e-13,atol=2e-15,method="DOP853")
        assert from_core.success
        amp=(power-degree+1)/(power+degree-2)*eps**(2*power-1)
        exact=(power+(1-power)*amp)/(1+amp)
        assert abs(from_core.y[0,-1]-exact)<2e-12
    print("general-degree tidal comparison identity exact; four independent core-slope checks passed")
    margins=[]
    for profile in ["self-bound","vacuum","thin vacuum layer"]:
        star=Star(.003,profile)
        grid=np.linspace(.00005,1.,1201)
        y=star.tide("gravity",1.e-5)(grid)
        c=star.base(grid)[2]*grid**2
        maxim=minimize_scalar(lambda r:-star.base(r)[2]*r*r,
                              bounds=(0.,1.),method="bounded",options={"xatol":1e-13})
        cm=max(float(-maxim.fun),star.C)
        margins.append(float(min(y/grid**2-1-tidal*(c/cm)**5)))
    assert min(margins)>0
    print(f"extremal tidal coefficient={tidal:.12g}, universal quadrupole factor={improved:.12g}, "
          f"least sampled pointwise margin={min(margins):.6g}")


if __name__=="__main__":
    identities()
    comparisons()
    extremal_tide()
