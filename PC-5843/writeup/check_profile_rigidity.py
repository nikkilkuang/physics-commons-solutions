"""First variation at fixed normalized electric profile, with an independent real curvature test."""
import mpmath as mp
import numpy as np
import sympy as sp

from check_toric_separation import cone_coefficients, minimal_variation
from check_toric_boundary import real_curvature
from check_electric_distribution import fixtures


e, n, j, z = sp.symbols("eta n j z")


def odd_polynomial(N):
    return (z**4-3*(N+2)*z**3+(3*N**2+7*N+9)*z**2
            -(N**3+6*N+4)*z-N*(N-4)*(N-1))


def flat_gravity_variations():
    """Coefficient dictionaries for C=1+epsilon and C=1+epsilon*eta."""
    base = [1-e**2,-2*e,sp.Integer(-2),sp.S.Zero]
    dip = [sp.diff(e*(1-e**2),e,i) for i in range(4)]
    even = [sp.S.Zero]*9
    odd = [sp.S.Zero]*9
    maxdegree = 0
    for exp, polynomial in cone_coefficients(minimal_variation()).items():
        for powers, weight in polynomial.items():
            if powers[6] or powers[7]:
                continue
            d = powers[-1]
            jets = list(powers[2:6])
            maxdegree = max(maxdegree, sum(jets))
            f = sp.Rational(weight.numerator,weight.denominator)*n**exp/48
            for i, count in enumerate(jets):
                if count:
                    jets[i] -= 1
                    common = f*count*sp.prod(v**a for v,a in zip(base,jets))
                    jets[i] += 1
                    even[d] += common*base[i]
                    odd[d] += common*dip[i]
    # Used for centered extraction in the independent control.
    assert maxdegree <= 4
    return [sp.expand(v) for v in even], [sp.expand(v) for v in odd]


def compose(A,B):
    """Composition of two 1D operators represented by derivative coefficients."""
    out=[sp.S.Zero]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j0,b in enumerate(B):
            if not a or not b:
                continue
            for k in range(i+1):
                out[i-k+j0]+=a*sp.binomial(i,k)*sp.diff(b,e,k)
    return [sp.expand(x) for x in out]


def jordan_powers():
    L=[0,2*e,e**2-1]
    powers=[[e]]
    for _ in range(4):
        A,B=compose(L,powers[-1]),compose(powers[-1],L)
        powers.append([sp.expand((a+b)/2) for a,b in zip(A,B)])
    return powers


def exact_operator():
    even,odd=flat_gravity_variations(); powers=jordan_powers()
    coeffs=sp.Poly(odd_polynomial(n*n),z)
    target=[sum(coeffs.nth(i)*p[d] for i,p in enumerate(powers) if len(p)>d)
            for d in range(9)]
    assert all(sp.expand(12*x-y)==0 for x,y in zip(odd,target))
    # Maxwell odd derivative: from M=(L-N)^2-N(1-G'')/3.
    L=[0,2*e,e**2-1]; Lminus=[-n*n,2*e,e**2-1]
    Lodd=[0,3*e**2-1,e*(e**2-1)]
    first=compose(Lminus,Lodd); second=compose(Lodd,Lminus)
    first[0]-=2*n*n*e
    for d in range(5):
        right=2*powers[2][d]-(2*(n*n+1)*powers[1][d] if d<3 else 0)
        assert sp.expand(first[d]+second[d]-right)==0
    # For constant variation the Legendre polynomials are exact eigenvectors.
    diag=sum(sp.Poly(c,e).nth(d)*sp.ff(j,d) for d,c in enumerate(even))
    N=n*n
    expect=[-N*(n-1)**2*(2*n-3)/2, N*(n-1)**2*(6*n+5)/18,
            -N*(n+1)**2*(6*n-5)/18,N*(n+1)**2*(2*n+3)/2]
    for a, goal in zip([-2,-1,0,1],expect):
        assert sp.factor(diag.subs(j,n+a)-goal)==0
    print("All nine differential coefficients of the gravitational dipole match the symmetric polynomial. Constant diagonals and Maxwell rows agree exactly.")
    return target


def direct_real_metric(target):
    """Exact derivative of the 4D real-metric densitized curvature (separate implementation)."""
    x,y=sp.symbols("x y")
    test=1+2*e+e**4
    step=sp.Rational(1,7)
    for order in [1,3]:
        responses={}
        for i in [-2,-1,1,2]:
            responses[i]=real_curvature(order,sp.S.One,i*step,0,0,0).subs({x:1,y:e})/48
        calculated=(responses[-2]-8*responses[-1]+8*responses[1]-responses[2])/(12*step)
        expected=sum(v.subs(n,order)*sp.diff(test,e,d) for d,v in enumerate(target))/12
        assert sp.cancel(calculated-expected)==0
    print("Two independent real four-metric curvature variations agree as exact polynomials on the whole polar interval.")


