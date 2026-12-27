"""Affine STU charge lines: determinant, curvature monopole and drift tests."""

import mpmath as mp
import numpy as np
from numpy.polynomial import Legendre, Polynomial
from numpy.polynomial.legendre import leggauss
import sympy as sp


def determinant_and_limit():
    x,y,b,h,m,g = sp.symbols("x y b h m g", real=True)
    c = sp.Matrix([x,y])
    species = sp.Matrix([[y,x],[x,-y]])/sp.sqrt(6)
    q = x*x+y*y
    cubic = (3*x*x*y-y**3)/sp.sqrt(6)
    assert (species**2-q*sp.eye(2)/6).applyfunc(sp.expand).is_zero_matrix
    assert sp.expand((c.T*species*c)[0]-cubic) == 0
    full = sp.Matrix.vstack(sp.Matrix.hstack(sp.Matrix([h]),-b*c.T/6),
                            sp.Matrix.hstack(b*c/3,m*sp.eye(2)+g*species))
    target = h*(m*m-g*g*q/6)+b*b*(q*m-g*cubic)/18
    assert sp.expand(full.det()-target)==0

    l,N,z,Z = sp.symbols("l N z Z")
    B = N*(N-1)+2*N*l-3*l*l
    M = (l-N)**2
    H = l**4/48
    beta = (4*N)**2/6
    det = (H-z*l*l/2)*(M**2-beta*z)+z*B**2*M/18
    # Critical joint scale z=Z*l^3. Degeneracy would be possible on the negative ray.
    leading = sp.Poly(sp.expand(det.subs(z,Z*l**3)),l).LC()
    assert sp.expand(leading-(1+8*N*Z)**2/48)==0
    coefficient = sp.expand(det).coeff(z,1)
    assert sp.Poly(coefficient,l).degree()==5
    assert sp.Poly(coefficient,l).LC()==N/3
    print("Exact 3-by-3 determinant; large-frequency coefficient (1+8*N*Z)^2/48,"
          " linear-parameter leading term N*l^5/3.")


def angular_mean():
    n,A,B,u = sp.symbols("n A B u",real=True)
    N=n*n
    G=(1-u*u)*(A+B*u)
    Q=1-A-3*B*u
    L=lambda f: -sp.diff(G*sp.diff(f,u),u)
    T=lambda k,f: k*(k+1)*f-L(f)
    V,H=(n+1)**2,n+1
    v=V+H
    fv,fh=-N*v/2,-n*v/2
    r=-2*Q
    W=T(-1,r)/2
    r1=2*(fv+fh+Q*H)
    def contract(k,f):
        return V*k*k*f+H*(k*f-L(f))
    W1=(T(n-1,r1)-contract(-1,r))/2+8*Q*fv/3
    J1=-fv*r
    J2=G*((fh+Q*(H-V))*r.diff(u)-Q*r1.diff(u))
    full=T(n-2,W1)-contract(-2,W)+v*T(-2,W)-(1-n)*J1+J2.diff(u)
    avg=-sp.integrate(sp.Poly(full,u).as_expr(),(u,-1,1))/48
    expectation=N*(N-1)**2*(3*N-8*A-4)/144
    assert sp.simplify(avg-expectation)==0
    d=sp.Symbol("d")
    mbar=N*N-N*(1+2*A)/3
    b0=N*(N-1)
    b_n=4*N
    effective=avg-b0*b0*(mbar-b_n*3*d)/(3*b_n*b_n)
    assert sp.factor(effective+N*(N-1)**2*(1+2*A-12*d)/48)==0
    print("Unrestricted angular curvature integral from (256): all spin-difference"
          " terms cancel. Exact limiting constant -N*(N-1)^2*(1+a+b+k_held)/48.")


