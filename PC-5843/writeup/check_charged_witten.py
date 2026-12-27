"""Polarization of the charged STU Witten identity and independent boundary tests."""
from itertools import combinations, product
from functools import reduce
import operator

import mpmath as mp
import numpy as np
import sympy as sp

from check_spin_energy import matrices
from check_charge_horizon_inverse import full_surface


PAIRS = list(combinations(range(5), 2))
SPATIAL_PAIRS = list(combinations(range(1, 5), 2))
PERMUTATIONS = [(a, b, c, d, int(sp.LeviCivita(a-1, b-1, c-1, d-1)))
                for a, b in SPATIAL_PAIRS for c, d in SPATIAL_PAIRS
                if len({a, b, c, d}) == 4]


def real_form(matrix):
    """Real integer matrix for a Gaussian integer matrix, in real/imaginary order."""
    real = np.array(matrix.applyfunc(sp.re), dtype=np.int64)
    imag = np.array(matrix.applyfunc(sp.im), dtype=np.int64)
    return np.block([[real, -imag], [imag, real]])


G = [real_form(x) for x in matrices()]
UP = [-G[0], *G[1:]]
PAIR = {(a, b): UP[a] @ UP[b] for a, b in PAIRS}
IMAG = real_form(sp.I*sp.eye(4))
ONE = np.eye(8, dtype=np.int64)
ZERO = np.zeros_like(ONE)
SPATIAL = range(1, 5)


def flux_operator(a, F):
    """Eight times the flux term of the gravitino with graviphoton F."""
    triple = sum((G[a] @ PAIR[b, c] * F[b, c] for b, c in PAIRS if a not in (b, c)), ZERO)
    contraction = sum((UP[c] * F[a, c] for c in range(5)), ZERO)
    return IMAG @ (2*triple - 4*contraction)


def residual(data):
    X = data[:3]
    dphi = data[3:13].reshape((2, 5))
    dphi = np.vstack([dphi, -np.sum(dphi, axis=0)])
    F = np.zeros((3, 5, 5), dtype=np.int64)
    for i in range(3):
        for j, (a, b) in enumerate(PAIRS):
            F[i, a, b] = data[13+10*i+j]
            F[i, b, a] = -F[i, a, b]
    total_f = np.sum(F, axis=0)
    T = sum(X)
    # P is 24 times the algebraic part of the spatial gravitino,
    # excluding the unitary line connection.
    P = [4*T*G[a]+flux_operator(a, total_f) for a in SPATIAL]
    slash = sum((G[a] @ P[a-1] for a in SPATIAL), ZERO)
    result = slash.T @ slash - sum((p.T @ p for p in P), ZERO)
    # Curvature of the unitary spin-c line, the Einstein scalar stress,
    # and the derivative of c=T/6. All terms are multiplied by 24^2.
    result += 288*IMAG @ sum((PAIR[a, b] * (X @ F[:, a, b]) for a,b in SPATIAL_PAIRS), ZERO)
    result += (72*np.sum(dphi*dphi) - 576*sum(a*b for a,b in combinations(X, 2))) * ONE
    for a in SPATIAL:
        result += 144*(G[0] @ G[a])*(dphi[:, 0] @ dphi[:, a]) - 288*G[a]*(X @ dphi[:, a])
    divergence = 0
    for i in range(3):
        H = F[i]
        # Maxwell stress of the scalar-rescaled two-form.
        result += 72*sum(H[a,b]**2 for a,b in PAIRS)*ONE
        for a in SPATIAL:
            result += 144*(H[0, 1:] @ H[a, 1:])*(G[0] @ G[a])
        # Three times the gaugino. Its square enters with coefficient 8 here.
        S = sum((UP[a]*dphi[i,a]*3 for a in range(5)), ZERO) - 2*(3*X[i]-T)*ONE
        S -= IMAG @ sum((PAIR[a,b]*(3*H[a,b]-total_f[a,b]) for a,b in PAIRS), ZERO)
        result -= 8*(S.T @ S)
        j,k = (i+1)%3,(i+2)%3
        divergence += dphi[i, 1:] @ H[0, 1:]
        divergence += sum(sign*F[j,a,b]*F[k,c,d] for a,b,c,d,sign in PERMUTATIONS)
        for a,b,c in combinations(SPATIAL, 3):
            dH = -(dphi[i,a]*H[b,c]+dphi[i,b]*H[c,a]+dphi[i,c]*H[a,b])
            result += 144*dH*(IMAG @ G[a] @ G[b] @ G[c])
    result -= 144*divergence*(IMAG @ G[0])
    return result


