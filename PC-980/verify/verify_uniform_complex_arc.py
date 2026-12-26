"""Uniform large semicircles and optical support in (R53)–(R54).

Check the matrix identities and rational inequalities, then solve the coupled
log-radial equation and the original separated Boyer–Lindquist equations.
The defective test uses a Hermitian polynomial pencil with the same norm
bounds and an exact Jordan block at the observation frequency.
"""
from fractions import Fraction as F
from math import exp

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import norm

from verify_scattering import angular_matrix


def certificate():
    p = F(24,5)
    low,high = F(255,256),F(257,256)
    a,c = F(33,32),F(9,8)
    assert (p/2-1)**2<2
    assert 1+F(2,128)+F(1,128**2)<a
    correction = 4*F(1,128**2)*(1+F(1,128))
    assert a*a+correction<c
    assert a/(low*p)**2+correction/(4*(low*p)**4)<F(1,16)
    assert (1-F(1,24))**2 < 1-F(1,16)
    assert F(21,20)**2*(1-F(1,16))>1
    assert high*(1+F(1,24))<F(9,8)
    assert 1-1/p**2 > F(9,10)**2
    assert F(9,10)-F(9,8)/49>F(4,5)
    assert a/(4*(p*low)**2)+F(1,48)<F(1,16)
    assert 1/(4*low**2*(1-F(1,16))) < F(3,10)
    assert c*F(3,10)/p**2 < F(1,50)
    assert 2*high/low*F(21,20)*F(3,10)*c < F(3,4)
    assert F(50,49)*F(3,4)<F(4,5)
    assert F(5,4)*F(50,49)*2*F(51,50)*high <3
    x=sp.symbols('x', positive=True)
    assert sp.integrate(x/(x**2+2)**2,(x,0,sp.oo))==sp.Rational(1,4)
    # Scalar polynomial identities hold in the commutative algebra generated
    # by the angular pencil at a fixed frequency, including nilpotents.
    H,aa,cc,Q,z=sp.symbols('H a c Q z', nonzero=True)
    d=2*H**2-aa+2*H*Q
    subst={cc:(2*H**2-aa)**2-(2*H*Q)**2}
    S=sp.Matrix([[1,-1/d],[-cc/d,1]])
    h=z*(H-aa/(2*H))
    M=sp.Matrix([[h,z/(2*H)],[-z*cc/(2*H),-h]])
    for term in M*S-S*sp.diag(z*Q,-z*Q):
        assert sp.factor(term.subs(subst))==0
    # Differentiate D=H_2+sqrt(H_2^2-c) before substituting its value.
    b=sp.symbols('b')
    root=sp.sqrt(b*b-cc)
    assert sp.simplify(sp.diff(1/(b+root),b)+1/(root*(b+root)))==0
    print('R53: exact block diagonalization, differentiated inverse, '
          'Optical integral 1/4, coupling 1/5, frequency cutoff 1024N '
          'and Green prefactor 3 passed.')


def physical_parts(m,s,n,quadrature):
    mat=[angular_matrix(m,w,s,n,quadrature) for w in (-1.,0.,1.)]
    minus,zero,plus=mat
    return zero,(plus-minus)/2,(plus+minus)/2-zero


def root_data(y,z,m,A0,V,U):
    eye=np.eye(len(A0),dtype=complex)
    x=np.exp(y)
    p=x+2+2/x
    w=1/z
    H=p-w*m/x
    Hp=x-2/x+w*m/x
    aa=U+w*V+w*w*(A0-eye/4)
    cc=aa@aa+4*w*w*(m*w-1)*eye
    perturb=-aa/H**2+(aa@aa-cc)/(4*H**4)
    R=eye.copy()
    term=eye.copy()
    for j in range(1,20):
        term=((1.5-j)/j)*(term@perturb)
        R+=term
    Bd=np.linalg.inv(2*H**2*eye-aa+2*H**2*R)
    Bp=-2*(Hp/H)*np.linalg.solve(R,Bd)
    S=np.block([[eye,-Bd],[-cc@Bd,eye]])
    zero=0*eye
    Sp=np.block([[zero,-Bp],[-cc@Bp,zero]])
    q=z*H*R
    return q,S,Sp,p


def matrix_tests():
    worst=0.
    minphase=2.
    for m,s,n in ((0,1,7),(3,-1,5),(-2,1,6)):
        A0,V,U=physical_parts(m,s,n,False)
        N=1+abs(m)+np.sqrt(norm(A0,2))
        for angle in (.011,.47,1.57,2.19,3.14):
            z=1024*N*np.exp(1j*angle)
            for y in (-4.,-.8,.16,1.75,5.):
                q,S,Sp,p=root_data(y,z,m,A0,V,U)
                eig=np.linalg.eigvalsh((q-q.conj().T)/(2j))[0]/(z.imag*p)
                eps=2e-5
                forward=root_data(y+eps,z,m,A0,V,U)[1]
                backward=root_data(y-eps,z,m,A0,V,U)[1]
                err=norm(Sp-(forward-backward)/(2*eps),2)
                minphase=min(minphase,eig)
                worst=max(worst,err)
                assert eig>.8 and norm(np.linalg.solve(S,Sp),2)*p*p<.8
    assert worst<1e-9
    print(f'75 physical modal matrices on both sides of the imaginary axis: '
          f'least observed Im(q)/(p Im(z)) {minphase:.9f}; '
          f'largest differentiated-gauge error {worst:.3e}.')


POINTS=np.array([-1.1,0.,.8])


