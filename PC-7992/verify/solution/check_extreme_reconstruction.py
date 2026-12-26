"""Recover all five continued curvature profiles from their first component."""
import random

import sympy as sp
from flint import nmod_poly

from check_weyl_fifth_equation import angular_matrices
from weyl_mode_jets import Angular


def remaining_rows(x, ix, Y, iY, Yp, Ypp, W, c, k, S, omega, kp, half):
    """The +3 and 33 rows of J in the rationalized five-component basis."""
    base = -(S*omega**2 + 2*kp*omega) - (3*S + k**2)*ix**2 - 3*c**2*ix**4 - W**2*iY
    j2 = [
        2*(c*(Yp-W)*iY-k)*ix**2+2*c*ix**3,
        0,
        base + 2*c*k*ix**3+4*omega*x+W*Yp*iY+half*(Ypp+Yp*ix+Y*ix**2),
        3*half*Y*ix**2,
        -3*(c*W*iY+k)*ix**2+3*c*ix**3,
    ]
    j4 = [-Y*ix**2, -Y*ix**2, 2*(-c*W+c*Yp-k*Y)*ix**2,
          2*(c*W+c*Yp+k*Y)*ix**2, base]
    d2 = [2*c*ix**2, 0, 2*Yp+Y*ix, 0, -3*c*ix**2]
    d4 = [0, 0, 2*c*Y*ix**2, 2*c*Y*ix**2, Yp+Y*ix]
    return d2, j2, d4, j4


def symbolic():
    x, c, k, S, omega, kp, nu = sp.symbols('x c k S omega kp nu')
    Y, W = [sp.Function(name)(x) for name in ('Y', 'W')]
    _, _, d, j = angular_matrices(x, Y, W, c, k, S, omega, kp)
    rows = remaining_rows(x, 1/x, Y, 1/Y, Y.diff(x), Y.diff(x,2), W,
                          c, k, S, omega, kp, sp.Rational(1,2))
    for data, row in zip(rows, [d.row(2), j.row(2), d.row(4), j.row(4)]):
        assert all(sp.cancel(a-b)==0 for a,b in zip(data,row))
    G = nu-3*k/x+12*c/x**2
    assert sp.cancel(G.diff(x,2)+2*G.diff(x)/x-24*c/x**4)==0
    print('Four full coefficient rows agree with the original angular pencil. The second differentiated divisor is 24c/x^4.')


def eigenvectors():
    s,e,b=sp.symbols('s e b', nonzero=True)
    m=(e**2-s**2)/(2*b)
    M=sp.Matrix([[2*e,2*b,0,0,0],[-m,e,3*b/2,0,0],
                 [0,-2*m,0,-2*b,0],[0,0,3*m/2,-e,-b],[0,0,0,2*m,-2*e]])
    t=(s-e)/b
    v=sp.Matrix([1,t,t**2,-t**3/2,t**4/4])
    assert all(sp.cancel(a)==0 for a in (M-2*s*sp.eye(5))*v)
    x,y,omega,kp,c,kw=sp.symbols('x y omega kp c kw')
    W=sp.Matrix([-omega*b0**2-kp+c*kw/b0**2 for b0 in (x,y)])
    assert sp.factor(W.jacobian([omega,kp]).det()-(x**2-y**2))==0
    def vector(t):
        return sp.Matrix([1,t,t**2,-t**3/2,t**4/4])
    # Direct rational evaluation of the 25 highest-sheet product polarizations.
    values=[sp.kronecker_product(vector(sp.Rational(i)), vector(sp.Rational(j,2)))
            for i in range(1,6) for j in range(6,11)]
    assert sp.Matrix.hstack(*values).rank()==25
    print('The eigenvector on z=2s is (1,t,t^2,-t^3/2,t^4/4); its two-coordinate products span dimension 25.')


