"""A rational Taylor-jet test of the scalar-to-metric and Weyl identities.

The calculation builds the metric and connection in Carter coordinates and
varies their Riemann tensor directly. It uses one ordinary point and a regular
axisymmetric polarization branch. It is a check on the cited general identities.
"""
import itertools
from dataclasses import dataclass
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.rings import ring

RING, dr, dy = ring("dr,dy", QQ)
N = 4
dim = range(5)
@dataclass(frozen=True)
class CarterBranch:
    """Zero azimuth, units ab=2, s=-i and sigma=2i."""
    spin_sum: object = QQ(5)
    mass: object = QQ(12)

    @property
    def gamma(self):
        return 8*(self.spin_sum+5)/9

    @property
    def cyclic(self):
        return {0:self.gamma,3:self.spin_sum*self.gamma,4:2*self.gamma}

    @property
    def lambda_scalar(self):
        return -3*self.gamma-3-(self.gamma-2)**2/4


ordinary = CarterBranch()
gamma, p_cyclic = ordinary.gamma, ordinary.cyclic


def trim(p):
    return RING.from_dict({k:v for k,v in p.items() if sum(k)<=N})


def value(p):
    return p.get((0,0),QQ.zero)


def inverse_series(p):
    c = value(p)
    delta = RING.one - p/c
    term = total = RING.one
    for _ in range(N):
        term = trim(term*delta)
        total += term
    return total/c


def product(A,B):
    return [[trim(sum((a*b for a,b in zip(row,col)),RING.zero))
             for col in zip(*B)] for row in A]


def inverse_matrix(A):
    base = sp.Matrix([[QQ.to_sympy(value(a)) for a in row] for row in A])
    inv = base.inv()
    constant = [[RING(QQ.from_sympy(inv[i,j])) for j in dim] for i in dim]
    remainder = [[RING(value(A[i][j]))-A[i][j] for j in dim] for i in dim]
    delta = product(constant,remainder)
    total = term = constant
    for _ in range(N):
        term = product(delta,term)
        total = [[total[i][j]+term[i][j] for j in dim] for i in dim]
    return total


def derivative(p, i, field=False):
    if i==1:
        return p.diff(dr)
    if i==2:
        return p.diff(dy)
    if field is True:
        field = p_cyclic
    return p*field[i] if field else RING.zero


def scalar(t, variable, radial, initial, branch=ordinary):
    # Eq. (12) in the real variables r or y. s=-i, sigma=2i,
    # alpha=i, beta=2, and omega=i*gamma.
    sign = -1 if radial else 1
    x2 = sign*t*t
    gamma = branch.gamma
    T = x2*x2-branch.spin_sum*x2+4
    X = T+branch.mass*x2 if radial else T
    chi = (x2+1)*(x2+4)
    P = branch.lambda_scalar*x2 - 4*gamma**2 + 4*(gamma-2)
    V = trim(-(gamma*T)**2*inverse_series(X) -
             (4*(x2+2)*X+2*(x2-2)*gamma*T)*inverse_series(chi))
    p = trim(X.diff(variable)*inverse_series(X) - inverse_series(t)
             - chi.diff(variable)*inverse_series(chi))
    q = trim(sign*(P-V)*inverse_series(X))
    coeff = list(initial)
    for n in range(N-1):
        total = QQ.zero
        for j in range(n+1):
            key = (j,0) if radial else (0,j)
            total += p.get(key,0)*(n-j+1)*coeff[n-j+1] + q.get(key,0)*coeff[n-j]
        coeff.append(-total/((n+1)*(n+2)))
    return sum((v*variable**j for j,v in enumerate(coeff)),RING.zero)


def carter_geometry(r,y,branch=ordinary):
    X = trim((r**4+branch.spin_sum*r*r+4)*inverse_series(r*r)-branch.mass)
    Y = trim(-(y**4-branch.spin_sum*y*y+4)*inverse_series(y*y))
    sigma = r*r+y*y
    inv_sigma = inverse_series(sigma)
    A = [RING.one,RING.zero,RING.zero,y*y,RING.zero]
    B = [RING.one,RING.zero,RING.zero,-r*r,RING.zero]
    C = [trim(int(i==4)-2*inv_sigma*(A[i]*inverse_series(r*r)+B[i]*inverse_series(y*y)))
         for i in dim]
    g = [[trim(-X*inv_sigma*A[i]*A[j]+Y*inv_sigma*B[i]*B[j]+r*r*y*y*C[i]*C[j])
          for j in dim] for i in dim]
    g[1][1],g[2][2] = trim(sigma*inverse_series(X)),trim(sigma*inverse_series(Y))
    inv = inverse_matrix(g)
    H = [[trim(-r*(int(i==1)*A[j]-int(j==1)*A[i])
               +y*(int(i==2)*B[j]-int(j==2)*B[i])) for j in dim] for i in dim]
    connection = [[[trim(sum(inv[a][m]*(derivative(g[m][c],b)+derivative(g[m][b],c)
                        -derivative(g[b][c],m)) for m in dim)/2)
                    for c in dim] for b in dim] for a in dim]
    return X,Y,sigma,g,inv,H,connection