def polarization():
    # X1 X2 X3=1 was used only to replace 1/Xi by Xj Xk.
    # The resulting identity is a homogeneous quadratic polynomial on R^43.
    basis = np.eye(43, dtype=np.int64)
    assert np.array_equal(reduce(operator.matmul, G), IMAG)
    for v in basis:
        assert not np.any(residual(v))
    for i,j in combinations(range(43),2):
        assert not np.any(residual(basis[i]+basis[j])), (i, j)
    print('All 946 quadratic coefficients vanish, using exact integer Clifford matrices.')


def horizon_checks():
    gamma = matrices()
    upper = [-gamma[0], *gamma[1:]]
    B = gamma[0]*gamma[4]
    P = (sp.eye(4)+B)/2
    c,rho = sp.symbols('c rho', real=True)
    z = sp.zeros(4)
    b = list(sp.symbols('B1:4', real=True))
    alpha = sp.symbols('alpha', real=True)
    F = sp.zeros(5)
    F[0,4] = alpha
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        F[i,j] = b[k-1]
    for a in (0,4):
        for j in range(1,4):
            F[a,j] = sp.Symbol(f'N{a}{j}', real=True)
    F = F-F.T
    for a in (1,2,3):
        f = 2*sum((gamma[a]*upper[u]*upper[v]*F[u,v] for u,v in PAIRS if a not in (u,v)), z)
        f -= 4*sum((upper[v]*F[a,v] for v in range(5)),z)
        out = P*(rho*B/2 + c*gamma[a]+sp.I*f/8)*P
        symmetric = (out+out.H)/2
        # In this chosen orientation i gamma_123 acts as +1 on the cut.
        expect = P*((rho/2+b[a-1]/4)*sp.eye(4)+c*gamma[a])*P
        assert (symmetric-expect).applyfunc(sp.expand)==z
    # Projected gaugino. Only the normal electric coefficient contributes
    # to its anti-Hermitian part, for arbitrary tangent magnetic and scalar data.
    L = sum((upper[a]*sp.Symbol(f'p{a}',real=True) for a in range(5)),z)-2*c*sp.eye(4)
    L -= sp.I*sum((upper[a]*upper[d]*F[a,d] for a,d in PAIRS),z)
    assert ((P*(L-L.H)*P)/2-sp.I*alpha*P).applyfunc(sp.expand)==z
    # The inner boundary term for both field strength and unitary connection.
    C = z.copy()
    for a in (1,2,3):
        f = 2*sum((gamma[a]*upper[u]*upper[v]*F[u,v] for u,v in PAIRS if a not in (u,v)),z)
        f -= 4*sum((upper[v]*F[a,v] for v in range(5)),z)
        C -= gamma[4]*gamma[a]*(sp.I*f/8-sp.I*sp.Symbol(f'A{a}',real=True)*sp.eye(4)/2)
    assert (P*C*P).applyfunc(sp.expand)==z
    for a in range(1,4):
        for j in range(a,4):
            assert P*(gamma[a]*gamma[j]+gamma[j]*gamma[a])*P==2*int(a==j)*P
    # Bloch norm squared follows for an arbitrary projected complex spinor.
    u,v,w,y=sp.symbols('u v w y',real=True)
    basis = (B-sp.eye(4)).nullspace()
    eta = basis[0]*(u+sp.I*v)+basis[1]*(w+sp.I*y)
    direction = [(eta.H*gamma[a]*eta)[0] for a in (1,2,3)]
    assert sp.expand(sum(t**2 for t in direction)-(eta.H*eta)[0]**2)==0
    print('Projected tangential Hermitian parts, electric part, inner flux and Pauli norm are exact.')


