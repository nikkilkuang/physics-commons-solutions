"""Exact fluxes and a rational enclosure of boundary logarithms at C=L=6."""
from fractions import Fraction as F
from math import comb, floor, ceil

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

from check_linearized_base import curvature_linearization, C, L, s


X = sp.symbols("X")
D0, C0, L0 = 4, 6, 6


def polynomial_identities():
    powers = curvature_linearization()
    for k,p in enumerate(powers):
        assert sp.expand(p.subs(s,2-k-s)-p) == 0
        if k:
            assert all(p.subs(s,-j) == 0 for j in range(k))
            assert p.subs(s,1) == 0
        for r in range(k-1):
            assert p.diff(s).subs(s,-r) == 0
    reduced = [sp.Poly(f.subs({C:C0,L:L0}),s,domain=sp.QQ) for f in powers]
    assert reduced[0].eval(1) == 576 and reduced[0].diff().eval(2) == 11520
    return reduced


def flux_coefficients(powers):
    def prime(k, power, order):
        return powers[k].diff((s,order)).eval(power)
    leading = sp.Matrix([D0**(r+1)*prime(r+1,-r,1) for r in range(4)]).T
    dual_rows = sp.Matrix(4,4,lambda j,r: (
        (D0**(j+r+2)*prime(j+r+2,-r,2)/2 if j+r+2 <= 4 else 0)
        -D0**(j+1)*prime(j+1,1,1)*leading[r]/powers[0].eval(1)))
    assert dual_rows[0,:] == sp.Rational(256,3)*sp.Matrix([[-30,20,-260,-288]])
    b = list(sp.symbols("b:4"))
    for r in (4,5):
        b.append(sp.expand(-sum(D0**k*powers[k].eval(4-k-r)*b[r-4+k] for k in range(4))
                           /(D0**4*powers[4].eval(-r))))
    # d(lambda_+)/d(amplitude) = -V(D_L-3D)p/2.
    eig = [0]*6
    for r0, coefficient in enumerate(b):
        h = -r0
        a = C0*h*(h+1)-L0
        d = D0*(h-1)*(h+3)
        pieces = [D0*h*(h+1)*d, C0*h*h*d+D0*h*(h-1)*a,C0*(h-1)**2*a]
        for k,expr in enumerate(pieces):
            if r0+k<len(eig):
                eig[r0+k] -= sp.Rational(expr,2)*coefficient
    eigen_rows = sp.Matrix(eig[2:6]).jacobian(b[:4])
    assert eig[:2]==[0,0] and eigen_rows.det()==77760
    assert sp.Matrix([[-225,271,-950,-1044]])*eigen_rows == 135*sp.Matrix([[-30,20,-260,-288]])
    return eigen_rows*dual_rows.inv()


def euler_powers(sign):
    # On u=Dx/(C+Dx) or v=1-u, E_x=sign*(1-z)*E_z.
    terms=[sp.Integer(1)]
    for k in range(8):
        terms.append(sp.expand(sign*(1-X)*(X*terms[-1].diff(X)+s*terms[-1])))
    return terms


def transformed(powers, inner):
    terms=euler_powers(1 if inner else -1)
    scaled=[p.mul_ground(sp.Rational(C0**k,144)) for k,p in enumerate(powers)]
    val=sum((X**k*(1-X)**(4-k) if inner else (1-X)**k*X**(4-k))*
            sum(co*terms[deg[0]] for deg,co in pk.terms()) for k,pk in enumerate(scaled))
    common=(X-1)**(4 if inner else 1)
    quotient,remainder=sp.div(sp.Poly(val,X),sp.Poly(common,X))
    assert remainder.is_zero and quotient.degree()==(4 if inner else 7)
    return [sp.Poly(quotient.nth(k),s) for k in range(quotient.degree()+1)],terms


def tail_certificate(rows, N):
    """Bound the full companion on all n>=N in a scaled backwards-difference basis."""
    degree=len(rows)-1
    H=sp.Matrix(degree,degree,lambda i,j:
                ((-1)**j*comb(i,j)*4**i if j<=i else 0))
    # Maps (a_n,a_{n-1},...) to its successive backwards differences divided by (1/4)^i.
    # Polynomial matrix in n for the step n -> n+1, with positive denominator.
    den=rows[0].shift(1)
    sign=sp.sign(den.LC())
    den=den.mul_ground(sign)
    polynomials=[-rows[j+1].shift(-j).as_expr()*sign for j in range(degree)]
    mat=sp.zeros(degree)
    for j in range(degree): mat[0,j]=polynomials[j]
    for j in range(1,degree):mat[j,j-1]=den.as_expr()
    mat=H*mat*H.inv()
    translated=den.shift(N)
    assert all(c>0 for c in translated.all_coeffs())
    ratio=sp.Integer(0)
    for i in range(degree):
        entries=[sp.Poly(mat[i,j],s).shift(N) for j in range(degree)]
        for k in range(9):
            ratio=max(ratio,sum(abs(p.nth(k)) for p in entries)/translated.nth(k))
    assert ratio < sp.Rational(3,2), (degree,N,float(ratio))
    return F(ratio)


def fpoly(poly):
    return [F(c) for c in poly.all_coeffs()]


def evaluate(co,n):
    value=0
    for c in co: value=value*n+c
    return value


def coefficients(rows, seed, count):
    arr=list(map(F,seed))
    cached=[fpoly(p) for p in rows]
    for n in range(len(arr),count+1):
        source=sum(evaluate(cached[k],n-k)*arr[n-k] for k in range(1,min(n,len(rows)-1)+1))
        arr.append(-source/evaluate(cached[0],n))
    return arr


