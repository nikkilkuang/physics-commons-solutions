"""Population estimate for the unrestricted marked-plane comparison.

The tests in this pilot use binary64. Its resampling estimates are diagnostics.
"""
import argparse
from itertools import combinations,product
import json
from time import perf_counter
import numpy as np
from numba import njit
from scipy.optimize import linprog

from area_affine import packet,weights_table
from flat_support import DATA,REF
from kz_population import AX,FLOOR,TOP,AREA,integer_points,small_interval,jets,support,upper_trace

LOG=np.array([[1,1,0,0],[1,-1,0,0],[0,0,1,0],[0,0,0,1],[-2,0,-1,-1]],float)
TRIADS=np.array([v for v in product((-1,0,1),repeat=3) if next((x for x in v if x),0)==1],np.float64)
BIN=np.array([[1.,0],[0.,1],[1.,-1],[1.,1]])
GUARD=1.e-8


def root():
    rows=[];rhs=[]
    def add(v,t):
        rows.append(v);rhs.append(np.log(t))
    I=np.eye(4)
    add(I[0],AREA);add(-I[0],250/327);add(I[0]+I[1],FLOOR)
    add(-I[1],np.sqrt(3)/2);add(I[2],1);add(I[3]-I[2],.75);add(LOG[4]-I[3],.75)
    # Three-dimensional Hermite and the projected binary bound.
    add(-2*I[0]-3*I[2],.5)
    mat=np.stack(rows);rhs=np.array(rhs)
    box=np.empty((2,14))
    for k in range(4):
        for z,sign in enumerate((1.,-1.)):
            res=linprog(sign*I[k],A_ub=-mat,b_ub=-rhs,bounds=(None,None),method='highs')
            assert res.success
            box[z,k]=res.x[k]-sign*1.e-6
    for j,(i,k) in enumerate(AX):
        box[0,4+j]=0. if k==i+1 else -.5
        box[1,4+j]=.5
    return box,mat,rhs


def root_banks():
    ii,jj=AX.T;raw=np.array(list(product((-1,0,1),repeat=10)),np.int64)
    G=np.tile(2*np.eye(5,dtype=np.int64)[None],(len(raw),1,1))
    G[:,ii,jj]=raw;G[:,jj,ii]=raw
    ok=(np.rint(np.linalg.det(G))==4)&(np.linalg.eigvalsh(G)[:,0]>0)
    P=G[ok]*4.**(-.2);Q=np.linalg.inv(P)
    bank=np.concatenate((np.stack((Q,P),axis=1),np.stack((P,Q),axis=1)))
    return np.ascontiguousarray(bank)


