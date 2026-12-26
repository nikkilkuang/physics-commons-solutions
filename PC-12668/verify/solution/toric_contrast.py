"""All-charge comparison and cap identities for a toric electric horizon."""
import math
import numpy as np
import sympy as sp
from numpy.polynomial import legendre as lg
from scipy.integrate import solve_ivp
from scipy.optimize import root_scalar, least_squares
from scipy.special import roots_legendre


def symbolic():
    t, sig, x, v1, v2, w1, u = sp.symbols('t sig x v1 v2 w1 u', real=True)
    z = 3 + 6*sig - 6*x
    U = -2*(4 + 12*sig - 4*x)*t**3 + 2*z*t**4 + 12*sig*t**2 + 4*x*t**6
    base = 6*t**4 - 8*t**3
    assert sp.expand(U-base-4*t*t*(t-1)**2*(3*sig+x*t*(t+2))) == 0
    Uw = -t*sp.diff(U,t)
    assert sp.expand(Uw + 24*t*t*(t-1)*(t+(2*t-1)*sig+x*t*(t*t+t-1))) == 0
    # In logarithmic orbit-ratio coordinates, y=exp(-v).
    assert sp.expand((v1*v1-v2-1-3*w1*w1).subs(v2,v1*v1-1-3*w1*w1)) == 0
    ell=sp.symbols('ell', real=True); a=sp.Function('a')(ell); q=sp.Function('q')(ell)
    y=sp.sqrt(a)*q
    gauged=sp.diff(y,ell,2)/sp.sqrt(a)-sp.diff(a*sp.diff(q,ell),ell)/a
    assert sp.simplify(gauged/q - (sp.diff(a,ell,2)/(2*a)-sp.diff(a,ell)**2/(4*a*a))) == 0
    for n in range(9):
        P=sp.legendre(n,t)
        assert sp.simplify(sp.diff((1-t*t)*sp.diff(P,t),t)+n*(n+1)*P)==0
    # Polynomial lower bounds, exact on either side of the reference point.
    A=lambda r:2*r**4+8*r**3
    B=lambda r:4*r**2*(r*r+4*r-3)
    D=lambda r:4*r**3*(r**3+2*r*r+r-2)
    S=lambda r:r*(4-3*r)/(6*(r-1)**2)
    g=lambda r:r*(r+2)/3
    assert sp.factor(sp.diff(S(t),t)-(t-2)/(3*(t-1)**3))==0
    def bern(expr,lo,hi):
        p=sp.Poly(sp.cancel(expr).subs(t,lo+(hi-lo)*u),u)
        n=p.degree()
        return [sp.factor(sum(p.nth(j)*sp.Rational(math.comb(i,j),math.comb(n,j))
                              for j in range(i+1))) for i in range(n+1)]
    h=sp.Rational(5,6)
    k=sp.Rational(6,7)
    assert A(h)+S(h)*B(h)==sp.Rational(4375,162)
    upper=(A(h*t)+S(t)*B(h*t)-26)*(t-1)**2/(6-5*t)
    c=bern(upper,1,1/h)
    assert min(c)>0
    for expr in (A(t), B(t), D(t)):
        assert min(bern(sp.diff(expr,t),h,1))>0
    assert min(bern(D(t),k,1))>0
    assert min(bern(sp.cancel((B(t)-D(t))/(1-t)),k,1))>0
    # t>=1: the logarithmic mean is at least 1.
    upper_side = (16*t**3-6*t**4, t*t*(-12*t*t+40*t-20),
                  4*t**3*(-t**3+2*t*t+5*t-4))
    assert tuple(f.subs(t,1) for f in upper_side)==(10,8,8)
    for f in upper_side:
        assert min(bern(sp.diff(f,t),1,1/h))>0
    assert A(k)+S(k)*D(k)==sp.Rational(3553632,117649)
    cp=bern((A(k*t)+D(k*t)*S(t)/g(t)-26)*(t-1)**2*(t+2),1,1/k)
    assert min(cp)==sp.Rational(16,27)
    assert S(sp.Rational(6,5))==2
    print(f"Maxwell lower-side value {A(h)+S(h)*B(h)}, upper-side Bernstein minimum {min(c)}.")
    print(f"Nonnegative-quartic lower-side value {A(k)+S(k)*D(k)}, upper-side Bernstein minimum {min(cp)}.")
    print(f"Uniform Maxwell oscillation lower polynomial at t=5/6: {A(h)}+({B(h)})sigma.")
    print("Orbit-radius, meridian conjugation, field polynomial and round Legendre identities: exact.")