def cofactor_test():
    mp.mp.dps=64
    n=2
    N=n*n
    b_n=4*N
    min_ratio=mp.inf
    largest=[mp.mpf(0)]*3
    singular_test=False
    for ell in map(mp.mpf, [400,2000,20000]):
        m=(ell-N)**2
        b=N*(N-1)+2*N*ell-3*ell**2
        # Include an exactly singular reference Maxwell subblock.
        for q in [ell**3/1000,ell**3,1000*ell**3,6*m*m/b_n**2]:
            for direction in (mp.matrix([1,0]),mp.matrix([0,1])):
                c=mp.sqrt(q)*direction
                S=mp.matrix([[c[1],c[0]],[c[0],-c[1]]])/mp.sqrt(6)
                matrix=mp.eye(3)
                matrix[0,0]=ell**4/48-q*ell**2/2
                for i in range(2):
                    matrix[0,i+1]=-b*c[i]/6
                    matrix[i+1,0]=b*c[i]/3
                    for j in range(2):
                        matrix[i+1,j+1]=b_n*S[i,j]+(m if i==j else 0)
                ratio=mp.det(matrix)/(ell**2*(ell**3+8*N*q)**2/48)
                min_ratio=min(min_ratio,ratio)
                inv=matrix**-1
                bounds=[ell**4*abs(inv[0,0]),
                        ell**mp.mpf('2.5')*max(abs(inv[0,1]),abs(inv[1,0]),
                                                abs(inv[0,2]),abs(inv[2,0])),
                        ell*max(abs(inv[i,j]) for i in (1,2) for j in (1,2))]
                largest=[max(a,b) for a,b in zip(largest,bounds)]
                if q==6*m*m/b_n**2:
                    assert abs(mp.det(matrix[1:3,1:3]))<mp.mpf('1e-40')*m*m
                    singular_test=True
    assert singular_test and min_ratio>mp.mpf('0.8') and max(largest)<70
    print("Independent joint matrix inverses including singular Maxwell blocks:"
          " min scaled determinant",mp.nstr(min_ratio,9),"; max scaled blocks",
          *(mp.nstr(a,8) for a in largest))


def projected_monopole(size,t):
    # Gauss-Legendre weak projection of the variable-coefficient cone operator.
    a,b,n,d=0.45,0.35,2,0.013
    A,B=(a+b)/2,(a-b)/2
    y=Polynomial([0,1])
    G=(1-y*y)*(A+B*y)
    Q=1-A-3*B*y
    C0=(1-G.deriv(2))/3
    L=lambda f: -(G*f.deriv()).deriv()
    Z=lambda f: G*f.deriv()
    T=lambda k,f: k*(k+1)*f-L(f)
    r=-2*Q
    W=T(-1,r)/2
    def grav(f):
        V,H=(n+1)**2*f,(n+1)*f-L(f)
        tr=V+H
        fv,fh=-n*n*tr/2,-(n*tr-L(tr))/2
        r1=2*(fv+fh+Q*H)
        def contraction(k,bg):
            return k*k*bg*V+(k*bg-L(bg))*H+2*(n+1)*k*bg.deriv()*Z(f)
        w1=(T(n-1,r1)-contraction(-1,r))/2+8*Q*fv/3
        bh=fh+Q*(H-V)
        mix=-n*Z(tr)/2+(n+1)*Q*Z(f)
        j1=-r*fv+r.deriv()*mix
        def flux(bg,w):
            return (bg*Z(w)).deriv()
        j2=n*flux(r,tr)/2-(n+1)*flux(r*Q,f)+(r.deriv()*G*bh).deriv()-flux(Q,r1)
        answer=T(n-2,w1)-contraction(-2,W)+tr*T(-2,W)-(1-n)*j1+j2
        return -answer/24
    nodes,weights=leggauss(36)
    functions=[Legendre.basis(j).convert(kind=Polynomial)*np.sqrt(2*j+1) for j in range(size)]
    test=np.array([f(nodes) for f in functions])*(weights/2)
    def mat(op):
        return test@np.array([op(f)(nodes) for f in functions]).T
    N=n*n
    h=mat(grav)
    l2=mat(lambda f:L(L(f)))
    l2[0,:]=l2[:,0]=0  # L annihilates constants on both sides of the pairing.
    M=mat(lambda f:L(L(f))-2*N*L(f)+(N*N-N*C0)*f)
    bmat=mat(lambda f:N*(N-1)*f+2*N*L(f)-3*L(L(f)))
    bmat[0,:]=bmat[:,0]=0
    bmat[0,0]=N*(N-1)
    c2=np.sqrt(6)*d
    bn=4*N
    ident=np.eye(size)
    q=t*t+c2*c2
    system=np.block([[h-q*l2/2, -t*bmat/6, -c2*bmat/6],
                     [t*bmat/3, M+bn*d*ident, bn*t*ident/np.sqrt(6)],
                     [c2*bmat/3, bn*t*ident/np.sqrt(6), M-bn*d*ident]])
    system[1:size,:]/=q
    system[size:,:]/=t
    coeff=np.concatenate(([1],np.linalg.solve(system[1:,1:],-system[1:,0])))
    return system[0]@coeff,-N*(N-1)**2*(1+a+b-12*d)/48


