"""Auxiliary AdS spinor energy, lens obstruction and the mixed-order pairs."""

from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as sp

from double_orders import possible, rows
from charged_bound import extra_form
from single_lens_fans import (charge_vectors, candidate_fans, passes,
                              ODD, EVEN, DIPOLE, DENOMINATOR)
from spin_fans import form_interval
from indicial import eigenvalue


def clifford():
    I=sp.I
    X=sp.Matrix([[0,1],[1,0]])
    Y=sp.Matrix([[0,-I],[I,0]])
    Z=sp.diag(1,-1)
    tensor=sp.kronecker_product
    gam=[I*tensor(X,sp.eye(2)),I*tensor(Y,sp.eye(2)),
         I*tensor(Z,X),I*tensor(Z,Y)]
    g0=-gam[0]*gam[1]*gam[2]*gam[3]
    eye,zero=sp.eye(4),sp.zeros(4)
    gammas=[g0,*gam]
    e=sp.symbols("E:4",real=True)
    B=sp.zeros(4)
    K=sp.zeros(4)
    for i in range(4):
        for j in range(i,4):
            K[i,j]=K[j,i]=sp.Symbol(f"K{i}{j}",real=True)
            if i<j:
                B[i,j]=sp.Symbol(f"B{i}{j}",real=True)
                B[j,i]=-B[i,j]
    a,b,t=sp.symbols("a b t",real=True)
    field=sp.zeros(5)
    field[1:,1:]=b*B
    for i in range(4):
        field[i+1,0]=a*e[i]
        field[0,i+1]=-a*e[i]
    slash=sum((2*field[i,j]*gammas[i]*gammas[j] for i in range(5)
               for j in range(i+1,5)),zero)
    em=[(-slash*gam[i]/4-sum((field[i+1,j]*gammas[j] for j in range(5)),zero)/2)/sp.sqrt(3)
        for i in range(4)]
    sen=[t*sum((K[i,j]*gam[j]*g0/2 for j in range(4)),zero) for i in range(4)]
    cosmo=[I*g/2 for g in gam]
    def contracted(p):
        return sum((g*h for g,h in zip(gam,p)),zero)
    def mixed(p,q):
        return (contracted(p).H*contracted(q)+contracted(q).H*contracted(p)
                -sum((v.H*w+w.H*v for v,w in zip(p,q)),zero)).applyfunc(sp.expand)
    for form in (em,sen,cosmo):
        T=contracted(form)
        for i in range(4):
            assert (gam[i]*T+T.H*gam[i]+form[i]-form[i].H).applyfunc(sp.expand)==zero
    assert mixed(sen,em)==zero and mixed(sen,cosmo)==zero
    assert mixed(cosmo,cosmo)==6*eye
    assert (mixed(sen,sen)-t*t*(sp.trace(K)**2-sp.trace(K*K))*eye/2).applyfunc(sp.expand)==zero
    bb=sum((B[i,j]*gam[i]*gam[j] for i in range(4) for j in range(i+1,4)),zero)
    assert (mixed(cosmo,em)+I*b*sp.sqrt(3)*bb).applyfunc(sp.expand)==zero
    poynt=sum((B[i,j]*e[j]*g0*gam[i] for i in range(4) for j in range(4)),zero)
    pf=B[0,1]*B[2,3]-B[0,2]*B[1,3]+B[0,3]*B[1,2]
    ee=sum(v*v for v in e)
    normB=sum(B[i,j]**2 for i in range(4) for j in range(i+1,4))
    quadratic=-(a*a*ee+b*b*normB)*eye/2+a*b*poynt+2*b*b*pf*g0
    assert (mixed(em,em)/2-quadratic).applyfunc(sp.expand)==zero
    # Spin-c curvature and the cosmological cross term cancel. Differentiate
    # the spatial Clifford coefficients using an intrinsic parallel frame.
    T=contracted(em)
    grad_coeff=[gam[i]*T+em[i] for i in range(4)]
    for i in range(4):
        for j in range(4):
            assert (grad_coeff[i].diff(e[j])+sp.sqrt(3)*a*g0*int(i==j)/2).applyfunc(sp.expand)==zero
        for j in range(4):
            for h in range(j+1,4):
                if i in (j,h):
                    assert grad_coeff[i].diff(B[j,h]).applyfunc(sp.expand)==zero
                else:
                    # All the magnetic derivative terms are a multiple of dB.
                    term=grad_coeff[i].diff(B[j,h])
                    if i<j:
                        assert (term-grad_coeff[h].diff(B[i,j])).applyfunc(sp.expand)==zero
                        assert (term+grad_coeff[j].diff(B[i,h])).applyfunc(sp.expand)==zero
    # Flux for arbitrary physical K and electric field, before using
    # maximality. The vacuum spatial slice has no ADM shift term.
    sen_flux=[gam[i]*contracted(sen)+sen[i] for i in range(4)]
    for i in range(4):
        raised=sum(((K[i,j]-sp.trace(K)*int(i==j))*gam[j]*g0 for j in range(4)),zero)
        assert (sen_flux[i]-t*raised/2).applyfunc(sp.expand)==zero
    primed_em=[z.subs(b,-b) for z in em]
    assert (contracted(em).H-contracted(primed_em)).applyfunc(sp.expand)==zero
    assert contracted(cosmo).H==-contracted(cosmo)
    assert (contracted(sen)+t*sp.trace(K)*g0/2).applyfunc(sp.expand)==zero
    # Eq. (5.39) in the source. (Our basis of the two rotation planes
    # uses the orientation in which physical positive Q pairs with J1+J2.)
    M,J1,J2,Q,aux=sp.symbols("M J_1 J_2 Q u", real=True)
    R1=I*g0*gam[0]*gam[1]
    R2=I*g0*gam[2]*gam[3]
    assert R1*R2==g0 and R1**2==R2**2==eye
    matrix=M*eye+t*(J1*R1+J2*R2)-aux*Q*g0
    for sign1,sign2 in product((-1,1),repeat=2):
        projection=(eye+sign1*R1)*(eye+sign2*R2)/4
        assert sp.trace(projection)==1
        eigen=M+t*(sign1*J1+sign2*J2)-aux*Q*sign1*sign2
        assert (matrix*projection-eigen*projection).applyfunc(sp.expand)==zero
    eterms=[v.subs({b:0}) for v in em]
    assert (sum((gam[0]*gam[j]*eterms[j] for j in range(1,4)),zero)
            +sp.sqrt(3)*a*e[0]*g0/2).applyfunc(sp.expand)==zero
    vec=sp.symbols("p:4",real=True)
    charge=sp.symbols("c",real=True)
    cliffv=charge*g0+sum((vec[i]*g0*gam[i] for i in range(4)),zero)
    assert (cliffv**2-(charge**2+sum(v*v for v in vec))*eye).applyfunc(sp.expand)==zero
    print("Intrinsic Clifford expansion for arbitrary symmetric K, electric E and magnetic B passed.")
    print("Extrinsic and Maxwell cross terms, gauge cancellation, Gauss and spatial Bianchi derivatives, and the electric boundary coefficient passed.")
    print("The uncontracted extrinsic boundary term, scaled formal adjoint, and all four end charge eigenvalues passed.")


