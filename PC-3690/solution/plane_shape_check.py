"""Integer box cover of the binary and ternary pure spectra of a shortest plane."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import ceil, floor, gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx
from numba import njit

from ambient import bounds
from plane_angle_check import ProjectedProof, A, PI
from plane_minimum import divisor_sum

GRID=1<<12
SCALE=1<<10
VALUE=SCALE*GRID**2


def graph(d):
    edges=list(combinations(range(d+1),2))
    rays=[]
    for i,j in edges:
        z=np.zeros(d,dtype=np.int64);z[j-1]=1
        if i: z[i-1]=-1
        rays.append(z)
    R=np.array(rays)
    forests=[]
    for f in combinations(range(len(edges)),d):
        T=R[list(f)].tolist()
        if d==2:
            det=T[0][0]*T[1][1]-T[0][1]*T[1][0]
        else:
            a,b,c=T
            det=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
        if det:
            assert abs(det)==1
            forests.append(f)
    pairs=np.array(list(combinations(range(len(edges)),2)),int)
    if d==2:
        normals=np.array([[int(R[i,0]*R[j,1]-R[i,1]*R[j,0])] for i,j in pairs])
    else:
        normals=np.cross(R[pairs[:,0]],R[pairs[:,1]])
    cuts=np.array([[int(t) for t in z] for z in product((0,1),repeat=d) if any(z)])@R.T
    return R,pairs,normals,np.array(forests),cuts**2


def orders(d):
    edge=list(combinations(range(d+1),2))
    A=[tuple(edge.index(tuple(sorted((p[i],p[j])))) for i,j in edge) for p in permutations(range(d+1))]
    for seq in permutations(range(len(edge))):
        if min(tuple(av[i] for i in seq) for av in A)==seq:
            yield np.array(seq,int)


def primitive_positive(z):
    return any(z) and next(i for i in z if i)>0


def spectra(d,q,upper,lower,cutv,cutp):
    R,pp,N,forests,cuts=graph(d)
    lim=floor((cutv+1)/q)
    vectors=[z for z in product(range(-lim,lim+1),repeat=d)
             if primitive_positive(z) and max(0,*z)-min(0,*z)<=lim]
    vcs=(np.array(vectors,dtype=np.int64)@R.T)**2
    if d==2:
        k=ceil((cutp+F(3,5))/lower)
        planes=np.arange(1,k+1,dtype=np.int64)[:,None]
    else:
        # For all three coordinates and their negative sum, use the maximum graph degree.
        area=cutp+F(3,5)
        cap=4*upper**2/(3*q**2)
        k=0
        while (k+1)**2*lower**2<=3*cap*area**2:
            k+=1
        planes=np.array([z for z in product(range(-k,k+1),repeat=d)
                         if primitive_positive(z) and abs(sum(z))<=k],dtype=np.int64)
    coeff=(planes@N.T)**2
    counts=np.array([divisor_sum(gcd(*map(abs,z))) for z in planes],dtype=np.int64)
    return vcs,coeff,counts,pp,forests,cuts


def tabulate(model,s,den):
    p=1+s//2
    fun=model.pure(s)
    cut=model.cut[p-1];taper=A(F(1) if p==1 else F(3,5))
    hi=int(((cut+taper)**p*den).upper().ceil().unique_fmpz())+1
    low=int(((model.q if p==1 else model.lo**2)*den).lower().floor().unique_fmpz())
    # Lower piecewise-linear interpolation. At a taper breakpoint a direct
    # cell lower bound is used for both endpoints of that one cell.
    dif=fun.dilation(p).scale(A(F(1,p)))
    sec=dif.dilation(p).scale(A(F(1,p))).plus(dif.scale(-1))
    y=np.zeros(hi+1,np.int64)
    loss=np.zeros(hi+1,np.int64)
    caps=np.full(hi+1,1<<60,np.int64)
    for i in range(low,hi+1):
        Q=arb(i)/den
        t=Q if p==1 else Q.sqrt()
        x=p*PI*t
        chord=fun.range(*bounds(x))*(-x).exp()/t**(p-1)
        w=(cut+taper-t)/taper
        wl=max(arb(0),min(arb(1),w.lower()));wh=min(arb(1),max(arb(0),w.upper()))
        y[i]=int((chord*wl.union(wh)*VALUE).lower().floor().unique_fmpz())
        if i==hi or Q>=(cut+taper)**p:
            continue
        Q=Q.union(arb(i+1)/den)
        t=Q if p==1 else Q.sqrt()
        x=p*PI*t;weight=(-x).exp()/t**(p-1)
        limits=bounds(x)
        if t.contains(cut) or t.contains(cut+taper):
            val=fun.range(*limits)*weight
            u=(cut+taper-t)/taper
            wl=max(arb(0),min(arb(1),u.lower()));wh=min(arb(1),max(arb(0),u.upper()))
            cap=int((val*wl.union(wh)*VALUE).lower().floor().unique_fmpz())
            caps[i]=min(cap,caps[i]);caps[i+1]=min(cap,caps[i+1])
        else:
            w=arb(1) if t<cut else (cut+taper-t)/taper
            curve=w*sec.range(*limits)
            if t>cut:
                curve+=t/(p*taper)*(-2*dif.range(*limits)+A(F(p-1,p))*fun.range(*limits))
            error=abs(weight*curve/Q**2)*VALUE/(8*den**2)
            n=int(error.upper().ceil().unique_fmpz())
            loss[i]=max(loss[i],n);loss[i+1]=max(loss[i+1],n)
    return np.minimum(y-loss,caps)


def table_group(model,d,den):
    slot=model.o if d==2 else 1-model.o
    data=[tabulate(model,slot,den),tabulate(model,slot+2,den)]
    slopes={0}
    for i in range(15):
        for j in (2,3):
            slopes.update([j*(1<<i),-j*(1<<i)])
    slopes=np.array(sorted(slopes),np.int64)
    count=max(len(z) for z in data)
    levels=count.bit_length()
    records=np.zeros((2,len(slopes),levels,count+1),dtype=np.int64)
    fg=np.zeros((2,count+1),np.int64)
    bins=np.arange(count+1,dtype=np.int64)
    for k,y in enumerate(data):
        fg[k,:len(y)]=y
        r=records[k]
        for j,s in enumerate(slopes):
            # An adverse bin endpoint gives a lower intercept on the whole bin.
            r[j,0]=fg[k]-s*(GRID*GRID//den)*bins
        for i in range(1,levels):
            jump=1<<(i-1)
            r[:,i,:-jump]=np.minimum(r[:,i-1,:-jump],r[:,i-1,jump:])
            r[:,i,-jump:]=r[:,i-1,-jump:]
    assert max(abs(int(records.min())),abs(int(records.max())))<1<<58
    log=np.zeros(count+2,np.int64)
    for i in range(1,len(log)):log[i]=i.bit_length()-1
    return slopes,records,fg,np.array(list(map(len,data)),np.int64)-1,log


@njit(cache=True)
def idot(a,b):
    v=0
    for i in range(len(a)):
        v+=a[i]*b[i]
    return v


@njit(cache=True)
def determinant(lo,forest):
    s=0
    for idx in forest:
        prod=1
        for j in idx:
            prod*=lo[j]
        s+=prod
    return s


@njit(cache=True)
def trim(lo,hi,order,cuts,tree,dtlo,dthi,cap,cutfloor):
    for _ in range(3):
        for k in range(1,len(order)):
            u,v=order[k-1],order[k]
            lo[v]=max(lo[v],lo[u])
        for k in range(len(order)-1,0,-1):
            u,v=order[k-1],order[k]
            hi[u]=min(hi[u],hi[v])
        for cut in cuts:
            bound=idot(cut,hi)
            if bound<cutfloor:
                return False
            for k in range(len(lo)):
                if cut[k]:
                    lo[k]=max(lo[k],cutfloor-bound+hi[k])
        if (lo>hi).any():
            return False
        low=determinant(lo,tree);high=determinant(hi,tree)
        if low>dthi or high<dtlo:
            return False
        for k in range(len(lo)):
            x,y=lo[k],hi[k]
            lo[k]=0;hi[k]=0
            bl=determinant(lo,tree);bh=determinant(hi,tree)
            lo[k]=1;hi[k]=1
            dl=determinant(lo,tree)-bl;dh=determinant(hi,tree)-bh
            # The cofactor is also bounded below by the contracted min-cut.
            dl=max(dl,cap)
            if bl>dthi or (not dh and dtlo>bh):
                return False
            lo[k]=max(x,(dtlo-bh)//dh if dh else 0)
            hi[k]=min(y,(dthi-bl+dl-1)//dl)
            if lo[k]>hi[k]:
                return False
    return True


@njit(cache=True)
def support(Q0,Q1,dt,k,den,fg,lengths,slopes,records,log,iz):
    # Q0 and Q1 use the common squared-norm denominator GRID squared.
    q0=max(Q0,dt)
    assert Q1>=q0
    d=GRID*GRID//den
    ix0=q0//d;ix1=Q1//d;N=lengths[k]
    if ix0>=N:
        return 0,0,0
    j=iz
    if ix1<N and ix1>ix0:
        slope=(fg[k,ix1]-fg[k,ix0])*den/(float(ix1-ix0)*GRID*GRID)
        loc=np.searchsorted(slopes,slope)
        if loc<=0:j=0
        elif loc>=len(slopes):j=len(slopes)-1
        else:j=loc if abs(slopes[loc]-slope)<abs(slopes[loc-1]-slope) else loc-1
    ix1=min(N,ix1+1)
    lg=log[ix1-ix0+1];end=ix1-(1<<lg)+1
    v=min(records[k,j,lg,ix0],records[k,j,lg,end])
    plain=min(records[k,iz,lg,ix0],records[k,iz,lg,end])
    return v,slopes[j],plain


@njit(cache=True)
def conditional(vertices,values,pairs,tree,cuts,dtlo,dthi,cutfloor,goal,norms):
    count,n=vertices.shape
    mult=GRID**(tree.shape[1]-1)
    fields=np.empty((2+len(cuts)+len(norms),count),np.int64)
    for i in range(count):
        v=vertices[i]
        D=determinant(v,tree)
        fields[0,i]=dtlo-D
        fields[1,i]=D-dthi
        for j in range(len(cuts)):
            fields[2+j,i]=(cutfloor-idot(cuts[j],v))*mult
        for j in range(len(norms)):
            area=0
            for k,(a,b) in enumerate(pairs):
                area+=norms[j,k]*v[a]*v[b]
            fields[2+len(cuts)+j,i]=D-GRID*area
    # Coordinate maximization selects unsigned multipliers for exact multilinear cuts.
    idx=np.array([j for j in range(len(fields)) if fields[j].max()>0])
    proposals=np.zeros(len(idx))
    base=values.astype(np.float64);span=max(1.,float(values.max()-values.min()))
    for it in range(3):
        for jj in range(len(idx)):
            row=fields[idx[jj]]
            trial=base-proposals[jj]*row
            slope=row[np.argmin(trial)]
            if slope<=0:
                proposals[jj]=0.;base=trial;continue
            amplitude=max(1.,float(np.abs(row).max()))
            low=0.;high=16*span/amplitude
            if row[np.argmin(trial+row*high)]>0:
                low=high
            else:
                for _ in range(12):
                    b=(low+high)/2
                    if row[np.argmin(trial+row*b)]>0:low=b
                    else:high=b
            proposals[jj]=low;base=trial+low*row
        if base.min()>goal+4096:
            break
    certified=values.copy()
    for jj in range(len(idx)):
        row=fields[idx[jj]];mx=max(1,np.abs(row).max())
        h=min((1<<55)//mx,int(min(float(1<<49),max(0.,proposals[jj]*1024))))
        for i in range(len(certified)):
            certified[i]+=(h*row[i])//1024
    return certified.min()


@njit(cache=True)
def bound_box(lo,hi,vcs,pcs,weights,pairs,threshold,den,fg,lengths,slopes,records,log,selection,tree,cuts,dtlo,dthi,cutfloor,goal,norms):
    n=len(lo)
    b1=np.zeros(n,np.int64);b2=np.zeros(len(pairs),np.int64)
    p0=np.array([lo[i]*lo[j] for i,j in pairs]);p1=np.array([hi[i]*hi[j] for i,j in pairs])
    base=0;plain=0;iz=len(slopes)//2
    for k,(v,bot,top) in enumerate(((vcs,lo*GRID,hi*GRID),(pcs,p0,p1))):
        for j in range(len(v)):
            if selection[k,j]==0:
                continue
            q0=idot(v[j],bot);q1=idot(v[j],top)
            if q1<threshold[k]:
                return 1<<60,1
            c,b,y=support(q0,q1,threshold[k],k,den,fg,lengths,slopes,records,log,iz)
            w=1 if k==0 else weights[j]
            base+=w*c;plain+=w*y
            if b:
                if k==0:
                    for i in range(n):b1[i]+=w*b*v[j,i]
                else:
                    for i in range(len(pairs)):b2[i]+=w*b*v[j,i]
    if plain>goal:
        return plain,0
    low=(1<<61)
    vertices=np.empty((1<<n,n),np.int64)
    values=np.empty(1<<n,np.int64)
    for mask in range(1<<n):
        v=lo.copy()
        for j in range(n):
            if mask>>j&1:
                v[j]=hi[j]
        z=base+GRID*idot(b1,v)
        for k,(i,j) in enumerate(pairs):
            z+=b2[k]*v[i]*v[j]
        low=min(low,z)
        vertices[mask]=v
        values[mask]=z
    if low<=goal:
        low=max(low,conditional(vertices,values,pairs,tree,cuts,dtlo,dthi,cutfloor,goal,norms))
    return max(low,plain),0


@njit(cache=True)
def cover(order,upper,cuts,tree,dtlo,dthi,cap,cutfloor,vcs,pcs,weights,pairs,threshold,
          den,fg,lengths,slopes,records,log,goal,census_limit,norms):
    n=len(order)
    stack=[(np.zeros(n,np.int64),np.full(n,upper,np.int64),0)]
    nodes=0;exterior=0;energy=0;depth=0;least=(1<<60)
    while stack:
        lo,hi,d=stack.pop()
        nodes+=1;depth=max(depth,d)
        if not trim(lo,hi,order,cuts,tree,dtlo,dthi,cap,cutfloor):
            exterior+=1;continue
        t=threshold.copy()
        if n==6:
            # The covolume of this ternary annihilator is the marked area A.
            t[1]=max(t[1],determinant(lo,tree)//GRID)
        selection=np.ones((2,max(len(vcs),len(pcs))),np.uint8)
        low,ext=bound_box(lo,hi,vcs,pcs,weights,pairs,t,den,fg,lengths,slopes,records,log,selection,
                          tree,cuts,dtlo,dthi,cutfloor,goal,norms)
        if ext:
            exterior+=1;continue
        if low>goal:
            energy+=1;least=min(low,least);continue
        k=np.argmax(hi-lo)
        if hi[k]-lo[k]<=1 or nodes>=census_limit:
            return nodes,exterior,energy,least,depth,lo,hi,low
        mid=(lo[k]+hi[k])//2
        v=lo.copy();v[k]=mid
        w=hi.copy();w[k]=mid
        stack.append((v,hi.copy(),d+1));stack.append((lo.copy(),w,d+1))
    return nodes,exterior,energy,least,depth,np.empty(0,np.int64),np.empty(0,np.int64),least


def apply(z,d,goal,den,limit,orders_used=None):
    ctx.prec=160
    m=ProjectedProof(z)
    assert GRID**2%den==0
    lo,hi,q,cutv,cutp=[F(str(z[k])) for k in ['lo','hi','q','cutv','cutp']]
    assert q>1 and hi>=lo>0 and d in (2,3)
    rays,planes,wt,pairs,forest,cuts=spectra(d,q,hi,lo,cutv,cutp)
    upper=ceil(GRID*(hi**2/q if d==2 else 4*hi**2/(3*q**2)))
    contraction=q if d==2 else 3*q*q/4
    cap=floor(contraction*GRID**(d-1))
    t=np.array([floor(q*GRID**2),floor(lo**2*GRID**2)],np.int64)
    slopes,records,fg,lens,log=table_group(m,d,den)
    # Uniform pre-operation bounds for every signed 64-bit support and volume sum.
    intcap=int(abs(records).max())*(len(rays)+sum(map(int,wt)))
    intcap+=int(abs(slopes).max())*(GRID*upper*sum(int(x) for x in rays.ravel())
                                  +upper**2*sum(int(w)*sum(map(int,row)) for w,row in zip(wt,planes)))
    assert intcap<1<<60 and len(forest)*upper**d<1<<58,(intcap,upper)
    _,_,normal_axes,_,_=graph(d)
    trial_normals=[v for v in product((-1,0,1),repeat=d) if primitive_positive(v) and abs(sum(v))<=1]
    norms=((np.array(trial_normals,np.int64)@normal_axes.T)**2 if d==3
           else np.empty((0,len(pairs)),np.int64))
    rows=[]
    for i,order in enumerate(orders(d)):
        if orders_used is not None and i not in orders_used:
            continue
        n,e,v,minv,dep,a,b,last=cover(order,upper,cuts,forest,floor(lo**2*GRID**d),ceil(hi**2*GRID**d),
                                      cap,floor(q*GRID),rays,planes,wt,pairs,t,den,fg,lens,slopes,records,log,
                                      ceil(goal*VALUE),limit,norms)
        row=dict(index=i,nodes=n,geometry=e,values=v,lower=minv/VALUE if v else None,depth=dep)
        if len(a):row.update(open=[a.tolist(),b.tolist()],failed=last/VALUE)
        rows.append(row)
        print(row,flush=True)
    return dict(version=2,dim=d,goal=str(goal),unit=VALUE,gram_unit=GRID,table_grid=den,volume_guard=intcap,
                norm_counts=[len(rays),len(planes)],orders=rows)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path);ap.add_argument('dim',type=int);ap.add_argument('--goal',type=F)
    ap.add_argument('--subtract',type=F,default=F(1,20));ap.add_argument('--den',type=int,default=512)
    ap.add_argument('--cap',type=int,default=600000);ap.add_argument('--orders',type=int,nargs='+')
    ap.add_argument('--out',type=Path)
    a=ap.parse_args();tic=perf_counter();z=json.loads(a.file.read_text())
    goal=a.goal if a.goal is not None else F(str(z['parts'][a.dim-2]))-a.subtract
    res=apply(z,a.dim,goal,a.den,a.cap,a.orders)
    res['source']=a.file.name;res['seconds']=perf_counter()-tic
    if a.out:
        a.out.write_text(json.dumps(res)+'\n')
    print(res['source'],res['dim'],sum(r['nodes'] for r in res['orders']),res['seconds'])
