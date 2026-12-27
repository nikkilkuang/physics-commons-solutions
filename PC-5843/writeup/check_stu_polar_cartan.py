"""A Cartan invariant of the actual regular KLR black hole at its horizon axes."""
from itertools import combinations, product

import mpmath as mp
import sympy as sp

Q = sp.Rational


def axis_identities():
    h,u,L,S,s=sp.symbols('h u L S s')
    M=u+L+S
    a,b=S/M,(S-L)/M
    p=L*S
    K=(h-p)/2
    # Recompute the angle residue and the time function in the published metric.
    D2=1-2*a+b
    c1=(3*h-u*u)/M**2
    D3=1-2*D2+a*b-a*a-b*b-c1
    V=sp.factor(2*M*s*(s/(2*M)+(1-a)/2-M*D3/(12*s)))
    assert sp.factor(V-(s*s+(u+L)*s+K))==0
    sigma=(1+h*s+u*s*s+s**3)**Q(1,3)
    C=sigma*(M+s)-V**2/sigma**2
    A=-s*V/sigma**2
    e=4*(M-K*K)
    assert sp.factor(C.subs(s,0)-e/4)==0
    assert sp.factor(sigma/(4*(M+s)*s*s)*(s*s/sigma**2+A*A/C)-1/(4*C))==0
    # The published radial magnetic term on the noncollapsing circle is -s.
    U=sp.Symbol('U',positive=True)
    magnetic=2*U*sp.diff(V/(s+U)-s,s).subs(s,0)
    assert sp.factor(magnetic-2*(u+L-K/U-U))==0
    # Direct intrinsic three-dimensional Ricci in affine Gaussian-null coordinates.
    from check_ambient_ricci_inverse import ambient_tensor,radial
    lam=radial
    d,c,A1,A2,C1,C2=sp.symbols('d c A1 A2 C1 C2',positive=True)
    metric=sp.eye(5)
    metric[0,0]=-d*d*lam*lam
    metric[0,1]=metric[1,0]=1
    metric[1,1]=0
    metric[0,2]=metric[2,0]=A1*lam+A2*lam**2/2
    metric[2,2]=c+C1*lam+C2*lam**2/2
    _,T,_=ambient_tensor(metric,{lam:0},(1,))
    ric=metric.subs(lam,0)*T
    assert sp.factor(ric[2,2]/c-ric[0,1]-d*d)==0
    dotA,ddA,dotC=sp.symbols('dotA ddA dotC')
    changed=ric[1,2].subs({A1:2*sp.sqrt(c)*dotA,A2:4*c*ddA+2*dotC*dotA,C1:2*sp.sqrt(c)*dotC})
    assert sp.simplify(changed/sp.sqrt(c)-2*sp.sqrt(c)*ddA)==0
    ward=2*(u+L-K*h/3-u/3)
    assert sp.factor(A.diff(s,2).subs(s,0)+ward-2*(K*h-u)/3)==0
    print("Published polar metric, gauge potentials, null-coordinate change and three-dimensional Ricci identities are exact.")


def mubar(h,u,k,M):
    return M*(h*h/3-u)+k*(3-h*u/3)+u*u/3-h


def cartan(h,u,p,T):
    K=(h-p)/2
    M=u+T
    e=4*(M-K*K)
    mu=4*mubar(h,u,K,M)
    m3=2*sp.sqrt(e)*(h*K-u)/3
    return tuple(map(sp.factor,(mu,m3,m3**2/mu)))


