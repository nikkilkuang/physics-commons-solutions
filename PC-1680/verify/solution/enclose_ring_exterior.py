"""Validated exterior bounds at the finite synchronized harmonic on the PS ring."""
import argparse
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import numpy as np

from validated.exterior_bernstein import Bank, Interval as I, Jet, choose, down, half, up

N=32768
HERE=Path(__file__).resolve().parent
with np.load(HERE/"ring_trial_32768.npz",allow_pickle=False) as _frame:
    CENTER=_frame["center"].copy()
    SCALE=np.diag(_frame["frame"])[3:].copy()
WIDTH=(F(23,100),F(16,100))


def parameters(box):
    u,t=(I(down(float(a)),up(float(b))) for a,b in box)
    lam,nu=u*(1+t),u.sq()*t
    return (1-u)/u, nu.root(), ((1+nu).sq()-lam.sq()).root()


def positive_square_sum(values):
    result=I(0)
    for val in values:
        result=result+val.sq()
    return result


def weighted_angular(a,b,diagonal,offdiag):
    """Return the components of a symmetric 2-tensor in an orthonormal basis."""
    f1,schur,det=diagonal
    b0,b1,b2=a
    tr=(b0/f1,(b1-b*b0)/det.root(),(b2-2*b*b1+b.sq()*b0)/schur)
    return tuple(q*offdiag for q in tr)


def derived(p,axis):
    a=p.v
    return Jet(a[1+axis],a[3+axis],a[4+axis])


def select_jet(mask,a,b):
    return Jet(*(choose(mask,x,y) for x,y in zip(a.v,b.v)))


