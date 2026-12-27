"""Invert first spacetime curvature jets on genuinely varying STU principal orbits."""

from itertools import product
import sympy as sp

from check_ambient_ricci_inverse import ambient_tensor, bivectors, coordinate, coords, gaussian_metric, radial

Q = sp.Rational
idx = range(5)


def factor(matrix):
    return matrix.applyfunc(sp.factor)


def comm(first,second):
    return first*second-second*first


def proportional(numer,denom):
    for i,j in product(range(2),repeat=2):
        if sp.simplify(denom[i,j])!=0:
            value = sp.factor(numer[i,j]/denom[i,j])
            assert factor(numer-value*denom)==sp.zeros(2)
            return value
    raise AssertionError('Zero comparison matrix')


def metric_derivative(metric,point):
    """Coordinate derivative of Riemann from the actual third metric jets."""
    inverse,ricci,curv=ambient_tensor(metric,point)
    active=(1,2)
    jets={}
    for count in range(4):
        for rr in range(count+1):
            xx=count-rr
            jets[rr,xx]=metric.diff(radial,rr).diff(coordinate,xx).subs(point)
    def derivative(a,b,*ds):
        if any(i not in active for i in ds):
            return 0
        return jets[ds.count(1),ds.count(2)][a,b]
    def lower(i,j,ds):
        return sp.Matrix([(derivative(j,k,i,*ds)+derivative(i,k,j,*ds)-derivative(i,j,k,*ds))*Q(1,2)
                          for k in idx])
    cov={(i,j):lower(i,j,()) for i,j in product(idx,repeat=2)}
    dcov={(i,j):lower(i,j,(2,)) for i,j in product(idx,repeat=2)}
    upper={k:inverse*v for k,v in cov.items()}
    dinv=-inverse*jets[0,1]*inverse
    dupper={key:dinv*value+inverse*dcov[key] for key,value in cov.items()}
    dvals={}
    for i,j in bivectors:
        for k,l in bivectors:
            if (k,l)<(i,j):
                dvals[i,j,k,l]=dvals[k,l,i,j]
                continue
            value=(derivative(i,l,j,k,2)+derivative(j,k,i,l,2)
                   -derivative(i,k,j,l,2)-derivative(j,l,i,k,2))*Q(1,2)
            value+=dcov[j,k].dot(upper[i,l])+cov[j,k].dot(dupper[i,l])
            value-=dcov[i,k].dot(upper[j,l])+cov[i,k].dot(dupper[j,l])
            dvals[i,j,k,l]=sp.factor(value)
    def dcurv(i,j,k,l):
        if i==j or k==l:
            return 0
        return (1 if (i<j)==(k<l) else -1)*dvals[*sorted((i,j)),*sorted((k,l))]
    def contraction(start):
        ran=range(start,5)
        tensor=sp.Matrix(len(ran),len(ran),lambda i,j:sp.factor(sum(
            inverse[a,b]*curv(a,i+start,b,j+start) for a,b in product(ran,repeat=2))))
        deriv=sp.Matrix(len(ran),len(ran),lambda i,j:sp.factor(sum(
            dinv[a,b]*curv(a,i+start,b,j+start)+inverse[a,b]*dcurv(a,i+start,b,j+start)
            for a,b in product(ran,repeat=2))))
        return factor(inverse[start:,start:]*tensor),factor(dinv[start:,start:]*tensor+inverse[start:,start:]*deriv)
    ric5,der5=contraction(0)
    assert ric5==ricci
    cut,der3=contraction(2)
    connection={i:sp.Matrix.hstack(*(upper[i,j] for j in idx)) for i in idx}
    return inverse,ric5,cut,der5,der3,curv,connection


