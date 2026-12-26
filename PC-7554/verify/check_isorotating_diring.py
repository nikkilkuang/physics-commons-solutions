"""Independent original-period solves and fixed-charge mass tests for the common-speed pairs."""

import csv
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root

import check_diring_cluster as cluster
from check_thermal_diring import Traces, adjusted


ROOT = Path(__file__).parent


def speeds(p,l,g,q,k,d):
    spacings = (p,l,g-q,q,k,d)
    def a(i,j):
        return sum(spacings[j-1:i-1])
    left = mp.sqrt(2*a(3,1)*a(6,1)*a(7,1)/(p*a(5,1)))
    right = mp.sqrt(2*a(4,3)*a(6,4)*a(7,4)/(a(4,2)*q))
    return (a(4,1)/(a(5,1)*left-q*right),
            (a(3,1)/left+a(4,3)/right)/a(4,1))


def initial_ratios(u,f):
    # An algebraic initial guess is rounded before solving the original three equations.
    s=u*u; x=f*s; y=(1-f)*s; t=1+s; z=x*y
    A=(z+2*t)*((s+z)**2+2*z+s)
    B=t*(z+2*t)*((s+z)**2+2*z+2*x)
    C=(1+y)*t*t*(x*x*(1+y)+3*(s+z)+2)
    d=2*C/(B+mp.sqrt(B*B+4*A*C))
    h=d+t; b=d+1+y; c=d+y
    third=h+b/(1+h*y*(2*t+z)/t**2)
    mass=third*(x*c+b*y)/(b*d)
    delta=b+d+mass-2*h
    product=h*x*t/(third-h)
    p=(delta+mp.sqrt(delta*delta+4*product))/2
    q=c*y/((third-c)*(h-c+p))
    return p/x,q/y,d*u


def solve_original(u,f):
    x,y = f*u*u,(1-f)*u*u
    ratios = initial_ratios(u,f)
    def eq(U,V,R):
        p,q,d = U*x,V*y,R/u
        _,cones,_,_=cluster.source(p,x,1,q,y,d,1)
        left,right=speeds(p,x,1,q,y,d)
        return (cones[0]/(u*x),(cones[1]-cones[0])/(u*y),mp.log(left/right))
    start = tuple(mp.mpf(mp.nstr(t,5)) for t in ratios)
    U,V,R=mp.findroot(eq,start,tol=mp.mpf('1e-78'),maxsteps=50)
    residual=max(map(abs,eq(U,V,R)))
    agreement=max(abs(a/b-1) for a,b in zip((U,V,R),ratios))
    assert residual<mp.mpf('1e-70') and agreement<mp.mpf('1e-62')
    d=R/u
    return tuple(v/d for v in (U*x,x,mp.mpf(1),V*y,y,d)),residual,agreement


def raw_hessian(u,f):
    shape,root_error,ratio_error=solve_original(u,f)
    p,l,g,q,k,d=shape
    _,cones,_,j=cluster.source(*shape,1)
    F=cluster.trace_means(*shape)
    controls=[mp.log(t) for t in (p,l,q,k)]+[g,d]
    def components(v):
        p0,l0,q0,k0=map(mp.exp,v[:4])
        a,z,_,_=cluster.source(p0,l0,v[4],q0,k0,v[5],1)
        return [mp.log(abs(b)) for b in a]+z
    jac=mp.matrix(6,6)
    for i in range(6):
        for c in range(6):
            def value(t):
                v=list(controls);v[c]=t
                return components(v)[i]
            jac[i,c]=mp.diff(value,controls[c])
    constraints=jac[:4,:]
    constraints[2:4,:]+=F*jac[4:,:]
    direction=mp.matrix([1,-f])
    v=mp.lu_solve(constraints[:,:4],-constraints[:,4:]*direction)
    z=jac[4:,:]*mp.matrix([*v,*direction])
    means=F*z
    mechanical=z[0]-f*z[1]+l*v[1]*means[0]+k*v[3]*means[1]
    scaled=mechanical/(g**3*f*(1-f))
    assert scaled<0
    return [u,f,j,g,scaled,root_error,ratio_error],shape


def compare_mass(shape,f):
    p,l,g,q,k,d=map(float,shape)
    seed=np.log([p,l,g-q,q,k,d])
    tr=Traces(80)
    base,_,m0=adjusted(seed,tr)
    def stencil(step):
        vals=[]; errors=[]
        for kstep in (-2,-1,1,2):
            h=kstep*step
            def residual(x):
                charges,_,_=adjusted(x,tr)
                v=np.exp(x)
                return np.r_[np.log(charges/base),v[2]+v[3]-g-h,v[5]-d+float(f)*h]
            result=root(residual,seed,tol=1e-12)
            error=max(abs(residual(result.x)))
            assert error<5e-12
            vals.append(adjusted(result.x,tr)[2]-m0)
            errors.append(error)
        return np.dot([-1.,16,16,-1],vals)/(12*step**2),max(errors)
    coarse,err_c=stencil(g/200)
    fine,err_f=stencil(g/400)
    result=(16*fine-coarse)/15
    assert result<0 and abs(result-fine)<2e-4*abs(result)
    return coarse,fine,result,max(err_c,err_f)


def main():
    mp.mp.dps=115
    nodes,weights=mp.gauss_quadrature(64,'legendre')
    cluster.PANELS=[((1+x)*mp.pi/4,w*mp.pi/4) for x,w in zip(nodes,weights)]
    rows=[];mass_rows=[]
    for u0 in ('0.0001','0.25','0.5','0.75'):
        for f0 in ('1e-18','0.1','0.5','0.9','0.999999999999999999'):
            u,f=mp.mpf(u0),mp.mpf(f0)
            row,shape=raw_hessian(u,f)
            rows.append(row)
            if u0=='0.5' and f0 in ('0.1','0.9'):
                mass_rows.append([u0,f0,*compare_mass(shape,f)])
    with (ROOT/'isorotating_diring_charges.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('sqrt_total_horizon_over_gap','outer_rod_fraction','reduced_spin','gap_over_inner_axis',
                         'mechanical_energy_over_c0_d_w3_f_1mf','original_root_max_error','root_formula_relative_error'))
        writer.writerows([[mp.nstr(v,19) for v in row] for row in rows])
    with (ROOT/'isorotating_diring_mass.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('sqrt_total_horizon_over_gap','outer_rod_fraction','coarse_hessian','fine_hessian',
                         'extrapolated_hessian','largest_charge_residual'))
        writer.writerows(mass_rows)
    print(len(rows),'original solves and constrained Hessians')
    print('Least negative scaled value',mp.nstr(max(v[4] for v in rows),17))
    print('At u=0.0001, maximum departure from -7/5',mp.nstr(max(abs(v[4]+mp.mpf('1.4')) for v in rows[:5]),12))
    for row in mass_rows:
        print('Mass stencil',row)


if __name__=='__main__':
    main()