def stress():
    # Orthogonal block normal form of a 4D skew tensor. Choose the first
    # block with the greater squared field strength.
    A,D,x,y,h,j=sp.symbols("A D x y h j",real=True)
    # x,y are squared electric norms in the two planes; h,j the squared
    # magnetic strengths. A=1-a^2, D=1-b^2. The following uses h>=j.
    energy=(A*(x+y)+D*(h+j))/2
    residual=energy**2-A*D*(h*x+j*y)-D**2*h*j
    square=(A*(x+y)-D*(h-j))**2/4+A*D*(h-j)*y
    assert sp.expand(residual-square)==0
    print("The sharp pointwise stress/Pfaffian bound reduces identically to a square and a nonnegative term.")


def electric_operator_jets():
    """Apply D*D - nabla*nabla at a point using independently constrained jets."""
    import numpy as np
    from scipy.linalg import block_diag

    unit = np.eye(4,dtype=complex)
    two = np.eye(2,dtype=complex)
    zero = 0*two
    pauli = (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))
    gamma = [np.block([[zero,p],[-p,zero]]) for p in pauli]
    gamma += [1j*np.block([[zero,two],[two,zero]])]
    time = -gamma[0]@gamma[1]@gamma[2]@gamma[3]
    rng = np.random.default_rng(4671)

    def coefficients(k,e,u,t,l):
        electric = sum(a*g for a,g in zip(e,gamma))
        return [t*sum(k[i,j]*g for j,g in enumerate(gamma))@time/2
                +u*(electric@gamma[i]-e[i]*unit)@time/(2*np.sqrt(3))
                +l*1j*gamma[i]/2 for i in range(4)]

    def contraction(c):
        return sum(g@v for g,v in zip(gamma,c))

    size = 0
    worst = 0.
    for test in range(27):
        b = rng.integers(-4,5,(4,4)).astype(float)
        b -= b.T.copy()
        e = rng.integers(-3,4,4).astype(float)
        k = rng.integers(-3,4,(4,4)).astype(float)
        k = (k+k.T)/2-np.trace(k)*np.eye(4)/4
        if test < 2:
            block = np.array([[0,1],[-1,0]])
            b = block_diag(3*block,(-1)**test*block)
            e = np.array([np.sqrt(32/3),0,0,0])
            k.fill(0)
        pf = b[0,1]*b[2,3]-b[0,2]*b[1,3]+b[0,3]*b[1,2]
        if not pf:
            continue
        size += 1
        p = b@e
        # Trace-free derivative jets with divergence 2 B e. The remaining
        # components can be freely changed without entering the constraint.
        dk = np.zeros((4,4,4))
        de = rng.integers(-3,4,(4,4)).astype(float)
        de[0,0] += 4*pf/np.sqrt(3)-np.trace(de)
        for j in range(4):
            i = (j+1)%4
            dk[i,i,j] = dk[i,j,i] = 2*p[j]
        k2 = np.sum(k*k)
        b2 = np.sum(b*b)/2
        scalar = -12+k2+2*(e@e+b2)
        for u,direction in product((-.5,.5),(-1,1)):
            t = direction*np.sqrt(3)/2
            c = coefficients(k,e,u,t,direction)
            T = contraction(c)
            primal = coefficients(k,e,u,np.sqrt(3)/2,1)
            direct = contraction(primal)
            assert np.max(np.abs(T-(direct if direction==1 else direct.conj().T))) < 1e-12
            mat = scalar*unit/4+T.conj().T@T-sum(v.conj().T@v for v in c)
            for i,g in enumerate(gamma):
                dc = coefficients(dk[i],de[i],u,t,0)
                mat += g@contraction(dc)+dc[i]
            q = (1-t*t)*k2/4+((1-u*u)*(e@e)+b2)/2
            expected = q*unit-t*sum(p[i]*time@gamma[i] for i in range(4))-2*u*pf*time
            worst = max(worst,np.max(np.abs(mat-expected)))
            spectral = np.linalg.eigvalsh(mat)
            assert spectral[0]>-2e-12
            if test<2:
                assert abs(spectral[0])<1e-12 and abs(spectral[1])<1e-12
    assert size>=20 and worst<2e-12
    print(f"Full electric-only point jets: {size} nonzero Pfaffians, both adjoints and charge signs; "
          f"largest matrix error {worst:.3g}. Two mixed-field equality controls passed.")


