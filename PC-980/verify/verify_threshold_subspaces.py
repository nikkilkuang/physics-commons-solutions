"""Checks for the sign-uniform radial inverse and approximation at both Kerr thresholds."""
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, qr

from verify_scattering import angular_matrix, jost


def algebra():
    k, b, d, u = sp.symbols('k b d u', positive=True)
    constant = d*(2*b-d)
    matrix = sp.Matrix([[b, u], [-constant/u, -b]])/(2*k)
    basis = sp.Matrix([[1, -u/d], [-constant/(u*d), 1]])
    q = (d-b)/(2*k)
    assert (matrix*basis-basis*sp.diag(q, -q)).applyfunc(sp.cancel) == sp.zeros(2)
    assert sp.cancel(basis.det()-2*(d-b)/d) == 0
    eps = Fraction(1, 16)
    off = eps / Fraction(15, 8)
    contraction = 2*off/(1-off)
    constant_k = ((1+off)/(1-off))*2/(eps*(1-contraction))
    assert off == Fraction(1,30) and contraction == Fraction(2,29)
    assert constant_k == Fraction(992,27) and constant_k < 37
    assert constant_k*Fraction(51,32) < 60
    print('Exact diagonalization at all three signs, off-diagonal bound 1/30, contraction 2/29, value constant 992/27 and derivative constant below 60.')


def sphere_sums():
    from scipy.special import sph_harm_y
    for low, high in [(1,31),(3,64),(16,33),(31,31),(50,96)]:
        low_norm = sum(Fraction(2*l+1,l*(l+1)) for l in range(low,high+1))
        harmonic = sum(Fraction(1,l)+Fraction(1,l+1) for l in range(low,high+1))
        assert low_norm == harmonic
        high_norm = sum(Fraction(2*l+1,l*l*(l+1)**2) for l in range(low,high+1))
        assert high_norm == Fraction(1,low**2)-Fraction(1,(high+1)**2)
    for ell in (1,3,8,15):
        for theta in (0.,.047,.6,1.53,2.8,np.pi):
            harmonics = sph_harm_y(ell,np.arange(-ell,ell+1),theta,.34)
            assert abs(np.vdot(harmonics,harmonics).real*4*np.pi/(2*ell+1)-1)<2e-13
    print('Five exact pairs of Hodge-inverse sums and 24 independent evaluations of the angular addition formula passed.')


def radial_case(spin, omega, azimuth, offset, section_ratio):
    detuning = 2*omega-azimuth
    level = offset+.25
    constant = offset**2+4*omega*(azimuth-omega)
    kmin = 2*omega+2*np.sqrt(omega*detuning)
    scale = kmin**2/16
    assert abs(offset)<=kmin**2/8 and abs(constant)<=kmin**4/256
    target = section_ratio*kmin
    span = np.arccosh((target-2*omega)/(2*np.sqrt(omega*detuning)))
    center = .5*np.log(detuning/omega)
    lo, hi = center-span, center+span
    left, right = center-.45, center+.60

    def values(y):
        k = omega*np.exp(y)+2*omega+detuning*np.exp(-y)
        ky = omega*np.exp(y)-detuning*np.exp(-y)
        b = 2*k*k-offset
        root = np.sqrt(b*b-constant)
        den = b+root
        h = b/(2*k)
        q = root/(2*k)
        basis = np.array([[1., -scale/den], [-constant/(scale*den), 1.]])
        dlog = (4*k*ky)/root
        dbasis = -dlog*(basis-np.eye(2))
        return k, ky, h, q, basis, dbasis, den

    def ode(y, coeffs):
        _, _, _, q, basis, dbasis, _ = values(y)
        return np.array([-1j*spin*q, 1j*spin*q])*coeffs - np.linalg.solve(basis,dbasis@coeffs)

    def column(is_left):
        begin, end = (lo, right) if is_left else (hi, left)
        primary = 0 if is_left==(spin==1) else 1
        psi = np.zeros(2,complex)
        psi[primary] = 1.
        sol = solve_ivp(ode,(begin,end),psi,method='DOP853',rtol=2e-12,atol=2e-14,dense_output=True)
        assert sol.success
        def state(y):
            k, ky, h, _, basis, _, _ = values(y)
            a,b = basis @ sol.sol(y)
            value = np.sqrt(k)*a
            derivative = (ky/(2*k)-1j*spin*h)*value-1j*spin*scale*b/(2*np.sqrt(k))
            return np.array([value, derivative])
        return state

    def reference(side, y):
        return jost(azimuth, None, spin, side, side, level, True, y, 3., 22,
                    frequency_pair=(omega,-detuning),include_phase=True)

    lcol, rcol = column(True), column(False)
    def green(get_left, get_right):
        l = get_left(left)
        r = get_right(left)
        wr = l[0]*r[1]-l[1]*r[0]
        return l*get_right(right)[0]/wr
    approximate = green(lcol,rcol)
    actual = green(lambda y: reference(-1,y),lambda y: reference(1,y))
    weight = kmin*kmin/np.sqrt(values(left)[0]*values(right)[0])
    normalized = weight*abs(actual-approximate)
    normalized[1] /= values(left)[0]
    ksize = weight*np.abs(actual)
    ksize[1] /= values(left)[0]
    den = values(hi)[-1]
    omitted = (30/29)*2*max(scale,abs(constant)/scale)/den
    certificate = np.array([992/27,60])*omitted/(1-2/29)
    assert np.all(ksize<np.array([37.,60.]))
    assert np.all(normalized<certificate)
    def coupling_norm(y):
        _, _, _, _, basis, dbasis, _ = values(y)
        return np.linalg.norm(np.linalg.solve(basis,dbasis),ord=np.inf)
    measured = quad(coupling_norm,lo,center,epsabs=1e-13)[0]+quad(coupling_norm,center,hi,epsabs=1e-13)[0]
    assert measured+omitted<=2/29
    return constant, np.max(normalized), np.max(certificate), measured, np.max(ksize)