def jets(w, sig, x):
    t=np.exp(-w)
    terms=np.array([-2*(4+12*sig-4*x)*t**3, 2*(3+6*sig-6*x)*t**4,
                    12*sig*t*t, 4*x*t**6])
    return sum(terms),sum(e*c for e,c in zip((-3,-4,-2,-6),terms))


def shoot(wpole, n, frac, cut=15.5):
    # x=frac*sigma, n counts the zeros of the initiating Legendre harmonic.
    def run(sig,dense=False):
        x=frac*sig
        U,Uw=jets(wpole,sig,x)
        eps=np.exp(-2*cut)
        def fun(xi,F):
            v,w,vp,wp=F
            U,Uw=jets(w,sig,x)
            e=np.exp(2*v)
            return vp,wp,2*e*U,-e*Uw/3
        init=[-cut+eps*U/2,wpole-eps*Uw/12,1+eps*U,-eps*Uw/6]
        sol=solve_ivp(fun,(-cut,cut),init,method='DOP853',rtol=1e-12,atol=2e-14,dense_output=dense)
        if not sol.success: raise ValueError('failed shot')
        v,w,vp,wp=sol.y[:,-1]
        residual=wp+np.exp(2*v)*jets(w,sig,x)[1]/(6*vp)
        return (residual/wpole,sol) if dense else residual/wpole
    guess=(n*(n+1)/2-1)/(1+frac)
    sig=root_scalar(run,x0=guess,x1=guess*1.015+.002,xtol=3e-13).root
    residual,sol=run(sig,True)
    assert abs(residual)<2e-10
    return sig,sol.sol


def collocate(wpole,n,frac,degree,sig0,profile):
    # Legendre series on the round two-sphere using s=tanh(xi); both axes included.
    s=np.r_[-1.,roots_legendre(degree-1)[0],1.]
    V=lg.legvander(s,degree)
    lap=V*(-np.arange(degree+1)*(np.arange(degree+1)+1))
    interior=s[1:-1]
    xi=np.arctanh(interior)
    v,w,vp,wp=profile(xi)
    vright,wright=profile(15.5)[:2]
    # V0 = v+log(cosh xi), V0(-1) fixed to -log 2 by the shooting translation.
    v0=np.r_[-np.log(2),v+np.log(np.cosh(xi)),vright+15.5-np.log(2)]
    w0=np.r_[wpole,w,wright]
    start=np.r_[np.linalg.solve(V,v0),np.linalg.solve(V,w0),sig0]
    def unpack(Y):
        return Y[:degree+1],Y[degree+1:-1],Y[-1]
    def residual(Y):
        a,b,sigma=unpack(Y); v=V@a; w=V@b
        U,Up=jets(w,sigma,frac*sigma)
        return np.r_[lap@a-1-2*np.exp(2*v)*U,lap@b+np.exp(2*v)*Up/3,
                     v[0]+np.log(2),w[0]-wpole]
    # One redundant row from the conserved Hamiltonian is included in the fit.
    ans=least_squares(residual,start,jac='cs',xtol=4e-15,ftol=4e-15,gtol=4e-15)
    assert ans.success
    a,b,sig=unpack(ans.x)
    fine=np.linspace(-1.,1.,703)
    vf,wf=lg.legval(fine,a),lg.legval(fine,b)
    U,Up=jets(wf,sig,frac*sig)
    j=np.arange(degree+1)
    test=max(np.max(abs(lg.legval(fine,-j*(j+1)*a)-1-2*np.exp(2*vf)*U)),
             np.max(abs(lg.legval(fine,-j*(j+1)*b)+np.exp(2*vf)*Up/3)))
    return a,b,sig,test


def transplant(a,b,sigma,x,m):
    # Test the comparison of the two quadratic forms directly in proper distance.
    z,wt=roots_legendre(96)
    eta=(np.pi/2)*z
    length=(np.pi/2)*np.dot(wt,np.exp(lg.legval(np.sin(eta),a)))
    assert length>=np.pi/2-1e-12
    def inverse(ell,theta):
        return np.exp(-lg.legval(np.sin(theta),a))
    inv=solve_ivp(inverse,(0,length),[-np.pi/2],method='DOP853',
                  rtol=3e-13,atol=1e-15,dense_output=True)
    assert inv.success and abs(inv.y[0,-1]-np.pi/2)<2e-11
    ends=(0,np.pi/4,length-np.pi/4,length)
    degrees=np.arange(m+2)
    eigen=4*degrees*(degrees+1)
    gram=np.zeros((m+2,m+2))
    for i,(lo,hi) in enumerate(zip(ends,ends[1:])):
        ell=lo+(hi-lo)*(1+z)/2
        theta=inv.sol(ell)[0]
        sn=np.sin(theta); cs=np.cos(theta)
        v0=lg.legval(sn,a); rho=cs*np.exp(v0)
        H=(-sn+cs*cs*lg.legval(sn,lg.legder(a)))/rho
        U=jets(lg.legval(sn,b),sigma,x)[0]
        ref=ell if i==0 else ell-length+np.pi/2 if i==2 else np.full_like(ell,np.pi/4)
        c=np.cos(2*ref); s=np.sin(2*ref)
        values=lg.legvander(c,m+1).T
        dy=np.stack([lg.legval(c,lg.legder(row)) for row in np.eye(m+2)])
        y=np.sqrt(s/2)*values
        yp=np.sqrt(s/2)*(-2*s*dy+c/s*values) if i!=1 else 0
        grad=yp-y*H/2
        gram+=((hi-lo)/2)*((grad*wt)@grad.T-(y*wt*(eigen[-1]+2+U))@y.T)
    ref=np.diag((eigen-eigen[-1])/(2*(2*degrees+1)))
    err=max(np.linalg.eigvalsh(gram-ref))
    assert err<4e-10
    return length,err


