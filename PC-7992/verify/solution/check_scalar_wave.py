"""An exact local vacuum four-solution test of the completed principal scalar.

At one frequency the stationary adjugate is an ordinary matrix polynomial.
Where its determinant is nonzero, divide the invariant by that determinant.
The value and first derivatives of the resulting scalar vanish on the witness,
so its second-order wave test is unaffected by this multiplication.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
import sympy as sp
import check_metric as metric
from check_metric import (carter_geometry, derivative, dim, dr, dy, QQ, RING,
                          separated_metric, value)


def cut(f,n=2):
    return RING.from_dict({key:entry for key,entry in f.items() if sum(key)<=n})


def scalar_value(f):
    return QQ.to_sympy(value(f))


def row_times(row,mat,n=2):
    return [cut(sum((x*y for x,y in zip(row,col)),RING.zero),n) for col in zip(*mat)]


def lower_christoffel(field, wave):
    return [[[cut((derivative(field[b][c],a,wave)+derivative(field[a][c],b,wave)
                    -derivative(field[a][b],c,wave))/2,4)
              for c in dim] for b in dim] for a in dim]


def coordinate_curvature(field,wave,quadratic,order):
    """Lowered R_abcd, with the supplied quadratic connection term or its variation."""
    @lru_cache(None)
    def entry(a,b,c,d):
        if a==b or c==d:
            return RING.zero
        if a>b:
            return -entry(b,a,c,d)
        if c>d:
            return -entry(a,b,d,c)
        if (a,b)>(c,d):
            return entry(c,d,a,b)
        def d2(i,j,k,l):
            return derivative(derivative(field[i][j],k,wave),l,wave)
        partial = (d2(a,d,b,c)+d2(b,c,a,d)-d2(a,c,b,d)-d2(b,d,a,c))/2
        return cut(partial+quadratic(a,d,b,c)-quadratic(a,c,b,d),order)
    return entry


def geometry_rows(geometry,branch):
    _,_,_,g,inv,H,G = geometry
    lo = lower_christoffel(g,False)
    def quadratic(a,b,c,d):
        return sum((lo[a][b][e]*G[e][c][d] for e in dim),RING.zero)
    R = coordinate_curvature(g,False,quadratic,3)
    pairs = list(combinations(dim,2))
    J = [[cut(sum(inv[a][i]*H[i][j]*inv[j][b] for i,j in product(dim,repeat=2)))
          for b in dim] for a in dim]
    terms = [(i+j,cut(4*J[i[0]][i[1]]*J[j[0]][j[1]]))
             for i,j in product(pairs,repeat=2) if J[i[0]][i[1]] and J[j[0]][j[1]]]
    # Coordinate slots of (J tensor J) contracted against an infinitesimal
    # change of curvature frame. The partial derivatives below act only on R.
    slot = [[RING.zero for e in dim] for i in dim]
    for ix,w in terms:
        for j,a in enumerate(ix):
            for e in dim:
                slot[a][e] += cut(w*R(*(ix[:j]+(e,)+ix[j+1:])))
    grad = [cut(sum(w*derivative(R(*ix),m) for ix,w in terms)
                -sum(slot[i][e]*G[e][m][i] for i,e in product(dim,repeat=2))) for m in dim]
    C = [cut(sum(grad[e]*inv[e][a] for e in dim)) for a in dim]
    for a,b in pairs:
        C.append(cut(sum(slot[a][e]*inv[b][e]-slot[b][e]*inv[a][e] for e in dim)))
    if branch==metric.ordinary:
        assert scalar_value(grad[1]) == sp.Rational(36864,5329)
    # Columns of the Killing transport endomorphism in covector/skew slots.
    columns = []
    for i in range(15):
        cov = [int(j==i) for j in dim]
        vec = [sum(inv[a][e]*cov[e] for e in dim) for a in dim]
        F = [[0 for _ in dim] for _ in dim]
        if i>=5:
            a,b = pairs[i-5]
            F[a][b],F[b][a] = 1,-1
        col = [cut(sum(G[e][0][b]*cov[e] for e in dim)+F[0][b]) for b in dim]
        col += [cut(sum(G[e][0][b]*F[e][c]+G[e][0][c]*F[b][e]+R(c,b,0,e)*vec[e]
                        for e in dim)) for b,c in pairs]
        columns.append(col)
    gamma = branch.gamma
    mat = [[RING(gamma*int(i==j))-columns[j][i] for j in range(15)] for i in range(15)]
    M0 = sp.Matrix([[scalar_value(f) for f in row] for row in mat])
    assert M0.det()!=0
    inverse = [[RING(QQ.from_sympy(x)) for x in row] for row in M0.inv(method="DM").tolist()]
    dif = [[m-RING(value(m)) for m in row] for row in mat]
    step = [row_times(row,inverse) for row in dif]
    first = row_times(C,inverse)
    second = row_times(first,step)
    third = row_times(second,step)
    corrected_row = [a-b+c for a,b,c in zip(first,second,third)]
    assert row_times(corrected_row,mat)==C
    return R,terms,slot,corrected_row


def measure(geometry,rows,h,cyclic):
    _,_,_,g,inv,_,G = geometry
    R,terms,slot,corrected_row = rows
    lo = lower_christoffel(h,cyclic)
    L = [[[cut(lo[a][b][e]-sum(h[e][f]*G[f][a][b] for f in dim)/2)
            for e in dim] for b in dim] for a in dim]
    def quadratic(a,b,c,d):
        return sum((L[a][b][e]*G[e][c][d]+G[e][a][b]*L[c][d][e] for e in dim),RING.zero)
    delta = coordinate_curvature(h,cyclic,quadratic,2)
    mixed = [row_times(row,inv) for row in h]
    vary_inv = [[cut(-sum(inv[a][i]*mixed[i][c] for i in dim)) for c in dim] for a in dim]
    for b,d in product(dim,repeat=2):
        residual = cut(sum(inv[a][c]*delta(a,b,c,d)+vary_inv[a][c]*R(a,b,c,d)
                           for a,c in product(dim,repeat=2)))
        assert not residual, (b,d,residual)
    # Independently vary the mixed connection and take its covariant curl.
    # This path differentiates a different expression for the Riemann tensor.
    dc = [[[cut(sum(inv[a][e]*(lo[b][c][e]-sum(h[e][f]*G[f][b][c] for f in dim))
                   for e in dim),3) for c in dim] for b in dim] for a in dim]
    @lru_cache(None)
    def curl(a,b,c,d):
        return cut(derivative(dc[a][d][b],c,cyclic)-derivative(dc[a][c][b],d,cyclic)
                   +sum(dc[a][c][f]*G[f][d][b]+G[a][c][f]*dc[f][d][b]
                        -dc[a][d][f]*G[f][c][b]-G[a][d][f]*dc[f][c][b] for f in dim))
    for (a,b,c,d),_ in terms:
        comparison = cut(sum(mixed[a][i]*R(i,b,c,d)+g[a][i]*curl(i,b,c,d) for i in dim))
        assert delta(a,b,c,d)==comparison
    raw = cut(sum(w*delta(*ix) for ix,w in terms)-sum(
        slot[i][e]*mixed[i][e] for i,e in product(dim,repeat=2))/2)
    def dh(b,a,c):
        return derivative(h[a][c],b,cyclic)-sum(G[e][b][a]*h[e][c]+G[e][b][c]*h[a][e]
                                              for e in dim)
    N = [h[0][b]/2 for b in dim]+[(dh(b,0,c)-dh(c,0,b))/2 for b,c in combinations(dim,2)]
    invariant = cut(raw-sum(a*b for a,b in zip(corrected_row,N)))
    def coeff(i,j):
        return QQ.to_sympy(invariant.get((i,j),QQ.zero))
    return [coeff(0,0),coeff(1,0),coeff(0,1),
            2*(scalar_value(inv[1][1])*coeff(2,0)+scalar_value(inv[2][2])*coeff(0,2))]


def check_frequency_formula():
    S,g=sp.symbols("S g")
    w,nu=sp.I*g,g-2
    lam=-3*g-3-nu**2/4
    equations=sp.Matrix([[w,0,(lam+3+nu**2/4)/3],
                         [-(lam+nu**2)/3,2*w,-2*S*w+2*nu*w],
                         [-2*w,-nu,4]])*sp.Matrix([sp.I,2,-1])
    assert sp.expand(equations[1]-sp.I*g*(8*S+40-9*g)/4)==0
    assert all(sp.expand(v.subs(g,8*(S+5)/9))==0 for v in equations)
    print("Exact normalized polarization family satisfies all three separation equations.")


def test_branch(branch):
    r,y=4+dr,QQ(3,2)+dy
    geometry=carter_geometry(r,y,branch)
    rows=geometry_rows(geometry,branch)
    init=[(QQ.one,QQ.zero),(QQ.zero,QQ.one)]
    columns=[]
    for rad,ang in product(init,repeat=2):
        h,_,_=separated_metric(r,y,geometry,rad,ang,branch)
        columns.append(sp.Matrix(measure(geometry,rows,h,branch.cyclic)))
    test=sp.Matrix.hstack(*columns)
    det=test.det()
    assert det!=0
    prime=1009
    def mod(x):
        return int(x.p)*pow(int(x.q),-1,prime)%prime
    reduced=test.applyfunc(mod)
    assert mod(det)==int(reduced.det())%prime
    # A direct permutation determinant over the residue field checks the number
    # independently of the rational matrix inverse and determinant.
    total=0
    for pi in permutations(range(4)):
        term=(-1)**sum(pi[i]>pi[j] for i,j in combinations(range(4),2))
        for i,j in enumerate(pi):
            term *= int(reduced[i,j])
        total += term
    assert total%prime==mod(det)
    print(f"Normalized spin sum {branch.spin_sum}, mass {branch.mass}, Killing frequency {branch.gamma}.")
    print("Independent connection-curl and lowered-coordinate variations agree through degree two.")
    print("All four reconstructed metric germs have zero linearized Ricci through second jet order.")
    print("Rows are value, r derivative, y derivative and radial/latitude wave principal part.")
    print("Matrix over the rationals, displayed modulo",prime)
    for i in range(4):
        print(*reduced[i,:])
    print("Nonzero determinant residue:",mod(det))
    witness=test.inv(method="DM")*sp.Matrix([0,0,0,1])
    assert test*witness==sp.Matrix([0,0,0,1])
    print("Exact rational witness verified: value and all first derivatives zero, reduced scalar wave equals one.")


if __name__=="__main__":
    metric.N=6
    check_frequency_formula()
    for branch in (metric.ordinary,metric.CarterBranch(QQ(85,9),QQ(16))):
        test_branch(branch)