def matrix_controls():
    Nchecks=0
    plane=np.array([[1/np.sqrt(2),1/np.sqrt(6)],[-1/np.sqrt(2),1/np.sqrt(6)],[0,-2/np.sqrt(6)]])
    for n0 in [1,2,3,8,17,40]:
        N=n0**2
        for u,L in [([1,1,1],.1),([.5,1,2],.25),([.01,1,100],30),
                    ([.01,.02,5000],.0001)]:
            u=np.array(u);U=sum(u);F=U+3*L/2; B=L/2
            t=(u+L/2)/F
            c=(u-U/3)/2
            labels=[(degree,kind) for degree in range(max(0,n0-2),n0+2)
                    for kind in range(3) if (kind==0 and (n0,degree)!=(1,0))
                    or (kind!=0 and degree in [n0-1,n0])]
            A=np.zeros((len(labels),len(labels)))
            gravs=[-N*(n0-1)**2*(2*n0-3)/2,N*(n0-1)**2*(6*n0+5)/18,
                   -N*(n0+1)**2*(6*n0-5)/18,N*(n0+1)**2*(2*n0+3)/2]
            cp=plane.T@c
            sc=plane.T@np.diag(c)@plane
            for i,(deg,k) in enumerate(labels):
                J=deg*(deg+1)
                bf=N*N-N+2*N*J-3*J**2
                for m,(deg2,k2) in enumerate(labels):
                    if deg2==deg:
                        if k==k2==0: A[i,m]=-F*gravs[deg-n0+2]
                        elif min(k,k2)==0: A[i,m]=-bf*cp[max(k,k2)-1]/6
                        else:
                            A[i,m]=(F*((J-N)*J-N/3)*(k==k2)-2*N*sc[k-1,k2-1])
                    elif abs(deg2-deg)==1 and k2==k:
                        g=min(deg,deg2); Z=(g+1)**2
                        mul=(g+1)/np.sqrt((2*g+1)*(2*g+3))
                        coef=float(odd_polynomial(N).subs(z,Z))/12 if k==0 else -Z*(Z-N-1)
                        A[i,m]=B*mul*coef
            signs=np.array([1 if k in (n0-2,n0) else -1 for k,_ in labels])
            scale=1/np.sqrt(abs(A.diagonal()))
            A=A*scale[:,None]*scale[None,:]
            assert np.linalg.norm(A-A.T)<1e-11
            for si in [1,-1]:
                ii=np.flatnonzero(signs==si)
                assert min(np.linalg.eigvalsh(si*A[np.ix_(ii,ii)]))>0
            assert sum(np.linalg.eigvalsh(A)>0)==sum(signs>0)
            assert min(t)>0
            Nchecks+=1
    print("Projected derivative inertia including order-one monopoles and extreme scalar ratios:",Nchecks,"cases.")


def polar_distances():
    mp.mp.dps=65
    errors=[]
    for raw_u,dsq,raw_L,entries in fixtures():
        cv=lambda x: mp.mpf(str(sp.N(x,72)))
        u=list(map(cv,raw_u)); ell=cv(raw_L)
        measured=[]
        for raw_S,raw_a,raw_b,raw_k in entries:
            S,a,b=map(cv,[raw_S,raw_a,raw_b])
            k=list(map(cv,raw_k))
            def intrinsic(theta):
                t=mp.sin(theta)**2
                H=mp.fprod(ui+ell*t for ui in u)
                return mp.root(H,6)/mp.sqrt(S-ell*t)
            def polar(theta):
                eta=mp.cos(2*theta)
                B=(a+b+(a-b)*eta)/2
                D=1-(a+b)/2-3*(a-b)*eta/2
                return mp.root(mp.fprod(D+ki for ki in k),6)/mp.sqrt(3*B)
            first=mp.quad(intrinsic,[0,mp.pi/2])
            second=mp.quadgl(polar,[0,mp.pi/2])
            errors.append(abs(first-second)); measured.append(first)
        assert measured[0]>measured[1]
        print("Pole distances in unit AdS radius:",*(mp.nstr(x,14) for x in measured))
    assert max(errors)<mp.mpf("1e-60")
    print("Two-coordinate, two-quadrature distance discrepancy:",mp.nstr(max(errors),4))


if __name__=="__main__":
    target=exact_operator()
    direct_real_metric(target)
    matrix_controls()
    polar_distances()
