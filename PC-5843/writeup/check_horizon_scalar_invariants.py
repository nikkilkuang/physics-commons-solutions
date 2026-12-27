"""Scalar invariant recognition, the near-horizon limit and unmarked-frame controls."""
from itertools import product

import numpy as np
import scipy.linalg as la
import sympy as sp

from check_ambient_ricci_inverse import coordinate, gaussian_metric, gutowski_reall, radial


def curvature_values(metric):
    """All Riemann and covariant-derivative slots, directly from third metric jets."""
    point = {radial:0,coordinate:0}
    directions = (radial,coordinate)
    derivatives = []
    for order in range(4):
        jets = np.zeros((5,)*order+(5,5))
        for entries in product((1,2),repeat=order):
            deriv = metric
            for entry in entries:
                deriv = deriv.diff(directions[entry-1])
            jets[entries] = np.asarray(deriv.subs(point),dtype=float)
        derivatives.append(jets)
    g,dg,ddg,dddg=derivatives
    inverse=la.inv(g)
    pos=range(5)
    ga=np.zeros((5,5,5))
    dga=np.zeros((5,5,5,5))
    for i,j,k in product(pos,repeat=3):
        ga[i,j,k]=(dg[i,j,k]+dg[j,i,k]-dg[k,i,j])/2
        for a in pos:
            dga[a,i,j,k]=(ddg[a,i,j,k]+ddg[a,j,i,k]-ddg[a,k,i,j])/2
    upper=ga@inverse
    dupper=np.empty_like(dga)
    for a in pos:
        dupper[a]=dga[a]@inverse-upper@dg[a]@inverse
    R=np.empty((5,)*4)
    dR=np.empty((5,)*5)
    for i,j,k,l in product(pos,repeat=4):
        R[i,j,k,l]=(ddg[j,k,i,l]+ddg[i,l,j,k]-ddg[j,l,i,k]-ddg[i,k,j,l])/2
        R[i,j,k,l]+=ga[j,k]@upper[i,l]-ga[i,k]@upper[j,l]
        for a in pos:
            dR[a,i,j,k,l]=(dddg[a,j,k,i,l]+dddg[a,i,l,j,k]-dddg[a,j,l,i,k]-dddg[a,i,k,j,l])/2
            dR[a,i,j,k,l]+=dga[a,j,k]@upper[i,l]+ga[j,k]@dupper[a,i,l]
            dR[a,i,j,k,l]-=dga[a,i,k]@upper[j,l]+ga[i,k]@dupper[a,j,l]
    cov=dR.copy()
    for a in pos:
        cov[a]-=np.einsum('im,mjkl->ijkl',upper[a],R)
        cov[a]-=np.einsum('jm,imkl->ijkl',upper[a],R)
        cov[a]-=np.einsum('km,ijml->ijkl',upper[a],R)
        cov[a]-=np.einsum('lm,ijkm->ijkl',upper[a],R)
    return g,R,cov


def change_frame(data,basis):
    g,R,cov=data
    return (basis.T@g@basis,
            np.einsum('ia,jb,kc,ld,ijkl->abcd',basis,basis,basis,basis,R,optimize=True),
            np.einsum('me,ia,jb,kc,ld,mijkl->eabcd',basis,basis,basis,basis,basis,cov,optimize=True))


