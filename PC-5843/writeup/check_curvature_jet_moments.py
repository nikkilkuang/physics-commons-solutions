"""Finite local curvature jets at both axes and principal orbits of an STU horizon."""
from itertools import combinations
from sympy import QQ
from sympy.polys.rings import ring
from sympy.polys.ring_series import (rs_exp, rs_integrate, rs_log, rs_series_inversion,
                                    rs_series_reversion, rs_subs, rs_trunc)

RING, x, aux = ring('x,aux',QQ)
PRECISION=12   # powers strictly below this number are kept in the model jets


def constant(p):
    return p.get((0,0),QQ.zero)


def trunc(p,n=PRECISION):
    return rs_trunc(p,x,n)


def inverse(p,n=PRECISION):
    return rs_series_inversion(p,x,n)


def substitute(p,arg,n=PRECISION):
    return rs_subs(p,{x:arg},x,n)


def revert(p,n=PRECISION):
    return rs_series_reversion(p,x,n,aux).compose(aux,x)


def unit_power(p,exponent,n=PRECISION):
    """Exact binomial series for a polynomial series with constant one."""
    assert constant(p)==1
    h=p-1
    ans=term=RING.one
    for j in range(1,n):
        term=trunc(term*h,n)*(exponent+1-j)/j
        ans+=term
    return ans


def primitive_jets(h_at_point,t0,z):
    """Use the published primitive-angle cut, with q=t-t0 and g=1."""
    u=tuple(q-t0 for q in h_at_point)
    b=sum(u); a=sum(p*q for p,q in combinations(u,2))
    assert min(u)>0
    M=b+1+z
    A=z/M; B=(z-1)/M; k=[(3*v-b)/M for v in u]
    c1=-sum(v*v for v in k)/6
    k2=(-9*A*A*B*B+6*A*B*(1+A+B)**2-(1+A+B)**3*(A+B-QQ(1,3))
        +4*k[0]*k[1]*k[2]/3-2*c1*(A*A+B*B-A*B+c1/2-1))
    assert k2>0
    eta=1-2*(t0+x)
    G=(1-eta**2)*(A+B+(A-B)*eta)/2
    d2=1-(A+B)/2-3*(A-B)*eta/2
    d3=1-2*d2+A*B-A*A-B*B-c1
    H=(d2+k[0])*(d2+k[1])*(d2+k[2])
    cube0=next(QQ(j) for j in range(1,25) if j**3==h_at_point[0]*h_at_point[1]*h_at_point[2])
    h0=3*cube0/M
    assert h0**3==constant(H)
    hs=unit_power(H/h0**3,QQ(1,3))*h0
    ih=inverse(hs)
    E=trunc(3*G*ih)
    sigma=((1-eta)/A,(1+eta)/B); theta=(1/A,-1/B)
    def gram(i,j):
        expr=((d3**2+k2)*G*theta[i]*theta[j]/16+
              (4*H-3*d3**2)*sigma[i]*sigma[j]/48+
              3*(A-B)*d3*G*(sigma[i]*theta[j]+theta[i]*sigma[j])/16)
        return trunc(expr*ih**2)
    det_derivative=gram(0,0).diff(x)*gram(1,1).diff(x)-gram(0,1).diff(x)**2
    volume_density_squared=k2/(144*A**2*B**2)
    scalar=trunc(-E.diff(x).diff(x)+det_derivative/(2*volume_density_squared),10)
    y=-scalar; W=trunc(E*y.diff(x)**2,9); lap=trunc(E*y.diff(x),9).diff(x)
    return u,y,W,lap,E


def normal_measurements(y,W,lap,E,axis,side):
    """The available covariant data are pulled back along an actual normal geodesic."""
    if axis:
        # v=side*(t-t0)>=0.  Integrating d rho=dv/sqrt(E) gives rho^2 as a series in v.
        e_series=substitute(E,side*x).exquo(x); e0=constant(e_series)
        assert e0>0
        source=unit_power(e_series/e0,QQ(-1,2),8)
        radial=sum((source.get((i,0),QQ.zero)*x**i/(2*i+1) for i in range(8)),RING.zero)
        rho_squared=trunc(4*x*radial**2/e0,8)
        t_displacement=side*revert(rho_squared,8)
    else:
        # Here the argument is normal arclength times sqrt(E(0)).
        scaled_arclength=rs_integrate(unit_power(E/constant(E),QQ(-1,2),8),x)
        t_displacement=revert(scaled_arclength,8)
    # In the axis case these truncations use covariant derivatives of y through twelve.
    return (substitute(y-constant(y),t_displacement,7),
            substitute(W,t_displacement,7),substitute(lap,t_displacement,6))