def radial_checks():
    rows=[]
    for omega,azimuth,offset in [(2.,0,-4.),(2.,0,4*(1-2**-34)),(2.,0,4.),
                                (2.,0,4*(1+2**-34)),(2.,0,7.),(3.,2,0.)]:
        for spin in (-1,1):
            for ratio in (5.,12.):
                rows.append(radial_case(spin,omega,azimuth,offset,ratio))
    low = rows[::2]
    high = rows[1::2]
    assert any(row[0]<0 for row in high) and any(row[0]==0 for row in high) and any(row[0]>0 for row in high)
    assert all(b[2]<a[2] for a,b in zip(low,high))
    print(f'{len(rows)} real two-ended comparisons against the original radial Teukolsky ODE, '
          f'both spins and both zero-constant branches. Max normalized value/derivative discrepancy '
          f'{max(r[1] for r in rows):.3e}.')
    print(f'At section k=12 k_min, maximum normalized discrepancy {max(r[1] for r in high):.3e}; '
          f'maximum analytic boundary-truncation allowance {max(r[2] for r in high):.3e}. '
          f'Largest measured coupling integral {max(r[3] for r in rows):.6f}.')


def angular_checks():
    defects=[]
    upper=[]
    round_errors=[]
    for m,spin,count in [(1,1,1),(-3,1,2),(4,-1,3),(7,1,2)]:
        full=22
        round_low = np.eye(full)[:,:count]
        sync=angular_matrix(m,m/2,spin,full,False)
        _, sync_low=eigh(sync,subset_by_index=(0,count-1))
        high,_=qr(sync_low[count:,:],mode='economic')
        basis=np.zeros((full,2*count))
        basis[:,:count]=round_low
        basis[count:,count:]=high
        assert np.linalg.norm(basis.T @ basis-np.eye(2*count)) < 2e-13
        for w in (0.,m/2):
            independent=angular_matrix(m,w,spin,full,True)
            vals,vecs=eigh(independent,subset_by_index=(0,count-1))
            for off in (0.,.0003,-.0003,.006,-.006,.06,-.06):
                actual=angular_matrix(m,w+off,spin,full,True)
                trial=angular_matrix(m,w+off,spin,full,False)
                ref=eigh(actual,subset_by_index=(0,count-1))[0]
                val=eigh(basis.T@trial@basis,subset_by_index=(0,count-1))[0]
                defect=np.max(np.abs(ref-val))
                if off==0:
                    defects.append(defect)
                    assert np.linalg.norm(basis@(basis.T@vecs)-vecs)<5e-12
                else:
                    assert np.min(val-ref)>-1e-12
                    upper.append(defect/(off**2))
            if w:
                round_errors.append(abs(eigh(round_low.T@independent@round_low)[0][0]-vals[0]))
    assert max(defects)<1e-11 and max(upper)<2 and max(round_errors)>1e-4
    print(f'Jacobi-quadrature and recurrence pencils at both thresholds in four physical sectors. '
          f'Maximum endpoint Ritz discrepancy {max(defects):.3e}; largest |delta lambda|/h^2 '
          f'over {len(upper)} detunings {max(upper):.6f}.')


