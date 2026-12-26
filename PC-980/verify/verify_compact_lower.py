"""Projection of genuine closed Maxwell Cauchy data onto the synchronous branch."""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from scipy.special import eval_jacobi, roots_jacobi, roots_legendre

from verify_endpoints import finite_wronskian, leading_wronskian
from verify_scattering import angular_L2


WSTAR = .5


def exact_jet(mode=1, power=0):
    r, theta = sp.symbols('r theta',positive=True)
    f = sp.Function('f')(r)
    z, sine = sp.cos(theta), sp.sin(theta)
    delta, area, H = (r-1)**2, r*r+1, r*r+z*z
    big = area**2-delta*sine**2
    shift = 2*r/big
    dyad = sp.sqrt(2)*(r+sp.I*z)
    base = (1-z)*sine**(mode-1)
    Y = base*z**power
    # Components are b_{theta,phi}, b_{phi,r}, b_{r,theta};
    # The common azimuthal factor is exp(i mode phi).
    angular_curl = (mode+1)*sine**(mode+1)*z**power
    if power:
        angular_curl -= power*sine**2*base*z**(power-1)
    b = [-sp.I*f*angular_curl, sp.I*sp.diff(f,r)*sine*Y, sp.diff(f,r)*Y]
    assert sp.trigsimp(sp.diff(b[0],r)+sp.diff(b[1],theta)+sp.I*mode*b[2]) == 0

    def electric(b):
        return [-sp.I*H*b[0]/(big*sine)-shift*b[1],
                -sp.I*delta*H*b[1]/(big*sine)+shift*b[0],
                -sp.I*delta*sine*b[2]/H]

    def field(b):
        er, et, ep = electric(b)
        value = (area/delta*(et+sp.I*ep/sine)-sp.I*sine*(er+ep/delta)
                 -b[0]/delta-sp.I*b[1]/sine+b[2])
        return (r-1)**sp.Rational(3,2)*value/(2*dyad)

    er, et, ep = electric(b)
    bt = [sp.diff(ep,theta)-sp.I*mode*et, sp.I*mode*er-sp.diff(ep,r),
          sp.diff(et,r)-sp.diff(er,theta)]
    jets = sp.symbols('f0 f1 f2')
    mapping = {sp.diff(f,r,j):jets[j] for j in range(3)}
    return sp.lambdify((r,theta,*jets),[field(b).xreplace(mapping),
                                         field(bt).xreplace(mapping)],'numpy',cse=True)


def bump(v):
    tail = (v-1)*(2-v)
    if tail<=0:
        return np.zeros(3)
    dtail = 3-2*v
    val = np.exp(4-1/tail)
    prime = dtail/tail**2
    return val*np.array([1.,prime,prime**2-2/tail**2-2*dtail**2/tail**3])


def radial_data(r, R, mode=1):
    x = r-1
    omega = mode/2
    phase = omega*x+2*omega*np.log(omega*x)
    dp, ddp = omega+2*omega/x, -2*omega/x**2
    c, cp, cpp = bump(r/R)
    return np.exp(-1j*phase)*np.array([
        c, cp/R-1j*dp*c, cpp/R**2-2j*dp*cp/R-(1j*ddp+dp**2)*c])


def independent_jet(r,theta,R,mode=1,power=0):
    def components(r, theta):
        f, fp, _ = radial_data(r,R,mode)
        s, z = np.sin(theta),np.cos(theta)
        base = (1-z)*s**(mode-1)
        angular = base*z**power
        angular_curl = (mode+1)*s**(mode+1)*z**power
        if power:
            angular_curl -= power*s**2*base*z**(power-1)
        return np.array([-1j*f*angular_curl,1j*s*angular*fp,angular*fp])

    def electric(r, theta, b):
        s,z = np.sin(theta),np.cos(theta)
        delta, A, H = (r-1)**2,r*r+1,r*r+z*z
        B = A*A-delta*s*s
        hdiag = np.array([H/delta,H,B*s*s/H])
        lapse = np.sqrt(delta*H/B)
        shift = 2*r/B
        e = -1j*lapse*hdiag*b/np.sqrt(np.prod(hdiag,axis=0))
        return e-shift*np.array([b[1],-b[0],np.zeros_like(b[0])])

    def e(r,th):
        return electric(r,th,components(r,th))

    dr, dth = .002, .0004
    er = (e(r-2*dr,theta)-8*e(r-dr,theta)+8*e(r+dr,theta)-e(r+2*dr,theta))/(12*dr)
    eth = (e(r,theta-2*dth)-8*e(r,theta-dth)+8*e(r,theta+dth)-e(r,theta+2*dth))/(12*dth)
    b = components(r,theta)
    eb = electric(r,theta,b)
    bt = np.array([eth[2]-1j*mode*eb[1],1j*mode*eb[0]-er[2],er[1]-eth[0]])
    s,z = np.sin(theta),np.cos(theta)
    delta = (r-1)**2
    l = [(r*r+1)/delta,1.,0.,1/delta]
    m = np.array([1j*s,np.zeros_like(s),np.ones_like(s),1j/s])/(np.sqrt(2)*(r+1j*z))

    def field(b):
        e = electric(r,theta,b)
        value = sum((l[0]*m[j+1]-m[0]*l[j+1])*e[j] for j in range(3))
        for j in range(3):
            i,k = (j+1)%3,(j+2)%3
            value += (l[i+1]*m[k+1]-l[k+1]*m[i+1])*b[j]
        return .5*(r-1)**1.5*value
    return field(b),field(bt)