def certify_ordering():
    h,y,u,M,t,delta=sp.symbols('h y u M t delta',real=True)
    a,b,c=sp.symbols('a b c',nonnegative=True)
    for sign in (1,-1):
        k=(h-sign*y)/2
        l=-sign*k
        comparison=sp.cancel((mubar(h,u,k,M)*(y*l-u)**2-mubar(y,u,l,M)*(h*k-u)**2)/(h-y))
        slope=u*(h+y)*(3*h*h-2*sign*h*y+3*y*y-8*u)/12
        assert sp.factor(comparison.diff(M)-slope)==0
        for region in ((1,2) if sign==1 else (3,)):
            base=u if region==1 else k*k
            shift=sp.Poly(comparison.subs(M,base).subs({h:y+delta,u:t*t}),delta)
            if region==1:
                # Homogenize the interval 0 <= delta < 2t by delta=2tc/(1+c).
                value=sum(coeff*(2*t*c)**power*(1+c)**(shift.degree()-power)
                          for (power,),coeff in shift.terms())
            else:
                value=shift.as_expr().subs(delta,(2*t if region==2 else 0)+c)
            poly=sp.Poly(value.subs(y,5*t/3+b).subs(t,Q(5,3)+a),a,b,c)
            assert all(coeff>0 for coeff in poly.coeffs())
            expected=[(130,Q(4124375,177147)),(88,Q(59440000,177147)),(98,Q(443120000,1594323))]
            assert (len(poly.terms()),poly.coeff_monomial(1))==expected[region-1]
            print("Positive polynomial certificate",region,": monomials",len(poly.terms()),"constant",poly.coeff_monomial(1))
    u=Q(7,2)
    H,Y=u,Q(163,48)
    values=[cartan(H,u,Y,sp.Integer(5)),cartan(Y,u,H,sp.Integer(5))]
    assert 0<values[0][2]<values[1][2]
    print("Exact polar-twin Cartan values:",values[0][2],values[1][2])


def full_metric_evaluator():
    """Differentiate the full 5D Appendix B metric, away from both coordinate singularities."""
    s,x,a,b,k1,k2,M=sp.symbols('s x a b k1 k2 M')
    # x=1-cos(vartheta); phi^2=b M chi on the uncollapsed axis.
    rr=s/M
    sin2=x*(2-x)
    D=a+(b-a)*x/2
    D2=1-(a+b)/2-3*(a-b)*(1-x)/2
    D3=1-2*D2+a*b-a*a-b*b+(k1*k1+k2*k2+(k1+k2)**2)/6
    H=sp.prod(3*rr+D2+k for k in (k1,k2,-k1-k2))
    f=3*rr/H**Q(1,3)
    sigma=sp.Matrix([0,0,0,x/a,(2-x)*M])
    angular=sp.Matrix([0,0,0,-1/a,M])
    timelike=sp.Matrix([1,0,0,0,0])
    timelike+=(rr/2+(1-D)/2-D3/(12*rr))*sigma+(a-b)*(1-D/rr)*sin2*angular/4
    base=sp.zeros(5)
    base[1,1]=1/(4*s*(M+s))
    base[2,2]=rr/(4*D*sin2)
    base+=rr*((1+rr)*sigma*sigma.T+D*sin2*angular*angular.T)/4
    g=base/f-f*f*timelike*timelike.T
    pairs=[(i,j) for i in range(5) for j in range(i,5) if g[i,j]!=0]
    slots=[]
    for derivative_s,derivative_x in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        slots+= [g[i,j].diff(s,derivative_s).diff(x,derivative_x) for i,j in pairs]
    evaluate=sp.lambdify((s,x,a,b,k1,k2,M),slots,modules='mpmath',cse=True)
    def jets(*args):
        raw=evaluate(*args)
        mats=[]
        for offset in range(0,len(raw),len(pairs)):
            mat=mp.matrix(5,5)
            for i,(j,k) in enumerate(pairs):
                mat[j,k]=mat[k,j]=raw[offset+i]
            mats.append(mat)
        return mats
    return jets


