"""Independent coordinate Riemann tensor and numerical quadrature, at r=1."""
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss


def connections():
    time, rho, y, phi, psi, k = sp.symbols("T rho y phi psi k", positive=True)
    coords = (time, rho, y, phi, psi)
    p = k*y + (1-y)/k
    diagonal = (-p**2*rho**2/4, p**2/(4*rho**2), p**2/(4*y*(1-y)),
                y/(k**3*p), k**3*(1-y)/p)
    indices, expressions = [], []
    for a, ga in enumerate(diagonal):
        for b in range(5):
            for c in range(5):
                term = ((sp.diff(ga,coords[b]) if a == c else 0)
                        + (sp.diff(ga,coords[c]) if a == b else 0)
                        - (sp.diff(diagonal[b],coords[a]) if b == c else 0))
                if term != 0:
                    symbol = sp.factor(term/(2*ga))
                    indices.append((a,b,c))
                    expressions.extend((symbol, sp.diff(symbol,rho), sp.diff(symbol,y)))
    fn = sp.lambdify((rho,y,k), [*diagonal,*expressions], modules="numpy", cse=True)
    return tuple(np.asarray(indices).T), fn


def invariants(y, k, indices, fn):
    values = fn(1.,y,k)
    metric = np.array(values[:5])
    inv = 1/metric
    conn = np.zeros((5,5,5))
    deriv = np.zeros((5,5,5,5))
    conn[indices], deriv[(1,*indices)], deriv[(2,*indices)] = np.reshape(values[5:], (-1,3)).T
    # d_c Gamma^a_db + Gamma^a_ce Gamma^e_db, then antisymmetrise in c,d.
    raw = deriv.transpose(1,3,0,2) + np.einsum('ace,edb->abcd',conn,conn)
    mixed = raw - raw.swapaxes(2,3)
    down = mixed * metric[:,None,None,None]
    Ric = np.einsum('abad->bd',mixed)
    scalar = np.diag(Ric) @ inv
    Ric2 = np.einsum('ab,ab,a,b',Ric,Ric,inv,inv)
    Riem2 = np.einsum('abcd,abcd,a,b,c,d',down,down,inv,inv,inv,inv)
    F = np.zeros((5,5))
    F[0,1], F[1,0] = np.sqrt(3)/4, -np.sqrt(3)/4
    Fu = F * inv[:,None] * inv[None,:]
    F2 = np.sum(F*Fu)
    stress = np.einsum('ac,bc,c->ab',F,F,inv)
    RicFF = np.einsum('ab,ab,a,b',Ric,stress,inv,inv)
    RiemFF = np.einsum('abcd,ab,cd',down,Fu,Fu)
    F4 = np.trace(np.linalg.matrix_power(F*inv[None,:],4))
    einstein = Ric - 2*stress + np.diag(metric)*F2/3
    # Use orthonormal-frame components for this residual.
    scale = np.sqrt(abs(inv[:,None]*inv[None,:]))
    p = k*y+(1-y)/k
    density = 8*np.sqrt(-np.prod(metric))  # round unit AdS2 has sqrt(-det)=1
    assert abs(density-p**2) < 2e-13*max(1,p**2)
    raw_inv = np.array([scalar**2,Ric2,Riem2,scalar*F2,RicFF,RiemFF,F2**2,F4])
    return density*raw_inv, np.max(abs(einstein*scale))


def expected(k):
    # Use the final formula only, with individual unit Wilson coefficients.
    c0 = np.array([.5,5.5,15.5,3.,6.,6.,18.,9.])
    J = c0 + np.array([0,0,7,0,0,-3,0,0])
    shape = (k-1/k)**2/2
    return 32*c0*shape + 64/5*J*shape**2


def run():
    indices, fn = connections()
    for n in (48,96):
        y, w = leggauss(n)
        previous = None
        for k in (1.,1.25,2.,3.):
            samples, residuals = zip(*(invariants((v+1)/2,k,indices,fn) for v in y))
            calc = (w @ np.asarray(samples))/2 * [2,2,2,4,4,4,8,8]
            if previous is None:
                previous = calc
            ref = expected(k)
            err = max(abs(calc-previous-ref) / np.maximum(1,abs(ref)))
            residual = max(residuals)
            print(f'n={n:2d} k={k:.2f}   lift error={err:.3g}   Einstein residual={residual:.3g}')
            assert err < 2e-9 and residual < 5e-8


if __name__ == '__main__':
    run()