@njit(cache=True)
def geometry(lo,hi,m,r,N,h,B,L,R,w,wh,mat,rhs,vec,contract):
    upper=np.exp(w+wh);lower=np.exp(w-wh)
    if np.any(mat@m[:4]+np.abs(mat)@r[:4]<rhs-GUARD):return 1
    area=np.exp(lo[0]);area2=area*area
    # Reduced pure binary and ternary blocks. Projected ternary norms are at least 1.
    for i in (0,2,3):
        if upper[i]*hi[4+([0,0,7,9][i])]**2+upper[i+1]<lower[i]-GUARD:return 1
    qbv=np.empty(4)
    for j in range(4):
        u,b=BIN[j]
        q=abs(u+N[0,1]*b)+h[0,1]*abs(b)
        qbv[j]=np.exp(hi[1])*q*q+np.exp(-lo[1])*b*b
        if np.exp(hi[0])*qbv[j]<np.exp(lo[0]+lo[1])-GUARD:return 1
    for j in range(len(TRIADS)):
        v=TRIADS[j];vabs=np.abs(v);lq=0.
        for i in range(3):
            v0=0.;er=0.
            for k in range(3):
                v0+=N[2+i,2+k]*v[k];er+=h[2+i,2+k]*vabs[k]
            lq+=upper[2+i]*(abs(v0)+er)**2
        if lq<lower[2]-GUARD:return 1
        d=np.sqrt(np.maximum(0.,1.-qbv*lq/area-GUARD))
        if np.max(d)>.5+GUARD or d[0]+d[1]+max(d[2],d[3])>1+GUARD:return 2
        pp=np.empty(2);rr=np.empty(2)
        for i in range(2):
            pp[i]=0.;rr[i]=0.
            for k in range(3):
                pp[i]+=N[i,k+2]*v[k];rr[i]+=h[i,k+2]*vabs[k]
        for z in range(4):
            if d[z]<=0:continue
            u,b=BIN[z];coef=u+b*N[0,1]
            phi=coef*pp[1]-b*pp[0]
            delta=abs(coef)*rr[1]+abs(b)*(rr[0]+h[0,1]*(abs(pp[1])+rr[1]))
            if abs(phi-np.rint(phi))+delta<d[z]-GUARD:return 2
    # Vector length floors at arbitrary integral rows. Test the dual/primal ceilings
    # when the dual coordinate estimates force every integer coordinate into {-1,0,1}.
    diagmax=np.zeros((2,5));short=np.full(2,100.)
    for du in range(2):
        for k in range(5):
            for i in range(5):
                a=N[i,k] if not du else B[k,i];da=h[i,k] if not du else L[k,i]+R[k,i]
                diagmax[du,k]+=(upper[i] if not du else 1/lower[i])*(abs(a)+da)**2
    for vv in vec:
        a=0.;b=0.;q=0.;s=0.
        for i in range(5):
            u=0.;v=0.;du=0.;dv=0.
            for k in range(5):
                u+=N[i,k]*vv[k];du+=h[i,k]*abs(vv[k])
                v+=B[k,i]*vv[k];dv+=(L[k,i]+R[k,i])*abs(vv[k])
            a+=upper[i]*(abs(u)+du)**2;b+=(abs(v)+dv)**2/lower[i]
            q+=lower[i]*max(0.,abs(u)-du)**2;s+=max(0.,abs(v)-dv)**2/upper[i]
        if a<FLOOR-GUARD or b<FLOOR-GUARD:return 3
        short[0]=min(short[0],q);short[1]=min(short[1],s)
    for side in (0,1):
        if np.max(diagmax[1-side])*TOP>=4-GUARD:short[side]=0.
    if max(short)>TOP+GUARD or short[0]*short[1]>49/25+GUARD:return 3
    return 0


@njit(cache=True)
def compound_bounds(N,H,e):
    C=np.empty((10,10));E=np.empty((10,10));scale=np.empty(10)
    for i in range(10):
        a,b=AX[i];scale[i]=e[a]*e[b]
        for j in range(10):
            c,d=AX[j]
            C[i,j]=N[a,c]*N[b,d]-N[a,d]*N[b,c]
            E[i,j]=abs(N[a,c])*H[b,d]+abs(N[b,d])*H[a,c]+H[a,c]*H[b,d]+abs(N[a,d])*H[b,c]+abs(N[b,c])*H[a,d]+H[a,d]*H[b,c]
    return C,E,scale


@njit(cache=True)
def area_test(N,h,B,L,R,w,wh,V,Va,area):
    for du in (0,1):
        if not du:C,E,e=compound_bounds(N,h,np.exp(w+wh))
        else:C,E,e=compound_bounds(B.T,(L+R).T,np.exp(wh-w))
        for j in range(len(V)):
            v=V[j];cost=0.;central=0.
            for i in range(10):
                a=0.;b=0.
                for k in range(10):
                    a+=C[i,k]*v[k]
                    b+=E[i,k]*Va[j,k]
                cost+=e[i]*(abs(a)+b)**2
                if cost>area+GUARD:break
            if cost<area-GUARD:return True
    return False


@njit(cache=True)
def mid_matrices(boxes):
    a=np.empty((len(boxes),2,5,5))
    for j in range(len(boxes)):
        m,r,N,h,B,L,R,w,wh=small_interval(boxes[j,0],boxes[j,1],LOG)
        e=np.exp(w)
        a[j,0]=N.T@(e.reshape((5,1))*N)
        a[j,1]=B@((1/e).reshape((5,1))*B.T)
    return a


