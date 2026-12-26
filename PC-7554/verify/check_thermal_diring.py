"""Independent source-charge, harmonic-trace and nonlinear fixed-charge checks."""

import csv
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from scipy.special import roots_legendre


def balanced(d_value):
    """Solve the source cubic at fixed innermost rod length, in 70 digits."""
    with mp.workdps(70):
        d=mp.mpf(d_value)
        poly=[4-7*d+4*d*d,-(8-8*d-d*d+4*d**3),5-2*d-2*d*d+d**3+d**4,-1]
        lo,hi=d,(1+d)/2
        assert mp.polyval(poly,lo)*mp.polyval(poly,hi)<0
        c=mp.findroot(lambda c:mp.polyval(poly,c),(lo,hi),solver='bisect',maxsteps=244,
                      tol=mp.mpf('1e-65'))
        b=1-c+d
        sm=(1-b)*(c*c+2*b-b*b)/(b*d)
        product=c*c/(b*d)
        q=mp.findroot(lambda v:(1+sm-v)*(c+v)-product,(0,(b-c)/2),
                      solver='anderson',verify=False)
        assert 0<q<b-c and abs((1+sm-q)*(c+q)-product)<mp.mpf('1e-60')
        p=sm-q
        ref=c*(1+(1-b+c)*d)**2/((1-b)*(1+d)**5)
        return np.array(list(map(float,(p,1-b,b-c-q,q,c-d,d)))),float(ref)


def original(s):
    """Iguchi–Mishima Appendix B. Obtain inner spin by Komar addition."""
    def a(i,j):
        return sum(s[j-1:i-1])
    bL=np.sqrt(2*a(3,1)*a(6,1)*a(7,1)/(a(2,1)*a(5,1)))
    bR=np.sqrt(2*a(4,3)*a(6,4)*a(7,4)/(a(4,2)*a(5,4)))
    X=a(5,1)*bL-a(5,4)*bR
    Y=a(4,3)*a(5,1)*bL+a(3,1)*a(5,4)*bR
    adm=(a(2,1)*a(5,1)*bL+a(4,2)*a(5,4)*bR)/a(4,1)
    outer=X*(a(2,1)*a(4,3)*a(5,1)*bL-a(3,1)*a(4,2)*a(5,4)*bR)/(a(4,1)*Y)
    inner=adm-outer
    SL=a(2,1)*a(3,2)*a(4,2)*a(6,2)*X**2/(a(4,1)*a(5,2)*a(7,2))**2
    SR=(2*a(6,1)*a(6,2)*a(6,4)*a(6,5)*a(7,1)*a(7,3)*a(7,4)
        /(a(6,3)*a(7,2)*a(7,5))**2)
    period1=(a(2,1)*a(4,2)*a(5,3)*a(6,2)*a(7,3)/(2*a(3,1)*a(4,3))
             *(Y/(a(4,1)*a(5,2)*a(6,3)*a(7,2)))**2)
    period2=a(7,1)*a(7,3)*a(7,4)*a(7,6)/(a(7,2)*a(7,5))**2
    mass_factor=a(3,1)+a(6,4)
    charges=np.array([outer,inner,a(3,2)*np.sqrt(SL),a(6,5)*np.sqrt(SR)])
    cones=-np.log([period1,period2])/2
    rates=np.array([a(4,1)/X,(a(3,1)/bL+a(4,3)/bR)/a(4,1)])
    return charges,cones,1.5*mass_factor,adm**2/(2*mass_factor**3),rates


class Traces:
    def __init__(self,order):
        u,w=roots_legendre(order)
        self.nodes=(1+u)/2
        self.weights=w/2
        self.theta=np.pi/2*self.nodes
        self.full=np.sin(self.theta)**2
        self.partial=np.sin(self.theta[:,None]*self.nodes[None,:])**2
        self.av=np.pi/2*self.weights*np.sin(2*self.theta)

    def evaluate(self,s,cone):
        a,b,c,d=(sum(s[k:]) for k in (1,2,4,5))
        l1,l2=s[1],s[4]
        p=-cone[1]*np.sqrt(a*b*c*d)/np.pi
        def integrand(x,left):
            if left:
                z=-a+l1*x
                density=-2/np.sqrt((c+z)*(d+z))
            else:
                z=-c+l2*x
                density=2/np.sqrt((a+z)*(b+z))
            return z,density
        z0,w0=integrand(self.full,True)
        C=(cone[0]-np.pi/2*p*(self.weights@(w0/z0)))/(np.pi/2*(self.weights@w0))
        values=[]
        for is_left,start,end in ((True,0,cone[0]),(False,cone[0],cone[1])):
            z,w=integrand(self.partial,is_left)
            profile=start+self.theta*((w*(C+p/z))@self.weights)
            z,w=integrand(self.full,is_left)
            endpoint=start+np.pi/2*(self.weights@(w*(C+p/z)))
            assert abs(endpoint-end)<2e-11*max(1,*np.abs(cone))
            values.append(profile)
        mean=np.array([self.av@v for v in values])
        far=-np.pi*C
        rod_sum=(s[2]+s[3])*cone[0]+s[5]*cone[1]+l1*mean[0]+l2*mean[1]
        assert abs(far-rod_sum)<2e-11*max(1,abs(far))
        return np.array(values),far


