"""Check the constrained axial mass against the uneliminated 5D electric equations."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import null_space
from scipy.optimize import least_squares

from axial_jacobi_index import maxwell_shot
from axial_physical_mass import pencil
from axial_spectrum import component_rows, metric_basis
from quadrupole_stable_check import axial_profile, axial_shot, parameters
from radial_metric import Jet
from stable_basin import matched_parameters
from stable_jacobi import potential_jet


def spacetime_fit(shot,n,check_angles):
    pole,sigma,coupling = shot
    bg = axial_profile(*shot,initial_radius=4e-6,tolerance=8e-14,dense=True)
    scale = 2*bg.t[-1]/np.pi
    z,_,ib = params = parameters(sigma,coupling)
    ee = np.sqrt(z)/ib
    a = coupling/sigma
    def table(theta,chi):
        h,hp,w,wp = bg.sol(scale*theta)[:4]
        U, Up, _ = potential_jet(w,sigma,params)
        hpp = h*(U/2-.75*wp**2)
        wpp = -2*hp*wp/h-Up/3
        return metric_basis(n,theta,chi,Jet(h,scale*hp,zz=scale**2*hpp),
                            Jet(w,scale*wp,zz=scale**2*wpp),scale,1/ib,ee)
    # Independent normalized physical equations are affine in mass. Estimate
    # the pencil away from gamma=0 to avoid dividing a cancelled raw row by it.
    def matrices(tables):
        gs = (-.083,.117)
        ls = np.array([g*(g+1) for g in gs])
        rows = [np.vstack([w*component_rows(sigma,t,g,a,ee) for w,t in tables]) for g in gs]
        slope = (rows[1]-rows[0])/(ls[1]-ls[0])
        return rows[0]-ls[0]*slope,slope
    x,wt = leggauss(2*n+4)
    tables = [(np.sqrt(weight),table(.09+(v+1)*.68,1.01)) for v,weight in zip(x,wt)]
    base,slope = matrices(tables)
    normalization = np.zeros(5*n)
    normalization[3*n:4*n]=(-1.)**np.arange(n)
    normal = normalization/(normalization@normalization)
    free = null_space(normalization[None,:])
    def residual(params):
        return (base+params[-1]*slope)@(normal+free@params[:-1])
    def jac(params):
        return np.column_stack(((base+params[-1]*slope)@free,slope@(normal+free@params[:-1])))
    estimate = 0. if coupling else -.10
    seed = np.linalg.lstsq((base+estimate*slope)@free,-(base+estimate*slope)@normal,rcond=None)[0]
    fit = least_squares(residual,np.r_[seed,estimate],jac=jac,
                        xtol=4e-14,ftol=4e-14,gtol=4e-14)
    assert fit.success
    val,vec = fit.x[-1],normal+free@fit.x[:-1]
    extra = [(1.,table(t,.73)) for t in check_angles]
    c2,s2 = matrices(extra)
    error = np.linalg.norm((c2+val*s2)@vec,np.inf)
    # Third raw radial power verifies affinity on the computed angular field.
    g = -.16
    direct = np.vstack([component_rows(sigma,t,g,a,ee) for _,t in extra])
    afferr = np.linalg.norm((direct-c2-g*(1+g)*s2)@vec,np.inf)
    return val,error,afferr


if __name__ == '__main__':
    for name,shot,orders in [('p=.003',matched_parameters(.003,axial_shot,True)[0],(3,5)),
                             ('Maxwell',maxwell_shot(.015,(.035,.10)),(4,8))]:
        physical = pencil(shot,8,12,96)[0][0]
        for n in orders:
            value,err,afferr = spacetime_fit(shot,n,[.21,.47,.86,1.21,1.49])
            print(f'{name}, {n} polar basis functions, original five-dimensional mass {value:.12g}, '
                  f'independent row residual {err:.3g}, pencil affinity {afferr:.2g}, '
                  f'variational discrepancy {abs(physical-value):.2g}.',flush=True)
            assert afferr<1e-8
        assert err<2e-6 and abs(value-physical)<4e-9