def charges(p,q):
    h=p+q-1
    T=F(-2*h*h,p*q)
    return ((F(1,q),F(1,p),0,0,T),
            (0,F(2*h,3*p*p),F(-1,q),F(q-1,p*p),F(2*h,9*p)*T),
            (F(2*h,3*q*q),0,F(p-1,q*q),F(-1,p),F(2*h,9*q)*T))


def combine(vectors,coef):
    return tuple(sum(a*x for a,x in zip(coef,col)) for col in zip(*vectors))


def mixed_rows(q):
    vectors=charges(1,q)
    out=[*rows(1,q),extra_form(1,q)]
    if q==2:
        # |a|=1/2, b=0 and the rational t below sqrt(3)/2.
        t=F(433,500)
        assert t*t<F(3,4)
        for j,h in product((-1,1),repeat=2):
            out.append(combine(vectors,(1,-1-t*j,-1-t*h)))
    else:
        # a=b=-1/3, t=1, on the cube root determinant lift.
        for j,h in ((1,0),(0,1)):
            out.append(combine(vectors,(F(2,3),-j,-h)))
    return out


def box_exclusion(forms,b1,lo,hi):
    if lo>=hi:
        return 0
    queue=[(lo,hi,0)]
    visits=0
    while queue:
        x,y,depth=queue.pop()
        visits+=1
        if possible(forms,*b1,x,y):
            assert depth<25,(b1,x,y,depth)
            m=(x+y)/2
            queue.extend(((x,m,depth+1),(m,y,depth+1)))
    return visits