def magnetic_equality_and_charge_planes():
    x = list(sp.symbols('x0:3', real=True))
    T = sum(x)
    b = sp.Matrix([T-2*a for a in x])
    center = sp.eye(3)-sp.ones(3)/3
    for k in range(3):
        signs = [-1]*3
        signs[k] = 1
        flip = sp.diag(*signs)
        others = [j for j in range(3) if j!=k]
        # Equality of the centered magnetic triples up to sign. Check that
        # the entire real linear kernel is exactly the one stated.
        for sign in (-1,1):
            eq = (center*(flip*b-sign*b)).jacobian(x)
            targets = [b[k]] if sign==-1 else [b[j] for j in others]
            rhs = sp.Matrix(targets).jacobian(x)
            assert eq.rank()==rhs.rank()==eq.col_join(rhs).rank()
        # This exceptional point really does pass the algebraic gaugino test.
        actual = sp.Matrix([2 if i==k else 1 for i in range(3)])
        ev = b.subs(dict(zip(x,actual)))
        assert center*ev==-center*flip*ev and center*ev!=sp.zeros(3,1)
    charges=list(sp.symbols('Q1 Q2 Q3 J1 J2'))
    zeros=set()
    for s,t in product((-1,1),repeat=2):
        for flips in [(1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)]:
            eps=[s*t*f for f in flips]+[s,t]
            assert sp.prod(eps)==1
            gap=sp.expand(sum(charges)-sum(a*b for a,b in zip(eps,charges)))
            flipped=tuple(i for i,h in enumerate(eps) if h==-1)
            assert gap==2*sum(charges[i] for i in flipped)
            zeros.add(flipped)
    assert len(zeros)==16 and sum(len(pair)==2 for pair in zeros)==10
    U=sp.symbols('U0:3',positive=True)
    ratio=sp.symbols('s',positive=True)
    q=[(U[i]*U[(i+1)%3]+U[i]*U[(i+2)%3]-U[(i+1)%3]*U[(i+2)%3]-1)/2
       for i in range(3)]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        assert sp.expand(q[j]+q[k]-(U[j]*U[k]-1))==0
        for t in (ratio,1/ratio):
            spin=sp.prod(U)*t-1-sum(q)
            assert sp.factor(q[i]+spin-U[j]*U[k]*(U[i]*t-1))==0
    print('All magnetic equality subspaces and all ten charge planes checked symbolically.')


def rest_frames():
    """Recover each charge kernel and check the inequalities in boosted SU(2,2) frames."""
    from scipy.linalg import expm
    rng = np.random.default_rng(5843)
    h = np.diag([1.,1.,-1.,-1.])
    worst = 0.
    for chirality, S in product([-1,1],[-2.,0.,3.]):
        for _ in range(5):
            j1,j2 = rng.uniform(.5,6,2) + max(0.,-S)
            m = j1+j2+S
            energies = np.array([0,2*(j1+j2),2*(j1+S),2*(j2+S)])
            if chirality==-1:
                energies = np.roll(energies,2)
            D = np.diag(energies)+S*chirality*h
            W = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            W = h@(W-W.conj().T)/14
            W -= np.trace(W)*np.eye(4)/4
            U = expm(W)
            assert np.linalg.norm(U.conj().T@h@U-h)<1e-13
            Dt = U.conj().T @ D @ U
            N = Dt - S*chirality*h
            vals,vecs = np.linalg.eigh(N)
            assert abs(vals[0])<1e-13 and vals[1]>.01
            ker = vecs[:,0]
            assert chirality*(ker.conj()@h@ker).real>0
            e = np.linalg.eigvals(h@Dt)
            error = np.max(np.abs(np.sort_complex(e.real)-np.sort(np.diag(h@D))))
            worst=max(worst,error,np.max(np.abs(e.imag)))
            assert m > max(abs(j1),abs(j2)) and j1+j2>0
    print('30 signed/neutral rest-frame reconstructions, maximum spectral discrepancy',format(worst,'.9g'))


def independent_surfaces():
    mp.mp.dps=68
    gamma = [mp.matrix([[complex(s) for s in row] for row in x.tolist()]) for x in matrices()]
    x=[mp.mpf(1)/7,mp.mpf(2)/9,-mp.mpf(23)/63]
    assert abs(sum(x))<mp.mpf('1e-65')
    b=mp.matrix([[0,-3,2,5],[-3,4,1,2],[2,1,3,-4],[5,2,-4,1]])/11
    b[0,0]=sum(b[a,a] for a in (1,2,3))+sum(t*t for t in x)/3
    currents=[[mp.mpf(k)/7 for k in row] for row in [[7,1,-2,3],[-3,2,6,1],[5,-2,-3,2]]]
    worst=mp.mpf(0)
    for signs in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]:
        signed=[[s*v for v in c] for s,c in zip(signs,currents)]
        for hand in [-1,1]:
            got,expect=full_surface(mp.mpf('1e-11'),hand,(1-2j,2+3j),b,signed,x,gamma)
            worst=max(worst,abs(got-expect))
    assert worst<mp.mpf('1e-20')
    print('Eight independent finite-cut five-dimensional fluxes, maximum discrepancy',mp.nstr(worst,9))


if __name__=='__main__':
    polarization()
    horizon_checks()
    magnetic_equality_and_charge_planes()
    rest_frames()
    independent_surfaces()
