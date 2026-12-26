"""A 5D third-jet certificate for closed evolution of the 25 curvature invariants."""
from itertools import product
from math import factorial, prod
import numpy as np
import check_curvature_space as jets
import check_metric as metric
from check_mixing_planes import matrices

D=5
p=jets.p
dim=range(D)


def metric_variations(r,y,geometry):
    X,Y,sigma,*_=geometry
    zero,one=metric.RING.zero,metric.RING.one
    inv,trim=metric.inverse_series,metric.trim
    A=[one,zero,zero,y*y,zero]
    B=[one,zero,zero,-r*r,zero]
    dC=[-trim(inv(sigma)*(A[i]*inv(r*r)+B[i]*inv(y*y))) for i in dim]
    C=[int(i==4)+2*dC[i] for i in dim]
    result=[]
    for mode,(dX,dY) in enumerate([(one,one),(-one,zero),(4*inv(r*r),-4*inv(y*y))]):
        h=[[trim((-dX*A[a]*A[b]+dY*B[a]*B[b])*inv(sigma)
                 +int(mode==2)*r*r*y*y*(dC[a]*C[b]+dC[b]*C[a])) for b in dim] for a in dim]
        h[1][1]=-trim(sigma*dX*inv(X*X))
        h[2][2]=-trim(sigma*dY*inv(Y*Y))
        result.append(h)
    return result


def gauge_and_parameters(branch):
    metric.N=6
    r,y=4+metric.dr,metric.QQ(3,2)+metric.dy
    geometry=metric.carter_geometry(r,y,branch)
    g=geometry[3]
    params=metric_variations(r,y,geometry)
    gcoef={(i,j,ar,ay):jets.reduce_fraction(g[i][j].get((ar,ay),metric.QQ.zero))
           for i,j in product(dim,repeat=2) for ar in range(5) for ay in range(5-ar)}
    def coeff(i,j,al):
        if min(al)<0 or al[0] or al[3] or al[4]:
            return 0
        return gcoef.get((i,j,al[1],al[2]),0)
    outmon=[tuple(a) for a in jets.mon if sum(a)<=3]
    inmon=[tuple(a) for a in jets.mon]
    out=np.zeros((15*len(outmon),5*len(inmon)+3),dtype='int64')
    for s,alpha in enumerate(outmon):
        alpha=np.array(alpha)
        fac=prod(factorial(a) for a in alpha)
        for j,beta in enumerate(inmon):
            diff=alpha-beta
            if min(diff)<-1:continue
            for i,(a,b) in enumerate(jets.metric_slots):
                for k in dim:
                    v=(diff[k]+1)*coeff(a,b,diff+jets.unit[k]) if min(diff)>=0 else 0
                    if beta[a]:
                        v+=beta[a]*coeff(k,b,diff+jets.unit[a])
                    if beta[b]:
                        v+=beta[b]*coeff(k,a,diff+jets.unit[b])
                    out[15*s+i,5*j+k]=fac*v%p
        if not alpha[0] and not alpha[3] and not alpha[4]:
            for i,(a,b) in enumerate(jets.metric_slots):
                out[15*s+i,-3:]=[fac*jets.reduce_fraction(h[a][b].get(
                    tuple(alpha[1:3]),metric.QQ.zero))%p for h in params]
    return out


def certificate(mat,rank):
    rows,cols=jets.pivots(mat)
    assert len(rows)==rank,(len(rows),rank)
    minor=mat[rows][:,cols]
    assert np.array_equal(minor@jets.invert(minor)%p,np.eye(rank,dtype='int64'))


def check(branch):
    gauge=gauge_and_parameters(branch)
    certificate(gauge[:,:-3],627)
    certificate(gauge,630)
    E,Q,deriv,wave=matrices(branch)
    high=840
    # The first-order Ricci prolongations are selected before second derivatives.
    einstein=E[np.all(E[:,high:]==0,axis=1),:high]
    certificate(einstein,85)
    measured=np.vstack((einstein,Q[:,:high],*(a[:,:high] for a in deriv)))
    assert not np.any(measured@gauge%p)
    certificate(measured,210)
    # A separate left reduction agrees with the intrinsic order-three count.
    stacked=np.vstack((E,Q,*deriv))
    rr,cc=jets.pivots(stacked)
    assert len(rr)==410
    old=stacked[rr]
    coeff=(wave[:,cc]@jets.invert(old[:,cc]))%p
    assert not np.any((coeff@old-wave)%p)
    print(f'S={branch.spin_sum}, mass={branch.mass}: gauge jets 627, with parameters 630 of 840; Ricci rows 85, with curvature first jets 210. Products vanish exactly modulo {p}.')
    print('All 25 wave rows reduce to the 410 old rows in this independent finite-field test.')


if __name__=='__main__':
    for parameters in (metric.ordinary,metric.CarterBranch(metric.QQ(85,9),metric.QQ(16))):
        check(parameters)