def mixed_topologies():
    for q,klo,khi in ((2,F(62,100),F(68,100)),(3,F(66,100),F(68,100))):
        forms=mixed_rows(q)
        for key in (ODD,DIPOLE):
            left,right=F(key,DENOMINATOR),F(key+1,DENOMINATOR)
            b1=(1/right-1,1/left-1)
            cap=F(99,40)
            if key==DIPOLE:
                count=box_exclusion(forms,b1,0,cap)
                print(f"(1,{q}) rejects k_d on the lens in {count} rational intervals.")
            else:
                count=box_exclusion(forms,b1,0,1/khi-1)+box_exclusion(forms,b1,1/klo-1,cap)
                print(f"(1,{q}) requires {klo} < k_sphere < {khi} at k_o in {count} rational intervals.")
        k=sp.symbols("k")
        pols=[]
        # For k<=17/25 and n>=16, X/n >= (1-k)n-k > 4.
        assert (1-khi)*16-khi>4
        for n in range(1,16):
            for j in range(1,n+1,2):
                poly=sp.Poly(eigenvalue(n+1,j*(j+1),k),k)
                for (x,y),multiplicity in poly.intervals(inf=sp.Rational(klo),sup=sp.Rational(khi),eps=sp.Rational(1,10**15)):
                    pols.append((n,j,x,y))
        if q==3:
            assert not pols
            print("The entire mixed (1,3) interval has no admissible odd resonance.")
        else:
            assert len(pols)==1 and pols[0][:2]==(9,9)
            n,j,x,y=pols[0]
            assert sp.Rational(653467714823,10**12)<x<=y<sp.Rational(653467714824,10**12)
            print("The sole (1,2) pair requires k_o on the lens and the (9,9) root in (0.653467714823, 0.653467714824) on the sphere.")


def reference_bound():
    # CCLP equations (10)-(14),(20)-(24), in their normalization at g=1.
    # In the regular black-hole range both radii satisfy -1<a,b<1 and
    # H=a+b+ab>0. For fixed a the minimum is approached when H=0.
    a,b=sp.symbols("a b",real=True)
    H=a+b+a*b
    ja=(2*a*(1+a+b)+b*(1+a*a))/(3*(1-a*a))
    jb=ja.xreplace({a:b,b:a})
    xa,xb=1-a*a,1-b*b
    mass_ratio=((1+a+b)*(2*xa+2*xb-xa*xb)+2*a*b*(xa+xb))/(3*xa*xb)
    assert sp.cancel(mass_ratio-1-ja-jb)==0
    assert sp.cancel(ja-(a+H)/(3*(1-a)))==0
    assert sp.factor(1+2*a-H-(1+a)*(1-b))==0
    assert sp.factor(a/(3*(1-a))+sp.Rational(1,9)-(1+2*a)/(9*(1-a)))==0
    # A physical rational point with angular charges of opposite signs.
    pa,pb=sp.Rational(-2,5),sp.Rational(7,10)
    values={a:pa,b:pb}
    j1=ja.subs(values)
    j2=ja.subs({a:pb,b:pa})
    assert H.subs(values)>0 and -sp.Rational(1,9)<j1<0<j2
    mass=1+j1+j2
    assert mass>sp.Rational(7,9)+abs(j1)+abs(j2)
    print("Independent CCLP normalization: the full regular range obeys the mixed test, including the opposite-sign rotation region.")


