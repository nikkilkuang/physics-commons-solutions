"""Check the projected fourth radial derivative and its full spacetime order."""
from functools import lru_cache

import sympy as sp
from flint import nmod_poly


def angular_matrices(x, Y, W, c, k, S, omega, kp):
    # The original five-component F,J pencil, conjugated by the odd-slot
    # frame sqrt(Y/2). This comparison leaves Y(x) and W(x) arbitrary.
    f=Y.diff(x)/(2*Y)
    Xi=sp.diag(2,-2,1,-1,0)
    I=sp.eye(5)
    M=sp.Matrix([[0,0,Y,0,0],[0,0,0,Y,0],[-1,0,0,0,sp.Rational(3,2)],
                 [0,-1,0,0,sp.Rational(3,2)],[0,0,-Y,-Y,0]])
    frame=sp.diag(0,0,f,f,0)
    def comm(a,b): return a*b-b*a
    plus,minus=1/x+f,1/x-f
    F0=c/x**2*(6*I-2*Xi**2)+k*Xi/x+plus*M/2+minus*comm(Xi**2,M)/2+W/Y*comm(Xi,M)+M*frame
    B1=(Y.diff(x)+Y/x)*I-2*c*M/x**2
    d33=-W**2/Y-S*omega**2-2*kp*omega-(k**2+3*S)/x**2-3*c**2/x**4
    g0=Y/(2*x**2)-Y.diff(x)**2/(4*Y)
    g1=W*Y.diff(x)/Y+2*c*k/x**3+4*omega*x
    B0=((d33-3*Y/x**2)*I+(g0+Y/(2*x**2))*Xi**2+g1*Xi-M*M/x**2
        +c/x**2*(minus*M+plus*comm(Xi**2,M))-2/x**2*(c*W/Y+k)*comm(Xi,M)
        +B1*frame+Y*(frame.diff(x)+frame**2))
    B1=B1+2*Y*frame
    return M, F0, B1, B0


def matrix_identities():
    x,c,k,nu,lam,omega,S,kp = sp.symbols('x c k nu lam omega S kp')
    Y,W = (sp.Function(n)(x) for n in ('Y','W'))
    M,F0,B1,B0 = angular_matrices(x,Y,W,c,k,S,omega,kp)
    f=Y.diff(x)/(2*Y)
    def equals(a,b): assert sp.cancel(a-b)==0
    equals(F0[0,0],-2*c/x**2+2*k/x)
    equals(F0[0,2],2*Y/x+W)
    equals(F0[2,0],1/x-2*f+W/Y)
    equals(F0[2,2],4*c/x**2+k/x)
    equals(F0[2,4],sp.Rational(3,2)*(1/x+W/Y))
    equals(B0[0,4],-3*Y/(2*x**2))
    equals(B0[0,2],Y/x**2*(4*c/x-2*c*W/Y-2*k))
    equals(B0[0,0],-S*omega**2-2*kp*omega-(W-Y.diff(x))**2/Y
           +(2*Y-k**2-3*S)/x**2-3*c**2/x**4+4*c*k/x**3+8*omega*x)
    assert all(F0[0,i]==M[0,i]==B1[0,i]==B0[0,i]==0 for i in [1,3])
    assert all(F0[2,i]==M[2,i]==0 for i in [1,3])
    av=(nu-F0[0,0])/Y; bv=-F0[0,2]/Y
    z=sp.cancel(-(B0[0,2]+B1[0,2]*bv)/B0[0,4])
    equals(z,sp.Rational(4,3)*(4*c/x-k))
    G=nu-F0[2,2]-sp.Rational(3,2)*(z.diff(x)+z*bv)-F0[2,4]*z
    equals(G,nu-3*k/x+12*c/x**2)
    print('Two rows of F and the first row of J give z=4(4c/x-k)/3 and G=nu-3k/x+12c/x^2 identically.')