def direct_green(A0,V,U,m,spin,z,y0,span):
    """Dirichlet endpoints in the coupled log-radial equation."""
    n=len(A0)
    eye=np.eye(n,dtype=complex)
    L=abs(z)
    pencil=A0+z*V+z*z*U
    def rhs(t,state):
        value,derivative=state.reshape((2,n,n))
        x=np.exp(y0+t/L)
        k=z*(x+2+2/x)-m/x
        kp=z*(x-2/x)+m/x
        return np.stack((derivative,((pencil-(k*k+2j*spin*kp)*eye)/L**2)@value)).ravel()
    arms=[]
    for side,obs in ((-1,POINTS[0]),(1,POINTS[2])):
        initial=np.stack((np.zeros_like(eye),eye)).ravel()
        sol=solve_ivp(rhs,(side*span,0.),initial,method='DOP853',t_eval=[obs,0.],
                      rtol=7e-12,atol=7e-14)
        assert sol.success
        val=sol.y.T.reshape(2,2,n,n)
        base_inv=np.linalg.inv(val[1,0])
        arms.append((val[0,0]@base_inv,val[1,1]@base_inv))
    left,right=arms
    middle=np.linalg.inv(right[1]-left[1])
    return np.stack((left[0]@middle,middle,right[0]@middle))


def raw_scalar(lam,m,s,z,y0,span):
    """Original radial variable, finite impedance at the remote ends."""
    L=abs(z)
    x0=exp(y0)
    power=s+.5
    arms=[]
    for side,obs in ((-1,POINTS[0]),(1,POINTS[2])):
        def where(t): return L*np.expm1(t/L)
        init=where(side*span)
        def coeff(v):
            X=1+v/L
            x=x0*X
            k=z*(x+2+2/x)-m/x
            pot=k*k-2j*s*k+4j*s*z*(1+x)-lam+power**2
            return X,k,pot
        def rhs(v,state):
            X,k,pot=coeff(v)
            return state[1],-(2*s+2)/(L*X)*state[1]-pot/(L*X)**2*state[0]
        X,k,_=coeff(init)
        sol=solve_ivp(rhs,(init,0.),[1+0j,(side*1j*k-power)/(L*X)],t_eval=[where(obs),0.],
                      method='DOP853',rtol=1.5e-12,atol=1e-14)
        assert sol.success
        u,du=sol.y[:,-1]
        arms.append((np.exp(power*obs/L)*sol.y[0,0]/u,
                     du/u+power/L))
    left,right=arms
    middle=1/(right[1]-left[1])
    return np.array([left[0]*middle,middle,right[0]*middle])


def physical_green_tests():
    for m,s,n,angle,y0 in ((3,1,4,.31,-.55),(0,-1,5,1.17,.3),(-2,1,4,2.64,.77)):
        p1=physical_parts(m,s,n,False)
        p2=physical_parts(m,s,n,True)
        N=1+abs(m)+np.sqrt(norm(p1[0],2))
        z=(1056*N)*np.exp(1j*angle)
        base=direct_green(*p1,m,s,z,y0,27.)
        fine=direct_green(*p1,m,s,z,y0,38.)
        a,b,c=p2
        vals,vecs=np.linalg.eig(a+z*b+z*z*c)
        iv=np.linalg.inv(vecs)
        scalar=np.array([raw_scalar(l,m,s,z,y0,32.) for l in vals]).T
        raw=np.array([(vecs*line)@iv for line in scalar])
        variation=max(norm(a-b,2) for a,b in zip(fine,base))
        discrepancy=max(norm(a-b,2) for a,b in zip(fine,raw))
        assert max(variation,discrepancy)<2e-9
        p0=2+np.exp(y0)+2*np.exp(-y0)
        ratios=[]
        for t,row in zip(POINTS,fine):
            dy=t/abs(z)
            p1r=2+np.exp(y0+dy)+2*np.exp(-y0-dy)
            dp=abs(np.exp(y0)*np.expm1(dy)+2*dy-2*np.exp(-y0)*np.expm1(-dy))
            upper=3*np.sqrt(p0*p1r)*np.exp(-.8*z.imag*dp)
            ratios.append(norm(row,2)/upper)
        assert max(ratios)<1
        print(f'm={m:+d}, s={s:+d}, dimension {n}, arg(z)={angle:.2f}: '
              f'coupled/raw normalized Green discrepancy {discrepancy:.3e}, '
              f'wall refinement {variation:.3e}, largest ratio to R53 {max(ratios):.6f}.')


def jordan_test():
    m,s,n=0,-1,2
    z=8192j
    eye=np.eye(n)
    A0=4*eye
    V=np.array([[0.,1.],[1.,0.]])
    U=.5*eye+np.diag([1.,-1.])/8192
    lam=4+.5*z*z
    nil=(A0+z*V+z*z*U-lam*eye)
    assert np.max(abs(nil@nil))==0 and norm(nil)>0
    data=direct_green(A0,V,U,m,s,z,.42,27.)
    base=raw_scalar(lam,m,s,z,.42,26.)
    h=abs(z)**2*3e-4
    vals=[raw_scalar(lam+j*h,m,s,z,.42,26.) for j in (-2,-1,1,2)]
    deriv=(vals[0]-8*vals[1]+8*vals[2]-vals[3])/(12*h)
    raw=base[:,None,None]*eye+deriv[:,None,None]*nil
    relative=max(norm(v-w,2)/norm(d*nil,2) for v,w,d in zip(data,raw,deriv))
    assert relative<2e-6
    print(f'Defective test at z=8192i: coupled Green versus scalar '
          f'value plus its nilpotent derivative, relative to the nilpotent term {relative:.3e}.')


if __name__=='__main__':
    certificate()
    matrix_tests()
    physical_green_tests()
    jordan_test()