def ratios(raw,x,j,params,*,curvature_norm=None,corner=None,full_data=False,ratio=2,
           exact_minimum=False):
    c,rnu,sd=params
    a=1-x.sq()
    a=I(np.maximum(0,a.lo),np.minimum(1,a.hi))
    s,v,w=a.root(),j.root(),(1-j).root()
    size=I(np.minimum(s.lo,v.lo),np.minimum(s.hi,v.hi))
    # d/s and d/v belong to [0,1], including limits at a joint collapse.
    def relative(sa):
        z=size/sa
        return I(np.where(sa.lo>0,np.maximum(0,z.lo),0),
                 np.where(sa.lo>0,np.minimum(1,z.hi),1))
    ds,dv=relative(s),relative(v)
    if exact_minimum:
        # If one normal radius is always smaller, its quotient into the
        # common scale is exactly one, also in its one-sided axis limit.
        ds=choose(s.hi<=v.lo, I(1), ds)
        dv=choose(v.hi<=s.lo, I(1), dv)
    if corner is not None:
        size,ds,dv=corner[:3]
    dd=size.sq()
    xj=Jet(x,-size*s,0,-dd*x,0,0)
    jj=Jet(j,0,2*size*v*w,0,0,2*dd*(1-2*j))
    sep=xj+1+jj*c
    r=sep.v[0]
    # Use the positive expression at the corner of the complete flat end.
    r=I(np.maximum(0,r.lo),r.hi)
    sep=Jet(r,*sep.v[1:])
    def capped(val,bound):
        # Both supplied analytic bounds are nonnegative.
        return I(np.where(r.lo>0,np.maximum(0,val.lo),0),
                 np.where(r.lo>0,np.minimum(bound.hi,val.hi),bound.hi))
    dsr=capped(size*s/r,1/(2*c).root())
    dvr=capped(size*v/r,1/c)
    ddr=capped(dd/r,1/c)
    if corner is not None:
        dsr,dvr,ddr=corner[3:]
    relr=Jet(I(np.ones_like(x.lo)),-dsr,2*c*w*dvr,-ddr*x,0,2*c*ddr*(1-2*j))
    common=relr.recip()
    second=common*common
    relatives=Jet(I(1),ds*x,0,-dd,0,0)
    relativev=Jet(I(1),0,dv*w,0,0,-dd)
    sj=Jet(s,size*x,0,-dd*s,0,0)
    vj=Jet(v,0,size*w,0,0,-dd*v)
    wj=Jet(w,0,-size*v,0,0,-dd*w)
    f={key:q.coord(xj,jj) for key,q in raw.items() if key!='phase'}
    f['f12']=f['f12']*rnu
    for name in ('w','y'):
        f[name+'1']=f[name+'1']*sd
        f[name+'2']=f[name+'2']*(sd*rnu)

    g0,g1=f['a']*second,f['b']*second
    ga=f['f1']*relativev*relativev*second
    gb=f['f12']*(s*v)*relativev*relativev*relatives*relatives*second
    gc=f['f2']*relatives*relatives*second
    h0,h1,fa,fb,fc=(q.v[0] for q in (g0,g1,ga,gb,gc))
    cross=fb/fa
    schur=fc-fb*cross
    det=fa*schur
    good=(h0.lo>0)&(h1.lo>0)&(fa.lo>0)&(schur.lo>0)
    spatial_inv=(h0.recip().root(),h1.recip().root())

    # Extrinsic curvature uses first derivatives of the angular shift. Its
    # horizon zero has already been divided out in the polynomial Y fields.
    lb2=f['lapse']
    lb=lb2.v[0].root()
    lapse=Jet(lb,lb2.v[1]/(2*lb),lb2.v[2]/(2*lb))
    good=good&(lb2.v[0].lo>0)
    near=j.lo>=.5
    ww=[f['w1'],f['w2']]
    yy=[f['y1'],f['y2']]
    zshift=[[],[]]
    for W,Y in zip(ww,yy):
        for i in range(2):
            far=relr*(derived(sep,i)*W*2+sep*derived(W,i))/(lapse*wj)
            close=wj*derived(Y,i)
            if i==1:
                close=close-vj*Y*(2*size)
            close=close/(lapse*r)
            zshift[i].append(select_jet(near,close,far))
    knfar=size*r*(ratio*ww[0].v[0]-ww[1].v[0])/(w*lb)
    knclose=size*w*(ratio*yy[0].v[0]-yy[1].v[0])/(r*lb)
    kn=choose(near,knclose,knfar)
    k=(ratio*dv/fa.root(),(-ds-cross*(ratio*dv))/schur.root())
    pgram=positive_square_sum(k)-kn.sq()
    paux=1/(fa+fc)-kn.sq()   # at least one of d/v and d/s equals one
    denom=I(np.maximum(a.lo,j.lo),np.maximum(a.hi,j.hi))
    psep=raw['phase'].v[0]/denom
    goodp=np.maximum(paux.lo,pgram.lo)
    ph=I(np.where(denom.lo>0,np.maximum(goodp,psep.lo),goodp),pgram.hi)

    diag=(fa,schur,det)
    k0terms=[]
    fk=[]
    covder=[]
    mixed_k=[]
    partial_k=[]
    for i in range(2):
        b1,b2=zshift[i]
        # Angular radius in this formula is frozen at the base point.
        ka=(ga*b1*v+gb*b2*s)*.5
        kb=(gb*b1*v+gc*b2*s)*.5
        def pair(ka,kb):
            return (spatial_inv[i]*ka/fa.root(),spatial_inv[i]*(kb-cross*ka)/schur.root())
        ki=pair(ka.v[0],kb.v[0])
        k0terms.extend(ki)
        mixed_k.append(ki)
        partial_k.append([])
        for m in range(2):
            row=tuple(q*spatial_inv[m] for q in pair(ka.v[m+1],kb.v[m+1]))
            covder.extend(row)
            partial_k[i].append(row)
        m0,m1,m2=weighted_angular([q.v[i+1] for q in (ga,gb,gc)],cross,diag,spatial_inv[i])
        fk.extend((m0*k[0]+m1*k[1]+2*kn*ki[0],m1*k[0]+m2*k[1]+2*kn*ki[1]))
    spin=positive_square_sum(fk).root()/2
    ksq=positive_square_sum(k0terms)

    def derivative_size(slot,weight):
        z0,z1,z2=weighted_angular([q.v[slot] for q in (ga,gb,gc)],cross,diag,weight)
        return positive_square_sum((z0,z1,z1,z2,weight*g0.v[slot]/h0,weight*g1.v[slot]/h1))
    first=(derivative_size(1,spatial_inv[0])+derivative_size(2,spatial_inv[1])).root()
    sec=(derivative_size(3,1/h0)+2*derivative_size(4,spatial_inv[0]*spatial_inv[1])+
         derivative_size(5,1/h1)).root()
    gam=first*1.5
    kk=(2*ksq).root()
    spatial=2*sec+2*gam.sq()+2*kk.sq()
    magnetic=2*((2*positive_square_sum(covder)).root()+2*gam*kk)
    curv=(17*spatial.sq()+4*magnetic.sq()).root()
    if curvature_norm is not None or full_data:
        def metric_jets(slot, scale):
            f00,f01,f11=weighted_angular([v.v[slot] for v in (ga,gb,gc)],cross,diag,scale)
            return scale*g0.v[slot]/h0,scale*g1.v[slot]/h1,f00,f01,f11
        first_jets=[metric_jets(i+1,spatial_inv[i]) for i in range(2)]
        second_jets=[[metric_jets(3+i+l,spatial_inv[i]*spatial_inv[l])
                      for l in range(2)] for i in range(2)]
        if curvature_norm is not None:
            sharp=curvature_norm(first_jets,second_jets,mixed_k,partial_k)
            curv=I(0,np.minimum(curv.hi,sharp.hi))
    valid=good&(ph.lo>0)&np.isfinite(spin.hi+ksq.hi+curv.hi+ph.lo)
    if full_data:
        # These are the normalized derivatives in x and y'=2j-1. The
        # horizon derivative of log(cos beta) times the j derivative
        # has the regular product -2*d^2*j.
        drift=[]
        for i in range(2):
            first=first_jets[i]
            spatial_trace=first[0]+first[1]+first[2]+first[4]
            grad_log_lapse=lb2.v[1+i]*spatial_inv[i]/(2*lb2.v[0])
            drift.append(spatial_trace/2+grad_log_lapse-first[i])
        dx=xj.v[1]*spatial_inv[0]
        dy=2*jj.v[2]*spatial_inv[1]
        bx=xj.v[3]/h0+dx*drift[0]
        by=2*(jj.v[5]-2*dd*j)/h1+dy*drift[1]
        return (ph,spin,ksq,curv,valid), (x,2*j-1,dx.sq(),dy.sq(),bx,by,
                     first_jets,second_jets,mixed_k,fk)
    return ph,spin,ksq,curv,valid