def finite_dipole_check():
    # A separate 75-digit calculation at one synchronous eigenvalue. The
    # baseline is the same finite matrix, constructed directly in mpmath.
    mp.mp.dps = 75
    reference_size = 10
    cosine = mp.matrix(reference_size + 1)
    for index in range(reference_size + 1):
        degree = mp.mpf(index + 1)
        cosine[index, index] = -1 / (degree * (degree + 1))
        if index:
            coefficient = (degree**2 - 1) / (degree * mp.sqrt(4 * degree**2 - 1))
            cosine[index-1, index] = cosine[index, index-1] = coefficient
    cosine_squared = cosine * cosine

    def pencil(frequency):
        angular = mp.matrix(reference_size)
        for row in range(reference_size):
            for column in range(reference_size):
                angular[row, column] = (2 * frequency * cosine[row, column]
                                        - frequency**2 * cosine_squared[row, column])
            degree = mp.mpf(row) + mp.mpf('1.5')
            angular[row, row] += degree**2 + frequency**2 - 2 * frequency
        return angular

    w0=mp.mpf('.5')
    e,v=mp.eigsy(pencil(w0))
    e0 = mp.matrix([1] + [0] * (reference_size - 1))
    orth=v[:,0]-e0*v[0,0]
    Q = mp.matrix(reference_size, 2)
    Q[:,0],Q[:,1]=e0,orth/mp.norm(orth)
    assert abs(mp.eigsy(Q.T*pencil(w0)*Q,eigvals_only=True)[0]-e[0])<mp.mpf('1e-70')
    coeff=[]
    for shift in [mp.mpf(2)**(-j) for j in (8,16,24,32,40)]:
        at=pencil(w0+shift)
        exact=mp.eigsy(at,eigvals_only=True)[0]
        pinned=mp.eigsy(Q.T*at*Q,eigvals_only=True)[0]
        coeff.append((pinned-exact)/shift**2)
    assert min(coeff)>0 and max(coeff)<mp.mpf('.01')
    assert abs(coeff[-1]-coeff[-2])<mp.mpf('1e-9')
    print(f'Independent 75-digit dipole compression at h=2^-40 gives '
          f'(lambda_trial-lambda_ref)/h^2 = {mp.nstr(coeff[-1],12)}.')

    from verify_galerkin import direct_reflection, limiting_reflection
    round_two = pencil(w0)[:2,:2]
    round_level = mp.eigsy(round_two,eigvals_only=True)[0]
    length = mp.pi/(2*(mp.sqrt(1-e[0])-mp.sqrt(1-round_level)))
    physical_size = 24
    _, ground = eigh(angular_matrix(1, .5, 1, physical_size, False), subset_by_index=(0, 0))
    trial = np.zeros((physical_size, 2))
    trial[0,0] = 1
    trial[1:,1] = ground[1:,0]/np.linalg.norm(ground[1:,0])
    ordinary = direct_reflection(2,float(length))
    physical = direct_reflection(None,float(length))
    adapted = direct_reflection(None,float(length),trial_basis=trial)
    exact_phase = limiting_reflection(e[0],length)
    round_phase = limiting_reflection(round_level,length)
    assert abs(physical-exact_phase) < 3e-7 and abs(ordinary-round_phase) < 3e-7
    assert abs(adapted-physical) < 1e-7 and abs(ordinary-physical) > .58
    print(f'At throat log-length {float(length):.8f}, two rank-two angular spaces give '
          f'reflection differences {abs(ordinary-physical):.9f} (round) and '
          f'{abs(adapted-physical):.3e} (both exact finite-model endpoint modes). '
          f'Maximum direct/gamma reflection discrepancy '
          f'{max(abs(physical-exact_phase),abs(ordinary-round_phase),abs(adapted-exact_phase)):.3e}.')


def source_duration_check():
    from verify_galerkin import angular_quadrature, limiting_reflection
    mp.mp.dps = 65
    loga, u = sp.symbols('loga u', real=True, nonnegative=True)
    exact = sp.integrate(sp.exp(-u)*(1+loga+u)**2, (u,0,sp.oo))
    assert sp.expand(exact-((1+loga)**2+2*(1+loga)+2))==0
    for exponent in (0,7,40):
        cutoff=mp.mpf(2)**(-exponent)
        b=1-mp.log(cutoff)
        integral=mp.quad(lambda x:(1-mp.log(x))**2,[0,cutoff])
        assert abs(integral/cutoff-(b*b+2*b+2))<mp.mpf('1e-55')
    level=angular_quadrature(15)
    nu=mp.sqrt(1-level)
    gaps=[]
    scales=[]
    for exponent in (10,13,16):
        error=mp.mpf(2)**(-exponent)
        nu_shift=mp.sqrt(nu**2-error)
        target=mp.pi*(nu+nu_shift)/(2*error)
        exp_target=mp.exp(-target)
        h=2*exp_target/(1+mp.sqrt(1-8*exp_target))
        scales.append(error*mp.log(1/h))
        assert abs(scales[-1]-mp.pi*nu)<3*error
        for relative in (mp.mpf('.75'),mp.mpf(1),mp.mpf('1.25')):
            displaced=relative*h
            length=-mp.log(displaced*(1-2*displaced))
            r0=limiting_reflection(level,length)
            r1=limiting_reflection(level+error,length)
            gaps.append(abs(r1-r0))
    assert min(gaps)>.55 and scales[0]<scales[1]<scales[2]<mp.pi*nu
    print(f'Time-window logarithm: exact integral and three independent quadratures. '
          f'Nine displaced leading reflection comparisons have minimum gap {min(gaps):.8f}; '
          f'pi times the finite-reference dipole index is {float(mp.pi*nu):.10f}.')


if __name__=='__main__':
    algebra()
    sphere_sums()
    radial_checks()
    angular_checks()
    finite_dipole_check()
    source_duration_check()
