"""Four-coordinate tensor gradient enclosures for the binary and Hermitian fixed loci."""
from functools import lru_cache
from itertools import permutations
from math import comb

from flint import arb
import numpy as np
from numba import njit

from ambient import bounds
from binary_fast import midrad
from binary_interpolation import node_axis
from binary_model import conversion, kernel_mass
from critical_three_models import kernel_data, radial_index


def multiply(a,b):
    endpoints=[a[...,i]*b[...,j] for i in (0,1) for j in (0,1)]
    return np.stack((np.nextafter(np.minimum.reduce(endpoints),-np.inf),
                     np.nextafter(np.maximum.reduce(endpoints),np.inf)),axis=-1)


def node_factors(chart,slot,axes,scalar):
    ns=tuple(map(len,axes));terms=chart.active[slot]
    out=np.empty(ns+(len(terms),5,2))
    cache={}
    for k,(v,powers) in enumerate(terms):
        for d in range(-1,4):
            f=np.array(scalar)
            for j,axis in enumerate(axes):
                z=int(v[j]) if j<chart.n else int(powers[j-chart.n])
                key=(j,z,d==j)
                if key not in cache:
                    if j<chart.n:
                        y=[(x*z).exp()*(z if d==j else 1) for x in axis]
                    elif j==d:
                        y=[z*x**(z-1) if z else arb(0) for x in axis]
                    else:
                        y=[x**z for x in axis]
                    form=[1]*4;form[j]=ns[j]
                    cache[key]=np.array([bounds(t) for t in y]).reshape(*form,2)
                f=multiply(f,cache[key])
            out[...,k,d+1,:]=f
    out=out.reshape(-1,len(terms),5,2)
    return midrad(out[...,0],out[...,1])


@njit(cache=True)
def sample(tab,labels,w,f,unc):
    ans=np.zeros((len(f),4));errors=np.zeros_like(ans)
    for t in range(len(f)):
        gross=np.zeros(4);loss=np.zeros(4)
        for i in range(len(w)):
            a=b=c=d=e=0.
            for k in range(labels.shape[1]):
                coeff=labels[i,k]
                a+=coeff*f[t,k,0];b+=coeff*f[t,k,1];c+=coeff*f[t,k,2]
                d+=coeff*f[t,k,3];e+=coeff*f[t,k,4]
            q=(a,b,c,d,e)
            small=np.nextafter(q[0]-unc[t,0],-np.inf)
            it,left=radial_index(q[0]);jt,_=radial_index(small)
            assert small>0 and jt>=0 and it<len(tab)
            z=tab[it];v=z[5];dx=q[0]-left
            for j in range(4,-1,-1):v=v*dx+z[j]
            e=(z[6]+tab[jt,7]*unc[t,0])*(1+2.**-42)+2.**-800
            for j in range(4):
                der=q[j+1];dr=unc[t,j+1]
                g=w[i]*v*der
                ans[t,j]+=g;gross[j]+=abs(g)
                loss[j]+=w[i]*(abs(v)*dr+e*(abs(der)+dr))
        eta=(len(w)+32)*2.**-48
        for j in range(4):
            errors[t,j]=(loss[j]+eta*gross[j])*(1+eta)+2.**-800
    return ans,errors


def bernstein4(values):
    B=values.copy();E=np.zeros_like(B)
    for j,n in enumerate(B.shape[:4]):
        assert n<=64
        a,ae=conversion(n)
        x=np.moveaxis(B,j,0);r=np.moveaxis(E,j,0);shape=x.shape
        x=x.reshape(n,-1);r=r.reshape(n,-1)
        y=a@x
        radius=(abs(a)@(r+2.**-43*abs(x))+ae@(abs(x)+r))*(1+2.**-42)+2.**-800
        B=np.moveaxis(y.reshape(shape),0,j);E=np.moveaxis(radius.reshape(shape),0,j)
    return B,E.max(axis=(0,1,2,3))


@lru_cache(3000)
def domain_factors(p,d,shape,R,shear):
    kappa=arb(shape);R=arb(R)
    if shear:
        ratio=[]
        for k in range(16):
            a=kappa*R*(k+1)/16;b=kappa*R*(1-(arb(k)/16)**2).sqrt()
            v=1-b*b
            if not v>0:return None
            if p==2:v=v*v-b*b
            if not v>0:return None
            ratio.append((v/((1+a*a/4).sqrt()+a/2)**(2*p)).lower())
        return bounds(min(ratio))[0],bounds((1+kappa*R)**(2*p))[1]
    if not d*R<arb.pi()/2:return None
    b=min(((-d*R*(k+1)/16).exp()*(d*R*(1-(arb(k)/16)**2).sqrt()).cos()).lower() for k in range(16))
    return bounds(b)[0],bounds((d*R).exp())[1]