def polynomial_ray():
    t=sp.symbols("t")
    c=[t**3+t,-t**3+t*t,-t*t-t]
    q=sp.expand(sum(a**2 for a in c))
    h=sp.expand(sum(a**3 for a in c))
    assert sp.Poly(q,t).degree()==6 and sp.Poly(h,t).degree()==8
    assert sp.Poly(h,t).LC()==3
    # Both real tails have positive cubic invariant. The complex test keeps q real.
    mp.mp.dps=60
    qfun,hfun=(sp.lambdify(t,f,"mpmath") for f in (q,h))
    sample=[]
    for radius in (mp.mpf(1000),mp.mpf(1000000),mp.mpf(10)**9):
        initial=(radius/mp.sqrt(2))**(mp.mpf(1)/3)*mp.exp(mp.j*mp.pi/3)
        root=mp.findroot(lambda z:qfun(z)-radius**2,initial)
        assert abs(qfun(root)/radius**2-1)<mp.mpf("1e-50")
        cubic=hfun(root)
        assert mp.re(cubic)<0
        sample.append(cubic/radius**(mp.mpf(8)/3))
    limit=3/mp.mpf(2)**(mp.mpf(4)/3)*mp.exp(2*mp.pi*mp.j/3)
    assert abs(sample[-1]-limit)<mp.mpf(".005")
    print("Cubic-path test with positive h3 on both real tails: at q=10^18,"
          " scaled h3 =",mp.nstr(sample[-1],9),
          "; limiting real part is negative.")


def pole_control():
    a,b=sp.Rational(9,20),sp.Rational(7,20)
    h=a-b
    delta=1-2*a+b
    P0=1-a-b-a*b+a*a+b*b
    A=1-a*a-b*b+a*b
    kmin=-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-sp.Rational(1,3))
    y=sp.Symbol("y")
    K=kmin-2*A*y-y*y
    real_square=sp.Rational(27,400)
    imaginary_square=-sp.Rational(693,400)
    assert sp.expand(K+(y-real_square)*(y-imaginary_square))==0
    q,p=(7*a-12*b)/2,(-12*b-7*a)/2
    num=2*q*(P0-y)-6*h*p
    assert num.subs(y,imaginary_square)==0 and num.subs(y,real_square)!=0
    assert delta*delta==3*real_square
    # A regular pole is necessary for the covariant stationary variables,
    # but the curvature and centered-potential equations have polynomial coefficients.
    print("Opposite axial weights (7,-12), spins 9/20,7/20:"
          " drift pole at s^2=27/400 coincides with a vanishing scalar denominator;"
          " its numerator vanishes at the other squared root -693/400.")


if __name__=="__main__":
    determinant_and_limit()
    angular_mean()
    cofactor_test()
    for sz in (6,9):
        obs,target=projected_monopole(sz,2e6)
        assert abs(obs-target)<1e-7
        print(f"Nonconstant-coefficient Galerkin limit, {sz} modes: {obs:.12g}; target {target:.12g}")
    polynomial_ray()
    pole_control()
