"""A real one-parameter test at every fixed electric value and first derivative."""
import mpmath as mp
import numpy as np
from numpy.polynomial import legendre
import sympy as sp

from check_hopf_stu import gravitational_quartic
from check_toric_separation import minimal_variation, cone_coefficients


def algebra():
    x,y,z,n,j,Nh,mu,p,c,h,U=sp.symbols("x y z n j N mu p c h U")
    L=j*(j+1)
    M=(L-n*n)**2-n*n
    # Keep the common-spin specialization in the exact rational ring.
    Q=gravitational_quartic(L-n*n,L,sp.S.Zero,sp.Integer(3))
    assert sp.factor(M-(j*j-n*n)*((j+1)**2-n*n))==0
    assert sp.factor(Q-sp.prod((j+i)**2-n*n for i in [-1,0,1,2]))==0
    w=sp.Symbol("w")
    mass=(w*w/4+c)/(1-p)
    shift=w/(2*mass)
    H=1+h*x+U*x*x+x**3
    P=H-mass*(x+shift)**2-c/mass
    standard=p+(h-w)*x+(U-mass)*x*x+x**3
    assert sp.factor(P-standard)==0
    small=standard.subs({w:1/mu,x:mu*y})
    r=sp.Symbol("r",positive=True)
    limit=sp.factor(sp.limit(small,mu,0).subs(p,1-r*r))
    for k in [-1,1]:
        assert sp.factor(limit.subs(y,-2*r*r+2*k*r))==0
    # The reciprocal limit of the rotation direction uses its first nonconstant term.
    assert sp.factor((z-x)*(y+shift)+(z-y)*(x+shift)
                     -(z*(x+y+2*shift)-2*x*y-shift*(x+y)))==0
    print("Flat metric and Maxwell factorizations, the real parameter curve, and both limiting short roots verified exactly.")


def shapes(u,c,p,w):
    data=[mp.mpf(v) for v in u]
    c,p,w=mp.mpf(c),mp.mpf(p),mp.mpf(w)
    h=sum(1/v for v in data)
    U=sum(data)
    M=(w*w/4+c)/(1-p)
    def P(s):
        return ((s+U-M)*s+h-w)*s+p
    # The largest root is found first; recover the small pair by Vieta to avoid
    # loss of the close roots in a nearly common-spin metric.
    s3=mp.findroot(P,(M-U,M-U+1))
    smallsum=(h-w+p/s3)/s3
    diff=mp.sqrt(smallsum**2+4*p/s3)
    s1,s2=(smallsum-diff)/2,(smallsum+diff)/2
    a,b=(s3-s1)/M,(s3-s2)/M
    k=[3*(v-U/3)/M for v in data]
    return a,b,k,1-U/M,(s1,s2,s3),M


def electric_control():
    mp.mp.dps=85
    configs=[([mp.mpf(1)/2,1,2],3,mp.mpf(1)/8),([1,1,1],mp.mpf(27)/20,0),
             ([mp.mpf(1)/2,mp.mpf(1)/2,4],mp.mpf(5)/2,mp.mpf(63)/64)]
    worst=mp.mpf(0)
    for u,c,p in configs:
        U=sum(u)
        h=sum(1/mp.mpf(v) for v in u)
        d=2*mp.sqrt(c)
        for w in [-128,-64,64,128]:
            a,b,k,A,(s1,s2,s3),M=shapes(u,c,p,w)
            coord=(s1+s2)/(s2-s1)
            # Published angular coefficient and differential scalar; neither
            # derivative below is obtained from P(s) in the normalized input chart.
            def delta2(t):
                return 1-(a+b)/2-3*(a-b)*t/2
            def fieldH(t):
                return mp.fprod(delta2(t)+v for v in k)
            def invmetric(t):
                return 12*(1-t*t)*(a+b+(a-b)*t)/2/mp.root(fieldH(t),3)
            c1=-sum(v*v for v in k)/6
            c2=mp.fprod(k)
            kap=mp.sqrt(-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-mp.mpf(1)/3)
                        +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))
            def electric(t):
                return 3*kap/mp.root(fieldH(t),3)**2
            d1=-2*d*h/3
            d2=d*(10*h*h/9-4*U/3)
            expected_lap=4*((h-w-h*p/3)*d1+p*d2)
            observed_grad=invmetric(coord)*mp.diff(electric,coord)**2
            observed_lap=mp.diff(lambda t:invmetric(t)*mp.diff(electric,t),coord)
            Xinv=[(delta2(coord)+v)/mp.root(fieldH(coord),3) for v in k]
            worst=max(worst,*[abs(a-b) for a,b in zip(u,Xinv)],
                      abs(electric(coord)-d),abs(observed_grad-4*p*d1**2),
                      abs(observed_lap-expected_lap))
    assert worst<mp.mpf("1e-61")
    print("Twelve independent primitive-angle measurements, including both axes. Maximum absolute discrepancy",mp.nstr(worst,5))


