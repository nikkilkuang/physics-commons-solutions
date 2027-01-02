"""Interval certification of annular physical shell bounds in all fourteen tangent directions."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb,ctx
from numba import njit

from ambient import bounds
from certify import PI,X4,X5
from check_axis_functional import combination,ins
from flat_support import DATA
from geodesic_exchange import tensor_data
from geodesic_shell import indices
from perfect_envelope import representative_data
from verify_spectral import A,Functional

GRID=12


def normalized_b(chart,side,p,j):
    row=representative_data()[chart];d=A(F(row['det']))
    tab=row['perfect_shells' if side else 'inverse_shells'][p-1]
    u,v,N=tab[j]
    return arb(u)/v*d.root(5)**((1-2*side)*p),N


def config(z,path):
    n=z['degree']+1;dg=z['derivative']
    a,b=([ins(v) for v in z['coefficients'][sl]] for sl in (slice(0,n),slice(n,2*n)))
    x=list(map(ins,z['gradient']));aa,bb,tau=x[:dg],x[dg:2*dg],A(x[-1])
    assert len(x)==2*dg+1
    cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if z['objective']=='Wilson' else (arb(0),1/(X5*X4))
    fun=Functional(path)
    base=fun.lower-(fun.constant if z['sense']=='zero' else arb(0))
    raw=[]
    for s in range(4):
        p=1+(s>=2)
        f=combination(s,[-q for q in a],[-q for q in b],(0,0) if z['sense']=='zero' else (cv,cp))
        g=combination(s,aa or [F(0)],bb or [F(0)],(cv*tau,cp*tau)).dilation(p).scale(arb(1)/p)
        raw.append((f,g))
    return base,raw


def tail_sign(f,g,bp,l,limits=(-1,1)):
    out=[]
    for j in limits:
        a=f.plus(g.scale(j*bp))
        for T in (48,64,96,128,192,256,512):
            if T>l and a.above(T):break
        else:raise ArithmeticError(('tail',j))
        stack=[(bounds(l)[0],float(T))];count=0
        while stack:
            u,w=stack.pop()
            if a.range(u,w)>0:count+=1;continue
            if w-u<2e-10:raise ArithmeticError(('unmarked',j,u,w))
            m=(u+w)/2;stack.extend([(u,m),(m,w)])
        out.append([T,count])
    return out


def aggregate(z):
    table=tensor_data(z['chart'])['tensors'];keys=list(map(tuple,z['features']))
    ns=[0]*4;c={}
    for pos,(s,b,N) in enumerate(z['shells']):
        p=1+(s>=2);s0=2*(p-1)+(s%2^z['reverse'])
        bp=(arb(p*(5-p))/5).sqrt()
        for key,val in zip(keys,z['support'][pos]):
            m=key[0]+2*key[1]+3*key[2]
            c[s0,ns[s],key]=A(ins(val))/bp**m
        ns[s]+=1
    constant=sum((A(ins(v[0])) for v in z['support']),arb(0))
    inv=list(map(lambda x:A(ins(x)),z['invariant']))
    # The linear term vanishes by each exact first shell moment. For higher
    # homogeneous degrees bound the residual coefficient of every monomial.
    error=arb(0);j=0;a0=arb(0);a1=arb(0)
    for k in range(2,z['power']+1):
        t=table[str(k)];entries=[(s,i,tuple(a)) for s,i,a in t['entries']]
        selected=[(v,c[tag]) for v,tag in enumerate(entries) if tag in c]
        for key,sz,vals in t['orbits']:
            rem=sum((w*A(F(vals[v])) for v,w in selected),arb(0))
            if k%2==0:rem-=inv[j]*A(F(vals[-2]))+inv[j+1]*A(F(vals[-1]))
            error+=sz*abs(rem)
        if k%2==0:a0+=inv[j];a1+=inv[j+1];j+=2
    assert j==len(inv)
    return constant+a0+min(arb(0),a1.lower())-error,error


@lru_cache(None)
def bern_basis(power):
    u,t,w=sp.symbols('u t w')
    h=2*u-1
    v=t*(1-h*h);k=h*h+v
    skew=t*(1-h)-1-h+2*w*(1-t)
    k3=h**3+3*h*v+v*skew
    polys=[sp.Poly(h**a*k**b*k3**c,u,t,w) for a,b,c in indices(power)]
    deg=tuple(max(z.degree(x) for z in polys) for x in (u,t,w))
    result=[]
    for pol in polys:
        tab=[]
        for ix in product(*(range(n+1) for n in deg)):
            total=F(0)
            for term,co in pol.terms():
                if not all(v<=i for v,i in zip(term,ix)):continue
                val=F(int(co))
                for i,v,n in zip(ix,term,deg):val*=F(comb(i,v),comb(n,v))
                total+=val
            tab.append(total)
        result.append(tab)
    return deg,result


def controls(power,w):
    keys=indices(power);deg,base=bern_basis(power)
    n=len(base[0]);coeff=[ins(v) for v in w]
    P=[sum((a*b[j] for a,b in zip(coeff,base)),F(0)) for j in range(n)]
    arr=[P]+[base[keys.index(a)] for a in ((0,0,0),(1,0,0),(0,1,0),(0,0,1))]
    a=np.array(arr,dtype=float).reshape(5,*[n+1 for n in deg])
    # All input coefficient conversions are ordinary nearest binary64.
    assert abs(a).max()<2**30 and np.isfinite(a).all()
    return a


@lru_cache(None)
def interpolation(grid,ia,ib,lobatto):
    if lobatto:nodes=[(-1,0),(1,0),(F(ia,grid)-1,0),(F(ia,grid)-1,1)]
    else:nodes=[(F(i,grid)-1,d) for i in [ia,ib] for d in (0,1)]
    mat=sp.Matrix([[(0 if d and k==0 else k*q**(k-1) if d else q**k)
                    for k in range(4)] for q,d in nodes])
    inv=mat.inv()
    return nodes,[[F(v) for v in row] for row in inv.tolist()]


def hermite_table(rhos,limits=(-1,1)):
    c=(arb(limits[0])+arb(limits[1]))/2;stretch=(arb(limits[1])-arb(limits[0]))/2
    size=2*GRID+1
    v=np.zeros((2,2,2,size,size,4))
    for ep,rho in enumerate(rhos):
        assert 0<=rho and rho<4
        for i in range(size):
            pairs=[(False,j) for j in range(i+1,size)]
            if 0<i<size-1:pairs.append((True,i))
            for lob,j in pairs:
                nodes,inv=interpolation(GRID,i,j,lob)
                for typ in (0,1):
                    vals=[]
                    for x,d in nodes:
                        z=c+stretch*A(F(x));e=(rho*z).exp()
                        vals.append(e*((1+rho*z if d else z) if typ else (rho if d else 1))*(stretch if d else 1))
                    for k,row in enumerate(inv):
                        y=sum((A(c)*a for c,a in zip(row,vals)),arb(0))
                        rep=float(y.mid())
                        # A common absolute error per coefficient is covered in the kernel.
                        assert abs(y-arb(rep))<(1+abs(rep))*arb(2)**-45
                        v[ep,typ,int(lob),i,j,k]=rep
    assert abs(v).max()<128
    return v


def radial_tables(f,g,b,bp,N,p,lr,ur,den,coarse):
    # Store values and first derivatives at exact dyadic centers and upper
    # absolute second derivatives throughout the coarser curvature cells.
    F1=f.dilation(p);F2=F1.dilation(p).plus(F1.scale(-p))
    G1=g.dilation(p).plus(g.scale(-p));G2=G1.dilation(p).plus(G1.scale(-2*p))
    y0=max(1,int(np.floor(lr*den))-3);y1=int(np.ceil(ur*den))+3
    nodes=np.zeros((y1-y0+1,4,2))
    for j in range(y0,y1+1):
        y=arb(j)/den;t=(b*y).root(p);x=p*PI*t
        weight=N*(-x).exp()/t**(p-1)
        l,h=bounds(x)
        for i,(r,w) in enumerate([(f,weight),(g,weight*bp/y),(F1,weight/(p*y)),(G1,weight*bp/(p*y*y))]):
            nodes[j-y0,i]=bounds(w*r.range(l,h))
    c0=max(1,int(np.floor(y0*coarse/den))-1);c1=int(np.ceil(y1*coarse/den))+1
    caps=np.zeros((c1-c0+1,3))
    for j in range(c0,c1+1):
        y=arb(j).union(arb(j+1))/coarse;t=(b*y).root(p);x=p*PI*t
        weight=N*(-x).exp()/t**(p-1);l,h=bounds(x)
        for i,(rr,w) in enumerate([(F2,weight/(p*p*y*y)),(G2,weight*bp/(p*p*y**3)),(G1,weight*bp/(p*y*y))]):
            caps[j-c0,i]=bounds(abs(w*rr.range(l,h)))[1]
    assert np.isfinite(nodes).all() and np.isfinite(caps).all() and abs(nodes).max()<1e25 and caps.max()<1e29
    return nodes,y0,caps,c0


@njit(cache=True)
def split(V,dim):
    # At most four successive dyadic averaging operations per control on any split.
    left=np.empty_like(V);right=np.empty_like(V);tmp=V.copy()
    deg=V.shape[1+dim]-1
    for j in range(deg+1):
        if dim==0:
            left[:,j,:,:]=tmp[:,0,:,:];right[:,deg-j,:,:]=tmp[:,deg-j,:,:]
            for k in range(deg-j):tmp[:,k,:,:]=(tmp[:,k,:,:]+tmp[:,k+1,:,:])*.5
        if dim==1:
            left[:,:,j,:]=tmp[:,:,0,:];right[:,:,deg-j,:]=tmp[:,:,deg-j,:]
            for k in range(deg-j):tmp[:,:,k,:]=(tmp[:,:,k,:]+tmp[:,:,k+1,:])*.5
        if dim==2:
            left[:,:,:,j]=tmp[:,:,:,0];right[:,:,:,deg-j]=tmp[:,:,:,deg-j]
            for k in range(deg-j):tmp[:,:,:,k]=(tmp[:,:,:,k]+tmp[:,:,:,k+1])*.5
    return left,right


@njit(cache=True)
def node_eval(V,lo,hi,herm,ec,amin,ymax,rhoeps,tab,offset,cap,c0,den,coarse):
    grid=(herm.shape[3]-1)//2
    h=lo[0]+hi[0]-1;t=(lo[1]+hi[1])*.5;w=(lo[2]+hi[2])*.5
    var=t*(1-h*h);delta=t*(1-h)-1-h+2*w*(1-t);disc=np.sqrt(max(0.,delta*delta+4*var))
    j=max(0,min(2*grid-1,round((1+h+(delta-disc)/2)*grid)))
    k=max(j+1,min(2*grid,round((1+h+(delta+disc)/2)*grid)))
    u=max(1,min(2*grid-1,round((1+h+t*(1-h-2*w))*grid)))
    C=np.empty((2,2,2,4))
    for ep in (0,1):
        for typ in (0,1):
            C[ep,typ,0]=herm[ep,typ,0,j,k]
            C[ep,typ,1]=herm[ep,typ,1,u,u]
    ctrl=V.reshape(5,-1);nc=ctrl.shape[1]
    L=np.full(2,1e50);H=np.full(2,-1e50)
    for ep in (0,1):
        for typ in (0,1):
            for p0 in range(nc):
                a=0.;b=0.
                for col in range(4):
                    a+=C[ep,typ,0,col]*ctrl[col+1,p0]
                    b+=C[ep,typ,1,col]*ctrl[col+1,p0]
                L[typ]=min(L[typ],a);H[typ]=max(H[typ],b)
    L-=rhoeps+ec;H+=rhoeps+ec
    yl=max(L[0],amin);yh=min(H[0],ymax)
    if yl>yh:return 1.e40
    dl=max(L[1],-yh);dh=min(H[1],yh)
    if dl>dh:return 1.e40
    iy=int(round((yl+yh)*.5*den));yc=iy/den;dc=(dl+dh)*.5
    yy=max(yc-yl,yh-yc);dd=max(dc-dl,dh-dc)
    i0=int(np.floor(min(yc,yl)*coarse));i1=int(np.floor(max(yc,yh)*coarse))
    assert 0<=iy-offset<len(tab) and 0<=i0-c0<=i1-c0<len(cap)
    nodes=tab[iy-offset];M0=0.;M1=0.;M2=0.
    for i in range(i0-c0,i1-c0+1):
        M0=max(M0,cap[i,0]);M1=max(M1,cap[i,1]);M2=max(M2,cap[i,2])
    val=nodes[0,0]+min(dc*nodes[1,0],dc*nodes[1,1])
    a=(nodes[2,0]+nodes[2,1]+dc*(nodes[3,0]+nodes[3,1]))*.5
    b=(nodes[1,0]+nodes[1,1])*.5
    e1=max(abs(a-(nodes[2,0]+min(dc*nodes[3,0],dc*nodes[3,1]))),
           abs(a-(nodes[2,1]+max(dc*nodes[3,0],dc*nodes[3,1]))))
    e2=max(abs(b-nodes[1,0]),abs(b-nodes[1,1]))
    cost=e1*yy+e2*dd+.5*yy**2*(M0+max(abs(dl),abs(dh),abs(dc))*M1)+yy*dd*M2
    low=1e200
    for ep in (0,1):
        co=a*C[ep,0,int(a<0)]+b*C[ep,1,int(b<0)]
        for l in range(nc):
            z=-ctrl[0,l]
            for j in range(4):z+=co[j]*ctrl[j+1,l]
            low=min(low,z)
    val+=low-a*yc-b*dc-cost
    # Absolute forward-error reserve for both four-term dot products, control
    # subdivision, interval endpoints and the Taylor estimate. The locations
    # used to choose a tangent, a subdivision or Hermite nodes can be arbitrary.
    mag=1+abs(val)+abs(low)+abs(cost)+np.max(np.abs(nodes))*(1+ymax)**2
    mag+=(abs(a)+abs(b))*(1+ymax)+(M0+(1+ymax)*M1+M2)*(1+ymax)**2
    return val-(abs(a)+abs(b))*(rhoeps+ec)-ec-mag*2.**-36


@njit(cache=True)
def cover(V,herm,amin,ymax,rhoeps,tab,offset,cap,c0,den,coarse,goal,depth):
    # One sibling is stored at each level of this depth-first traversal.
    stack=[(V,np.zeros(3),np.ones(3),0)]
    least=1.e80;n=0;cut=0
    ec=(1.+np.max(np.abs(V)))*(1.+np.max(np.abs(herm)))*2.**-37
    while len(stack):
        v,l,h,level=stack.pop();n+=1
        z=node_eval(v,l,h,herm,ec,amin,ymax,rhoeps,tab,offset,cap,c0,den,coarse)
        if z<goal and level<depth:
            widths=(h-l)*np.array([1.,.23,.06])
            dim=int(np.argmax(widths));mid=(h[dim]+l[dim])/2
            left,right=split(v,dim)
            u=h.copy();u[dim]=mid;w=l.copy();w[dim]=mid
            stack.append((right,w,h,level+1));stack.append((left,l,u,level+1))
        else:
            least=min(least,z)
            if level==depth and z<goal:
                goal=z;cut+=1
    return least,n,cut


def test(path,den=256,coarse=32,depth=18,slices=1,verbose=False):
    ctx.prec=160;at=perf_counter();z=json.loads(Path(path).read_text())
    assert z['power'] in (2,3,4) and z['features']==[list(v) for v in indices(z['power'])]
    assert all(t>=0 for t in z['annulus']) and den>=coarse>=16 and not den&(den-1) and not coarse&(coarse-1)
    base,raw=config(z,path)
    proof=None
    if z.get('angular_sos'):
        from geodesic_moments import certified_average
        expected,error,proof=certified_average(z)
    else:
        expected,error=aggregate(z)
    r0,r1=[A(ins(r)) for r in z['annulus']]
    rp=[r0+(r1-r0)*i/slices for i in range(slices+1)]
    total=base+expected;results=[];st=[]
    for s in range(4):
        p=1+(s>=2);side=s%2^z['reverse'];bp=(arb(p*(5-p))/5).sqrt()
        f,g=raw[s];q=A(ins(z['floors'][s%2]))
        assert q<=arb((69 if z['objective']=='E3' else 71) if z['sense']=='zero' else (74 if z['objective']=='E3' else 75))/64
        floor=q if p==1 else max(0 if z['sense']=='zero' else arb(513)/512,arb(3).sqrt()*q/2)**2
        rows=[i for i,v in enumerate(z['shells']) if v[0]==s]
        from angular_spectrum import slot_domain,change_support
        lim=slot_domain(z,s)
        nextb,_=normalized_b(z['chart'],side,p,len(rows))
        lower=max(floor,(nextb*(lim[0]*r1*bp).exp()).lower()).root(p)*PI*p
        st.append(tail_sign(f,g,bp,lower,lim))
        rho=r1*bp;lr=bounds((lim[0]*rho).exp())[0];ur=bounds((lim[1]*rho).exp())[1]
        groups=[]
        for r,h in zip(rp,rp[1:]):
            hs=hermite_table([r*bp,h*bp],lim);eps=bounds(((h-r)*bp)**2*(h*bp).exp()/8)[1]
            groups.append((hs,eps))
        for j,i in enumerate(rows):
            b,N=normalized_b(z['chart'],side,p,j)
            assert float(z['shells'][i][1])-1e-8<float(b)<float(z['shells'][i][1])+1e-8 and N==z['shells'][i][2]
            V=controls(z['power'],change_support(z['power'],z['support'][i],lim));tab,off,cap,c0=radial_tables(f,g,b,bp,N,p,lr,ur,den,coarse)
            raw_target=(-.000025-.00007*np.max(abs(V[0])))
            if z.get('individual_goals'):raw_target=z['individual_goals'][i]
            lower=1.e50;nodes=0;cuts=0
            for hs,eps in groups:
                ans,n,c=cover(V,hs,max(lr,bounds(floor/b)[0]),ur,eps,tab,off,cap,c0,den,coarse,raw_target,depth)
                lower=min(lower,ans);nodes+=n;cuts+=c
            if lower>1.e30:raise ArithmeticError(('empty angular domain',s,j))
            results.append([s,j,lower,nodes,cuts]);total+=arb(lower)
        if verbose:print('slot',s,'partial',bounds(total)[0],'nodes',sum(v[3] for v in results if v[0]==s),flush=True)
    return dict(source=Path(path).name,annulus=z['annulus'],objective=z['objective'],sense=z['sense'],
                precision=ctx.prec,grid=den,curvature_grid=coarse,depth=depth,slices=slices,tail=st,
                constant=bounds(base)[0],shell_mean=bounds(expected)[0],polynomial_error=bounds(error)[1],
                shells=results,lower=bounds(total)[0],direction_certificate=proof,seconds=perf_counter()-at)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('file',type=Path);a.add_argument('--grid',type=int,default=256)
    a.add_argument('--coarse',type=int,default=32);a.add_argument('--depth',type=int,default=18)
    a.add_argument('--slices',type=int,default=1);a.add_argument('--out',type=Path);a.add_argument('--verbose',action='store_true')
    t=a.parse_args();v=test(t.file,t.grid,t.coarse,t.depth,t.slices,t.verbose)
    if t.out:t.out.parent.mkdir(exist_ok=True);t.out.write_text(json.dumps(v,separators=(',',':'))+'\n')
    print(v['lower'],v['polynomial_error'],v['seconds'],flush=True)
