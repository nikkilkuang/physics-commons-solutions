"""Time evolution of a constrained Maxwell packet versus real-frequency inversion.

The time calculation uses the unseparated equation and an angular collocation
grid. The independent frequency calculation integrates separated end columns.
A compact time test has an exactly known entire Fourier transform. Numba
accelerates only the scalar radial integrator.
"""
import numpy as np
from numba import njit
from scipy.integrate import simpson
from scipy.integrate._ivp import dop853_coefficients as dop853
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.special import eval_jacobi, roots_jacobi, roots_legendre

from verify_compact_lower import exact_jet, independent_jet, radial_data

RADIUS = 4.
CENTERS = np.array([-25., 14., 38.])
BOX_HALF_WIDTH = 2.
BOX_COUNT = 12
W_CENTER = .5

# The twelve-stage eighth-order explicit Runge--Kutta formula distributed
# with SciPy. Every channel chooses its steps in the radial phase scale.
RK_A = np.ascontiguousarray(dop853.A[:12, :12])
RK_B = np.ascontiguousarray(dop853.B)
RK_C = np.ascontiguousarray(dop853.C[:12])


def round_polynomials(z, n):
    return np.array([np.sqrt((2*j+3)/8)*eval_jacobi(j, 2, 0, z) for j in range(n)])