def angular(z, size, mode=1, polar_offset=0):
    n = np.arange(size)
    alpha, beta = mode+1, mode-1
    omega = mode/2
    nodes, weights = roots_jacobi(size+2,alpha,beta)
    norms = 2.**(2*mode+1)/(2*n+2*mode+1)
    for k in range(1,mode):
        norms *= (n+k)/(n+mode+1+k)
    basis = np.array([eval_jacobi(j,alpha,beta,nodes)/np.sqrt(norms[j]) for j in n])
    mat = (np.diag((n+mode+.5)**2+omega**2-2*omega*mode)
           +(basis*(weights*(2*omega*nodes-omega**2*nodes**2)))@basis.T)
    eigen, vec = eigh(mat,subset_by_index=[polar_offset,polar_offset])
    coeff = vec[:,0]*np.sign(vec[polar_offset,0])
    ground = (1-z)*(1-z*z)**(beta/2)
    S = ground*sum(coeff[j]*eval_jacobi(j,alpha,beta,z)/np.sqrt(norms[j]) for j in n)
    return eigen[0],S


def right_column(r,lam,series,mode=1):
    omega = mode/2
    t = omega*(r-1)
    if series:
        power, c, total = -1.5, 1.+0j, 1.+0j
        for j in range(15):
            c *= ((power-j)**2-lam+4j*omega*(power-j))/(2j*(j+1)*t)
            total += c
        return t**power*np.exp(1j*(t+2*omega*np.log(t)))*total
    mu = mp.sqrt(lam-mode**2)
    kappa = 1j*mode-1
    return complex((-2*mp.j)**(-kappa)*mp.whitw(kappa,mu,-2*mp.j*t)/mp.sqrt(t))


def projected_overlap(R, jet, independent, mode=1, power=0, polar_offset=0):
    zs, wz = roots_legendre(41 if independent else 46)
    theta = np.arccos(zs)
    omega = mode/2
    lam, S = angular(zs,29 if independent else 35,mode,polar_offset)
    vs, weights = roots_legendre(79 if independent else 65)
    vs, weights = 1.5+.5*vs, .5*weights
    values=[]
    for v in vs:
        r = R*v
        x = r-1
        u, ut = (independent_jet(r,theta,R,mode,power) if independent
                 else jet(r,theta,*radial_data(r,R,mode)))
        a2 = (x+2+2/x)**2-1+zs*zs
        a1 = 2*(1j*(x-2/x)-zs)-mode*(4/x+4/x**2)
        G = a2*(1j*omega*u-ut)+1j*a1*u
        values.append(right_column(r,lam,independent,mode)*np.dot(wz,S*G)/x)
    angular_data = (1-zs)*(1-zs*zs)**((mode-1)/2)*zs**power
    leading_per_R = (2*np.sqrt(2*omega)*np.dot(wz,S*angular_data)
                     *np.dot(weights,[bump(v)[0] for v in vs]))
    return np.dot(weights,values),leading_per_R


def projected_ratio(R, jet, independent, mode=1):
    overlap, leading=projected_overlap(R,jet,independent,mode)
    return overlap/leading


def reflection_scaling():
    lam = angular_L2(1,1,WSTAR,1,36,False)
    index = np.sqrt(1-lam)
    for n in (1,2,3):
        h = np.exp(-2*np.pi*n/index)
        moduli, leading = [],[]
        for v in (1.,2.):
            detuning = h*v
            w = .5*(1-detuning)
            finite = finite_wronskian(1,1,w,detuning,1)
            limit = leading_wronskian(1,1,w,detuning,1,'sync')
            cs = (angular_L2(1,1,w,1,34,True)-.25)**2+4*w*(1-w)
            moduli.append(np.sqrt(cs*(1+4/abs(finite)**2)/16))
            leading.append(float(mp.sqrt(cs*(1+4/abs(limit)**2)/16)))
        error = max(abs(np.array(moduli)-leading))
        print(f'Synchronous scaling n={n}, |r|(v=1,2)={moduli[0]:.9f}, '
              f'{moduli[1]:.9f}, Whittaker discrepancy={error:.3e}')
        assert abs(moduli[0]-moduli[1])>1e-5
        if n>=2:
            assert error<5e-7


def main():
    mp.mp.dps=32
    jet=exact_jet()
    previous=1.
    for R in (48.,192.,768.,3072.):
        ratio=projected_ratio(R,jet,False)
        other=projected_ratio(R,jet,True)
        print(f'R={R:.0f}, physical synchronous overlap / leading term={ratio:.9g}, '
              f'independent discrepancy={abs(ratio-other):.3e}')
        assert abs(ratio-other)<3e-7
        assert abs(ratio-1)<previous and abs(ratio-1)<10/R
        previous=abs(ratio-1)
    reflection_scaling()


if __name__=='__main__':
    main()