@njit(cache=True)
def filter_boxes(boxes,mat,rhs,vec,base):
    out=np.empty(len(boxes),np.int64)
    for j in range(len(boxes)):
        lo=boxes[j,0];hi=boxes[j,1]
        m,r,N,h,B,L,R,w,wh=small_interval(lo,hi,LOG)
        g=geometry(lo,hi,m,r,N,h,B,L,R,w,wh,mat,rhs,vec,False)
        if not g and area_test(N,h,B,L,R,w,wh,base,np.abs(base),np.exp(2*lo[0])):g=4
        out[j]=g
    return out


@njit(cache=True)
def energy_boxes(boxes,ids,centers,V,Z,W,tab,rev,radius):
    out=np.empty(len(boxes),np.int64)
    for j in range(len(boxes)):
        lo=boxes[j,0];hi=boxes[j,1]
        m,r,N,h,B,L,R,w,wh=small_interval(lo,hi,LOG)
        G,D,E=jets(m,r,N,h,B,L,R,w,wh,LOG)
        cut=0
        for id in ids[j]:
            if upper_trace(centers[id],G,D,E)<10+radius-GUARD:cut=5;break
        if not cut:
            val,T=support(G,V,Z,W,tab,rev)
            if val-upper_trace(T,G,D,E)>REF[1]+GUARD:cut=6
        out[j]=cut
    return out


def run(args):
    rng=np.random.default_rng(args.seed)
    boxes,mat,rhs=root();boxes=boxes[None]
    class Ident:
        def floating_metric(self,point,du):return np.eye(5)
    raw=packet(Ident(),None,args.vector,args.area);V=raw[0][0];Z,W=raw[1]
    base=np.ascontiguousarray(Z[(Z*Z).sum(1)<=args.plane**2].astype(float))
    bank=root_banks();flat=bank.reshape(-1,50).T.copy()
    tab=weights_table();vec=integer_points().astype(float)
    history=[];factor=1.;start=perf_counter()
    weights=np.array([2.3,1.45,1.55,1.5]+[1.4]*10)
    for level in range(args.depth+1):
        rs=filter_boxes(boxes,mat,rhs,vec,base)
        ix=np.flatnonzero(rs==0)
        if len(ix):
            sub=boxes[ix];gs=mid_matrices(sub).reshape(-1,50)
            ids=np.argmin(gs@flat,axis=1).astype(np.int64)[:,None]
            rs[ix]=energy_boxes(sub,ids,bank,V,Z,W,tab,args.rev,args.radius)
        good=np.flatnonzero(rs==0)
        rec=dict(level=level,tests=len(boxes),kept=len(good),factor=factor,estimated_survivors=len(good)*factor,
                 cuts=np.bincount(rs,minlength=7).tolist(),elapsed=perf_counter()-start)
        history.append(rec)
        if level%3==0:print(rec,flush=True)
        if len(good)==0:break
        if len(good)>args.samples:
            factor*=len(good)/args.samples;good=rng.choice(good,args.samples,replace=False)
        bb=boxes[good];s=np.argmax((bb[0,1]-bb[0,0])*weights)
        L=bb.copy();R=bb.copy();x=(L[:,0,s]+R[:,1,s])/2;L[:,1,s]=x;R[:,0,s]=x;boxes=np.concatenate((L,R))
    return dict(params=vars(args),history=history,bank=len(bank),charges=[len(V),len(Z)],area_tests=len(base))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--samples',type=int,default=256);p.add_argument('--depth',type=int,default=80)
    p.add_argument('--seed',type=int,default=369380);p.add_argument('--rev',type=int,default=0)
    p.add_argument('--vector',type=float,default=7.5);p.add_argument('--area',type=float,default=3.15)
    p.add_argument('--plane',type=float,default=2.15);p.add_argument('--radius',type=float,default=17/25)
    args=p.parse_args();z=run(args)
    (DATA/f'plane_population_{args.seed}_{args.rev}_{args.samples}.json').write_text(json.dumps(z,indent=2)+'\n')