def ode_profiles(p):
    order=13
    imag=next(i for i in range(p) if (i*i+1)%p==0)
    half, thirds=pow(2,-1,p), pow(3,-1,p)
    def poly(v):
        return nmod_poly([int(i)%p for i in v],p)
    rng=random.Random(7992110)
    passed=[0,0,0]
    for S,c,mass,r in [(5,2,12,4),(13,6,27,5),(5,-2,9,6)]:
        Srad=S-mass
        x0=imag*r%p
        bank=Angular(p,order,x0,Srad,c)
        x=poly([x0,1])
        ix=x.inverse_series_trunc(order+1)
        Y=poly(bank.Y)
        yp=Y.derivative()
        iY=Y.inverse_series_trunc(order+1)
        d=lambda a:a.derivative()
        odd_scale=poly(bank.sqrt_one(bank.Y*pow(int(bank.Y[0]),-1,p)%p)*int(bank.Y[0])*half%p)
        # The independent ODE code uses a constant normalization of the odd slots.
        unscale=odd_scale.inverse_series_trunc(order+1)
        for case in range(3):
            for trial in range(6):
                om,kw,ell,nu,kp=[rng.randrange(1,p) for _ in range(5)]
                if case==1:
                    kw=8*c*pow(x0,-1,p)%p
                    nu=12*c*pow(x0,-2,p)%p
                if case==2:
                    om=nu=0
                else:
                    kp=(-nu*(nu**2+4*ell)*(nu**2+ell-3)+6*om*kw*(7*nu**2+4*ell)
                        -144*c*om**2)*pow(72*om*nu,-1,p)%p
                values=bank.cauchy(ell,nu,om,kw,kp,order)
                if values is None:
                    continue
                B=-om*x*x-kp+c*kw*ix**2
                lam=ell-Srad*om**2-2*kp*om
                f0=-2*c*ix**2+2*kw*ix
                A=(nu-f0)*iY
                B1=-2*ix-B*iY
                z=4*thirds*(4*c*ix-kw)
                G=nu-3*kw*ix+12*c*ix**2
                if case==1:
                    assert G[0]==d(G)[0]==0
                b0=(-Srad*om**2-2*kp*om-(B-yp)**2*iY+(2*Y-kw**2-3*Srad)*ix**2
                    -3*c**2*ix**4+4*c*kw*ix**3+8*om*x)
                d2,j2,d4,j4=remaining_rows(x,ix,Y,iY,yp,d(yp),B,c,kw,Srad,om,kp,half)
                for col in range(2):
                    u=poly(values[:,0,col])
                    P2=(2*thirds*x*x*iY*(Y*d(d(u))+(yp+Y*ix)*d(u)
                                          +(b0-lam-2*c*(nu-f0)*ix**2)*u)).truncate(order-1)
                    P3=(-d(u)+3*half*d(P2)+(ix-yp*iY+B*iY+3*half*z*A)*u
                        +3*half*(ix+B*iY)*P2).truncate(order-2)
                    H1=(d(P3)-B1*P3-G*A*u).truncate(order-3)
                    v=(x**4*pow(24*c,-1,p)*(d(H1)+(2*ix-B1)*H1-d(G)*A*u)).truncate(order-4)
                    Z=(P2+z*v).truncate(order-4)
                    arr=[u,poly([0]),v,poly([0]),Z]
                    def residual(i,der,alg):
                        return Y*d(d(arr[i]))-lam*arr[i]+sum(w*d(a)+b*a for w,b,a in zip(der,alg,arr))
                    arr[3]=(-2*thirds*x*x*iY*residual(2,d2,j2)).truncate(order-6)
                    arr[1]=(x*x*iY*residual(4,d4,j4)).truncate(order-7)
                    for i,a in enumerate(arr):
                        ref=poly(values[:,i,col])
                        if i in [2,3]:
                            ref=ref*unscale
                        assert not (a-ref).truncate(5), (p,case,i)
                    passed[case]+=1
    assert min(passed)>=30
    print(f'Prime {p}: five radial slots and four derivatives recovered on {passed[0]} generic, '
          f'{passed[1]} double-zero G, and {passed[2]} zero-frequency germs.')


if __name__=='__main__':
    symbolic()
    eigenvectors()
    for prime in [1009,1013]:
        ode_profiles(prime)
