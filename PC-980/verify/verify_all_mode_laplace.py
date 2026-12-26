"""Adversarial checks of the full angular Laplace bound (R55) and energy (R56)."""
from fractions import Fraction as F

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import block_diag, eig, norm, solve

from verify_real_axis_proof import chebyshev_grid
from verify_uniform_complex_arc import physical_parts


def constants_and_algebra():
    x,z,q,m,V,U,A0,s=sp.symbols('x z q m V U A0 s', nonzero=True)
    p=x+2+2/x
    om=1/(x*p)
    D=lambda f:x*sp.diff(f,x)
    P=p*p-U
    A=lambda w:A0+w*V+w*w*U
    k=z*p-m/x
    H=-2*m*om*U-V
    original=k*k-A(z)+2*sp.I*s*D(k)
    shifted=P*q*q-A(m*om)+(H+2*sp.I*s*D(p))*q-2*sp.I*s*m*p*D(om)
    assert sp.factor(original-shifted.subs(q,z-m*om))==0
    denom=x*x+2*x+2
    assert sp.factor(denom**2*(1+4*D(om))-(x**4+4*x**3+4))==0
    n=sp.symbols('n',nonnegative=True)
    lower=n*n/4-2*n+F(5,4)+10
    assert sp.expand(lower-(1+n*n/8)-(n-8)**2/8)==F(9,4)
    pr=F(24,5)
    assert pr*pr-1>16 and 4*pr<pr*pr-1
    assert pr*pr/(pr*pr-1)<F(21,20)**2
    assert (2*F(1,4)*F(21,20))**2*8 < F(3,2)**2
    assert 8*F(1,4)**2 < F(3,4)**2
    assert 1+F(5,2)+F(3,2)+F(3,4)<6
    assert F(1,16)+2<F(9,4)
    assert 2*(F(3,4))**2<4
    print('Exact rotating-time conjugation, angular lower bound, derivative of the '
          'rotation, four energy costs, both flux traces and prefactor 2 passed.')


def geometry(y):
    x=np.exp(y)
    p=x+2+2/x
    pp=x-2/x
    om=1/(x*p)
    omp=-2*x*(x+1)*om**2
    return x,p,pp,om,omp


def local_jets():
    rng=np.random.default_rng(980)
    errors=[]
    margins=[]
    coerc=[]
    for m,s,n in ((0,1,6),(1,-1,5),(-3,1,4),(48,-1,6),(-192,1,5)):
        A0,V,U=physical_parts(m,s,n,False)
        eye=np.eye(n)
        for y in (-5.,-.8,.0,1.3,4.7):
            x,p,pp,om,omp=geometry(y)
            P=p*p*eye-U
            B=A0+m*om*V+(m*om)**2*U+10*eye
            H=-2*m*om*U-V
            coerc.append(np.linalg.eigvalsh(B)[0]/(1+m*m/8))
            for z in (m*om+3.001j,-.21*m+4.125j,m/2+8j,1.6*m+3.75j):
                u=rng.standard_normal(n)+1j*rng.standard_normal(n)
                up=rng.standard_normal(n)+1j*rng.standard_normal(n)
                phase=-1j*(z-m*om)
                Du=phase*u
                k=z*p-m/x
                kp=z*pp+m/x
                upp=(A0+z*V+z*z*U-(k*k+2j*s*kp)*eye)@u
                energy=(np.vdot(Du,P@Du)+np.vdot(up,up)+np.vdot(u,B@u)).real
                Jp=2*(np.vdot(upp,Du)+np.vdot(up,phase*up+1j*m*omp*u)).real
                signed=(2*np.vdot(Du,(-2*s*pp*eye+1j*H)@Du+(10-2j*s*m*p*omp)*u)
                        -2*np.vdot(up,1j*m*omp*u)).real
                errors.append(abs(2*z.imag*energy-Jp-signed)/energy)
                margins.append(Jp/(2*energy)-(z.imag-3))
                assert abs(2*np.vdot(up,Du).real)*np.sqrt(p*p-1) <= energy*(1+1e-13)
    assert max(errors)<1e-8 and min(margins)>0 and min(coerc)>1
    print(f'{len(errors)} stationary complex Maxwell-spin jets from the unshifted '
          f'equation: max energy-identity residual/e {max(errors):.3e}, '
          f'least margin J\'/(2e)-(Im z-3) {min(margins):.6f}.')


def interpolator(nodes,point):
    close=np.flatnonzero(abs(nodes-point)<2e-15)
    if len(close):
        return np.eye(len(nodes))[close[0]]
    weights=(-1.)**np.arange(len(nodes))
    weights[[0,-1]]*=.5
    values=weights/(point-nodes)
    return values/values.sum()


