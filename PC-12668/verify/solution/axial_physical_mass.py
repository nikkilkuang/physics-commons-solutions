"""Even leaf-quadrupole physical masses on fully nonlinear axial horizons.

The potential is the exact Einstein/dual-electric Hessian. A separate
minimization of the kinetic norm implements the trace and angular gauge
quotient. Stiffness and kinetic forms use different auxiliary fields.
"""
import numpy as np
from numpy.polynomial.legendre import legder, leggauss, legval, legvander
from scipy.linalg import eigh, solve

from axial_jacobi_index import maxwell_shot
from quadrupole_stable_check import axial_profile, axial_shot, parameters
from stable_basin import matched_parameters
from stable_jacobi import axial_operator, potential_jet

J = 6


def fields(theta, n, sine_power, cosine_power=0):
    """Values and two theta derivatives of a pole-regular Legendre basis."""
    s,c = np.sin(theta),np.cos(theta)
    x = np.cos(2*theta)
    v = legvander(x,n-1)
    eye = np.eye(n)
    vx = np.column_stack([legval(x,legder(a)) for a in eye])
    vxx = np.column_stack([legval(x,legder(a,2)) for a in eye])
    dx, d2x = -2*np.sin(2*theta), -4*x
    wt = s**sine_power*c**cosine_power
    logp = sine_power*c/s-cosine_power*s/c
    logpp = -sine_power/s**2-cosine_power/c**2
    return (wt[:,None]*v, (wt*logp)[:,None]*v+(wt*dx)[:,None]*vx,
            (wt*(logpp+logp**2))[:,None]*v
            + (wt*(2*logp*dx+d2x))[:,None]*vx+(wt*dx**2)[:,None]*vxx)


def block(v, index, sizes):
    return np.pad(v,((0,0),(sum(sizes[:index]),sum(sizes[index+1:]))))


def eliminate(matrix, count):
    """Schur complement of all columns following the primary fields."""
    primary, cross, auxiliary = matrix[:count,:count], matrix[count:,:count], matrix[count:,count:]
    return primary - cross.T@solve(auxiliary,cross,assume_a='pos')