def half_jets(rows, terms, seed, N):
    arr=coefficients(rows,seed,N)
    d=len(rows)-1
    state=max(4**i*abs(sum((-1)**j*comb(i,j)*arr[-1-j] for j in range(i+1))) for i in range(d))
    # Tail for each E_z^i jet at z=1/2. All operations, including the signs of
    # the polynomial coefficient bounds above, are exact rational arithmetic.
    moments,errors=[],[]
    for i in range(8):
        moments.append(sum(a*n**i/F(2**n) for n,a in enumerate(arr)))
        ratio=F(3,4)*F(N+2,N+1)**i
        errors.append(state*(N+1)**i/F(2**N)*F(3,4)/(1-ratio))
    out=[]
    for op in terms[:8]:
        poly=sp.Poly(op.subs(X,sp.Rational(1,2)),s)
        mids=sum(F(poly.nth(i))*moments[i] for i in range(poly.degree()+1))
        rad=sum(abs(F(poly.nth(i)))*errors[i] for i in range(poly.degree()+1))
        out.append((mids,rad))
    return out


def green_matrix(powers):
    h=sp.symbols('h')
    matrix=sp.zeros(8)
    for k,p in enumerate(powers):
        poly=sp.Poly(sp.cancel((p.as_expr()-p.as_expr().subs(s,h))/(s+h+k-2)),s,h)
        for (i,j),value in poly.terms():matrix[i,j]+=value*D0**k*sp.Rational(C0,D0)**(k-2)
    assert matrix==-matrix.T
    return [[F(matrix[i,j]) for j in range(8)] for i in range(8)]


def pair(matrix,left,right):
    mid=rad=F(0)
    for i,(a,e) in enumerate(left):
        for j,(b,f) in enumerate(right):
            c=matrix[i][j]
            mid+=c*a*b
            rad+=abs(c)*(abs(a)*f+abs(b)*e+e*f)
    return mid,rad


def numeric_shoot(powers, duals, matrix):
    # Separate integration in physical log radius. Use original x and 1/x
    # Frobenius series at the starting radii, without either conformal map.
    co=np.array([[float(p.nth(i)) for i in range(9)] for p in powers])
    def system(t,y):
        x=np.exp(t)
        weights=(D0*x)**np.arange(5)
        row=weights@co
        return np.r_[y[1:],-np.dot(row[:-1],y)/row[-1]]
    def shoot(inner, seed):
        g=sp.Rational(1,30)
        if inner:
            rows=[p.mul_ground(D0**k) for k,p in enumerate(powers)]
            arr=coefficients(rows,seed,18)
            u=g
        else:
            rows=[sp.Poly(powers[4-k].as_expr().subs(s,-s)*D0**(4-k),s) for k in range(5)]
            arr=coefficients(rows,seed,18)
            u=g
        sign=1 if inner else -1
        initial=[float(sum(F(u**n)*(sign*n)**i*a for n,a in enumerate(arr))) for i in range(8)]
        res=solve_ivp(system,(np.log(float(u) if inner else 1/float(u)),np.log(C0/D0)),
                      initial,method='DOP853',rtol=2e-13,atol=2e-15)
        assert res.success
        return res.y[:,-1]
    y=shoot(True,[0,0,1])
    G=np.array(matrix,dtype=float)
    return [y@G@shoot(False,row) for row in duals]


def certified_transfer():
    powers=polynomial_identities()
    dual_matrix=flux_coefficients(powers)
    duals=[[F(x) for x in dual_matrix.row(i)] for i in range(4)]
    inner,op_i=transformed(powers,True)
    outer,op_o=transformed(powers,False)
    N=220
    for rows in (inner,outer):
        ratio=tail_certificate(rows,N)
        ceiling=ceil(ratio*10**8)
        print(f"Order-{len(rows)-1} tail companion, certified row norm <= {ceiling}/10^8 < 3/2.")
    left=half_jets(inner,op_i,[0,0,F(C0,D0)**2],N)
    G=green_matrix(powers)
    actual=[]
    for r,dual in enumerate(duals,2):
        seed=[dual[0]]+[sum(dual[j]*F(D0,C0)**j*comb(n-1,j-1) for j in range(1,n+1))
                        for n in range(1,4)]
        right=half_jets(outer,op_o,seed,N)
        mid,rad=pair(G,left,right)
        assert rad < F(1,10**24)
        closed_form=-81 if r==2 else 0
        assert mid-rad<=closed_form<=mid+rad
        lo,hi=floor((mid-rad)*10**9),ceil((mid+rad)*10**9)
        assert hi-lo<=2, (lo,hi,float(mid),float(rad))
        actual.append((mid,rad))
        print(f"Ricci logarithm i_{r} in [{lo}/10^9, {hi}/10^9].")
    obs=numeric_shoot(powers,duals,G)
    error=max(abs(float(mid)-v) for (mid,rad),v in zip(actual,obs))
    assert error < 1e-6
    checks=[-225,271,-950,-1044]
    assert abs(sum(c*v[0] for c,v in zip(checks,actual))-18225) <= sum(abs(c)*v[1] for c,v in zip(checks,actual))
    print(f"Independent original-radius DOP853 transfer absolute discrepancy {error:.3g}.")
    print("The four independently enclosed logarithmic coefficients contain the exact closed-form values (-81, 0, 0, 0).")
    print("Exact boundary flux: -225 i_2 + 271 i_3 - 950 i_4 - 1044 i_5 = 18225.")


if __name__=='__main__':
    certified_transfer()