def recover_unmarked(data):
    g,R,derivative=data
    ric=np.einsum('ik,ijkl->jl',la.inv(g),R)
    mixed=la.solve(g,ric)
    eigen, right=la.eig(mixed)
    ordering=np.argsort(eigen.real)
    eigen=eigen[ordering]
    # Real Schur subspace also handles a nondiagonalizable least-eigenvalue block.
    threshold=(eigen[1].real+eigen[2].real)/2
    _,unitary,count=la.schur(mixed,output='real',sort=lambda real,imag: real<threshold)
    assert count==2 and abs(eigen[-1].imag)<1e-9
    normal=unitary[:,:2]
    norms,axes=la.eigh(normal.T@g@normal)
    assert norms[0]<0<norms[1]
    normal=normal@axes@np.diag(1/np.sqrt(abs(norms)))
    radial_vector=right[:,ordering[-1]].real
    radial_vector/=np.sqrt(radial_vector@g@radial_vector)
    complement=la.null_space(np.column_stack((normal,radial_vector)).T@g)
    triangle=la.cholesky(complement.T@g@complement,lower=False)
    complement=complement@la.inv(triangle)
    adapted=np.column_stack((normal,radial_vector,complement))
    metric,R,D=change_frame(data,adapted)
    lorentz=np.diag([-1.,1.,1.,1.,1.])
    assert np.max(abs(metric-lorentz))<1e-10
    ambient=np.einsum('ik,ijkl->jl',lorentz,R)
    d_ambient=np.einsum('ik,mijkl->mjl',lorentz,D)
    cut=np.einsum('abad->bd',R[2:,2:,2:,2:])
    d_cut=np.einsum('abad->bd',D[2,2:,2:,2:,2:])
    # The true normal block can have a nilpotent part before the horizon dilation.
    n,z=(-ambient[0,0]+ambient[1,1])/2,ambient[2,2]
    A=ambient[3:,3:]-cut[1:,1:]
    shape=la.solve(z*np.eye(2)-ambient[3:,3:],d_ambient[3:,3:,2].T)
    assert np.max(abs(shape-shape.T))<1e-9
    rates,basis=la.eigh((shape+shape.T)/2)
    A=basis.T@A@basis
    omega=basis.T@(2*R[0,1,2,3:])
    square=np.outer(omega,omega)
    dA=basis.T@(d_ambient[2,3:,3:]-d_cut[1:,1:])@basis
    dB=basis.T@(-shape@shape-R[2,3:,2,3:])@basis
    if abs(A[0,1])<1e-9:
        assert abs(dB[0,1])>1e-8
        slope=-dA[0,1]/dB[0,1]
    else:
        target=-square[0,1]/(2*A[0,1])
        slopes=rates.sum()+np.array([-1.,1.])*np.sqrt((rates[1]-rates[0])**2+target)
        residuals=[]
        for candidate in slopes:
            mm=-2*(A+candidate*np.diag(rates))
            rot=np.diag(2*rates-candidate)
            norm_eq=la.norm(rot@mm@rot-square)/(1+la.norm(square)+la.norm(rot)**2*la.norm(mm))
            rank_eq=abs(la.det(mm))/(1+la.norm(mm)**2)
            residuals.append(norm_eq+rank_eq+max(-np.trace(mm),0)/(1+la.norm(mm)))
        slope=slopes[np.argmin(residuals)]
        assert min(residuals)<1e-7 and max(residuals)>1e-5
    yy=-2*(A+slope*np.diag(rates))
    e=R[0,1,0,1]-(slope*slope+np.trace(yy))/4
    mass=e+np.trace(yy)
    q=3*(5*slope*slope/2-slope*rates.sum()-(z-cut[0,0]))/8
    u=(6*slope*slope-3*e-4*n-2*z)/8-q
    p0=q/u
    h=3*abs(slope)/(2*np.sqrt(p0))
    tau=(2*h*(1-p0/3)-2*np.sqrt(p0)*rates.sum()*np.sign(slope))/mass
    return np.array((h,u,mass,tau,e,p0))


def unmarked_frame_control():
    cases=[([sp.Rational(1,2),1,2],sp.Integer(13),sp.S.Zero,sp.Integer(4)),
           ([sp.Rational(1,10),1,10],sp.Rational(12321,350),sp.Rational(5,111),sp.Rational(12321,175))]
    errors=[]
    rng=np.random.default_rng(5843)
    for offsets,M,tau,e in cases:
        offsets=list(map(sp.sympify,offsets))
        x,r=coordinate,radial
        H=sp.prod(x+i for i in offsets)
        P=H-M*(x+tau)**2-e/(4*M)
        metric=gaussian_metric(H**sp.Rational(1,3),P,4*M,sp.sqrt(e),x+tau)
        # Alter negative-weight components and then erase the coordinate marking.
        for i,j in [(2,2),(2,3),(3,4),(4,4)]:
            value=r*(i+j+x)+r*r*(i-j+2*x)
            metric[i,j]+=value
            if i!=j:
                metric[j,i]+=value
        metric[0,0]+=r**3*(1+x)
        metric[0,3]+=r**2*(1-x)
        metric[3,0]=metric[0,3]
        data=curvature_values(metric)
        # Balance first. The subsequent arbitrary nonorthogonal frames mix all directions.
        values,vectors=la.eigh(data[0])
        balance=vectors@np.diag(1/np.sqrt(abs(values)))
        target=np.array((sum(1/i for i in offsets),sum(offsets),4*M,tau,e,P.subs(x,0)),dtype=float)
        for _ in range(6):
            rotation,_=la.qr(rng.normal(size=(5,5)))
            mixing=rotation@(np.eye(5)+rng.normal(size=(5,5))/8)
            measured=change_frame(data,balance@mixing)
            observed=recover_unmarked(measured)
            err=max(abs(observed-target)/(1+abs(target)))
            assert err<2e-7, (err,observed,target)
            errors.append(err)
    print('Twelve unmarked-frame reconstructions from all raw 5D curvature-jet slots, with altered transverse coefficients: maximum normalized error',max(errors))