def adjusted(q,quadrature):
    s=np.exp(q)
    ch,cone,mass,_,_=original(s)
    w,far=quadrature.evaluate(s,cone)
    adjusted=ch.copy()
    adjusted[2:]*=np.exp(w)@quadrature.av
    return adjusted,cone,mass+far


def jacobian(fun,q):
    return np.asarray([fun(q+1e-23j*v).imag/1e-23 for v in np.eye(6)]).T


def compare(d,quad):
    s,j_reference=balanced(d)
    q=np.log(s)
    ch,cone,mass,j,rates=original(s)
    assert np.max(abs(cone))<4e-13
    assert abs(j/j_reference-1)<1e-13 and abs(rates[0]/rates[1]-1)<2e-13
    ell=s[1]
    assert abs(ch[2]/ch[3]-1)<3e-13
    def seeds(q2):
        c,u,*_=original(np.exp(q2))
        return np.r_[np.log(c),u]
    A=jacobian(seeds,q)
    F=np.array([quad.evaluate(s,z)[0]@quad.av for z in np.eye(2)]).T
    physical=A[:4].copy()
    physical[2:]+=F@A[4:]
    t=(s[2]+s[3])/sum(s[1:5])
    center=1/5<=t<=2/3
    axial=5 if center else None
    if center:
        chosen=2
    else:
        seed=np.linalg.solve(A,np.r_[0,0,-F[:,0],1,0])
        chosen=int(np.argmax(abs(seed)))
    unit=np.eye(6)
    last=unit[axial] if center else A[5]
    mat=np.vstack((physical,unit[chosen],last))
    v=np.linalg.solve(mat,[0,0,0,0,1,0])
    z=A[4:]@v
    w,_=quad.evaluate(s,z)
    means=w@quad.av
    variance=((w-means[:,None])**2)@quad.av
    rod_v=s*v
    mech=z[0]*(rod_v[2]+rod_v[3])+z[1]*rod_v[5]+means@rod_v[[1,4]]
    prediction=mech-variance@s[[1,4]]
    assert prediction<=mech<0
    baseline,ub,m0=adjusted(q,quad)
    def differences(h):
        errors=[]; ms=[]
        for k in (-2,-1,1,2):
            def residual(trial):
                c,u,_=adjusted(trial,quad)
                control=trial[axial]-q[axial] if center else u[1]-ub[1]
                return np.r_[np.log(c/baseline),trial[chosen]-q[chosen]-k*h,control]
            ans=root(residual,q+k*h*v,tol=2e-12)
            err=max(abs(residual(ans.x)))
            assert err<2e-13,(d,err)
            errors.append(err);ms.append(adjusted(ans.x,quad)[2]-m0)
        return np.dot([-1.,16.,16.,-1.],ms)/(12*h*h),max(errors)
    step=.004
    coarse,e1=differences(step)
    fine,e2=differences(step/2)
    extrap=(16*fine-coarse)/15
    rel=abs(extrap/prediction-1)
    assert rel<3e-4,(d,rel)
    return [d,t,j,'central rods' if center else 'right cone fixed',chosen+1,
            mech,prediction,coarse,fine,extrap,rel,max(e1,e2)]


def main():
    rows=[]
    for d in ('0.01','0.075','0.14','0.14686','0.15','0.25','0.44','0.72','0.90','0.95'):
        row=compare(d,Traces(64))
        print(row[0],row[2],row[6],row[9],row[10],flush=True)
        rows.append(row)
    with Path(__file__).with_name('thermal_diring_mass_checks.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('h4','t','reduced_ADM_spin_squared','control','unit_log_rod','mechanical_energy',
                    'rod_hessian','coarse_mass_hessian','fine_mass_hessian','extrapolated_mass_hessian',
                    'relative_difference','max_log_constraint_error'))
        w.writerows(rows)


if __name__=='__main__':
    main()
