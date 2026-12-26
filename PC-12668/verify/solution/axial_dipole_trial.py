"""A constrained leaf dipole on a nonlinear four-lobed Maxwell branch."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from axial_jacobi_index import maxwell_shot
from quadrupole_stable_check import axial_profile, parameters
from stable_jacobi import potential_jet


def original_forms(R,Rp,q,qp,eta1,eta2,B,f,sigma):
    """Contract physical tensors in (xi,chi,phi) for Y=cos chi, j=2."""
    total_n = total_k = 0.
    nodes, weights = leggauss(7)
    for y,wt in zip(nodes,weights):
        sn = np.sqrt(1-y*y)
        met = np.diag([1.,R**2,R**2*sn**2])
        inv = np.diag(1/np.diag(met))
        dmet = np.zeros((3,3,3))
        dmet[0] = np.diag([0.,2*R*Rp,2*R*Rp*sn**2])
        dmet[1,2,2] = 2*R**2*y*sn
        conn = np.einsum('kl,lij->kij',inv,
                         (dmet.transpose(1,0,2)+dmet.transpose(1,2,0)-dmet)/2)
        tensor = np.diag([-2*q*y,R**2*q*y,R**2*sn**2*q*y])
        tensor[0,1]=tensor[1,0]=-R**2*eta1*sn
        dT = np.zeros((3,3,3))
        leafp = 2*R*Rp*q+R**2*qp
        dT[0] = np.diag([-2*qp*y,leafp*y,leafp*y*sn**2])
        dT[0,0,1]=dT[0,1,0]=-(2*R*Rp*eta1+R**2*eta2)*sn
        dT[1] = np.diag([2*q*sn,-R**2*q*sn,R**2*q*sn*(2*y*y-sn**2)])
        dT[1,0,1]=dT[1,1,0]=-R**2*eta1*y
        cov = (dT-np.einsum('mki,mj->kij',conn,tensor)
               -np.einsum('mkj,im->kij',conn,tensor))
        up = np.einsum('ka,ib,jc,abc->kij',inv,inv,inv,cov)
        grad = np.sum(up*(cov/2-cov.transpose(1,0,2)))
        tnorm = np.trace(inv@tensor@inv@tensor)
        dp = np.array([qp*y,-q*sn,0.])
        flux = np.array([0.,-f*q*sn/2,0.])
        divflux = -f*q*y
        total_n += 1.5*wt*B*(grad-(2*f*f-12*sigma)*tnorm/3+dp@inv@dp+4*divflux**2)
        total_k += 1.5*wt*(tnorm/2+4*flux@met@flux)
    return total_n,total_k


def evaluate(shot,order,tolerance):
    _,sigma,_ = shot
    bg = axial_profile(*shot,initial_radius=2e-6,tolerance=8e-14,dense=True)
    length = bg.t[-1]
    rate = np.pi/(2*length)
    z,_,ib = params = parameters(sigma,0.)
    def fields(ell):
        h,hp,u,up = bg.sol(ell)[:4]
        S,Sp,Spp = potential_jet(u,sigma,params)
        theta = rate*ell
        q = np.sin(theta)*np.cos(theta)
        qp = rate*np.cos(2*theta)
        qpp = -4*rate**2*q
        W = h**3*np.exp(-1.5*u)
        source = (-3*qpp-6*hp/h*qp+3*up*qp-(3*Sp+Spp)*q+6*q/h**2)/4
        return h,hp,u,up,Spp,q,qp,qpp,W,source
    def rhs(t,_):
        *_,W,source = fields(t)
        return [-W*source]
    # The missing pole integral is O(start^5) since q is a smooth degree-one
    # scalar. Reflecting the result across the equator gives the other half.
    start = 3e-6
    ct = solve_ivp(rhs,(start,length),(0.,),method='DOP853',
                   rtol=tolerance,atol=tolerance/100,dense_output=True)
    assert ct.success
    ns,weights = leggauss(order)
    ell = (ns+1)*length/2
    h,hp,u,up,Spp,q,qp,qpp,W,source = fields(ell)
    Cprime = ct.sol(ell)[0]/W
    Cpp = -(3*hp/h-1.5*up)*Cprime-source
    A,R,B,f = np.exp(-u),h*np.exp(-u),np.exp(u)/ib,np.sqrt(z)*np.exp(-u)
    Rp = (hp-h*up)
    etal = (2*Cprime-3*qp)/2
    eta1 = etal/A
    eta2 = ((2*Cpp-3*qpp)/2+up*etal)/A**2
    integ = lambda data: weights@data*length/2
    jq = integ(h**2*qp**2+(2+h**2*(3*up**2-Spp/3))*q**2)
    numerator = -integ(4*h**2*(Cprime+1.5*up*q)**2)/ib+3*jq/ib
    den = integ(A*R**2*(3*q*q+2*R**2*eta1**2+2*R**2*f**2*q**2))
    direct = np.array([original_forms(*args,sigma) for args in
                       zip(R,Rp,q,qp/A,eta1,eta2,B,f)])
    direct_n,direct_k = (integ(A*R**2*v) for v in direct.T)
    # Weak form of (18) computed with the physical metric, not the scalar ODE.
    tests=[]
    for k in [1,2,4,7]:
        trial = np.sin(2*k*rate*ell)
        trialp = 2*k*rate*np.cos(2*k*rate*ell)/A
        F = Rp/R
        current = R**2*B*(3*qp/A+6*F*q+4*eta1)
        mixed = 2*B*R**2*(eta1*(up/A-2*F)+2*f*f*q)
        tests.append(integ(A*(current*trialp+mixed*trial)))
    eq_error = np.max(np.abs(tests))/(1+den)
    error = max(abs(direct_n-numerator),abs(direct_k-den))/(1+den)
    assert jq<0 and numerator<0 and eq_error<2e-8 and error<2e-8
    sampled = np.linspace(1e-4,length-1e-4,401)
    slope = bg.sol(sampled)[3]
    turns = np.flatnonzero(slope[1:]*slope[:-1]<0)
    assert len(turns)==1
    root = brentq(lambda l:bg.sol(l)[3],sampled[turns[0]],sampled[turns[0]+1])
    return numerator/den,error,eq_error,root/length


if __name__=='__main__':
    for pole,bracket in ((.015,(2.,5.)),(.055,(2.,5.))):
        shot = maxwell_shot(pole,bracket)
        lower = evaluate(shot,48,2e-11)
        finer = evaluate(shot,96,2e-13)
        print(f'Four-lobed Maxwell, pole w={3*pole:.3f}, sigma={shot[1]:.9f}, '
              f'interior northern critical point at {finer[-1]:.9f} of half-length, '
              f'dipole mass trial N/K={finer[0]:.10f}. '
              f'Refinement {abs(lower[0]-finer[0]):.2g}, independent '
              f'covariant action and warp residuals {finer[1]:.2g}, {finer[2]:.2g}.')
        assert abs(lower[0]-finer[0])<2e-8