def numerical():
    for wp,n,frac in [(0.02,2,0.),(-.04,3,0.),(.075,3,.45),(.14,2,0.),(-.20,3,0.)]:
        sig,profile=shoot(wp,n,frac)
        a,b,s,res=collocate(wp,n,frac,60 if abs(wp)>.15 else 44,sig,profile)
        assert res<2e-10 and abs(s-sig)<2e-8
        axis=lg.legval(np.array([-1,1]),b)
        pot_axis=jets(axis,s,frac*s)[0]
        # The first derivative roots of the collocation scalar count interior critical tori.
        roots=lg.legroots(lg.legder(b))
        nodes=sorted(float(z.real) for z in roots if abs(z.imag)<1e-9 and -1<z.real<1)
        m=len(nodes)
        assert m==n-1
        vals=lg.legval(np.r_[-1.,nodes,1.],b)
        F=np.exp(-np.linspace(min(vals),max(vals),1201))
        mean=np.divide(F-1,np.log(F),out=np.ones_like(F),where=F!=1)
        x=frac*s
        U=jets(-np.log(F),s,x)[0]
        kt=8*F**2*mean*(F+s*(2*F-1)+x*F*(F*F+F-1))-U
        # Independent cap criterion from reconstructed radii in normalized xi coordinates.
        pts=np.linspace(-1,1,5001)
        v0=lg.legval(pts,a)
        delta_left,delta_right=v0[0]+np.log(2),v0[-1]+np.log(2)
        r1sq=(1+pts)*np.exp(v0-delta_right)
        r2sq=(1-pts)*np.exp(v0-delta_left)
        assert min(kt)<4*(m+1)*(m+2)+2
        for rcap,ucap in [(max(r1sq),pot_axis[-1]),(max(r2sq),pot_axis[0])]:
            assert (rcap>1+1e-8)==(ucap>0)
        # In harmonic coordinates U at an end is a weighted gradient integral.
        # Integrate in the compact s-coordinate to avoid subtracting large asymptotes.
        z,wg=roots_legendre(96); vv=lg.legval(z,a); du=lg.legval(z,lg.legder(b))
        moment=[np.dot(wg,(1-z)*np.exp(-vv)*du*du),
                np.dot(wg,(1+z)*np.exp(-vv)*du*du)]
        # y=e^{-v} has left/right leading coefficients e^{-delta_left/right}.
        # Left regular slope in y includes -U_left*exp(delta_left)/2; similarly right.
        lhs=-np.exp(np.array([delta_left,delta_right]))*pot_axis/2
        rhs=np.exp(-np.array([delta_right,delta_left]))-1.5*np.array(moment)
        assert max(abs(lhs-rhs))<4e-9
        length,trans=transplant(a,b,s,x,m)
        print(f"m={m}, x/sigma={frac:.2f}, pole={wp:+.3f}, sigma_E={s:.9f}, "
              f"field ratio={np.exp(max(vals)-min(vals)):.8f}, K_min={min(kt):.7f} <= {4*(m+1)*(m+2)+2}.")
        print(f"  U at axes {pot_axis[0]:.7f}, {pot_axis[1]:.7f}, max opposite radius squares "
              f"{max(r2sq):.8f}, {max(r1sq):.8f}; two solvers differ by {abs(s-sig):.2g}, "
              f"off-grid residual {res:.2g}, cap moment error {max(abs(lhs-rhs)):.2g}.")
        print(f"  meridian length {length:.8f}, largest eigenvalue of transplant minus round form {trans:.6g}.")


if __name__=='__main__':
    symbolic()
    numerical()