def interpolant(c,lo,hi,ns=(9,9,9,9),outer=(11.,5.25),inner=(7.,3.25),chebyshev=False,*,both=False,sample_fn=sample):
    packet,err=c.region_packet(lo,hi,*outer)
    kappa=bounds(((arb(hi[0])-arb(lo[1]))/2).exp())[1]
    table,kinds,W,radial=kernel_data()
    samples=np.zeros((np.prod(ns),4));errors=np.zeros_like(samples);mass=np.zeros_like(samples)
    axes=[node_axis(l,h,n) for l,h,n in zip(lo,hi,ns)]
    measures=[];tail=[arb(err[0]) for _ in range(4)]
    for s,(label,absolute,scalar,w,floor) in enumerate(packet):
        p=1+s//2
        ll,_=c.enclose((label,absolute,scalar,w,None),c.factors(s,lo,hi,0))
        floor=np.maximum(floor,ll[:,0])
        use=floor<=(inner[0] if p==1 else inner[1]**2)
        op=[float(max(abs(int(v[j])) for v,pow_ in c.active[s])) for j in range(c.n)]
        op.extend([bounds(2*p*arb(kappa))[1]]*c.t)
        kw=np.array(kinds[s],np.int64)
        removed=kernel_mass(table,kw,W[0,s],w[~use],floor[~use],1.)
        for j in range(4):tail[j]+=arb(removed)*op[j]
        w=w[use];label=label[use];floor=floor[use]
        assert len(w) and len(w)<2**24 and label.shape[1]<128
        assert np.array_equal(label,np.rint(label)) and abs(label).max()<2**51
        f,fe=node_factors(c,s,axes,scalar)
        delta=(abs(label).max(axis=0)@(fe+2.**-40*abs(f)))*(1+2.**-39)+2.**-800
        y,e=sample_fn(radial[s,0],label,w,f,delta)
        samples+=y;errors+=e;mass+=abs(y)
        mant,ex=np.frexp(floor);small=np.ldexp(np.floor(256*mant),ex-8)
        assert np.all(small>0) and np.all(small<=floor) and int(w.max())*len(w)<2**58
        uq,inv=np.unique(small,return_inverse=True);wt=np.zeros(len(uq),np.int64);np.add.at(wt,inv,w)
        measures.append((wt,uq,op))
    pe=((errors+2.**-44*mass)*(1+2.**-42)+2.**-800).max(axis=0)
    from hermitian_chebyshev import convert
    one=[];radii=[]
    for j,n in enumerate(ns):
        width=(arb(hi[j])-arb(lo[j]))/2
        trials=[]
        for raw in (.25,.3125,.375,.4375,.5,.5625,.625):
            R=raw if j<c.n else bounds(arb(raw)/kappa)[0]
            L=[arb(0) for _ in range(4)];good=True
            for s,(w,floor,op) in enumerate(measures):
                p=1+s//2;d=int(op[j]) if j<c.n else 0
                factors=domain_factors(p,d,kappa,R,j>=c.n)
                if factors is None:good=False;break
                low,high=factors
                size=kernel_mass(table,np.array(kinds[s],np.int64),W[0,s],w,floor,low)
                for k in range(4):L[k]+=arb(size)*high*op[k]
            if good:trials.append((R,[(2*z*(width/(2*arb(R)))**n).upper() for z in L]))
        R,vals=min(trials,key=lambda z:max(z[1]));radii.append(R);one.append(vals)
    leb=[arb(2*n-1).sqrt() for n in ns];model_errors=[]
    for k in range(4):
        acc=[]
        for order in permutations(range(4)):
            weight=arb(1);r=arb(0)
            for j in order:r+=weight*one[j][k];weight*=leb[j]
            acc.append(r.upper())
        model_errors.append(min(acc)+weight*arb(pe[k]))
    def in_basis(cheb):
        B,ne=(convert if cheb else bernstein4)(samples.reshape(*ns,4))
        error=[bounds(x+arb(n)+t)[1] for x,n,t in zip(model_errors,ne,tail,strict=True)]
        info=dict(sizes=[int(sum(w)) for w,_,_ in measures],outer=outer,inner=inner,degrees=list(ns),
                  radii=radii,tail=[bounds(x)[1] for x in tail],error=error,numerical=ne.tolist())
        return B,np.asarray(error),info
    if both:
        return in_basis(False),in_basis(True)
    return in_basis(chebyshev)


def split_coeff(B,axis):
    v=np.moveaxis(B,axis,0).copy();n=len(v);l=np.empty_like(v);h=np.empty_like(v)
    l[0]=v[0];h[-1]=v[-1]
    for i in range(1,n):
        v=.5*(v[:-1]+v[1:])
        l[i]=v[0];h[-1-i]=v[-1]
    return np.moveaxis(l,0,axis),np.moveaxis(h,0,axis),np.max(abs(B),axis=(0,1,2,3))*2.**-45+2.**-800


def root_box(B,E,lo,hi):
    ns=B.shape[:4]
    weights=[np.array([comb(n-1,j)*.5**(n-1) for j in range(n)]) for n in ns]
    derivative=[]
    for j in range(4):
        w=weights.copy();w[j]=np.array([comb(ns[j]-2,k)*.5**(ns[j]-2) for k in range(ns[j]-1)])
        derivative.append(np.einsum('a,b,c,d,abcde->e',*w,np.diff(B,axis=j)*(ns[j]-1),optimize=True))
    try:C=np.linalg.inv(np.array(derivative).T)
    except np.linalg.LinAlgError:return lo,hi
    if not np.isfinite(C).all() or abs(C).max()>1e6:return lo,hi
    Y=np.moveaxis(np.indices(ns),0,-1)/(np.array(ns)-1)
    val=Y-B@C.T;mag=np.max(abs(B),axis=(0,1,2,3))
    eps=(abs(C)@(E+2.**-43*mag)+2.**-43)*(1+2.**-42)+2.**-800
    low=val.min(axis=(0,1,2,3));high=val.max(axis=(0,1,2,3))
    l=lo.copy();h=hi.copy()
    for j in range(4):
        scale=arb(hi[j])-arb(lo[j])
        l[j]=max(l[j],bounds(arb(lo[j])+scale*(arb(low[j])-float(eps[j])))[0])
        h[j]=min(h[j],bounds(arb(lo[j])+scale*(arb(high[j])+float(eps[j])))[1])
    return l,h
