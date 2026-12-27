"""Endpoint gauges, model parameter directions, and finite-dimensional comparisons."""

from itertools import product
import sympy as sp


def conformal_gauge():
    z, x, t = coordinates = sp.symbols("z x t", positive=True)
    ell = sp.symbols("ell", positive=True)
    boundary = sp.Matrix([[1+x*z, x*z], [x*z, -1+z**2]])
    g = sp.diag(ell**2, boundary) / z**2
    Y = [z*(2+x+z*x**2), x+x**2*z, x*z+z**2]
    lie = sp.Matrix(3, 3, lambda i,j: sum(
        Y[k]*g[i,j].diff(coordinates[k])+g[k,j]*Y[k].diff(coordinates[i])
        +g[i,k]*Y[k].diff(coordinates[j]) for k in range(3)))
    assert sp.factor(z**2*lie[0,0]-2*ell**2*z*sp.diff(Y[0]/z,z)) == 0
    for a in range(1,3):
        actual = z**2*lie[0,a]-ell**2*sp.diff(Y[0],coordinates[a])
        assert sp.factor(actual-sum(boundary[a-1,b-1]*Y[b].diff(z) for b in (1,2))) == 0
    bad = z*sp.log(z)
    assert sp.simplify(z*sp.diff(bad/z,z)) == 1
    print("Conformal radial and mixed gauge equations agree componentwise. "
          "A z log(z) normal gauge changes the boundary radial norm.")


def parameter_directions():
    c, d, y = sp.symbols("c d y", real=True)
    a,b = c+d,c-d
    D1 = (a+b+(a-b)*y)/2
    D2 = 1-(a+b+3*(a-b)*y)/2
    G = (1-y**2)*D1
    speed = 12*(1+G*(D2.diff(y)/D2)**2)/D2
    assert sp.factor(speed.diff(c).subs(d,0)-12/(1-c)**2) == 0
    assert sp.factor(speed.diff(d).subs(d,0)-36*y/(1-c)**2) == 0
    k1,k2 = sp.symbols("k1 k2")
    charge=(k1,k2,-k1-k2)
    # Differentiate log X, which agrees with the variation of X at X=1.
    logs=[sum(sp.log(1-c+k)/3 for k in charge)-sp.log(1-c+charge[i])
          for i in range(3)]
    jac = sp.Matrix(logs).jacobian([k1,k2]).subs({k1:0,k2:0})
    assert ((1-c)*jac-sp.Matrix([[-1,0],[0,-1],[1,1]])).applyfunc(sp.factor).is_zero_matrix
    pts = [(1,0,0),(0,1,0),(0,0,1),(0,0,-1)]
    spin = sp.Matrix([[1,3*x,3*y0,3*z] for x,y0,z in pts])
    assert abs(spin.det()) == 54

    # A split first appearing at order h can acquire two transverse components
    # at a later order n by a genuine smooth rotation of order n-h.
    s,A,B,L = sp.symbols("s A B L")
    identity = sp.eye(3)
    K=sp.Matrix([[0,0,A],[0,0,B],[-A,-B,0]])
    axis = sp.Matrix([0,0,1])
    for h,n in [(1,2),(2,5),(4,5),(4,9)]:
        k=n-h
        # These are the exact Taylor coefficients of exp(s**k K) needed at n.
        rotation=identity+s**k*K
        before=L*s**h*axis
        after=rotation*before
        assert sp.simplify((after-before)/s**n-L*sp.Matrix([A,B,0])).is_zero_matrix
        assert (h+2*k)>n
    print("The mean spin, three oriented dipoles and two traceless charge "
          "directions are independent. Delayed rotations preserve all lower "
          "coefficients in four exact tests.")


def positive_comparison():
    # A Lorentzian curvature difference can be nonzero with zero contracted
    # square, even at a point where the two metrics themselves are identical.
    u,v,x,k=sp.symbols("u v x k",real=True)
    coords=(u,v,x)
    metric=sp.Matrix([[k*x**2,1,0],[1,0,0],[0,0,1]])
    inv=metric.inv()
    gamma=[sp.Matrix(3,3,lambda a,b:sum(inv[a,c]*(metric[c,b].diff(coords[i])
             +metric[c,i].diff(coords[b])-metric[i,b].diff(coords[c]))/2
             for c in range(3))) for i in range(3)]
    lower={}
    for i,j in product(range(3),repeat=2):
        mat=metric*(gamma[j].diff(coords[i])-gamma[i].diff(coords[j])
                    +gamma[i]*gamma[j]-gamma[j]*gamma[i])
        for a,b in product(range(3),repeat=2):
            e=sp.factor(mat[a,b].subs(x,0))
            if e != 0:
                lower[a,b,i,j]=e
    original=inv.subs(x,0)
    lorentz=sum(val*other*sp.prod(original[i,j] for i,j in zip(idx,jdx))
                for idx,val in lower.items() for jdx,other in lower.items())
    euclidean=sum(val**2 for val in lower.values())
    assert lorentz == 0 and sp.expand(euclidean-4*k**2) == 0
    s=sp.symbols("s",positive=True)
    # Minimum of (b^2+s)^2 over real b at negative input of b^2-p.
    b=sp.symbols("b",real=True)
    assert sp.expand((b*b+s)**2-s*s-b*b*(b*b+2*s)) == 0
    print("A nonzero Lorentzian curvature array has zero contracted square "
          "and Euclidean component square 4 k^2. The real-parameter "
          "one-sided minimum control has positive error s^2.")


if __name__ == "__main__":
    conformal_gauge()
    parameter_directions()
    positive_comparison()