def invert(geom,sgn):
    inverse,ric5,cut,der5,der3,curv,connection=geom
    Ginv=inverse[3:,3:];G=Ginv.inv()
    unit=sgn*sp.sqrt(inverse[2,2])
    normal=ric5[0,0];z=ric5[2,2]
    orbit=ric5[3:,3:]
    assert normal==ric5[1,1] and all(sp.simplify(z-v)>0 for v in orbit.eigenvals())
    # Recover the shape from angular covariant derivatives of spacetime Ricci.
    shape=sp.Matrix.hstack(*[(z*sp.eye(2)-orbit).inv()*(comm(connection[i],ric5)[3:,2])*unit
                              for i in (3,4)])
    shape=factor(shape)
    assert sp.factor(shape.trace()**2-4*shape.det())>0
    difference=factor(orbit-cut[1:,1:])
    dP=factor(unit*((der5[3:,3:]-der3[1:,1:])+comm(connection[2][3:,3:],difference)))
    radial_curv=Ginv*sp.Matrix(2,2,lambda i,j:unit**2*curv(2,3+i,2,3+j))
    dshape=factor(-shape**2-radial_curv)
    twist=Ginv*sp.Matrix([2*unit*curv(0,1,2,i) for i in (3,4)])
    twist_square=factor(twist*twist.T*G)
    bracket=factor(comm(shape,difference))
    if bracket==sp.zeros(2):
        slope=-proportional(factor(comm(shape,dP)),factor(comm(shape,dshape)))
        kind='aligned'
    else:
        target=-proportional(factor(comm(shape,twist_square)),bracket)/2
        variable=sp.Symbol('t')
        candidates=sp.solve(sp.factor((2*shape-variable*sp.eye(2)).det()-target),variable)
        retained=[]
        for candidate in candidates:
            square=factor(-2*(difference+candidate*shape))
            rot=2*shape-candidate*sp.eye(2)
            if (sp.factor(square.det())==0 and sp.simplify(square.trace())>0
                    and factor(rot*square*rot-twist_square)==sp.zeros(2)):
                retained.append(candidate)
        assert len(retained)==1,retained
        slope=retained[0]
        kind='nonaligned'
    slope=sp.factor(slope)
    yy=factor(-2*(difference+slope*shape))
    assert yy.det().simplify()==0 and sp.simplify(yy.trace())>0
    e=sp.factor(curv(0,1,0,1)-(yy.trace()+slope**2)/4)
    mass=sp.factor(e+yy.trace())
    pu=sp.factor(Q(3,8)*(5*slope**2/2-slope*shape.trace()-(z-cut[0,0])))
    u=sp.factor((6*slope**2-3*e-4*normal-2*z)/8-pu)
    p0=sp.factor(pu/u)
    h=sp.factor(3*abs(slope)/(2*sp.sqrt(p0)))
    tau=sp.factor((2*h*(1-p0/3)-2*sp.sqrt(p0)*shape.trace()*sp.sign(slope))/mass)
    return tuple(map(sp.simplify,(h,u,mass,tau,e,p0))),kind,sp.factor(shape.det())


def fixtures():
    cases=[
        ([Q(1,2),sp.S.One,sp.Integer(2)],sp.Integer(13),sp.S.Zero,sp.Integer(4),'nonaligned'),
        ([Q(1,4),sp.Integer(2),sp.Integer(2)],sp.Integer(16),Q(1,10),sp.Integer(4),'nonaligned'),
    ]
    aligned=[Q(1,10),sp.S.One,sp.Integer(10)]
    h=sum(1/i for i in aligned)
    for M in [sp.Integer(30),2*h*h/7]:
        cases.append((aligned,M,1/(2*h),2*M,'aligned'))
    for offsets,M,tau,e,expected_branch in cases:
        x=coordinate
        h=sum(1/i for i in offsets); u=sum(offsets)
        H=sp.prod(x+i for i in offsets)
        P=H-M*(x+tau)**2-e/(4*M)
        assert P.subs(x,-min(offsets))<0<P.subs(x,0) and P.subs(x,1)<0
        metric=gaussian_metric(H**Q(1,3),P,4*M,sp.sqrt(e),x+tau)
        data=metric_derivative(metric,{radial:0,x:0})
        for sgn in (1,-1):
            output,kind,det=invert(data,sgn)
            assert kind==expected_branch and output==(h,u,4*M,tau,e,P.subs(x,0))
        if M==2*h*h/7 and expected_branch=='aligned':
            assert det==0
        print('Full third metric jet, both normal orientations:',kind,'shape determinant',det,
              'recovered (scalar sum, reciprocal sum, mass, shift, electric squared, orbit polynomial)',output)


def identities():
    h,u,p,t,trB,Qnn,n,z,e=sp.symbols('h u p t H Q n z e')
    energy=4*p*(2*h*h/3-2*u)
    Bsum=-6*n-8*u-6*e
    radial_diff=3*e/2+Bsum/2+energy/2
    pn=5*t*t/2-8*p*u/3-t*trB
    rec_pu=3*(5*t*t/2-t*trB-pn)/8
    rec_u=(6*t*t-3*e-4*n-2*(n+radial_diff))/8-rec_pu
    assert sp.factor(rec_pu-p*u)==0
    assert sp.factor((rec_u-u).subs(t*t,4*p*h*h/9))==0
    k1,k2,s=sp.symbols('k1 k2 s')
    other=2*(k1+k2)-s
    assert sp.factor((2*k1-other)+(2*k2-s))==0
    assert sp.factor((2*k2-s)**2-(2*k1-s)**2-2*(k2-k1)*(other-s))==0
    print('Principal inverse and uniqueness of the signed logarithmic derivative checked symbolically.')


if __name__=='__main__':
    identities()
    fixtures()
