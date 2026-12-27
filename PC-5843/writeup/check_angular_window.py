"""Angular spectral counts, turning-point actions and a near-pole Schur test.

The two independent discretizations use a smooth polar Jacobi basis and
piecewise-linear finite elements in polar angle, respectively. The action
and the Jordan-block location also have analytic checks.
"""
import mpmath as mp
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import roots_legendre

from check_mixed_resolvent import a, b, polar_basis


A, B = (a+b)/2, (a-b)/2


def symbols(k):
    q = (a*k[0]+b*k[1])/2
    p = (b*k[1]-a*k[0])/2
    return p, q


def G(y):
    return (1-y)*(1+y)*(A+B*y)


def counts_jacobi(k, thresholds, count=112):
    p, q = symbols(k)
    y, weights = roots_legendre(count+sum(map(abs,k))//2+80)
    values, grads = polar_basis(k,count,y)
    potential = q*q+(p-q*y)**2/G(y)
    stiff = (grads.T @ ((weights*G(y))[:,None]*grads)
             + values.T @ ((weights*potential)[:,None]*values))
    mass = values.T @ (weights[:,None]*values)
    frequencies = np.sqrt(np.maximum(0,eigh(stiff,mass,eigvals_only=True)))
    assert frequencies[-1] > max(thresholds)+1
    return np.searchsorted(frequencies,thresholds), frequencies


def counts_fem(k, thresholds, cells):
    # Assemble all three independent entries of each linear-element
    # stiffness and mass matrix in y=cos(theta). Use the index of K-E M,
    # so a nondiagonal mass matrix requires no eigensolver.
    p,q = symbols(k)
    gauss, weight = roots_legendre(8)
    width = np.pi/cells
    s = (gauss+1)/2
    theta = (np.arange(cells)[:,None]+s)*width
    y, sint = np.cos(theta), np.sin(theta)
    gy = sint**2*(A+B*y)
    dy = width*weight[None,:]*sint/2
    kinetic = np.sum(dy*(A+B*y),axis=1)/width**2
    pot = q*q+(p-q*y)**2/gy
    # Leading regular scalar must vanish at an axis with nonzero weight.
    begin, end = int(k[0]!=0), cells+1-int(k[1]!=0)
    counts = []
    for T in thresholds:
        factor = dy*(pot-T*T)
        diag = np.zeros(cells+1)
        diag[:-1] = kinetic+np.sum(factor*(1-s)**2,axis=1)
        diag[1:] += kinetic+np.sum(factor*s*s,axis=1)
        off = -kinetic+np.sum(factor*s*(1-s),axis=1)
        previous = diag[begin]
        negatives = int(previous<0)
        for j in range(begin+1,end):
            assert abs(previous)>1e-15
            previous = diag[j]-off[j-1]**2/previous
            negatives += int(previous<0)
        counts.append(negatives)
    return np.array(counts)


def turning_action(T,k):
    p,q = symbols(k)
    alpha = (T-q)*(T+q)
    if alpha <= 0:
        return 0., 0.
    y = Polynomial([0,1])
    D_poly = alpha*(1-y*y)*(A+B*y)-(p-q*y)**2
    def D(v):
        return alpha*G(v)-(p-q*v)**2
    sites = [-1,1]+[z.real for z in D_poly.deriv().roots()
                      if abs(z.imag)<1e-12 and -1<z.real<1]
    peak = max(sites,key=D)
    if D(peak)<=0:
        return 0., 0.
    left = -1. if D(-1)==0 else brentq(D,-1,peak,xtol=6e-15)
    right = 1. if D(1)==0 else brentq(D,peak,1,xtol=6e-15)
    span = (right-left)/2
    def integrand(theta,derivative):
        # Evaluate distances to both axes without subtraction near a pole.
        dm = 1-right+2*span*np.sin(theta/2)**2
        dp = 1+left+2*span*np.cos(theta/2)**2
        y0 = (right+left)/2+span*np.cos(theta)
        c = alpha*(A+B*(y0+left+right))+q*q
        if derivative:
            return T/np.sqrt(c)
        return (span*np.sin(theta))**2*np.sqrt(c)/(dm*dp*(A+B*y0))
    return tuple(quad(integrand,0,np.pi,args=(deriv,),epsabs=2e-10)[0]
                 for deriv in (False,True))


def angular_checks():
    worst_count, worst_density, derivative_error = 0., 0., 0.
    tested = 0
    for m in (12,48,96):
        for k in ((m,0),(0,m),(m,2*m),(m,-m),(0,0)):
            p,q = symbols(k)
            # The equal-sign ground frequency is exact by factorization.
            trial = 0.5 if k==(0,0) else np.sqrt(q*q+abs(q))
            if k[0]*k[1]<0:
                _,freq = counts_jacobi(k,[max(1.,abs(q))],count=26)
                trial = freq[0]
            ts = [trial-.19,trial+.19,trial+4.27,trial+5.12,trial+12.35]
            if k!=(0,0) and k[0]*k[1]>=0:
                ts.append(abs(q)+.0002)
            counts, freq = counts_jacobi(k,ts)
            assert np.array_equal(counts,counts_fem(k,ts,1300))
            assert np.array_equal(counts,counts_fem(k,ts,2700))
            if k[0]*k[1]>=0:
                assert abs(freq[0]**2-(q*q+abs(q)))<9e-9
            for count,T in zip(counts,ts):
                I,dI = turning_action(T,k)
                step = 1e-6
                num = (turning_action(T+step,k)[0]-turning_action(T-step,k)[0])/(2*step)
                derivative_error = max(derivative_error,abs(num-dI))
                worst_count = max(worst_count,abs(count-I/np.pi))
                worst_density = max(worst_density,dI/np.pi)
                tested += 1
    assert worst_count<1.15 and worst_density<2.5 and derivative_error<3e-5
    print(f"{tested} angular thresholds: two finite-element counts and Jacobi agree. "
          f"max |N-I/pi|={worst_count:.6f}, max I'/pi={worst_density:.6f}, "
          f"max independent derivative discrepancy={derivative_error:.2e}.")


def jordan_checks():
    # Use an exact unequal-spin eigenvalue. On the ground mode of weight
    # (m,0), the nonnormal lower-order addition z*N preserves the mode.
    mp.mp.dps = 95
    for m in (84,224,504):
        q = mp.mpf(5)*m/34
        T = mp.sqrt(q*q+q)
        distance = T**-4
        z = T+distance
        n = 3
        nilpotent = mp.matrix(n)
        for i in range(n-1):
            nilpotent[i,i+1] = 1
        M = ((z*z-T*T)*mp.eye(n)+z*nilpotent)/T
        inv = M**-1
        forward = mp.svd(M,compute_uv=False)
        inverse = mp.svd(inv,compute_uv=False)
        predicted = abs((z/T)**2/((z*z-T*T)/T)**3)
        assert mp.almosteq(abs(inv[0,2]),predicted)
        assert abs(forward[n-1]*inverse[0]-1)<mp.mpf('1e-60')
        scaled = inverse[0]*distance**3
        assert abs(scaled-mp.mpf(1)/8) < mp.mpf('.0001')
        # Evaluate the normalized symbol at a disk anchor off the real line.
        za = T+4j
        anchor = ((za*za-T*T)*mp.eye(n)+za*nilpotent)/T
        assert min(mp.svd(anchor,compute_uv=False)) > 6
        print(f"m={m} exact T={float(T):.7f} distance={float(distance):.3e} "
              f"Schur inverse norm={float(inverse[0]):.6e} "
              f"distance^3 times norm={float(scaled):.9f}")


if __name__ == '__main__':
    angular_checks()
    jordan_checks()
