"""Recompute annular certificates with integer Bernstein subdivision and outward scalar arithmetic."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb,ctx
from numba import njit

from ambient import bounds
from check_axis_functional import ins
from geodesic_verify import (aggregate, bern_basis, config, hermite_table, indices, normalized_b,
                             radial_tables, tail_sign)
from verify_spectral import A

SCALE = 2**38


def lower_controls(power,weights):
    deg,polys=bern_basis(power)
    ks=indices(power)
    w=[ins(x) for x in weights]
    support=[sum((c*v for c,v in zip(w,col)),F(0)) for col in zip(*polys)]
    allrows=[support]+[polys[ks.index(k)] for k in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]]
    integers=[[x.numerator*SCALE//x.denominator for x in row] for row in allrows]
    assert max(abs(v) for row in integers for v in row)<2**49
    return np.array(integers,dtype=np.int64).reshape(5,*[k+1 for k in deg])


@njit(cache=True)
def isplit(V,dim):
    left=np.empty_like(V);right=np.empty_like(V);W=V.copy()
    n=V.shape[dim+1]-1
    for j in range(n+1):
        if dim==0:
            left[:,j,:,:]=W[:,0,:,:];right[:,n-j,:,:]=W[:,n-j,:,:]
            for k in range(n-j):W[:,k,:,:]=(W[:,k,:,:]+W[:,k+1,:,:])//2
        if dim==1:
            left[:,:,j,:]=W[:,:,0,:];right[:,:,n-j,:]=W[:,:,n-j,:]
            for k in range(n-j):W[:,:,k,:]=(W[:,:,k,:]+W[:,:,k+1,:])//2
        if dim==2:
            left[:,:,:,j]=W[:,:,:,0];right[:,:,:,n-j]=W[:,:,:,n-j]
            for k in range(n-j):W[:,:,:,k]=(W[:,:,:,k]+W[:,:,:,k+1])//2
    return left,right


@njit(cache=True)
def down(x):
    return np.nextafter(x,-np.inf)


@njit(cache=True)
def up(x):
    return np.nextafter(x,np.inf)


@njit(cache=True)
def product_lower(a,b,l,h):
    if a>=0:
        return down((a if l>=0 else b)*l)
    if b<=0:
        return down((a if h>=0 else b)*h)
    return down(min(a*h,b*l))


@njit(cache=True)
def linear(V,C,rad,subtract):
    # All dyadic controls and their integer error bound are exactly representable.
    ctrl=V.reshape(5,-1)
    low=np.inf
    for i in range(ctrl.shape[1]):
        z=-(ctrl[0,i]+rad)/SCALE if subtract else 0.
        for k in range(4):
            u=ctrl[k+1,i]
            z=down(z+product_lower(C[k,0],C[k,1],u/SCALE,(u+rad)/SCALE))
        low=min(z,low)
    return low


@njit(cache=True)
def at_node(V,lo,hi,level,herm,amin,amax,eps,tab,off,caps,c0,grid,coarse):
    g=(herm.shape[3]-1)//2
    h=lo[0]+hi[0]-1.;t=(lo[1]+hi[1])*.5;w=(lo[2]+hi[2])*.5
    v=t*(1-h*h);s=t*(1-h)-1-h+2*w*(1-t)
    d=np.sqrt(max(0.,s*s+4*v))
    i=max(0,min(2*g-1,round((1+h+(s-d)/2)*g)))
    j=max(i+1,min(2*g,round((1+h+(s+d)/2)*g)))
    k=max(1,min(2*g-1,round((1+h+t*(1-h-2*w))*g)))
    # Only this choice of interpolation sites uses the unvalidated angular midpoint.
    mats=np.empty((2,2,2,4,2))
    for ep in (0,1):
        for typ in (0,1):
            for kind in (0,1):
                a=herm[ep,typ,kind,i,j] if kind==0 else herm[ep,typ,kind,k,k]
                for m in range(4):
                    err=up(up(1+abs(a[m]))*2.**-44)
                    mats[ep,typ,kind,m,0]=down(a[m]-err)
                    mats[ep,typ,kind,m,1]=up(a[m]+err)
    rad=1+4*level
    ls=np.zeros(2);hs=np.zeros(2)
    for typ in (0,1):
        low=np.inf;high=-np.inf
        for ep in (0,1):
            low=min(low,linear(V,mats[ep,typ,0],rad,False))
            high=max(high,-linear(V,-mats[ep,typ,1,:,::-1],rad,False))
        ls[typ]=down(low-eps);hs[typ]=up(high+eps)
    yl=max(amin,ls[0]);yh=min(amax,hs[0])
    dl=max(-yh,ls[1]);dh=min(yh,hs[1])
    if yl>yh or dl>dh:
        return np.inf
    ix=int(round((yl+yh)*.5*grid))
    yc=ix/grid;dc=(dl+dh)*.5
    yy=up(max(abs(yc-yl),abs(yh-yc)))
    dd=up(max(abs(dc-dl),abs(dh-dc)))
    i0=int(np.floor(min(yc,yl)*coarse));i1=int(np.floor(max(yc,yh)*coarse))
    assert 0<=ix-off<len(tab) and 0<=i0-c0<=i1-c0<len(caps)
    C=tab[ix-off]
    A1=down(C[2,0]+product_lower(dc,dc,C[3,0],C[3,1]))
    A2=up(C[2,1]-product_lower(-dc,-dc,C[3,0],C[3,1]))
    a=(A1+A2)*.5;b=(C[1,0]+C[1,1])*.5
    eA=up(max(abs(A1-a),abs(A2-a)));eB=up(max(abs(C[1,0]-b),abs(C[1,1]-b)))
    cost=up(up(yy*eA)+up(dd*eB))
    ca=0.;cb=0.;cd=0.
    for m in range(i0-c0,i1-c0+1):
        ca=max(ca,caps[m,0]);cb=max(cb,caps[m,1]);cd=max(cd,caps[m,2])
    cost=up(cost+up(up(.5*up(yy*yy))*up(ca+up(cb*max(abs(dl),abs(dh))))))
    cost=up(cost+up(up(yy*dd)*cd))
    cost=up(cost+up(up(abs(a)+abs(b))*eps))
    center=down(C[0,0]+product_lower(dc,dc,C[1,0],C[1,1]))
    center=down(down(down(center-cost)-up(a*yc))-up(b*dc))
    bot=np.inf
    for ep in (0,1):
        cc=np.zeros((4,2))
        for typ in (0,1):
            mult=a if typ==0 else b
            B=mats[ep,typ,int(mult<0)]
            for u in range(4):
                cc[u,0]=down(cc[u,0]+down(mult*B[u,int(mult<0)]))
                cc[u,1]=up(cc[u,1]+up(mult*B[u,int(mult>=0)]))
        bot=min(bot,linear(V,cc,rad,True))
    return down(center+bot)


@njit(cache=True)
def visit(V,hs,amin,amax,eps,tab,off,C,c0,grid,coarse,goal,depth):
    stack=[(V,np.zeros(3),np.ones(3),0)]
    m=np.inf
    nodes=0
    while len(stack):
        v,l,h,level=stack.pop();nodes+=1
        z=at_node(v,l,h,level,hs,amin,amax,eps,tab,off,C,c0,grid,coarse)
        if z<goal and level<depth:
            dim=int(np.argmax((h-l)*np.array([1.,.24,.075])))
            a,b=isplit(v,dim);j=(l[dim]+h[dim])/2
            u=h.copy();u[dim]=j
            t=l.copy();t[dim]=j
            stack.append((b,t,h,level+1));stack.append((a,l,u,level+1))
        else:
            m=min(m,z)
            if level==depth:
                goal=min(goal,z)
    return m,nodes


def run(path,grid,coarse,depth,nslices,first=None):
    start=perf_counter();ctx.prec=176
    z=json.loads(path.read_text());base,raw=config(z,path)
    assert z['features']==[list(k) for k in indices(z['power'])]
    old=json.loads(first.read_text()) if first else {}
    if z.get('angular_sos'):
        from geodesic_moments import certified_average
        average,error,proof=certified_average(z,old.get('direction_certificate'))
    else:
        average,error=aggregate(z)
    r,h=[A(ins(v)) for v in z['annulus']];total=base+average
    assert 0<=r<=h and nslices>0 and 0<depth<=40 and coarse>=16 and coarse<=grid
    assert grid&(grid-1)==0 and coarse&(coarse-1)==0
    results=[];tails=[]
    qlimit=(arb(69 if z['objective']=='E3' else 71)/64 if z['sense']=='zero'
            else arb(74 if z['objective']=='E3' else 75)/64)
    for s in range(4):
        p=1+s//2
        side=s%2 ^ z['reverse']
        bp=(arb(p*(5-p))/5).sqrt()
        f,g=raw[s]
        q=A(ins(z['floors'][s%2]))
        assert q<=qlimit
        floor=q if p==1 else max(arb(0) if z['sense']=='zero' else arb(513)/512,arb(3).sqrt()*q/2)**2
        ids=[idx for idx,v in enumerate(z['shells']) if v[0]==s]
        from angular_spectrum import slot_domain,change_support
        lim=slot_domain(z,s)
        last=normalized_b(z['chart'],side,p,len(ids))[0]
        from certify import PI
        tails.append(tail_sign(f,g,bp,max(floor,(last*(lim[0]*h*bp).exp()).lower()).root(p)*p*PI,lim))
        limits=bounds((lim[0]*bp*h).exp())[0],bounds((lim[1]*bp*h).exp())[1]
        groups=[]
        for i in range(nslices):
            x=(r+(h-r)*i/nslices)*bp;y=(r+(h-r)*(i+1)/nslices)*bp
            groups.append((hermite_table([x,y],lim),bounds((y-x)**2*y.exp()/8)[1]))
        for j,idx in enumerate(ids):
            b,N=normalized_b(z['chart'],side,p,j)
            assert z['shells'][idx][2]==N and abs(b-arb(z['shells'][idx][1]))<arb('1e-8')
            V=lower_controls(z['power'],change_support(z['power'],z['support'][idx],lim))
            assert max(V.shape[1:])<=5
            tab,off,C,c0=radial_tables(f,g,b,bp,N,p,*limits,grid,coarse)
            goal=old['shells'][idx][2]-.000001 if old else -.00002
            least=np.inf;nodes=0
            for hg,eps in groups:
                low,n=visit(V,hg,max(limits[0],bounds(floor/b)[0]),limits[1],eps,tab,off,C,c0,
                            grid,coarse,goal,depth)
                least=min(least,low);nodes+=n
            # An entirely impossible first shell would exclude this annulus outright.
            assert np.isfinite(least)
            results.append([s,j,least,nodes]);total+=arb(least)
        print('slot',s,'total',bounds(total)[0],flush=True)
    out=dict(source=path.name,annulus=z['annulus'],lower=bounds(total)[0],nodes=sum(v[-1] for v in results),
             grid=grid,coarse=coarse,slices=nslices,depth=depth,shells=results,tails=tails,
             mean=bounds(average)[0],residual=bounds(error)[1],seconds=perf_counter()-start)
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('record',type=Path);p.add_argument('--grid',type=int,default=1024)
    p.add_argument('--coarse',type=int,default=256);p.add_argument('--depth',type=int,default=21)
    p.add_argument('--slices',type=int,default=6);p.add_argument('--first',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args();rec=run(a.record,a.grid,a.coarse,a.depth,a.slices,a.first)
    if a.out:a.out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    print(rec['lower'],rec['nodes'],rec['seconds'],flush=True)