def metric_ratio(jets):
    g,gs,gx,gss,gsx,gxx=jets
    inverse=g**-1
    order=range(5)
    null=mp.matrix(5,5)
    first=[null,gs,gx,null,null]
    second={(1,1):gss,(1,2):gsx,(2,1):gsx,(2,2):gxx}
    def d2(i,j,k,l):
        return second.get((i,j),null)[k,l]
    gamma={(i,j):mp.matrix([(first[i][j,k]+first[j][i,k]-first[k][i,j])/2 for k in order])
           for i,j in product(order,repeat=2)}
    upper={key:inverse*val for key,val in gamma.items()}
    def curvature(i,j,k,l):
        return ((d2(j,k,i,l)+d2(i,l,j,k)-d2(j,l,i,k)-d2(i,k,j,l))/2
                +mp.fdot(gamma[j,k],upper[i,l])-mp.fdot(gamma[i,k],upper[j,l]))
    sub=(0,1,4)
    g3=mp.matrix([[g[i,j] for j in sub] for i in sub])
    inv3=g3**-1
    ric5,ric3=mp.matrix(3),mp.matrix(3)
    for ii,i in enumerate(sub):
        for jj,j in enumerate(sub):
            ric5[ii,jj]=sum(inverse[a,b]*curvature(a,i,b,j) for a,b in product(order,repeat=2))
            ric3[ii,jj]=sum(inv3[aa,bb]*curvature(a,i,b,j) for aa,a in enumerate(sub) for bb,b in enumerate(sub))
    C=g3[2,2]
    A=g3[0,2]
    H=A*A/C-g3[0,0]
    k=mp.matrix([1,0,0]);t=mp.matrix([0,0,1/mp.sqrt(C)])
    ell=mp.matrix([-1/H,1/mp.sqrt(g3[1,1]*H),A/(C*H)])
    def bilinear(matrix,u,v):
        return mp.fdot(u,matrix*v)
    normal=bilinear(ric5,k,ell)
    axis=bilinear(ric5,t,t)
    beta=bilinear(ric5,ell,t)/(axis-normal)
    L=ell-beta*t-beta**2*k/2
    line=t+beta*k
    mu=bilinear(ric5,L,L)
    mixed=bilinear(ric3,L,line)
    return (mu,mixed,mixed*mixed/mu)


def direct_controls():
    evaluate=full_metric_evaluator()
    mp.mp.dps=210
    u=Q(7,2);h1=u;h2=Q(163,48)
    def real(x):
        return mp.mpf(str(sp.N(x,mp.mp.dps)))
    def offsets(h):
        if h==h1:
            return [Q(1,2),sp.S.One,sp.Integer(2)]
        return [Q(3,4),(33-sp.sqrt(321))/24,(33+sp.sqrt(321))/24]
    for sign,TS in ((1,sp.Integer(5)),(-1,sp.Integer(12))):
        for h,p in ((h1,sign*h2),(h2,sign*h1)):
            roots=[(TS-sp.sqrt(TS**2-4*p))/2,(TS+sp.sqrt(TS**2-4*p))/2]
            L,S=roots
            factors=offsets(h)
            assert min(factors)+min(0,L)>0 and S>max(0,L)
            M=u+TS
            a,b=S/M,(S-L)/M
            charges=[3*(v-u/3)/M for v in factors]
            args=list(map(real,(a,b,*charges[:2],M)))
            expected=list(map(real,cartan(h,u,p,TS)))
            diffs=[]
            for s in (mp.mpf('1e-5'),mp.mpf('1e-9')):
                # The polar plane terms are suppressed even after the two factors of the transverse null tangent.
                value=metric_ratio(evaluate(s,s**8,*args))
                diffs.append(max(abs(x-y)/(1+abs(y)) for x,y in zip(value,expected)))
            assert diffs[1]<mp.mpf('5e-6') and diffs[1]<diffs[0]/1000,(diffs,value,expected)
            print("Full off-axis and off-horizon 5D metric, signed polar root",p,
                  "Cartan limit",mp.nstr(expected[-1],16),
                  "scaled discrepancies at radii 1e-5 and 1e-9",*(mp.nstr(v,7) for v in diffs))


if __name__=='__main__':
    axis_identities()
    certify_ordering()
    direct_controls()