def coupled(m,s,n,z,y0,width,count,offsets):
    """Independent coupled Chebyshev problem with a derivative jump at y0."""
    A0,V,U=physical_parts(m,s,n,False)
    eye=np.eye(n)
    pencil=A0+z*V+z*z*U
    grids=[]
    derivs=[]
    ops=[]
    for lo,hi in ((y0-width,y0),(y0,y0+width)):
        y,deriv,_=chebyshev_grid(lo,hi,count)
        x,p,pp,_,_=geometry(y)
        k=z*p-m/x
        kp=z*pp+m/x
        op=np.kron(deriv@deriv,eye).astype(complex)
        for j,val in enumerate(k*k+2j*s*kp):
            cut=slice(j*n,(j+1)*n)
            op[cut,cut]+=val*eye-pencil
        grids.append(y)
        derivs.append(deriv)
        ops.append(op)
    matrix=block_diag(*ops)
    length=count*n
    rhs=np.zeros((2*length,n),complex)
    matrix[:n]=matrix[-n:]=0
    matrix[:n,:n]=matrix[-n:,-n:]=eye
    a=slice(length-n,length)
    b=slice(length,length+n)
    matrix[a]=matrix[b]=0
    matrix[a,a]=eye
    matrix[a,b]=-eye
    matrix[b,:length]=-np.kron(derivs[0][-1],eye)
    matrix[b,length:]=np.kron(derivs[1][0],eye)
    rhs[b]=eye
    field=solve(matrix,rhs).reshape(2,count,n,n)
    assert norm(field[1,0]-field[0,-1])<5e-10
    out=[]
    for dy in offsets:
        i=int(dy>0)
        row=interpolator(grids[i],y0+dy)
        out.append(np.einsum('j,jab->ab',row,field[i]))
    return np.array(out)


def raw_level(lam,m,s,z,y0,width,offsets):
    """Propagate the original radial field R in x with outgoing end impedances."""
    power=s+.5
    ends=[]
    for side in (-1,1):
        x0=np.exp(y0+side*width)
        x1=np.exp(y0)
        small=offsets[offsets*side>0]
        xobs=np.exp(y0+small)
        times=np.append(xobs,x1)
        def pot(x):
            k=z*(x+2+2/x)-m/x
            return k,k*k-2j*s*k+4j*s*z*(1+x)-lam+power**2
        def rhs(x,row):
            _,v=pot(x)
            return row[1],-(2*s+2)*row[1]/x-v*row[0]/(x*x)
        k,_=pot(x0)
        sol=solve_ivp(rhs,(x0,x1),[1+0j,(1j*side*k-power)/x0],t_eval=times,
                      method='DOP853',rtol=2e-12,atol=2e-14)
        assert sol.success
        value,slope=sol.y[:,-1]
        ends.append(((xobs/x1)**power*sol.y[0,:-1]/value,power+x1*slope/value))
    (left,dl),(right,dr)=ends
    return np.array([left[0],1.,right[0]])/(dr-dl)


def physical_responses():
    for m,s,n,y0,real,height in ((0,1,4,-.3,7.,4.5),(24,-1,4,.15,12.,3.05),
                                 (-64,1,3,-.8,-18.,4.125),(96,1,4,.25,18.,6.5)):
        z=real+1j*height
        offsets=np.array([-.095,0.,.12])
        coarse=coupled(m,s,n,z,y0,1.45,80,offsets)
        fine=coupled(m,s,n,z,y0,1.65,103,offsets)
        A0,V,U=physical_parts(m,s,n,True)
        vals,vecs=eig(A0+z*V+z*z*U)
        inv=np.linalg.inv(vecs)
        scalar=np.array([raw_level(l,m,s,z,y0,1.8,offsets) for l in vals]).T
        raw=np.array([(vecs*line)@inv for line in scalar])
        err=max(norm(a-b,2) for a,b in zip(fine,raw))
        refine=max(norm(a-b,2) for a,b in zip(fine,coarse))
        ratios=[]
        for dy,row in zip(offsets,fine):
            D=abs(quad(lambda y:np.sqrt(geometry(y)[1]**2-1),y0,y0+dy)[0])
            ratios.append(norm(row,2)*(height-3)*np.exp((height-3)*D)/2)
        assert max(err,refine)<2e-8 and max(ratios)<1
        print(f'm={m:+d}, spin={s:+d}, z={z:+.3f}, n={n}: coupled/original radial '
              f'Green discrepancy {err:.3e}, wall/order change {refine:.3e}, '
              f'largest ratio to R55 {max(ratios):.6f}.')


if __name__=='__main__':
    constants_and_algebra()
    local_jets()
    physical_responses()