def observed_moments(y,W,lap,axis):
    """No model parameter appears here. W and lap are measured in the cut metric."""
    q_of_y=revert(y,7)
    wy=substitute(W,q_of_y,7)
    by=substitute(lap,q_of_y,6)
    numerator=trunc(by-wy.diff(x),6)
    denominator=wy
    if axis:
        numerator=numerator.exquo(x)
        denominator=denominator.exquo(x)
    count=5 if axis else 6
    h=rs_exp(rs_integrate(trunc(numerator*inverse(denominator,count),count),x),x,count+1)
    s=rs_integrate(h,x)
    es=substitute(trunc(h*h*wy,7),revert(s,7),7)
    if axis:
        es=es.exquo(x)
    coeffs=3*rs_log(es/constant(es),x,count+1)
    return [(-1)**(j-1)*j*coeffs.get((j,0),QQ.zero) for j in range(1,count+1)]


def local_cases():
    for hs,t0,z in [((1,2,4),QQ(1,2),QQ(4)),((1,1,8),QQ(1,3),QQ(4)),
                     ((2,2,2),QQ(2,5),QQ(3)),((1,2,4),QQ(0),QQ(4)),
                     ((1,1,8),QQ(0),QQ(2)),((2,4,8),QQ(1),QQ(4)),
                     ((2,2,2),QQ(1),QQ(2))]:
        u,y,W,lap,E=primitive_jets(tuple(map(QQ,hs)),t0,z)
        axis=t0 in (0,1)
        side=1 if t0!=1 else -1
        y0=constant(y); slope=constant(y.diff(x))
        assert slope>0 and ((side*constant(lap)>0) if axis else (constant(W)>0))
        actual=observed_moments(*normal_measurements(y,W,lap,E,axis,side),axis)
        p=[slope*(q-t0) for q in (0,1,z)]
        h=[-slope*(v+t0) for v in u]
        expected=[3*sum((-1/r)**j for r in p if r)-sum((-1/r)**j for r in h)
                  for j in range(1,len(actual)+1)]
        assert actual==expected
        # A nonlinear recalibration must produce the same affine coordinates up to slope.
        change=3*(y-y0)+2*(y-y0)**2
        dy=3+4*(y-y0)
        wnew=trunc(dy**2*W,8); bnew=trunc(dy*lap+4*W,7)
        other=observed_moments(*normal_measurements(change,wnew,bnew,E,axis,side),axis)
        assert all(v==3**j*w for j,(v,w) in enumerate(zip(actual,other),1))
        print('Exact model and recalibrated inverse:',tuple(map(str,u)),'t0 =',t0,
              '; signed moments checked',len(actual))


def interleavings(weights):
    n=len(weights)
    for first in combinations(range(2*n),n):
        picked=set(first); i=j=0; d=0; signs=[]
        for k in range(2*n):
            if k in picked:
                d+=weights[i]; i+=1
            else:
                d-=weights[j]; j+=1
            if d:
                signs.append(1 if d>0 else -1)
        assert d==0
        yield signs


def check_sign_changes():
    for where,left,right,ceiling in [
        ('principal',(3,3),(-1,-1,-1,3),5),
        ('lower axis',(3,3),(-1,-1,-1),4),
        ('upper axis',(3,),(-1,-1,-1,3),4)]:
        maxima=0; tested=0
        for before in interleavings(left):
            for after in interleavings(right):
                seq=before+after
                maxima=max(maxima,sum(p!=q for p,q in zip(seq,seq[1:])))
                tested+=1
        assert maxima==ceiling
        print(where,':',tested,'ordered interleavings, maximal number of CDF sign changes',maxima)
    from sympy import sqrt,expand,radsimp
    z=4+sqrt(2); a,b,c=11,6,6
    assert expand(radsimp(z*(a+2*b+2+z)/((z-1)*(a-z)))-(1978+155*sqrt(2))/329)==0
    assert expand(4*c*(b+1+z)-(a-z)**2)==213+38*sqrt(2)
    print('The v=(1,2,3), z=4+sqrt(2) reference is regular and its canonical angular direction is irrational.')


if __name__=='__main__':
    local_cases()
    check_sign_changes()
