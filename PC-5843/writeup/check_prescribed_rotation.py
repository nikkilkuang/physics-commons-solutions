"""Angular inversion on every fixed canonical rotation ray, including rational rays."""
from itertools import product

import mpmath as mp
import numpy as np
import sympy as sp

from check_charged_modes import cone_polynomial
from check_hopf_stu import gravitational_quartic

Q = sp.Rational


def weighted_first_variation():
    A,j,m,n=sp.symbols('A j m n')
    N=n*n
    J=j*(j+1)
    q=A*m
    ell=A*(J-m*m)
    v=ell+q*q-N
    P=q*q-N
    H=gravitational_quartic(v,ell,q,1+2*A)/48
    M=v*v+(1+2*A)*P/3-q*q
    B=P*P+(1-2*ell)*P-3*(ell*ell-q*q)
    # Use a separate cone curvature recurrence to check the weighted gravitational multiplier.
    primitive=A**4*cone_polynomial(1+n,1/A,m,J-m*m)/48
    assert sp.cancel(primitive-H)==0
    assert sp.factor(M.subs(A,1)-(j*j-N)*((j+1)**2-N))==0
    assert sp.factor(48*H.subs(A,1)-sp.prod((j+i)**2-N for i in (-1,0,1,2)))==0
    grav=[
        n*(n-1)*(2*n-3)*(m*m+n*n-n)/2,
        -(n-1)*((n-1)*N*(6*n+5)+m*m*(6*N+n+2))/18,
        (n+1)*((n+1)*N*(6*n-5)+m*m*(6*N-n+2))/18,
        -n*(n+1)*(2*n+3)*(m*m+n*n+n)/2]
    t=sp.Symbol('t')
    for i,offset in enumerate((-2,-1,0,1)):
        jj=n+offset
        assert sp.factor((-H.diff(A)).subs({A:1,j:jj})-grav[i])==0
        if offset in (-1,0):
            sign=-1 if offset==-1 else 1
            unsigned=(M.diff(A)/2+(q*q-N)*(t-Q(1,3))).subs({A:1,j:jj})*sign
            target=(N*((n-1)+t)+m*m*(n-t) if sign==-1 else N*((n+1)-t)+m*m*(n+t))
            assert sp.factor(unsigned-target)==0
            offdiag=sp.factor(-sign*B.subs({A:1,j:jj})/12)
            assert sp.factor(offdiag-(N-m*m)*(n+sign)/3)==0
    print("All four charged gravitational derivatives, both central species blocks, flat multiplicities and off-diagonal factors are exact.")