def limits_on_more_rods():
    # Directed rational enclosures. The endpoint evaluations suffice because
    # g(k)=(1-k)(1+5k)/k^2 decreases strictly for k>0.
    k=sp.symbols("k")
    odd=23-135*k+213*k**2-75*k**3
    mixed=2904*k**3-7869*k**2+6828*k-1912
    assert sp.factor(eigenvalue(10,90,k)-10800*(k-1)*mixed)==0
    def least(poly):
        return sp.Poly(poly,k).intervals(eps=sp.Rational(1,10**22))[0][0]
    def g(k):
        return (1-k)*(1+5*k)/k**2
    ko,ks,kd=least(odd),least(mixed),least(4*k**2-30*k+9)
    low=(g(ko[1])/2+g(ks[1])-4)/12
    high=(g(ko[0])/2+g(ks[0])-4)/12
    denom=10**12
    assert sp.Rational(828769347369,denom)<low<=high<sp.Rational(828769347370,denom)
    assert 20<g(ko[1])<g(ko[0])<21
    assert g(ko[0])+g(kd[0])<40
    import mpmath as mp
    with mp.workdps(55):
        a=mp.findroot(lambda v:23-135*v+213*v**2-75*v**3,
                      (mp.mpf('.28'),mp.mpf('.30')))
        b=mp.findroot(lambda v:2904*v**3-7869*v**2+6828*v-1912,
                      (mp.mpf('.65'),mp.mpf('.66')))
        bb,hh=1/a-1,1/b-1
        cap=(bb*(bb+6)/2+hh*(hh+6)-4)/12
        assert mp.mpf(str(low.evalf(45)))<cap<mp.mpf(str(high.evalf(45)))
        print("Mixed (1,2) support cap a/ell^2 =",mp.nstr(cap,23),"(strict upper bound).")
    print("Two spheres on a general smooth fan have at most 20 finite rods; attaining 20 forces both k_o.")


def lens_and_fans():
    grid=F(1,10**12)
    t=F(433,500)
    intervals=[]
    counts={}
    for key,orders in ((EVEN,(3,5,7,9)),(ODD,(2,3)),(DIPOLE,(2,3))):
        lo=F(key,DENOMINATOR)
        for order in orders:
            keep=drop=0
            for fan,u,v in candidate_fans(order,key==EVEN):
                if not passes(fan,u,v,key):
                    continue
                divisor=gcd(*(sum(ray)-1 for ray in fan))
                assert divisor in (1,2)
                if divisor==1:
                    keep+=1
                    continue
                q,l1,l2=charge_vectors(fan,u,v)
                if l1==l2:
                    # The older L1+L2<=0 and Q>0 guarantee the new bound.
                    keep+=1
                    continue
                assert fan==((1,0),(1,2),(0,1)) and key==ODD
                # Here L1<0<L2. This is M'-Q'-t*(L2'-L1').
                deficit=combine((q,l1,l2),(1,-1+t,-1-t))
                lower,upper=form_interval(deficit,lo,lo+grid)
                assert F(-34,10)<lower<=upper<F(-33,10)
                intervals.append((lower,upper))
                drop+=1
            counts[key,order]=(keep,drop)
    assert len(intervals)==1 and sum(a for a,b in counts.values())==32
    print("Three-rod (1,2) single lens: the necessary positivity combination is strictly between -3.4 and -3.3 in the normalized units (30).")
    print("After the new energy tests the 33 earlier single-lens records leave 32, with only the two nonspin order-two diagrams remaining.")

    # Separate high-precision computation from the raw flux formula (15).
    import mpmath as mp
    mp.mp.dps=55
    k=mp.findroot(lambda z:23-135*z+213*z*z-75*z**3,(mp.mpf('.28'),mp.mpf('.30')))
    g=(1-k)*(5*k+1)/k**2
    rho=2*(1-k)**2*(7*k+2)/(9*k**3)
    Q=g/2-4
    L1=-rho/2
    L2=g/3-mp.mpf(8)/9
    # The topological translation in L2 is -8/9 in (30) units.
    # For the single lens use M_1^{-1}(L_R,L_R)=(L_R,0) and B=(0,c).
    L1-=mp.mpf(16)/9
    M=2*Q-L1-L2
    val=M-Q-mp.mpf(433)/500*(abs(L1)+abs(L2))
    assert -3.4<val<-3.3 and float(intervals[0][0])<=float(val)<=float(intervals[0][1])
    print("Independent raw-flux value of the violated combination:",mp.nstr(val,22))


if __name__=="__main__":
    clifford()
    stress()
    electric_operator_jets()
    mixed_topologies()
    lens_and_fans()
    limits_on_more_rods()
    reference_bound()