def pencil(shot, n, n_aux, order):
    pole,sigma,coupling = shot
    bg = axial_profile(*shot, initial_radius=3e-6, tolerance=8e-14, dense=True)
    length = bg.t[-1]
    nodes, weights = leggauss(order)
    theta = (1+nodes)*np.pi/4
    ell = (1+nodes)*length/2
    wt = weights*length/2
    dtheta = np.pi/(2*length)
    h,hp,w,wp = bg.sol(ell)[:4]
    z,x,ib = params = parameters(sigma,coupling)
    U, Up, Upp = potential_jet(w,sigma,params)
    hpp = h*(U/2-.75*wp**2)
    wpp = -Up/3-2*hp*wp/h
    H = hp/h
    A,R = np.exp(-w),h*np.exp(-w)
    # F is d log R /d physical distance; Fprime uses that same distance.
    F = (H-wp)/A
    dF = (hpp/h-H**2-wpp+wp*(H-wp))/A**2
    B = np.exp(w)/ib
    field = np.sqrt(z)*np.exp(-w)
    alpha = coupling/sigma if sigma else 0.
    disp = field*(1+4*alpha*field**2)
    denergy = 4*field
    d2energy = 4/(1+12*alpha*field**2)
    assert min(disp)>0 and min(d2energy)>0
    def gram(weight,u,v=None):
        if v is None:
            return u.T@((wt*weight)[:,None]*u)
        out = u.T@((wt*weight)[:,None]*v)
        return (out+out.T)/2

    scalar, scalar_t, _ = fields(theta,n,2)
    relative, _, _ = fields(theta,n,4)
    warp, warp_t, _ = fields(theta,n_aux,2)
    sizes = (n,n,n,n_aux)
    c = block(scalar,0,sizes)
    d = c+block(relative,1,sizes)
    m = block(scalar,2,sizes)
    p = block(warp,3,sizes)
    cp = block(scalar_t*dtheta,0,sizes)
    pp = block(warp_t*dtheta,3,sizes)
    D,C,Q = d+p,c+p,p
    Cp,Qp = cp+pp,pp
    minus,plus = 2*C-D,2*C+D
    # The fixed-E body, then the exact local Legendre correction at fixed flux.
    V = (gram(2.,D)+gram(4*J,D,C)-gram(3*J,Q)
         +gram(h**2*(2*H**2-1.5*wp**2),minus)
         +gram(8*h*hp,minus,Cp)-gram(6*h**2*wp,minus,Qp)
         +gram(4*h**2,Cp)-gram(3*h**2,Qp)
         +gram(h**2*U,plus)+gram(2*h**2*Up,plus,Q)+gram(h**2*Upp,Q))/ib
    density_mismatch = disp[:,None]*(m-d-2*c)+(denergy/d2energy)[:,None]*p
    V -= gram(A*R**2*B*d2energy,density_mismatch)
    # At fixed physical angular metric and displacement the full warp row is
    # the positive ground-state transform. It checks all signs in the body.
    direct_warp = gram(R**2*B/A,warp_t*dtheta)+gram(J*A*B,warp)
    warp_error = np.linalg.norm(V[-n_aux:,-n_aux:]-direct_warp)/np.linalg.norm(direct_warp)
    assert warp_error < 2e-12, warp_error
    N = -eliminate(V,3*n)

    sizes = (n,n,n,n_aux,n_aux)
    c = block(scalar,0,sizes)
    d = c+block(relative,1,sizes)
    m = block(scalar,2,sizes)
    lin, lin_t, lin_tt = fields(theta,n_aux,1,1)
    zeta = block(lin,3,sizes)
    zetap = block(lin_t*dtheta/A[:,None],3,sizes)
    zetapp = block((lin_tt*dtheta**2+wp[:,None]*lin_t*dtheta)/A[:,None]**2,3,sizes)
    v = block(lin,4,sizes)
    vp = block(lin_t*dtheta/A[:,None],4,sizes)
    theta0 = d+2*c
    theta0p = (3*block(scalar_t,0,sizes)+block(fields(theta,n,4)[1],1,sizes))*dtheta/A[:,None]
    eta = (theta0+zetap+2*F[:,None]*zeta)/J
    etap = (theta0p+zetapp+2*dF[:,None]*zeta+2*F[:,None]*zetap)/J
    transport = v+disp[:,None]*zeta
    tangential = (vp+2*F[:,None]*v-disp[:,None]*m)/J+disp[:,None]*eta
    vol = A*R**2
    K = (gram(3*vol,d+zetap)+gram(J*vol,zeta/R[:,None]+R[:,None]*etap)
         +gram(J*(J-2)*vol,eta)+gram(vol*denergy/disp,transport)
         +gram(J*vol*denergy/disp*R**2,tangential))
    K = eliminate(K,3*n)
    masses = eigh((N+N.T)/2,(K+K.T)/2,eigvals_only=True)
    return masses[:3],warp_error


def check():
    shots = [('finite quartic p=.003',matched_parameters(.003,axial_shot,True)[0]),
             ('finite quartic p=.006',matched_parameters(.006,axial_shot,True)[0]),
             ('Maxwell mild', maxwell_shot(.015,(.035,.10))),
             ('Maxwell distorted', maxwell_shot(.12,(.50,1.))),
             ('Maxwell larger', maxwell_shot(.2,(2.,5.)))]
    for name,shot in shots:
        values = []
        resolutions = [(5,9,72),(8,12,96),(12,17,144)]
        if name == 'Maxwell larger':
            resolutions.extend([(18,24,180),(22,28,220)])
        for n,aux,order in resolutions:
            low,err = pencil(shot,n,aux,order)
            values.append(low[0])
            print(f"{name}, basis {n}/{aux}, physical masses {low[0]:.12g}, "
                  f"{low[1]:.8g}, {low[2]:.8g}; warp-block test {err:.2g}.")
        j0 = axial_operator(shot)[0](15,164)[0]
        print(f"{name}, stationary ground {j0:.11g}, physical/stationary {values[-1]/j0:.9g}, "
              f"last refinement {abs(values[-1]-values[-2]):.2g}.")
        assert np.sign(values[-1])==np.sign(j0)
        if shot[2]:
            assert abs((values[-1]/j0)/(17/1408)-1)<.035
        assert abs(values[-1]-values[-2])<max(4e-10,abs(values[-1])*3e-5)


if __name__=='__main__':
    check()