def curvature_coefficients():
    G,G1,G2,G3,n=sp.symbols("G G1 G2 G3 n")
    coeff=[sp.S.Zero]*9
    for deg,poly in cone_coefficients(minimal_variation()).items():
        for powers,val in poly.items():
            if powers[6] or powers[7]:
                continue
            e,e1,e2,e3=powers[2:6]
            coeff[powers[-1]]+=sp.Rational(val.numerator,val.denominator)*n**deg*G**e*G1**e1*G2**e2*G3**e3/48
    return sp.lambdify((G,G1,G2,G3,n),coeff,"numpy",cse=True)


def angular_arrays(a,b,n,k,gravity,cutoff):
    """Direct Legendre Galerkin projection of (341)-(342) and (245)."""
    from numpy.polynomial.polynomial import Polynomial
    grid,weights=np.polynomial.legendre.leggauss(36)
    G=Polynomial([1,0,-1])*Polynomial([(a+b)/2,(a-b)/2])
    jets=[G.deriv(i)(grid) for i in range(4)]
    polys=[legendre.Legendre.basis(j)*np.sqrt((2*j+1)/2) for j in range(cutoff+1)]
    Y=np.column_stack([v(grid) for v in polys])
    derivative=[np.column_stack([v.deriv(d)(grid) for v in polys]) for d in range(9)]
    L=-jets[0][:,None]*derivative[2]-jets[1][:,None]*derivative[1]
    L2=jets[0][:,None]**2*derivative[4]+(4*jets[0]*jets[1])[:,None]*derivative[3]
    L2+=(3*jets[0]*jets[2]+2*jets[1]**2)[:,None]*derivative[2]
    L2+=(jets[0]*jets[3]+jets[1]*jets[2])[:,None]*derivative[1]
    N=n*n
    B=(N*N-N)*Y+2*N*L-3*L2
    M=L2-2*N*L+(N*N-N*(1-jets[2])/3)[:,None]*Y
    H=sum(np.broadcast_to(coef,grid.shape)[:,None]*d for coef,d in zip(gravity(*jets,n),derivative))
    c=np.array(k)/6
    basis=np.array([[1/np.sqrt(2),1/np.sqrt(6)],[-1/np.sqrt(2),1/np.sqrt(6)],[0,-2/np.sqrt(6)]])
    ct=basis.T@c
    sc=basis.T@np.diag(c)@basis
    def project(Z):
        return (Y*weights[:,None]).T@Z
    op=[[project(H-c.dot(c)*L2/2),-ct[0]*project(B)/6,-ct[1]*project(B)/6]]
    for i in range(2):
        op.append([ct[i]*project(B)/3,*[int(i==j)*project(M)+4*N*sc[i,j]*np.eye(cutoff+1) for j in range(2)]])
    op=np.block(op)
    J=np.arange(cutoff+1)*(np.arange(cutoff+1)+1)
    op=op*np.concatenate([(1.+J)**-4,(1.+J)**-2,(1.+J)**-2])
    return op[1:,1:] if n==1 else op


def inverse_control():
    gravity=curvature_coefficients()
    u=[mp.mpf(1)/2,1,2]
    cutoff=7
    for n in [1,2,4]:
        values=[]
        for w in [80,160,320]:
            a,b,k,A,_,_=shapes(u,3,mp.mpf(1)/8,w)
            a,b,A=map(float,(a,b,A))
            k=np.array(k,dtype=float)
            ref=angular_arrays(A,A,n,k,gravity,cutoff)
            varied=angular_arrays(a,b,n,k,gravity,cutoff)
            # Check the true homogeneous metric block with the independent
            # gravitational quartic, including the characteristic zero at A=1.
            for j in range(1,cutoff+1):
                ell=A*j*(j+1)
                centered=k/6
                h=gravitational_quartic(ell-n*n,ell,0,1+2*A)/48-sum(centered**2)*ell**2/2
                pos=j-int(n==1)
                assert abs(ref[pos,pos]-h/(1+j*(j+1))**4)<1e-9
            values.append(np.linalg.norm(np.linalg.solve(ref,varied-ref),ord=2))
        assert values[-1]<values[0]/2 and values[-1]<1
        print("Order",n,"projected inverse times physical angular change for w=80,160,320:",
              ", ".join(f"{v:.7g}" for v in values))


if __name__=="__main__":
    algebra()
    electric_control()
    inverse_control()
