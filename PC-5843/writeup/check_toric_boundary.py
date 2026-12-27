"""Independent real-metric check of the unequal-spin pencil and bound states."""
from fractions import Fraction
import mpmath as mp
import sympy as sp
from sympy.polys.fields import field

from check_toric_separation import minimal_variation


def real_curvature(n, a, b, d, Q, M):
    # Use the two *real exponential* angular frequencies Q,M, i.e. complex
    # continuation of a Fourier character. Everything below is rational.
    F,x,y=field('x,y',sp.QQ)
    S=1+d*x
    G=(1-y*y)*(a+b*y)
    zero,one=F.zero,F.one
    H=[[x*S,x*y*S],[x*y*S,x*(y*y*S+G)]]
    vol=H[0][0]*H[1][1]-H[0][1]*H[1][0]
    inv=[[H[1][1]/vol,-H[0][1]/vol],[-H[1][0]/vol,H[0][0]/vol]]
    inv4=[[inv[i%2][j%2] if i//2==j//2 else zero for j in range(4)] for i in range(4)]

    def diff(f,i,mode):
        f=F(f)
        if i==0:
            return S*x*f.diff(x)
        if i==1:
            return y*S*x*f.diff(x)+G*f.diff(y)
        return (Q if i==2 else M)*f if mode else zero

    def grad(f,mode):
        return [diff(f,i,mode) for i in range(4)]

    def div(v,mode):
        return sum(diff(f,i,mode) for i,f in enumerate(v))

    def dot(A,v):
        return [sum(a*b for a,b in zip(row,v)) for row in A]

    def mm(A,B):
        return [list(z) for z in zip(*(dot(A,v) for v in zip(*B)))]

    def add(A,B):
        return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]

    def scale(A,c):
        return [[c*v for v in row] for row in A]

    def tr(A):
        return sum(A[i][i] for i in range(4))

    def hessian_from_gradient(v,mode):
        # Real covariant metric corresponding to dd^c f with I fixed.
        # Its cross blocks retain the independent imaginary Hermitian entries.
        mat=[[zero]*4 for _ in range(4)]
        for i in range(2):
            for j in range(2):
                A=diff(v[j],i,mode)+diff(v[2+j],2+i,mode)
                B=diff(v[2+j],i,mode)-diff(v[2+i],j,mode)
                mat[i][j]=mat[i+2][j+2]=A
                mat[i][j+2]=mat[j+2][i]=B
        return mat

    def vectorflux(inv,R,mode):
        return [vol*f for f in dot(inv,grad(R,mode))]

    p=x**(n+1)*(1+2*y+y**4)
    metric1=hessian_from_gradient(grad(p,True),True)
    u=mm(inv4,metric1)
    trace1=tr(u)/2
    inv1=scale(mm(u,inv4),-1)
    rho=scale(hessian_from_gradient([f/vol for f in grad(vol,False)],False),-one/2)
    rho1=scale(hessian_from_gradient(grad(trace1,True),True),-one/2)
    ric=mm(inv4,rho)
    ric1=add(mm(inv1,rho),mm(inv4,rho1))
    R=tr(ric)
    R1=tr(ric1)
    flux=vectorflux(inv4,R,False)
    lapR=div(flux,False)/vol
    vinv=add(inv1,scale(inv4,trace1))
    flux1=[a+b for a,b in zip(vectorflux(vinv,R,False),vectorflux(inv4,R1,True))]
    lapR1=div(flux1,True)/vol-trace1*lapR
    W=lapR/2+F(2)/3*tr(mm(ric,ric))-R*R/3
    W1=lapR1/2+F(4)/3*tr(mm(ric,ric1))-F(2)/3*R*R1
    # Vary the densitized divergence directly, without the Bianchi formula or
    # any projections onto the two Ricci eigenspaces.
    ri=mm(ric,inv4)
    ri1=add(mm(ric1,inv4),mm(ric,vinv))
    baseflux=[a+b for a,b in zip(vectorflux(inv4,W,False),vectorflux(ri,R,False))]
    assert div(baseflux,False)==0
    fluxes=[vectorflux(vinv,W,False),vectorflux(inv4,W1,True),
            vectorflux(ri1,R,False),vectorflux(ri,R1,True)]
    response=-2*div([sum(a) for a in zip(*fluxes)],True)/vol
    return (x**(3-n)*response).as_expr()


def real_test():
    a,b,d,eta,radius=map(sp.Rational,('3/8','1/12',4,'-2/7','5/6'))
    # G is the angular profile at the evaluation point; its jet is evaluated
    # separately from the real-metric routine above.
    x,y=sp.symbols('x y')
    G=(1-y*y)*(a+b*y)
    symbolic=minimal_variation()
    R=symbolic.ring
    trans=R.symbols
    full=symbolic.as_expr()
    angular=1+2*y+y**4
    for n,Q,M in [(2,0,0),(3,1,2)]:
        real=real_curvature(n,a,b,d,Q,M).subs({x:radius,y:eta})
        values=dict(zip(trans[:8],[1/(1+d*radius),n,G.subs(y,eta),G.diff(y).subs(y,eta),
                    G.diff(y,2).subs(y,eta),G.diff(y,3).subs(y,eta),-sp.I*(M-Q*eta),-sp.I*Q]))
        jet=sp.Poly(full.subs(values),trans[8])
        pred=sum(c*angular.diff(y,m[0]).subs(y,eta) for m,c in jet.terms())
        assert sp.cancel(pred-real)==0
        print('Real 4D densitized curvature and the Laurent pencil agree at n,Q,M =',n,Q,M)


def spectral_tests():
    mp.mp.dps=45
    for q in [mp.mpf('0.7'),mp.mpf(2),mp.mpf('3.4'),mp.mpf(5)]:
        for j in range(1,int(mp.ceil(q))):
            b=q-j
            # At a discrete eigenvalue the Gauss series is a polynomial.
            def eig(t):
                y=mp.exp(t)
                z=y/(1+y)
                poly=sum(mp.rf(b+q,k)*mp.rf(-j,k)*z**k/(mp.rf(1+2*b,k)*mp.factorial(k))
                         for k in range(j+1))
                return z**b*poly
            assert abs(sum(mp.rf(b+q,k)*mp.rf(-j,k)/(mp.rf(1+2*b,k)*mp.factorial(k))
                           for k in range(j+1)))<mp.mpf('1e-39')
            for t in [mp.mpf('-1.2'),mp.mpf('0.9')]:
                lhs=-mp.diff(lambda z:(1+mp.exp(z))*mp.diff(eig,z),t)+q*q/(1+mp.exp(t))*eig(t)
                assert abs(lhs-(q*q-b*b)*eig(t))<mp.mpf('1e-38')
        # Away from a bound state the constant outer coefficient is nonzero.
        b=mp.mpf('0.37')
        explicit=mp.gamma(1+2*b)/(mp.gamma(1+b+q)*mp.gamma(1+b-q))
        y=mp.mpf('1e20')
        z=y/(1+y)
        numerical=z**b*mp.hyp2f1(b+q,b-q,1+2*b,z)
        assert abs(explicit)>mp.mpf('0.001') and abs(numerical-explicit)<mp.mpf('2e-16')
    # The physical coordinates in (44) give beta=0 only on a primitive
    # weight line. Normalization of its first genuinely exceptional character.
    a,b=Fraction(5,17),Fraction(8,17)
    P=1-a-b-a*b+a*a+b*b
    for m1,m2 in [(12,1),(-12,-1),(7,5)]:
        q=(a*m1+b*m2)/2
        moment=(b*m2-a*m1)/2
        drift=q*P-3*(a-b)*moment
        if (m1,m2) in ((12,1),(-12,-1)):
            assert drift==0 and abs(q)==2
        else:
            assert drift!=0
    print('All eight radial bound-state polynomials at the selected charges pass the direct differential equation; the four off-eigenvalue outer coefficients agree with Gauss evaluation.')
    print('At spins 5/17,8/17 the primitive surviving line has |q|=2 at (12,1).')


if __name__=='__main__':
    real_test()
    spectral_tests()