def actual_modes():
    # Independent inputs use the full 10 by 10 eigensystem and second-order
    # curvature ODE from the November paper, not the eliminated scalar equation.
    from weyl_mode_jets import Angular
    import random
    rng=random.Random(7992107)
    for p in (1009,1013):
        imag=next(i for i in range(p) if i*i%p==p-1)
        checked=0
        def poly(v): return nmod_poly([int(i)%p for i in v],p)
        half=pow(2,-1,p)
        thirds=pow(3,-1,p)
        for S,c,mass,r in [(5,2,12,4),(13,6,27,5),(5,-2,9,6)]:
            Srad=S-mass
            x=poly([imag*r,1])
            ix=x.inverse_series_trunc(9); d=lambda v:v.derivative()
            bank=Angular(p,7,imag*r%p,Srad,c)
            Y=poly(bank.Y); iY=Y.inverse_series_trunc(9)
            f=d(Y)*iY*half
            for _ in range(10):
                om,kw,ell,nu=[rng.randrange(1,p) for _ in range(4)]
                kp=(-nu*(nu**2+4*ell)*(nu**2+ell-3)+6*om*kw*(7*nu**2+4*ell)
                    -144*c*om**2)*pow(72*om*nu,-1,p)%p
                V=bank.cauchy(ell,nu,om,kw,kp,7)
                if V is None: continue
                W=-om*x*x-kp+c*kw*ix**2
                lam=ell-Srad*om**2-2*kp*om
                f00=-2*c*ix**2+2*kw*ix
                A=(nu-f00)*iY
                B=-2*ix-W*iY
                z=4*thirds*(4*c*ix-kw)
                G=nu-3*kw*ix+12*c*ix**2
                b00=(-Srad*om**2-2*kp*om-(W-d(Y))**2*iY+(2*Y-kw**2-3*Srad)*ix**2
                     -3*c**2*ix**4+4*c*kw*ix**3+8*om*x)
                for col in range(2):
                    u=poly(V[:,0,col])
                    h=(2*thirds*x*x*iY*(Y*d(d(u))+(d(Y)+Y*ix)*d(u)
                                    +(b00-lam-2*c*(nu-f00)*ix**2)*u)).truncate(7)
                    v=(-d(u)+3*half*d(h)+(ix-2*f+W*iY+3*half*z*A)*u
                       +3*half*(ix+W*iY)*h).truncate(6)
                    res=(G*(d(v)-B*v)-d(G)*v-G**2*A*u).truncate(4)
                    assert not res
                    checked+=1
        assert checked >= 50
        print(f'Independent five-component ODE, prime {p}: {checked} radial germs satisfy the scalar identity and its first three derivatives.')


def principal():
    r,y,S,c,mu=sp.symbols('r y S c mu', nonzero=True)
    t,R,h,P,w=sp.symbols('t R h P w')
    X=r*r+S-mu+c*c/r**2
    Y=S-y*y-c*c/y**2
    sigma=r*r+y*y
    omega,kp,kw=sp.I*t,-sp.I*P,-sp.I*w
    A=r*r*t+P+c*w/r**2
    B=y*y*t-P+c*w/y**2
    q=(X*R*R-A*A/X+Y*h*h+B*B/Y)/sigma+w*w/(r*r*y*y)
    ell=Y*h*h+B*B/Y+w*w/y**2
    x=sp.I*r
    W=-omega*x*x-kp+c*kw/(x*x)
    D=-sp.I*R
    assert sp.cancel(D+W/X-sp.I*(A/X-R))==0
    assert sp.cancel(X*D**2-W**2/X-kw**2/x**2-ell+sigma*q)==0
    assert sp.cancel(-3*kw/x-3*w/r)==0
    print('In the Carter metric the highest operator is a nonzero base multiple of q L^2 (symbol(F)+3 k(partial_w)/r).')


if __name__=='__main__':
    matrix_identities()
    actual_modes()
    principal()