def time_evolution(ny, nang, centers=CENTERS):
    y = np.linspace(-5., 5., ny)
    x = np.exp(y)[:, None]
    dy = y[1]-y[0]
    z, wz = roots_jacobi(nang, 2, 0)
    th = np.arccos(z)
    basis = round_polynomials(z, nang)
    angular = basis.T @ (np.arange(1.5, nang+1.5)[:, None]**2 * basis*wz)
    u, ut = np.zeros((2, ny, nang), dtype=complex)
    for j in np.flatnonzero((1+x[:, 0] >= RADIUS) & (1+x[:, 0] <= 2*RADIUS)):
        f, ft = independent_jet(1+x[j, 0], th, RADIUS)
        u[j], ut[j] = f/(1-z), ft/(1-z)

    mass_inv = 1 / ((x+2+2/x)**2 - 1 + z**2)
    drift = 1j*(2j*(x-2/x)-2*z-4/x-4/x**2)
    static = 1/x**2 + 2j/x
    def accel(field, velocity):
        second = np.zeros_like(field)
        second[3:-3] = (
            (field[:-6]+field[6:])/90 - .15*(field[1:-5]+field[5:-1])
            + 1.5*(field[2:-4]+field[4:-2]) - (49/18)*field[3:-3])/dy**2
        angular_part = np.einsum('jk,yk->yj', angular, field)
        return mass_inv*(second+static*field-angular_part+drift*velocity)

    stop = max(centers)+BOX_COUNT*BOX_HALF_WIDTH
    steps = int(np.ceil(stop/(1.6*dy)))
    dt = stop/steps
    times = np.linspace(0, stop, steps+1)
    obs = np.zeros_like(times, dtype=complex)
    for k in range(steps+1):
        obs[k] = np.sqrt(3/8)*np.dot(wz, u[ny//2])
        if k == steps:
            break
        v1 = ut
        a1 = accel(u, v1)
        v2 = ut+dt*a1/2
        a2 = accel(u+dt*v1/2, v2)
        v3 = ut+dt*a2/2
        a3 = accel(u+dt*v2/2, v3)
        v4 = ut+dt*a3
        a4 = accel(u+dt*v3, v4)
        u += dt/6*(v1+2*v2+2*v3+v4)
        ut += dt/6*(a1+2*a2+2*a3+a4)

    spline = BSpline.basis_element(np.arange(BOX_COUNT+1), extrapolate=False)
    result = []
    for center in centers:
        delay = center-times
        weight = np.nan_to_num(spline((delay/BOX_HALF_WIDTH+BOX_COUNT)/2))/(2*BOX_HALF_WIDTH)
        result.append(simpson(obs*np.exp(-1j*W_CENTER*delay)*weight, x=times))
    return np.array(result)


@njit
def propagate(w, d, lam, y, end, u, du, phase_step):
    ku = np.zeros(12, np.complex128)
    kv = np.zeros(12, np.complex128)
    direction = 1. if end > y else -1.
    while direction*(end-y) > 1e-14:
        x = np.exp(y)
        speed = abs(w*x)+abs(d/x)+2*abs(w)+np.sqrt(abs(lam))+1
        step = direction*min(abs(end-y), phase_step/speed)
        for j in range(12):
            val, der = u, du
            for i in range(j):
                val += step*RK_A[j,i]*ku[i]
                der += step*RK_A[j,i]*kv[i]
            t = np.exp(y+RK_C[j]*step)
            k = w*t+2*w+d/t
            pot = k*k-lam+2j*(w*t-d/t)
            ku[j], kv[j] = der, -pot*val
        for j in range(12):
            u += step*RK_B[j]*ku[j]
            du += step*RK_B[j]*kv[j]
        y += step
    return u, du


@njit
def end_column(w, d, lam, end, outgoing, T):
    xi = w if end == 1 else d
    rho = np.sign(xi)
    physical_phase = end*outgoing
    p = physical_phase*end*rho
    offset, eta = rho*2*w, -w*d
    power = -.5-physical_phase
    prev, last = 0j, 1+0j
    val, der_series = last, 0j
    for j in range(19):
        term = (((power-j)**2-lam+2j*p*offset*(power-j))*last
                +2j*p*eta*(j-1-2*power)*prev/T)/(2j*p*(j+1)*T)
        val += term
        der_series -= (j+1)*term
        prev, last = last, term
    der = end*((power+1j*p*(T+offset-eta/T))*val+der_series)
    y = end*np.log(T/abs(xi))
    return y, val, der


@njit
def outside_source_kernel(w, lam, radii_y, outgoing, phase_step):
    d = 2*w-1
    T = 100+2*abs(lam)+w*w
    yl, left, dl = end_column(w,d,lam,-1,outgoing,T)
    left, dl = propagate(w,d,lam,yl,0.,left,dl,phase_step)
    yr, right, dr = end_column(w,d,lam,1,outgoing,T)
    vals = np.empty(len(radii_y), np.complex128)
    for i in range(len(radii_y)-1,-1,-1):
        right, dr = propagate(w,d,lam,yr,radii_y[i],right,dr,phase_step)
        yr = radii_y[i]
        vals[i] = right
    right, dr = propagate(w,d,lam,yr,0.,right,dr,phase_step)
    return vals*left/(left*dr-dl*right)


def frequency_nodes(width, order, lim, fine):
    edges = list(np.arange(-lim, lim, width))+[lim]
    for threshold in (0., .5):
        edges = [a for a in edges if abs(a-threshold) > .12499]
        edges.extend([threshold, *[threshold+s*.125*2.**(-i)
                                  for s in (-1,1) for i in range(0, fine, 2)]])
    edges = sorted(set(edges))
    nodes, weights = roots_legendre(order)
    freqs, quad = [], []
    for left,right in zip(edges,edges[1:]):
        if right-left < 1e-14:
            continue
        freqs.extend((left+right+(right-left)*nodes)/2)
        quad.extend((right-left)*weights/2)
    return np.array(freqs), np.array(quad)


def frequency_spectrum(freq_order, radial_order, modes, phase_step, advanced=False):
    n = max(18, modes+6)
    z, wz = roots_jacobi(n+7, 2, 0)
    basis = round_polynomials(z,n)
    zmat = (basis*(wz*z))@basis.T
    z2mat = (basis*(wz*z*z))@basis.T
    nodes, weights = roots_legendre(radial_order)
    start, stop = np.log(RADIUS-1), np.log(2*RADIUS-1)
    ys = (stop+start+(stop-start)*nodes)/2
    wy = (stop-start)*weights/2
    src0, src1 = np.empty((2,radial_order,n),dtype=complex)
    jet = exact_jet()
    for j,y in enumerate(ys):
        x = np.exp(y)
        r = 1+x
        u, ut = jet(r,np.arccos(z),*radial_data(r,RADIUS))
        mass = (x+2+2/x)**2-1+z*z
        a1 = 2j*(x-2/x)-2*z-4/x-4/x**2
        src0[j] = basis@(wz*(-mass*ut+1j*a1*u)/(1-z))
        src1[j] = basis@(wz*1j*mass*u/(1-z))
    freqs, dw = frequency_nodes(.375, freq_order, 5.25, 24 if freq_order<8 else 32)
    samples = np.zeros(len(freqs),complex)
    for j,w in enumerate(freqs):
        mat = np.diag(np.arange(1.5,n+1.5)**2+w*w-2*w)+2*w*zmat-w*w*z2mat
        levels, vecs = eigh(mat,subset_by_index=[0,modes-1])
        src = src0+w*src1
        for i, lam in enumerate(levels):
            kernel = outside_source_kernel(w,lam,ys,-1 if advanced else 1,phase_step)
            samples[j] += vecs[0,i]*np.dot(wy*kernel,src@vecs[:,i])
    filt = np.sinc(BOX_HALF_WIDTH*(freqs-W_CENTER)/np.pi)**BOX_COUNT
    return freqs, dw, samples, filt


def frequency_inverse(freq_order, radial_order, modes, phase_step, advanced=False):
    freqs, dw, samples, filt = frequency_spectrum(freq_order, radial_order, modes, phase_step, advanced)
    return np.exp(-1j*np.outer(CENTERS,freqs))@(dw*samples*filt)/(2*np.pi)


def main():
    coarse_time = time_evolution(451,7)
    fine_time = time_evolution(901,10)
    print('Time evolution, coarse and fine:',coarse_time, fine_time, flush=True)
    coarse_freq = frequency_inverse(6,36,4,.48)
    print('Real-axis inverse, coarse:',coarse_freq, flush=True)
    fine_freq = frequency_inverse(10,60,6,.35)
    print('Real-axis inverse, fine:',fine_freq, flush=True)
    advanced = frequency_inverse(10,56,6,.37,advanced=True)
    print('Opposite radiation conditions:',advanced, flush=True)
    for j, center in enumerate(CENTERS):
        print(f'test center {center:+g}, |time-frequency|={abs(fine_freq[j]-fine_time[j]):.3e}, '
              f'time refinement={abs(coarse_time[j]-fine_time[j]):.3e}, '
              f'frequency refinement={abs(coarse_freq[j]-fine_freq[j]):.3e}')
    assert max(abs(fine_time-fine_freq)) < 2e-5
    assert abs(fine_freq[0]) < 2e-6
    assert abs(advanced[0]) > 1e-5 and abs(advanced[-1]) < 2e-6


if __name__=='__main__':
    main()