def separated_metric(r,y,geometry,radial_data,angular_data,branch=ordinary):
    X,Y,sigma,g,inv,H,connection = geometry
    Hmixed = product(H,inv)
    Du,Dv = [inverse_matrix([[Hmixed[i][j]+u*int(i==j) for j in dim] for i in dim])
             for u in (-1,2)]
    radial = scalar(r,dr,True,radial_data,branch)
    angular = scalar(y,dy,False,angular_data,branch)
    Z = trim(radial*angular)
    cyclic = branch.cyclic

    def mv(matrix,v):
        return [x[0] for x in product(matrix,[[a] for a in v])]

    # Eq. (3) with the factors of i explicitly canceled for the imaginary
    # frequency and polarization parameters.
    xi = [row[0] for row in g]
    u,v = -1,2
    Pu = mv(Du,[derivative(Z,i,cyclic)-2*xi[i]*Z/(u-v) for i in dim])
    Pv = mv(Dv,[derivative(Z,i,cyclic)+2*xi[i]*Z/(u-v) for i in dim])
    V = [a+b for a,b in zip(Pu,Pv)]
    w0 = (Pu[0]-Pv[0])/(u+v)
    DPv = [[trim(derivative(Pv[j],i,cyclic)-sum(connection[m][i][j]*Pv[m] for m in dim))
            for j in dim] for i in dim]
    first, last, ux = product(Du,DPv), product(Du,g), mv(Du,xi)
    raw = [[trim(-first[i][j]+ux[i]*V[j]/(u-v)+w0*last[i][j]) for j in dim] for i in dim]
    h = [[(raw[i][j]+raw[j][i])/2 for j in dim] for i in dim]
    return h,radial,angular


def main():
    r,y = 4+dr, QQ(3,2)+dy
    geometry = carter_geometry(r,y)
    X,Y,sigma,g,inv,H,connection = geometry
    h,radial,angular = separated_metric(r,y,geometry,(QQ.one,QQ(1,3)),(QQ.one,QQ(-2,5)))
    dh = [[[trim(derivative(h[a][b],c,True)-sum(connection[m][c][a]*h[m][b]
                 +connection[m][c][b]*h[a][m] for m in dim))
            for b in dim] for a in dim] for c in dim]
    varied = [[[trim(sum(inv[a][m]*(dh[b][c][m]+dh[c][b][m]-dh[m][b][c]) for m in dim)/2)
                for c in dim] for b in dim] for a in dim]
    assert sum(value(h[i][j])*value(inv[i][j]) for i,j in itertools.product(dim,repeat=2)) == 0
    assert all(sum(value(inv[i][j])*value(dh[i][j][b]) for i,j in itertools.product(dim,repeat=2)) == 0 for b in dim)

    R0, R1 = {}, {}
    for a,b,c,d in itertools.product(dim,repeat=4):
        R0[a,b,c,d] = (value(derivative(connection[a][d][b],c)-derivative(connection[a][c][b],d))
                         +sum(value(connection[a][c][l])*value(connection[l][d][b])
                             -value(connection[a][d][l])*value(connection[l][c][b]) for l in dim))
        R1[a,b,c,d] = (value(derivative(varied[a][d][b],c,True)-derivative(varied[a][c][b],d,True))
                         +sum(value(varied[a][c][l])*value(connection[l][d][b])
                             +value(connection[a][c][l])*value(varied[l][d][b])
                             -value(varied[a][d][l])*value(connection[l][c][b])
                             -value(connection[a][d][l])*value(varied[l][c][b]) for l in dim))
    assert all(sum(R0[a,b,a,d] for a in dim) == 0 for b,d in itertools.product(dim,repeat=2))
    assert all(sum(R1[a,b,a,d] for a in dim) == 0 for b,d in itertools.product(dim,repeat=2))
    print("Exact Carter metric jets: background Ricci=0, perturbation trace=0, divergence=0, all linearized Ricci entries=0.")

    # Contract only after computing the full coordinate curvature variation.
    r0,y0,X0,Y0,S0 = [QQ.to_sympy(value(p)) for p in (r,y,X,Y,sigma)]
    ell = [r0**2/X0,-1,0,1/X0,2/(r0**2*X0)]
    n = [r0**2/(2*S0),X0/(2*S0),0,1/(2*S0),2/(2*r0**2*S0)]
    e = [-y0**2,0,-sp.I*Y0,1,-2/y0**2]
    hll = sum(ell[i]*ell[j]*QQ.to_sympy(value(h[i][j])) for i,j in itertools.product(dim,repeat=2))
    projected = 0
    for a,b,c,d in itertools.product(dim,repeat=4):
        if not e[b] or not ell[c] or not e[d]:
            continue
        lowered = sum(value(g[a][i])*R0[i,b,c,d] for i in dim)
        change = sum(value(h[a][i])*R0[i,b,c,d]+value(g[a][i])*R1[i,b,c,d] for i in dim)
        projected += e[b]*ell[c]*e[d]*(ell[a]*QQ.to_sympy(change)+hll*n[a]*QQ.to_sympy(lowered))
    omega = sp.cancel(projected/(2*Y0*(r0+sp.I*y0)**2))

    def transform(x, psi, prime, second, k_over_X, derivative_ratio):
        v = x*x-sp.I*x+2
        D = prime+k_over_X*psi
        D2 = second+2*k_over_X*prime+(derivative_ratio+k_over_X**2)*psi
        return sp.cancel((v*D2-(2*x-sp.I)*D+2*psi)/v**2)

    ig = sp.I*QQ.to_sympy(gamma)
    tx = sp.Symbol("x")
    T = (tx*tx-1)*(tx*tx-4)
    br = ig*T/(T+12*tx*tx)
    xx = sp.I*r0
    radial_result = transform(xx,1,-sp.I/3,-QQ.to_sympy(2*radial[2,0]),
                              br.subs(tx,xx),sp.diff(br,tx).subs(tx,xx))
    angular_result = transform(y0,1,-sp.Rational(2,5),QQ.to_sympy(2*angular[0,2]),ig,0)
    predicted = sp.cancel(Y0*radial_result*angular_result/4)
    assert omega != 0 and sp.cancel(omega-predicted)==0, (omega,predicted)
    print("Exact Carter metric jets: nonzero Weyl ++ equals the factorized scalar transform, including its normalization.")


if __name__ == "__main__":
    main()