def matrix_controls():
    # Independent finite differences of the physical pencil using the curvature recurrence.
    mp.mp.dps=65
    plane=mp.matrix([[1/mp.sqrt(2),1/mp.sqrt(6)],[-1/mp.sqrt(2),1/mp.sqrt(6)],[0,-2/mp.sqrt(6)]])
    delta=mp.mpf('1e-18')
    maximum=mp.mpf(0)
    least=np.inf
    samples=0
    for n in (1,2,4,9):
        for j in (n-1,n):
            for m in sorted({0,j//2,j}):
                for t0 in ((mp.mpf(1)/7,mp.mpf(3)/7,mp.mpf(3)/7),
                           (mp.mpf('0.0002'),mp.mpf('0.0001'),mp.mpf('0.9997'))):
                    t=mp.matrix(t0)
                    z=plane.T*(t-mp.matrix([mp.mpf(1)/3]*3))
                    T=plane.T*mp.diag(t)*plane
                    N=n*n
                    sign=-1 if j<n else 1
                    def physical(eps):
                        A=1-eps
                        S=1+2*A
                        charge=eps*z/2
                        Sc=eps*(T-mp.eye(2)/3)/2
                        C=1/A
                        H=mp.mpf(A)**4*cone_polynomial(1+n,C,m,j*(j+1)-m*m)/48
                        q=A*m;ell=A*(j*(j+1)-m*m);P=q*q-N
                        B=P*P+(1-2*ell)*P-3*(ell*ell-q*q)
                        M=(ell+P)**2+S*P/3-q*q
                        mat=mp.matrix(3)
                        mat[0,0]=H-mp.fdot(charge,charge)*(ell*ell-q*q)/2
                        for i in range(2):
                            mat[0,i+1]=mat[i+1,0]=-B*charge[i]/6
                            for ii in range(2):
                                mat[i+1,ii+1]=-M*(i==ii)/2+2*P*Sc[i,ii]
                        return mat
                    fd=sign*(physical(delta)-physical(-delta))/(2*delta)
                    pred=mp.matrix(3)
                    if sign==-1:
                        pred[0,0]=(n-1)*((n-1)*N*(6*n+5)+m*m*(6*N+n+2))/mp.mpf(18)
                        bottom=N*((n-1)*mp.eye(2)+T)+m*m*(n*mp.eye(2)-T)
                    else:
                        pred[0,0]=(n+1)*((n+1)*N*(6*n-5)+m*m*(6*N-n+2))/mp.mpf(18)
                        bottom=N*((n+1)*mp.eye(2)-T)+m*m*(n*mp.eye(2)+T)
                    for i in range(2):
                        pred[0,i+1]=pred[i+1,0]=(N-m*m)*(n+sign)*z[i]/3
                        for k in range(2):
                            pred[i+1,k+1]=bottom[i,k]
                    maximum=max(maximum,mp.norm(fd-pred)/(1+mp.norm(pred)))
                    chosen=[1,2] if n==1 and j==0 else [0,1,2]
                    basic=np.array([[float(fd[i,k]) for k in chosen] for i in chosen])
                    # Normalize the diagonal to check definiteness across orders and anisotropies.
                    scale=1/np.sqrt(np.diag(basic))
                    least=min(least,np.linalg.eigvalsh(scale[:,None]*basic*scale[None,:])[0])
                    samples+=1
    assert maximum<mp.mpf('1e-28') and least>0
    print("Independent centered differences on",samples,"physical central blocks:",
          "maximum scaled error",mp.nstr(maximum,7),"smallest eigenvalue after diagonal rescaling",least)


def slope_families():
    h,u,L,S,t,R=sp.symbols('h u L S t R',nonzero=True)
    M=u+L+S
    slope=S*(h+2*u*L+2*L*L+L*S)/((S-L)*(h-L*S))
    ray=(1+2*t+R*(1-t))*L**2+2*u*t*L-h*t*(R*(1-t)-1)
    assert sp.factor(ray+((S-L)*(h-L*S)*(R-slope)*t/S).subs(S,L/t))==0
    # Independent canonical direction from the angular residues (114), before using (927).
    a=S/M;b=(S-L)/M
    c1=(3*h-u*u)/M**2
    Pstar=1-a-b-a*b+a*a+b*b+c1
    assert sp.factor(a*(Pstar+3*(a-b))/(b*(Pstar-3*(a-b)))-slope)==0
    assert sp.factor(a-(1-u/M)+L/M)==0 and sp.factor(b-(1-u/M)+2*L/M)==0
    U=Q(7,2)
    ex={h:U,u:U,L:1,S:7}
    assert slope.subs(ex)==-Q(13,2)
    aa,bb=map(lambda w:w.subs(ex),(a,b))
    assert (aa,bb)==(Q(14,23),Q(12,23)) and (2*aa+13*bb)/2==4
    assert (4*M-(h-L*S)**2).subs(ex)==Q(135,4)
    assert Q(2*sp.factorial(1)*sp.factorial(12),sp.factorial(15))==Q(1,1365)
    print("Primitive angular residues agree identically on every slope. Regular example: spins",aa,bb,
          "slope -13/2, electric square 135/4, holomorphic weight 4, helicity coefficient 1/1365.")
    e,p,q,g1,g2,g3,x,z=sp.symbols('e p q g1 g2 g3 x z')
    m=(e+q*q)/(4*(1-p))
    assert sp.factor(1+h*x+u*x*x+x**3-m*(x+q/(2*m))**2-e/(4*m)-
                     (p+(h-q)*x+(u-m)*x*x+x**3))==0
    # Check the two small roots used in the electric slice with z=1/sqrt(M).
    for sign in (-1,1):
        small=sign*sp.sqrt(p)*z+(h-q)*z*z/2
        P=p+(h-q)*small+(u-1/z**2)*small**2+small**3
        assert sp.expand(P).coeff(z,0)==0 and sp.expand(P).coeff(z,1)==0
    print("Both orders of both small roots and the electric-slice cubic agree exactly.")


def independent_roots():
    mp.mp.dps=70
    h,u=mp.mpf('3.5'),mp.mpf('3.5')
    maximum=mp.mpf(0)
    count=0
    for ratio in (mp.mpf('1.5'),mp.mpf(17),-mp.mpf(13)/2,-mp.mpf('1.001'),mp.inf):
        for tau in (mp.mpf('1e-3'),mp.mpf('1e-6'),mp.mpf('1e-10')):
            if ratio==mp.inf:
                L=mp.sqrt(h*tau)
            else:
                A=1+2*tau+ratio*(1-tau)
                C=-h*tau*(ratio*(1-tau)-1)
                disc=(u*tau)**2-A*C
                if disc<=0:
                    continue
                candidates=[(-u*tau+s*mp.sqrt(disc))/A for s in (1,-1)]
                pos=[x for x in candidates if x>0]
                if len(pos)!=1:
                    continue
                L=pos[0]
            S=L/tau
            M=u+L+S
            aa=S/M;bb=(S-L)/M
            charges=[(3*v-u)/M for v in (mp.mpf('0.5'),mp.mpf(1),mp.mpf(2))]
            c1=-mp.fdot(charges,charges)/6
            P=1-aa-bb-aa*bb+aa*aa+bb*bb+c1
            d1,d2=aa*(P+3*(aa-bb)),bb*(P-3*(aa-bb))
            residual=(abs(d2) if ratio==mp.inf else abs(d1-ratio*d2)/(1+abs(ratio)))
            maximum=max(maximum,residual/(abs(d1)+abs(d2)))
            assert 0<bb<aa<1 and min(1-2*aa+bb+k for k in charges)>0
            expected=(2*(1-u/M)-aa-bb)*M/L
            assert abs(expected-3)<mp.mpf('1e-45')
            count+=1
    assert maximum<mp.mpf('1e-45')
    print("Independent primitive spin and charge directions on",count,
          "curve evaluations; maximum projective residual",mp.nstr(maximum,8))


if __name__=='__main__':
    weighted_first_variation()
    matrix_controls()
    slope_families()
    independent_roots()
