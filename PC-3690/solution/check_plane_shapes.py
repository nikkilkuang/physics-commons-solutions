"""Independent closed-cell check of the compact spectra in a least-plane witness."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, floor, gcd
from pathlib import Path

import numpy as np
from flint import arb, arb_poly, ctx
from numba import njit

from ambient import bounds
from check_polar_survey import gamma_value
from plane_angle_check import ProjectedProof
from verify_spectral import A, PI

U = 1 << 30
G = 1 << 11
DENSITY = 1 << 11


def lower_kernel_table(f, rank, radius, cut, taper, den):
    # Each entry bounds the entire closed squared-norm cell, including at a corner of the taper.
    upper = ceil((cut+taper)**rank*den)+1
    start = floor(radius*den)
    y = np.zeros(upper+1, dtype=np.int64)
    deriv = f.dilation(rank).scale(arb(1)/rank)

    def enclosed(row, x):
        a,b = bounds(x)
        x0,x1 = arb(a),arb(b)
        p = row.p(arb_poly([(x0+x1)/2,(x1-x0)/2]))
        e = sum((abs(v) for v in list(p)[1:]), arb(0))
        v = p[0]+arb(0,e.upper())
        for j,k in row.k.items():
            v += k*gamma_value(j,a).union(gamma_value(j,b))
        return v

    for k in range(start,upper):
        q0,q1 = arb(k)/den,arb(k+1)/den
        Q = q0.union(q1)
        t = Q if rank==1 else Q.sqrt()
        mid = (q0+q1)/2
        tm = mid if rank==1 else mid.sqrt()
        x = PI*rank*t
        xm = PI*rank*tm
        raw = enclosed(f,xm)*(-xm).exp()/tm**(rank-1)
        der = enclosed(deriv,x)*(-x).exp()/(Q*t**(rank-1))
        val = raw+arb(0,(abs(der)/(2*den)).upper())
        w = (A(cut+taper)-t)/A(taper)
        low = min(arb(1),max(arb(0),w.lower()))
        high = min(arb(1),max(arb(0),w.upper()))
        y[k] = int((val*low.union(high)*U).lower().floor().unique_fmpz())
    return y


def coefficients(d, q, amin, amax, cv, cp):
    edge = list(combinations(range(d+1),2))
    # Use the last superbase vertex as ground instead of the first one.
    inc = np.eye(d+1,d,dtype=np.int64)
    R = np.stack([inc[i]-inc[j] for i,j in edge])
    forests = [I for I in combinations(range(len(R)),d)
               if abs(round(np.linalg.det(R[list(I)])))==1]
    for I in combinations(range(len(R)),d):
        # Independently check the spanning tree test on its graph.
        connected = {d}
        for _ in range(d):
            for j in I:
                a,b = edge[j]
                if a in connected or b in connected:
                    connected.update((a,b))
        assert (len(connected)==d+1)==(I in forests)
    pair = np.array(list(combinations(range(len(R)),2)),np.int64)
    if d==2:
        normals = np.array([R[i,0]*R[j,1]-R[i,1]*R[j,0] for i,j in pair],np.int64)[:,None]
    else:
        normals = np.cross(R[pair[:,0]],R[pair[:,1]])
    cuts = (np.array([z for z in product((0,1),repeat=d) if any(z)],np.int64)@R.T)**2
    lim = floor((cv+1)/q)
    vectors = [v for v in product(range(-lim,lim+1),repeat=d)
               if any(v) and next(i for i in v if i)>0 and max(0,*v)-min(0,*v)<=lim]
    mv = (np.array(vectors,np.int64)@R.T)**2
    cap = amax**2/(q if d==2 else 3*q*q/4)
    if d==2:
        planes = [(j,) for j in range(1,1+ceil((cp+F(3,5))/amin))]
    else:
        lim = 0
        while (lim+1)**2*amin**2<=3*cap*(cp+F(3,5))**2:
            lim+=1
        # Include also the harmless normals with large coordinate sum.
        planes = [n for n in product(range(-lim,lim+1),repeat=3)
                  if any(n) and next(i for i in n if i)>0]
    mp = (np.array(planes,np.int64)@normals.T)**2
    weights = np.array([sum(i for i in range(1,gcd(*v)+1) if gcd(*v)%i==0) for v in planes],np.int64)
    # gcd(a) is |a|, including in rank two.
    assert all(weights>0)
    perms = [[edge.index(tuple(sorted((p[i],p[j])))) for i,j in edge] for p in permutations(range(d+1))]
    order = [s for s in permutations(range(len(edge))) if not any(tuple(p[t] for t in s)<s for p in perms)]
    small=mp[[max(map(abs,v))==1 and abs(sum(v))<=1 for v in planes]] if d==3 else mp[:0]
    return mv,mp,weights,pair,cuts,np.array(forests,np.int64),np.array(order,np.int64),ceil(cap*G),small


def supports(y):
    # Integer affine minorants of a piecewise-constant lower enclosure.
    slopes = sorted({0}|{sign*a*(1<<b) for a in (1,3) for sign in (-1,1) for b in range(13)})
    slopes = np.array(slopes,np.int64)
    bins = np.arange(len(y),dtype=np.int64)
    v = y[None,:]-slopes[:,None]*(bins[None,:]+(slopes[:,None]>0))*(G*G//DENSITY)
    size = len(y).bit_length()
    table = np.empty((size,len(slopes),len(y)),np.int64)
    table[0]=v
    for j in range(1,size):
        t = 1<<(j-1)
        table[j,:,:-t] = np.minimum(table[j-1,:,:-t],table[j-1,:,t:])
        table[j,:,-t:] = table[j-1,:,-t:]
    return slopes,table


@njit(cache=True)
def tree_value(v,forest):
    val = 0
    for I in forest:
        h=1
        for i in I:
            h*=v[i]
        val+=h
    return val


@njit(cache=True)
def trim_inverse(lo, hi, forest, pairs, normals):
    # For a ternary normal n, C-inverse[n] >= 1. If C(lo)-nn^t is
    # positive definite the entire upper orthant is exterior.
    det=tree_value(lo,forest)
    ddet=np.empty(len(lo),np.int64)
    for j in range(len(lo)):
        lo[j]+=1
        ddet[j]=tree_value(lo,forest)-det
        lo[j]-=1
    for vec in normals:
        base=det
        grad=ddet.copy()
        for k,(a,b) in enumerate(pairs):
            c=G*vec[k]
            base-=c*lo[a]*lo[b]
            grad[a]-=c*lo[b]
            grad[b]-=c*lo[a]
        if base>0:
            return False
        for j in range(len(lo)):
            if grad[j]>0:
                hi[j]=min(hi[j],lo[j]-(base//grad[j]))
    return True


@njit(cache=True)
def exact_support(Ql,Qh,N,tbl,slopes,y):
    unit = G*G//DENSITY
    i=Ql//unit
    if i>=N:
        return 0,0,0
    j=min(N,Qh//unit)
    k=(j-i+1)
    lev=0
    while (1<<(lev+1))<=k:
        lev+=1
    right=j-(1<<lev)+1
    zero=len(slopes)//2
    idx=zero
    if j>i and j<N:
        want=(y[j]-y[i])/((j-i)*unit)
        v=np.searchsorted(slopes,want)
        idx=min(len(slopes)-1,v)
        if idx and abs(slopes[idx-1]-want)<abs(slopes[idx]-want):
            idx-=1
    return (min(tbl[lev,idx,i],tbl[lev,idx,right]),slopes[idx],
            min(tbl[lev,zero,i],tbl[lev,zero,right]))


@njit(cache=True)
def constrained(values, points, cuts, forest, pairs, normals, threshold, dl, dh, target):
    n=points.shape[1]
    rows=np.zeros((2+len(cuts)+len(normals),len(points)),np.int64)
    for i in range(len(points)):
        v=points[i]
        det=tree_value(v,forest)
        rows[0,i]=dl-det
        rows[1,i]=det-dh
        for j in range(len(cuts)):
            w=0
            for a in range(n):
                w+=cuts[j,a]*v[a]
            rows[2+j,i]=threshold[0]-G*w
        for j in range(len(normals)):
            area=0
            for k,(a,b) in enumerate(pairs):
                area+=normals[j,k]*v[a]*v[b]
            rows[2+len(cuts)+j,i]=det-G*area
    # Increase the least vertex value by adding a nonnegative multiple of a
    # constraint which is nonpositive on every feasible point of the box.
    work=values.copy()
    for _ in range(7):
        mn=work.min()
        if mn>target:
            break
        bad=np.argmin(work)
        best=mn;cut=-1;mul=0
        for j in range(len(rows)):
            if rows[j,bad]<=0:
                continue
            # Find a slope by bisection of the lower envelope of affine functions.
            cap=(1<<52)//max(1,np.abs(rows[j]).max())
            u=0;v=int(min(float(cap),131072.*float(work.max()-mn+1)/max(1,np.abs(rows[j]).max())+1.))
            for _it in range(17):
                if v<=u+1:
                    break
                mid=(u+v)//2
                ii=np.argmin(work.astype(np.float64)+(mid/65536.)*rows[j])
                if rows[j,ii]>0:
                    u=mid
                else:
                    v=mid
            h=max(0,min(cap,(u+v)//2))
            low=(work+(h*rows[j])//65536).min()
            if low>best:
                best=low;mul=h;cut=j
        if cut<0:
            break
        work+=(mul*rows[cut])//65536
    return work.min()


@njit(cache=True)
def check_order(order,mv,mp,weights,pair,cuts,forest,cap,cof,threshold,DL,DH,goal,
                slopes,tv,tp,yv,yp,normals,limit):
    n=len(order)
    stack=[(np.zeros(n,np.int64),np.full(n,cap,np.int64))]
    nodes=0
    best=1<<60
    good=0
    while stack:
        lo,hi=stack.pop()
        nodes+=1
        rejected=False
        for _ in range(3):
            for j in range(n-1):
                lo[order[j+1]]=max(lo[order[j+1]],lo[order[j]])
                h=n-1-j
                hi[order[h-1]]=min(hi[order[h-1]],hi[order[h]])
            for row in cuts:
                z=0
                for j in range(n):
                    z+=row[j]*hi[j]
                if z*G<threshold[0]:
                    rejected=True
                    break
                for j in range(n):
                    if row[j]:
                        lo[j]=max(lo[j],threshold[0]//G-z+hi[j])
            low=tree_value(lo,forest)
            high=tree_value(hi,forest)
            if rejected or low>DH or high<DL or (hi<lo).any():
                rejected=True
                break
            for j in range(n):
                a=lo[j];b=hi[j]
                lo[j]=0;hi[j]=0
                l=tree_value(lo,forest);h=tree_value(hi,forest)
                lo[j]=1;hi[j]=1
                dl=max(cof,tree_value(lo,forest)-l)
                dh=tree_value(hi,forest)-h
                lo[j]=max(a,(DL-h)//max(1,dh))
                hi[j]=min(b,-((l-DH)//dl))
                if lo[j]>hi[j]:
                    rejected=True
                    break
            if not rejected and n==6 and not trim_inverse(lo,hi,forest,pair,normals):
                rejected=True
            if rejected:
                break
        if rejected:
            continue
        dt=tree_value(lo,forest)
        pL=np.empty(len(pair),np.int64);pH=pL.copy()
        for j,(a,b) in enumerate(pair):
            pL[j]=lo[a]*lo[b]
            pH[j]=hi[a]*hi[b]
        intercept=0
        direct=0
        linear=np.zeros(n,np.int64);quad=np.zeros(len(pair),np.int64)
        for slot in range(2):
            if slot==0:
                v=mv;low=lo*G;high=hi*G;y=yv;tab=tv;co=linear;floorQ=threshold[0]
            else:
                v=mp;low=pL;high=pH;y=yp;tab=tp;co=quad;floorQ=max(threshold[1],dt//G if n==6 else 0)
            for j in range(len(v)):
                ql=0;qh=0
                for a in range(len(low)):
                    ql+=v[j,a]*low[a]
                    qh+=v[j,a]*high[a]
                if qh<floorQ:
                    rejected=True
                    break
                z,s,t=exact_support(max(ql,floorQ),qh,len(y)-1,tab,slopes,y)
                w=1 if slot==0 else weights[j]
                intercept+=w*z
                direct+=w*t
                for a in range(len(co)):
                    co[a]+=w*s*v[j,a]
            if rejected:
                break
        if rejected:
            continue
        val=direct
        if val<=goal:
            alt=1<<60
            vertices=np.zeros((1<<n,n),np.int64)
            vals=np.zeros(1<<n,np.int64)
            for bits in range(1<<n):
                v=lo.copy()
                z=intercept
                for i in range(n):
                    if bits>>i&1:
                        v[i]=hi[i]
                    z+=G*linear[i]*v[i]
                for k,(a,b) in enumerate(pair):
                    z+=quad[k]*v[a]*v[b]
                vertices[bits]=v
                vals[bits]=z
                alt=min(alt,z)
            if alt<=goal:
                alt=max(alt,constrained(vals,vertices,cuts,forest,pair,normals,threshold,DL,DH,goal))
            val=max(val,alt)
        if val>goal:
            good+=1
            best=min(best,val)
            continue
        if nodes>limit:
            return nodes,good,-1
        k=order[0]
        for j in order[1:]:
            if hi[j]-lo[j]>=hi[k]-lo[k]:
                k=j
        if hi[k]-lo[k]<=1:
            return nodes,good,-2
        mid=(lo[k]+hi[k])//2
        l=lo.copy();l[k]=mid
        h=hi.copy();h[k]=mid
        stack.append((lo.copy(),h));stack.append((l,hi.copy()))
    return nodes,good,best


def audit(task):
    file, rec, dest, limit = task
    mdata=json.loads(file.read_text())
    cert=json.loads(rec.read_text())
    d=cert['dim']
    out=dest/rec.name
    if out.exists() and json.loads(out.read_text()).get('ok'):
        return out.name,'cached'
    ctx.prec=176
    m=ProjectedProof(mdata)
    q,lo,hi,cv,cp=[F(str(mdata[k])) for k in ('q','lo','hi','cutv','cutp')]
    mv,mp,weights,pairs,cuts,forest,orders,cap,small=coefficients(d,q,lo,hi,cv,cp)
    slot=m.o if d==2 else 1-m.o
    yv=lower_kernel_table(m.pure(slot),1,q,cv,F(1),DENSITY)
    yp=lower_kernel_table(m.pure(slot+2),2,lo**2,cp,F(3,5),DENSITY)
    slopes,tv=supports(yv)
    same,tp=supports(yp)
    assert np.array_equal(slopes,same)
    maxsum=(len(mv)+sum(map(int,weights)))*max(int(abs(tv).max()),int(abs(tp).max()))
    var=cap*G*sum(map(int,mv.ravel()))+cap**2*sum(int(w)*sum(map(int,v)) for w,v in zip(weights,mp))
    assert maxsum+var*int(abs(slopes).max())<2**58 and len(forest)*cap**d<2**57
    cof=floor(G**(d-1)*(q if d==2 else 3*q*q/4))
    thresholds=np.array([floor(G**2*q),floor(G**2*lo**2)],np.int64)
    goal=F(cert['goal'])-F(1,1600)
    assert len(forest)*cap**d+G*len(pairs)*4*cap**2<2**57
    rows=[check_order(o,mv,mp,weights,pairs,cuts,forest,cap,cof,thresholds,
                      floor(lo*lo*G**d),ceil(hi*hi*G**d),ceil(goal*U),slopes,tv,tp,yv,yp,small,limit) for o in orders]
    rec=dict(dim=d,goal=str(goal),ok=all(b>=0 for n,g,b in rows),orders=rows,unit=U,
             denominator=DENSITY,source=file.name,grid=G)
    out.write_text(json.dumps(rec)+'\n')
    return out.name,rec['ok'],sum(n for n,g,b in rows),len([1 for n,g,b in rows if b<0])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('files',type=Path,nargs='+')
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--limit',type=int,default=200000)
    p.add_argument('--dimensions',type=int,nargs='+',default=[2,3])
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    tasks=[(f,a.records/(f.stem+'_d'+str(d)+'.json'),a.out,a.limit) for f in a.files for d in a.dimensions]
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(audit,v) for v in tasks]):
            print(t.result(),flush=True)