def scalar_signatures(data):
    g,R,D=data
    inv=la.inv(g)
    ric=np.einsum('ik,ijkl->jl',inv,R)
    d_ric=np.einsum('ik,mijkl->mjl',inv,D)
    grad=np.einsum('jl,mjl->m',inv,d_ric)
    kretschmann=np.einsum('ia,jb,kc,ld,ijkl,abcd->',inv,inv,inv,inv,R,R,optimize=True)
    cov_norm=np.einsum('me,ia,jb,kc,ld,mijkl,eabcd->',inv,inv,inv,inv,inv,D,D,optimize=True)
    ric_norm=np.einsum('me,ia,jb,mij,eab->',inv,inv,inv,d_ric,d_ric,optimize=True)
    return np.array((np.trace(inv@ric),np.trace((inv@ric)@(inv@ric)),kretschmann,
                     grad@inv@grad,ric_norm,cov_norm)),grad


def finite_order_control():
    from check_stu_spacetime_jet import metric_derivative
    original,at=gutowski_reall()
    R0=at[radial]
    physical=original.subs(radial,radial+R0)
    # Construct the limiting metric by the actual near-horizon dilation.
    limit=sp.zeros(5)
    for i,j in product(range(5),repeat=2):
        degree=(i==0)+(j==0)-(i==1)-(j==1)
        if degree>=0:
            limit[i,j]=radial**degree*physical[i,j].diff(radial,degree).subs(radial,0)/sp.factorial(degree)
    observed,gradient=scalar_signatures(curvature_values(physical))
    near,near_gradient=scalar_signatures(curvature_values(limit))
    assert np.max(abs(near-observed)/(1+abs(near)))<1e-10
    assert abs(gradient[1])>1 and la.norm(near_gradient)<1e-10
    order=[0,2,1,3,4]
    values=[]
    for metric in (physical,limit):
        interchanged=metric.xreplace({radial:coordinate,coordinate:radial}).extract(order,order)
        result=metric_derivative(interchanged,{radial:0,coordinate:0})
        values.append(sp.simplify(result[3].trace()))
    assert values[0]!=0 and values[1]==0
    assert abs(float(values[0])-gradient[1])<1e-9
    print('Actual GR and its near-horizon solution: two exact areal-radius derivatives of the ambient scalar',*values)
    print('Six scalar curvature contractions agree at the horizon. Largest normalized difference',
          np.max(abs(near-observed)/(1+abs(near))))


def trace_extraction():
    a,b,c,d,e,f=sp.symbols('a b c d e f')
    U=sp.Matrix([[a,b],[b,c]]);V=sp.Matrix([[d,e],[e,f]])
    one=sp.diag(1,0);two=sp.diag(0,1)
    assert (one*U*two*V).trace()==b*e
    k,l,t=sp.symbols('k l t')
    B=sp.diag(k,l);M=-2*(U+t*B);F=2*B-t*sp.eye(2);square=F*M*F
    ab=(one*U*two*U).trace()
    assert sp.factor((one*square*two*U).trace()+2*ab*(2*k-t)*(2*l-t))==0
    print('Trace extraction of the signed off-diagonal product and both angular roots is exact.')


if __name__=='__main__':
    trace_extraction()
    unmarked_frame_control()
    finite_order_control()
