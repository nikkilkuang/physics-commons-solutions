"""Radial separation of the stationary curvature equation on an unequal-spin CCLP base.

All identities are in a rational Laurent polynomial ring. G,G1,G2,G3 are
independent jets of the angular cubic, k is the local horizontal momentum,
q its vertical momentum, and h tests every angular derivative.
"""
from sympy import QQ
from sympy.polys.rings import ring

RING,r,n,G,G1,G2,G3,k,q,h=ring('r,n,G,G1,G2,G3,k,q,h',QQ)
one=RING.one
zero=RING.zero
S=RING.from_dict({(-1,0,0,0,0,0,0,0,0):1})
invG=RING.from_dict({(0,0,-1,0,0,0,0,0,0):1})


def euler(weight,f):
    """Action of x d/dx on x^weight f with r=1/(1+Dx)."""
    return weight*f-r*(1-r)*f.diff(r)


def angular(f,frequency):
    """Plain eta derivative on exp(frequency*eta) times the displayed coefficient."""
    return frequency*f+G1*f.diff(G)+G2*f.diff(G1)+G3*f.diff(G2)-q*f.diff(k)


def hessian(weight,f,charged=True):
    # In the real toric logarithmic chart d/du_1=S E, d/du_2=eta S E+G d/deta.
    # The Hermitian Hessian is (d/du_i+k_i)(d/du_j-k_j) with the Fourier factor removed.
    # Apply the row and column change second -> second-eta*first, then raise the
    # first matrix index by diag(1/S,1/G)/x. The common x^(weight-1) is implicit.
    a,b,c=(q,k,h) if charged else (zero,zero,zero)
    t=S*euler(weight,f)
    y=G*angular(f,c)
    return [[euler(weight,t)-a*a*r*f,
             euler(weight,y-b*f)+a*r*(y-b*f)],
            [invG*(S*euler(weight,y+b*f)-a*(y+b*f)),
             angular(y,c)-b*b*invG*f+t]]


def trace(matrix):
    return matrix[0][0]+matrix[1][1]


def trace_product(M,N):
    return sum(M[i][j]*N[j][i] for i in range(2) for j in range(2))


def multiply(M,N):
    return [[sum(M[i][j]*N[j][l] for j in range(2)) for l in range(2)] for i in range(2)]


def lap(weight,f,charged=True):
    a,b,c=(q,k,h) if charged else (zero,zero,zero)
    t=S*euler(weight,f)
    return euler(weight,t)+t-a*a*r*f+angular(G*angular(f,c),c)-b*b*invG*f


def radial_eigenbasis(weight,degree,charged=True):
    a=q if charged else zero
    v=one
    for _ in range(degree):
        v=euler(weight,S*euler(weight,v))+a*a*(1-r)*v
    return v


def cone_coefficients(full):
    # r=1 and separation by n. Avoid evaluating negative Laurent exponents in a polynomial routine.
    cone={}
    for powers,c in full.items():
        deg=powers[1]
        exp=(0,0)+powers[2:]
        dest=cone.setdefault(deg,{})
        dest[exp]=dest.get(exp,QQ(0))+c
    return {deg:RING.from_dict(values) for deg,values in cone.items() if any(values.values())}


def minimal_variation():
    Q=1+G2/2
    a=-3*(S-1)/2
    b=a-Q
    scalar=2*(a+b)
    W=lap(-1,scalar,False)/2-QQ(8,3)*a*b
    DR=hessian(-1,scalar,False)
    DW=hessian(-2,W,False)
    u=hessian(n+1,one)
    v=hessian(n,trace(u))
    lam=[a,b]
    dn=[[-v[i][j]/2-u[i][j]*lam[j] for j in range(2)] for i in range(2)]
    dr=2*trace(dn)
    ddr=hessian(n-1,dr)
    prod=multiply(u,DR)
    dh=[[ddr[i][j]-prod[i][j] for j in range(2)] for i in range(2)]
    dw=trace(dh)/2-QQ(8,3)*(dn[0][0]*b+dn[1][1]*a)
    gr=[euler(-1,scalar),angular(scalar,zero)]
    grad=S*gr[0]*euler(n-1,dr)+G*gr[1]*angular(dr,h)
    grad-=sum(d*gr[i]*u[i][j]*gr[j] for i,d in enumerate([S,G]) for j in range(2))/2
    return -2*(lap(n-2,dw)-trace_product(u,DW)+trace_product(dn,DR)
               +a*dh[0][0]+b*dh[1][1]+grad)


def angular_L(f):
    return -angular(G*angular(f,h),h)+k*k*invG*f


def adjoint_entries(F):
    # Row (i,j) is paired with F_ij in the bilinear integral against the
    # Hessian of the test potential x*w at opposite angular momentum.
    # With density dt deta the transpose of E+1 is 1-E.
    def t(f):
        return f-euler(n,f)
    f=F[0][0]
    out=t(S*t(f))-q*q*r*f
    f=F[1][1]
    out+=t(S*f)-angular_L(f)
    f=F[0][1]
    g=t(f)-q*r*f
    out+=-angular(G*g,h)+k*g
    f=F[1][0]*invG
    g=t(S*f)+q*f
    return out-angular(G*g,h)-k*g


def matter_variations():
    u=hessian(n+1,one)
    m=hessian(n,one)
    tr=trace(u)
    dR=hessian(n,tr)
    a=-3*(S-1)/2
    max_metric=(-trace_product(u,hessian(-1,one,False))-lap(n-1,u[1][1])
                +(dR[0][0]+2*a*tr)/3)
    # Contraction of two Hermitian endomorphisms uses opposite matrix entries.
    grav_metric=adjoint_entries([[u[1][1],-u[1][0]],[-u[0][1],u[0][0]-2*u[1][1]]])/4
    grav_matter=adjoint_entries([[-m[1][1]-m[0][0]/3,m[1][0]],
                                 [m[0][1],m[1][1]-m[0][0]/3]])/2
    return max_metric,grav_metric,grav_matter


def separated(full, max_degree):
    cone=cone_coefficients(full)
    assert max(cone)<=2*max_degree and all(i%2==0 for i in cone), cone.keys()
    rebuilt=sum(weight*radial_eigenbasis(n,deg//2) for deg,weight in cone.items())
    assert rebuilt==full
    return cone


def main():
    full=minimal_variation()
    cone=separated(full,4)
    assert set(cone)=={0,2,4,6,8} and cone[8]==one
    print('Unequal-spin minimal curvature equation equals its angular cone pencil in the radial operator, identically in nine Laurent variables.')
    print('Distinct full monomials:',len(full),'; cone coefficient lengths:',[len(cone[2*i]) for i in range(5)])
    U,H,M=matter_variations()
    results=[separated(f,2) for f in (U,H,M)]
    print('Coupled STU matter-to-metric, metric-to-matter and metric-stress entries also separate; full term counts:',[len(f) for f in (U,H,M)])
    P=q*q-n*n
    B=P*P+(1-2*angular_L(one))*P-3*angular_L(angular_L(one))+3*q*q
    for expr, expected in [(U,B/3),(H,-(angular_L(angular_L(one))-q*q)/2)]:
        recovered=sum(f*n**d for d,f in cone_coefficients(expr).items())
        assert recovered==expected
    assert M*2==-U
    print('All-weight coupling B, its transpose, and the L^2-q^2 stress identity agree; restriction to zero Hopf momentum gives (245).')


if __name__=='__main__':
    main()
