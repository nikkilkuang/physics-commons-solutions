"""Enclose both fixed-space gradients on a three-parameter box by Chebyshev interpolation."""
from functools import lru_cache
from itertools import permutations,product
import json
from math import factorial,frexp,ldexp

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from binary_derivatives import BinaryJets,frac
from binary_fast import midrad,short_pool,short_box
from binary_interpolation import basis_packet,node_axis
from binary_model import bernstein,derivative_sizes,kernel_mass
from binary_support import Chart,poly_out,bernstein as shear_powers
from certify import PI,X4,X5
from critical_flat_cover import allrows,domain
from flat_derivatives import Derivatives,get_scales
from flat_support import DATA,Flat,outside_poly
from flat_short import pool as flat_pool,test as flat_short
from kernel_table import FIRST,PARTS,FILE
from lines import ball

NAMES=('E3','Wilson')

@lru_cache(1)
def kernel_data():
    ctx_table=np.load(FILE,mmap_mode='r')
    kinds=[[1,2,3],[1,2,0],[4],[5]]
    weights=np.zeros((2,4,3,2))
    for s in range(4):
        for j,k in enumerate(kinds[s]):
            z=(arb(([1,-.25,0] if s==0 else [-.25,1,0])[j]) if s<2 else arb(1))/(X4*X5)
            w=arb(5).zeta()*(z*PI/15+(1/X5 if s<2 and j==2 else 0))
            weights[0,s,j]=bounds(z) if z else (0,0)
            weights[1,s,j]=bounds(w) if w else (0,0)
    # For each radial cell, store a signed polynomial for the full first derivative
    # of the physical kernel, plus a uniform error and a bound on its slope.
    n=len(ctx_table)
    tab=np.zeros((4,2,n,8))
    step=np.repeat(2.**np.arange(FIRST,FIRST+n//PARTS)/PARTS,PARTS)
    for s in range(4):
        for o in range(2):
            err=np.zeros(n);mass=np.zeros(n);slope=np.zeros(n)
            for d in range(6):
                lower=np.zeros(n);higher=np.zeros(n)
                for j,k in enumerate(kinds[s]):
                    x,y=weights[o,s,j];u,v=ctx_table[:,k,d+1].T
                    ends=[x*u,x*v,y*u,y*v]
                    lower=np.nextafter(lower+np.nextafter(np.min(ends,axis=0),-np.inf),-np.inf)
                    higher=np.nextafter(higher+np.nextafter(np.max(ends,axis=0),np.inf),np.inf)
                c=(lower+higher)/(2*factorial(d))
                rad=(higher-lower)/factorial(d)+np.abs(c)*2.**-45+2.**-850
                tab[s,o,:,d]=(-1 if d%2==0 else 1)*c
                err+=rad*step**d;mass+=np.abs(c)*step**d
            for j,k in enumerate(kinds[s]):
                w=max(abs(weights[o,s,j]))
                err+=w*ctx_table[:,k,7,1]*step**6/720
                slope+=w*ctx_table[:,k,2,1]
            tab[s,o,:,6]=(err+mass*2.**-44)*(1+2.**-42)+2.**-800
            tab[s,o,:,7]=slope*(1+2.**-44)+2.**-800
    return ctx_table,kinds,weights,tab

class Space:
    def __init__(self,mode,i,j=0,floor=.875):
        self.mode=mode;self.id=i;self.chart=j;self.floor=floor
        if mode=='flat':
            assert j==0
            self.c=Flat(allrows()[i]);self.g=Derivatives(self.c)
            self.box,l,h,self.normals,self.rhs=domain(self.c,floor);self.dependent=(l,h)
            self.pool=flat_pool(self.c,self.box)
        else:
            tables=json.loads((DATA/'critical_binary_factors.json').read_text())
            maps=json.loads((DATA/'critical_binary_maps.json').read_text())
            self.c=Chart(tables[i],j,local_systole=floor)
            self.box=self.c.box.copy()
            d=maps[i][j];assert d['rep']==j
            if d['reflection']:self.box[0,2]=0.
            self.bs=[BinaryJets(self.c),BinaryJets(self.c)]
            self.bs[1].kinds=np.array([[1,2,3],[1,2,0],[4,-1,-1],[5,-1,-1]])
            self.bs[1].weights=kernel_data()[2][1].copy()
            self.pool=short_pool(self.c) if np.all(self.box[0]<=self.box[1]) else None
        self.name=self.c.id if mode=='flat' else self.c.name

    def geometry(self,lo,hi):
        if np.any(lo>hi):return ['empty']
        if self.mode=='flat':
            z=self.c.lam[-1]
            ll=sum(frac(t)*arb(b) for t,b in zip(z,hi))
            hh=sum(frac(t)*arb(b) for t,b in zip(z,lo))
            l,h=self.dependent
            if hh<l or ll>h:return ['pure']
            k=outside_poly(self.normals,self.rhs,lo,hi)
            if k<0:
                z=flat_short(self.c,self.pool,lo,hi,self.floor)
                if z is not None:return ['short',*z]
        else:
            k=poly_out(self.c,lo,hi)
            if k<0:
                z=short_box(self.c,self.pool,lo,hi,self.floor)
                if z is not None:return ['short',*z]
        if k>=0:return ['linear',int(k)]
        return None

    def packet(self,lo,hi,vc,rc):
        if self.mode=='flat':return self.g.packet(lo,hi,vc,rc)
        master=self.bs[0].make(lo,hi,vc,rc,True)
        data,err=self.bs[0].select(master,lo,hi,vc,rc)
        fac=arb(5).zeta()*(PI/15+4*X4/5)
        return data,np.array([err,[bounds(fac*arb(e))[1] for e in err]])

    def eval(self,pack,lo,hi,order):
        if self.mode=='flat':return self.g.eval(pack,lo,hi,order)
        return np.array([g.eval((pack[0],pack[1][o]),lo,hi,order) for o,g in enumerate(self.bs)])

    def small(self,lo,hi,vc,rc,small_v,small_r):
        data,err=self.packet(lo,hi,vc,rc)
        err=err[:,0].copy();group=[]
        T,kinds,W,_=kernel_data()
        kappa=arb(1) if self.mode=='flat' else max(arb(1),((arb(hi[0])-arb(lo[1]))/2).exp().upper())
        for s,row in enumerate(data):
            a,b,w=row[:3];p=s//2+1
            if self.mode=='flat':
                sc=get_scales(self.c,s,lo,hi)
                floor=np.zeros(len(w))
                for c,v in enumerate(sc[:,0]):
                    floor=np.nextafter(floor+np.nextafter(a[:,c]*v,-np.inf),-np.inf)
                pos=np.arange(a.shape[1])
            else:
                pos,floor=row[3:]
                # Each log-sector polynomial is the norm squared of a
                # projected exterior component. Bound its shear minimum first.
                factors=shear_powers(lo[2],hi[2])
                scal=self.bs[0].lin[s]
                interval_floor=np.zeros(len(w))
                for sector in np.unique(pos[:,0]):
                    use=pos[:,0]==sector
                    low=a[:,use];high=b[:,use]
                    f=factors[:,pos[use,1]]
                    fm,fe=midrad(f[...,0],f[...,1])
                    am,ae=midrad(low,high)
                    ordinate=am@fm.T
                    er=(np.abs(am)@(fe+2.**-45*np.abs(fm)).T+
                        ae@(np.abs(fm)+fe).T)*(1+2.**-43)+2.**-800
                    v=np.maximum(0.,np.nextafter(ordinate-er,-np.inf).min(axis=1))
                    ls=[(1-2*(s%2))*frac(t) for t in scal[sector]]
                    ef=sum(t*(arb(l).union(arb(h))) for t,l,h in zip(ls,lo,hi)).exp()
                    interval_floor=np.nextafter(interval_floor+np.nextafter(v*bounds(ef)[0],-np.inf),-np.inf)
                floor=np.maximum(floor,interval_floor)
            use=floor<=(small_v if p==1 else small_r**2)
            assert np.all(floor>0)
            if not use.all():
                # In the rational flats all active log-exponents have absolute value <=2.
                f=floor[~use];ww=w[~use];ki=np.array(kinds[s],np.int64)
                for o in range(2):
                    z=kernel_mass(T,ki,W[o,s],ww,f,1.)
                    err[o]=bounds(arb(err[o])+2*p*kappa*arb(z))[1]
            group.append((a[use],b[use],w[use],pos,floor[use]))
        return group,err

    def factors(self,s,pos,axes):
        # Each monomial and each of its coordinate derivatives is separable.
        # Compute the one-dimensional balls in Arb, followed by directed
        # tensor products on the exact interpolation nodes.
        shape=tuple(map(len,axes))+(len(pos),4,2)
        res=np.empty(shape)
        def times(a,b):
            p=[a[...,i]*b[...,j] for i in (0,1) for j in (0,1)]
            return np.stack([np.nextafter(np.minimum.reduce(p),-np.inf),
                             np.nextafter(np.maximum.reduce(p),np.inf)],axis=-1)
        for h,c in enumerate(pos):
            if self.mode=='flat':
                lam=[frac(v) for v in self.c.slopes[s][c]]
                ex=[[(t*v).exp() for v in ax] for t,ax in zip(lam,axes)]
                third=[t*lam[2] for t in ex[2]]
            else:
                sec,power=c
                lam=[frac(v)*(1-2*(s%2)) for v in self.bs[0].lin[s][sec]]
                ex=[[(t*v).exp() for v in ax] for t,ax in zip(lam,axes[:2])]
                power=int(power)
                def integer_power(x,n):
                    v=x**n
                    if v.is_finite():return v
                    t=arb(1)
                    for _ in range(n):t*=x
                    return t
                ex.append([integer_power(v,power) for v in axes[2]])
                third=[power*integer_power(v,power-1) if power else arb(0) for v in axes[2]]
            a,b,z=[np.array([bounds(v) for v in row]) for row in ex]
            xy=times(a[:,None,:],b[None,:,:])[:,:,None,:]
            f=times(xy,z[None,None,:,:])
            res[:,:,:,h,0,:]=f
            for j in (0,1):res[:,:,:,h,1+j,:]=times(f,np.array(bounds(lam[j])))
            der=np.array([bounds(v) for v in third])
            res[:,:,:,h,3,:]=times(xy,der[None,None,:,:])
        res=res.reshape(-1,len(pos),4,2)
        return midrad(res[...,0],res[...,1])

    def complex_bound(self,data,lo,hi,j,R,o):
        if self.mode=='binary':
            return derivative_sizes(self.bs[o],(data,[0,0]),lo,hi,j,R,True)
        T,kinds,W,_=kernel_data();z=[arb(0) for _ in range(3)]
        for s,(_,_,w,pos,floor) in enumerate(data):
            slopes=self.c.slopes[s]
            # Removing identically zero columns only tightens this bound.
            e=max(abs(frac(a[j])).upper() for a in slopes)
            theta=e*R
            assert theta<PI/2
            parts=8
            b=min(((-theta*(h+1)/parts).exp()*(theta*(1-(arb(h)/parts)**2).sqrt()).cos()).lower() for h in range(parts))
            mass=kernel_mass(T,np.array(kinds[s]),W[o,s],w,floor,bounds(b)[0])
            for v in range(3):
                maxs=max(abs(frac(a[v])).upper() for a in slopes)
                z[v]+=arb(mass)*maxs*theta.exp()
        return z

@njit(cache=True)
def radial_index(q):
    m,e=frexp(q)
    j=int(2*m*PARTS)-PARTS
    return (e-1-FIRST)*PARTS+j,ldexp((PARTS+j)/PARTS,e-1)

@njit(cache=True)
def grad_nodes(tab,a,w,f,delta):
    N=len(f);out=np.zeros((N,2,3));unc=np.zeros_like(out)
    assert a.shape[1]<=50 and len(w)<2**24
    eps=(len(w)+24)*2.**-48
    for t in range(N):
        gross=np.zeros((2,3));error=np.zeros((2,3))
        for i in range(len(w)):
            q=0.;x=0.;y=0.;z=0.
            for j in range(a.shape[1]):
                aa=a[i,j]
                q+=aa*f[t,j,0];x+=aa*f[t,j,1];y+=aa*f[t,j,2];z+=aa*f[t,j,3]
            low=np.nextafter(q-delta[t,0],-np.inf)
            assert low>0
            it,origin=radial_index(q);jt,oo=radial_index(low)
            assert jt>=0 and it<len(tab[0])
            dx=q-origin
            for o in range(2):
                v=tab[o,it];v1=v[5]
                for k in range(4,-1,-1):v1=v1*dx+v[k]
                er=(v[6]+tab[o,jt,7]*delta[t,0])*(1+2.**-43)+2.**-800
                for k,der in enumerate((x,y,z)):
                    val=w[i]*v1*der
                    out[t,o,k]+=val;gross[o,k]+=abs(val)
                    e=delta[t,k+1]
                    error[o,k]+=w[i]*(abs(v1)*e+er*(abs(der)+e))
        for o in range(2):
            for k in range(3):unc[t,o,k]=(error[o,k]+eps*gross[o,k])*(1+eps)+2.**-800
    return out,unc

def model(sp,data,lo,hi,n):
    group,tail=data
    axes=[node_axis(l,h,n) for l,h in zip(lo,hi)]
    T,kinds,W,tab=kernel_data()
    sums=np.zeros((n**3,2,3));errors=np.zeros_like(sums);mass=np.zeros_like(sums)
    for s,(l,h,w,pos,floors) in enumerate(group):
        a,ae=midrad(l,h);f,fe=sp.factors(s,pos,axes)
        # Positive gross mass pays for the matrix product and all charge dot products.
        largest=abs(a).max(axis=0)
        de=(largest@(fe+2.**-42*np.abs(f))+ae.max(axis=0)@(np.abs(f)+fe))*(1+2.**-41)+2.**-800
        got,er=grad_nodes(tab[s],a,w,f,de)
        sums+=got;mass+=abs(got);errors+=er
    point_error=np.max((errors+mass*2.**-44)*(1+2.**-43)+2.**-800,axis=0)
    # The angular-radius estimate needs only a lower squared norm and a
    # multiplicity. Q times each positive derivative magnitude is decreasing.
    compressed=[]
    for a,b,w,pos,floors in group:
        m,e=np.frexp(floors)
        bins=np.ldexp(np.floor(m*256),e-8)
        assert (bins>0).all() and (bins<=floors).all() and int(w.max())*len(w)<2**58
        uq,ix=np.unique(bins,return_inverse=True);wt=np.zeros(len(uq),np.int64)
        np.add.at(wt,ix,w)
        compressed.append((None,None,wt,pos,uq))
    B,num=bernstein(sums.reshape(n,n,n,6))
    B=B.reshape(n,n,n,2,3);num=num.reshape(2,3);result=np.zeros((2,3));details=[]
    for o in (0,1):
        error=[];rads=[];cache={}
        for j in range(3):
            width=(arb(hi[j])-arb(lo[j]))/2
            trials=[]
            for raw in (.3125,.4375,.5625):
                R=arb(raw)
                if sp.mode=='binary' and j==2:
                    R/=((arb(hi[0])-arb(lo[1]))/2).exp()
                key=(j if sp.mode=='flat' else j==2,raw)
                if key not in cache:cache[key]=sp.complex_bound(compressed,lo,hi,j,R,o)
                if cache[key] is None:continue
                us=[(2*m*(width/(2*R))**n).upper() for m in cache[key]]
                trials.append((R,us))
            R,best=min(trials,key=lambda p:max(p[1]));error.append(best);rads.append(float(R))
        leb=arb(2*n-1).sqrt()
        for k in range(3):
            rem=min((error[a][k]+leb*error[b][k]+leb**2*error[c][k]).upper() for a,b,c in permutations(range(3)))
            result[o,k]=bounds(rem+leb**3*arb(point_error[o,k])+arb(num[o,k])+arb(tail[o]))[1]
        details.append(dict(radii=rads,tail=tail[o],nodes=point_error[o].tolist(),uniform=result[o].tolist()))
    return B,result,details