def extent(xlo,xhi,jlo,jhi,widths=None,center=CENTER):
    widths=WIDTH if widths is None else widths
    z0=(I(xlo,xhi)-I(center[0]))/(I(SCALE[0])*I.exact(widths[0]))
    z1=(I(jlo,jhi)-I(center[1]))/(I(SCALE[1])*I.exact(widths[1]))
    return np.maximum(z0.absmax(),z1.absmax())


def enclose(start=1.,tol=.52,maxdepth=38,batch=40,bank=None,harmonic=None,widths=None,
            *,center=CENTER,ratio=2):
    bank=Bank() if bank is None else bank
    harmonic=N if harmonic is None else harmonic
    params=parameters(bank.bounds)
    queue=[(0,np.array([[-1.,1.,0.,1.]]),bank.net[None])]
    counts=np.zeros(3,dtype=int)
    smallest=np.inf
    worst=0.
    deepest=0
    while queue:
        depth,boxes,nets=queue.pop()
        x0,x1,j0,j1=boxes.T
        active=extent(x0,x1,j0,j1,widths,center)>start
        counts[0]+=np.count_nonzero(~active)
        if not active.any():
            continue
        boxes,nets=boxes[active],nets[active]
        x0,x1,j0,j1=boxes.T
        with np.errstate(all='ignore'):
            raw=bank.fields_at(nets)
            ph,spin,ksq,curv,valid=ratios(raw,I(x0,x1),I(j0,j1),params,ratio=ratio)
            frac=(4*spin+(12*ksq+2*curv)/harmonic)/(harmonic*ph)
            accepted=valid&(frac.hi<tol)
        if accepted.any():
            counts[1]+=np.count_nonzero(accepted)
            smallest=min(smallest,np.min(ph.lo[accepted]))
            worst=max(worst,np.max(frac.hi[accepted]))
            deepest=max(depth,deepest)
        if accepted.all():
            continue
        nets,boxes=nets[~accepted],boxes[~accepted]
        if depth>=maxdepth:
            idx=np.nonzero(~accepted)[0][0]
            endpoint=lambda z: (z.lo[idx],z.hi[idx])
            print("Unresolved exterior box",boxes[0],"P, spin, K0^2, R upper, ratio",
                  *[endpoint(v) for v in (ph,spin,ksq)],curv.hi[idx],frac.hi[idx],flush=True)
            raise RuntimeError("exterior bound not established")
        axis=depth%2
        left,right=half(nets,axis)
        mid=(boxes[:,axis*2]+boxes[:,axis*2+1])*.5
        children=np.concatenate((boxes,boxes))
        children[:len(boxes),axis*2+1]=mid
        children[len(boxes):,axis*2]=mid
        sub=np.concatenate((left,right))
        counts[2]+=len(boxes)
        for at in range(0,len(children),batch):
            queue.append((depth+1,children[at:at+batch],sub[at:at+batch]))
    print("Exterior certificate: inner leaves, exterior leaves, subdivisions, max depth",
          *counts, deepest, flush=True)
    print("Minimum scaled angular square",float(smallest),"maximum relative loss",float(worst),flush=True)
    return smallest,worst


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('--start',type=float,default=1)
    parser.add_argument('--tol',type=float,default=.52)
    parser.add_argument('--depth',type=int,default=38)
    args=parser.parse_args()
    enclose(args.start,args.tol,args.depth)
