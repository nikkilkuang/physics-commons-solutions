"""Cover four-dimensional local-minimum candidates by interval Chebyshev and derivative tests."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from time import perf_counter

import numpy as np
from flint import arb,ctx

from critical_three_cover import read,write
from hermitian_chebyshev import bisect,contract,ranges
from hermitian_directions import direction
from hermitian_interpolation import interpolant
from hermitian_local_cover import OUT,charts,hessian,mean_or_negative,name,normal_sign
from hermitian_local_space import model
from hermitian_newton import contract_gradient


def run(task,make_model=interpolant):
    i,j,head,ll,hh,n,target,force,limit,*packet_option=task
    ctx.prec=144
    path=target/name(i,j)/((head or 'root')+'.json.gz')
    if path.exists() and not force:
        z=read(path)
        return i,j,head,'saved',z['tally']
    c=model(i,j);records=[];details=[];certs=[];start=perf_counter();nodes=0
    policy=packet_option[0] if packet_option else 'direct'
    basis=packet_option[1] if len(packet_option)>1 else 'chebyshev'
    fine_roots=len(packet_option)>2 and packet_option[2]=='fine-roots'
    if policy=='direct':
        c.charge_manager=None
    else:
        from hermitian_packets import LocalPackets
        old=getattr(c,'charge_manager',None)
        shared=policy=='shared'
        if old is None or old.shared!=shared:c.charge_manager=LocalPackets(c,shared)
        c.charge_manager.select_parent(head[:-2])

    def put(path,*z):records.append([path,*z])

    def direct(k,l,h,lev=0,bank=None,domain=None):
        nonlocal nodes
        nodes+=1
        if np.any(l>h):put(k,'empty');return
        geo=c.geometry(l,h)
        if geo:put(k,*geo);return
        if nodes>limit or lev>28:put(k,'open',l.tolist(),h.tolist());return
        # A single signed normal Hessian on the entire mirror segment excludes
        # points off that fixed locus. The classified lower-dimensional locus
        # accounts for the on-mirror case.
        if bank is None or max(h-l)<.25*max(domain[1]-domain[0]):
            pad=np.maximum(.03*(h-l),.0002)
            al=l-pad;bh=h+pad
            for z,m in enumerate(c.mir):
                a,b,_=c.mirror_hull(l,h,z)
                if max(b-a)<max(.008,1.4*max(h-l)):
                    al=np.minimum(al,a);bh=np.maximum(bh,b)
            bank=c.region_packet(al,bh,12.,5.5);domain=al,bh
        mid=(l+h)/2
        jet=c.jet(bank,l,h,2);H=hessian(jet)
        sg=np.flatnonzero((jet[:4,0]>0)|(jet[:4,1]<0))
        if len(sg):put(k,'gradient',int(sg[0]));return
        for z,(_,_,V) in enumerate(c.mir):
            if not normal_sign(H,V,c.n):continue
            a,b,_=c.mirror_hull(l,h,z)
            if np.any(a<domain[0]) or np.any(b>domain[1]):continue
            if normal_sign(hessian(c.jet(bank,a,b,2)),V,c.n):
                put(k,'mirror',z);return
        g=c.jet(bank,mid,mid,1)
        reason=mean_or_negative(H,g,l,h,mid)
        if reason:put(k,*reason);return
        a,b=contract_gradient(H,g,l,h,mid)
        if np.any(a>b):put(k,'Newton_empty');return
        for ix,cert in enumerate(certs):
            if np.all(a>=cert['lo']) and np.all(b<=cert['hi']):
                put(k,'ambient',ix);return
        if max(b-a)<.0009:
            # Widen an individual small root enclosure to allow reuse across
            # neighboring subdivision faces; inclusion of the box is checked.
            for radius in (.0008,0.):
                al=a-radius;bh=b+radius
                z=direction(c,al,bh)
                if z is not None:
                    certs.append(dict(lo=al.tolist(),hi=bh.tolist(),**z))
                    put(k,'ambient',len(certs)-1);return
        if max(b-a)<.7*max(h-l):
            put(k,'contract',a.tolist(),b.tolist())
            direct(k+'c',a,b,lev+1,bank,domain)
            return
        put(k,'direct_split')
        for bit,(al,bh) in enumerate(c.split(l,h)):
            direct(k+str(bit),al,bh,lev+1,bank,domain)

    def analyze(k,B,E,l,h,lev,pass_):
        nonlocal nodes
        nodes+=1
        if basis=='chebyshev':
            low,high=ranges(B,E)
        else:
            low=np.nextafter(B.min(axis=(0,1,2,3))-E,-np.inf)
            high=np.nextafter(B.max(axis=(0,1,2,3))+E,np.inf)
        sg=np.flatnonzero((low>0)|(high<0))
        if len(sg):put(k,'polynomial_sign',int(sg[0]));return
        if basis=='chebyshev':a,b=contract(B,E,l,h)
        else:
            from hermitian_interpolation import root_box
            a,b=root_box(B,E,l,h)
        if np.any(a>b):put(k,'polynomial_empty');return
        geo=c.geometry(a,b)
        if geo:put(k,'polynomial_geometry',geo);return
        width=max(b-a)
        direct_width=(.026,.006,.00012)[pass_]
        split_limit=(8,7,14)[pass_]
        if width<direct_width or lev>=split_limit:
            refine=(pass_==0 and .012<width<.22) or (fine_roots and pass_<2 and .00012<width<.05)
            if refine:
                scale=2**18
                al=np.floor(a*scale)/scale;bh=np.maximum(np.ceil(b*scale),np.floor(a*scale)+1)/scale
                assert np.all(al<=a) and np.all(bh>=b)
                put(k,'refine',al.tolist(),bh.tolist());patch(k+'r',al,bh,pass_+1)
            else:
                put(k,'direct',a.tolist(),b.tolist());direct(k+'d',a,b)
            return
        j0=int(np.argmax((h-l)*c.width_weights));m=(l[j0]+h[j0])/2
        assert arb(m)==(arb(l[j0])+arb(h[j0]))/2
        put(k,'polynomial_split',j0)
        if basis=='chebyshev':halves=bisect(B,j0)
        else:
            from hermitian_interpolation import split_coeff
            left,right,err=split_coeff(B,j0)
            halves=((left,err),(right,err))
        for bit,(v,de) in enumerate(halves):
            al=l.copy();bh=h.copy()
            if bit:al[j0]=m
            else:bh[j0]=m
            analyze(k+str(bit),v,np.nextafter(E+de,np.inf),al,bh,lev+1,pass_)

    def patch(k,l,h,pass_):
        geo=c.geometry(l,h)
        if geo:put(k,*geo);return
        degree=n if pass_==0 else 6
        outer=(11.,5.25) if pass_==0 else (14.,6.)
        inner=(7.,3.25) if pass_==0 else (9.,4.25)
        if pass_==2:
            outer,inner=(15.,6.5),(12.,5.5)
        try:B,E,doc=make_model(c,l,h,(degree,)*4,outer,inner,basis=='chebyshev')
        except AssertionError as err:
            if not err.args or not isinstance(err.args[0],tuple) or len(err.args[0])!=2:raise
            put(k,'box_split')
            for bit,(a,b) in enumerate(c.split(l,h)):patch(k+str(bit),a,b,pass_)
            return
        details.append(dict(path=k,**doc));analyze(k,B,E,l,h,0,pass_)
    l0,h0=np.array(ll),np.array(hh)
    scale=2**20
    al=np.floor(l0*scale)/scale
    bh=np.ceil(h0*scale)/scale
    assert np.all(al<=l0) and np.all(bh>=h0)
    if np.array_equal(al,l0) and np.array_equal(bh,h0):
        patch('',l0,h0,0)
    else:
        put('','enlarge',al.tolist(),bh.tolist())
        patch('e',al,bh,0)
    tally=dict(Counter(r[1] for r in records))
    result=dict(i=i,j=j,head=head,box=[ll,hh],n=n,nodes=nodes,records=records,models=details,
                directions=certs,tally=tally,seconds=perf_counter()-start,packet_policy=policy,basis=basis)
    write(path,result)
    return i,j,head,nodes,tally,len(certs),round(result['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('families',nargs='+',type=int);p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--n',default=10,type=int);p.add_argument('--cap',default=1800,type=int)
    p.add_argument('--limit',type=int);p.add_argument('--head');p.add_argument('--force',action='store_true')
    p.add_argument('--packets',choices=['direct','sparse','shared'],default='direct')
    p.add_argument('--basis',choices=['chebyshev','bernstein'],default='chebyshev')
    a=p.parse_args();tasks=[];target=OUT/('models' if a.basis=='chebyshev' else 'bernstein')
    for i,j in charts(a.families):
        q=[(i,j,head,*data,a.n,target,a.force,a.cap,a.packets,a.basis) for head,k,*data in read(OUT/(name(i,j)+'.json.gz'))['rows']
           if k=='patch' and (not a.head or a.head==head)]
        if a.limit and len(q)>a.limit:q=[q[z] for z in np.linspace(0,len(q)-1,a.limit,dtype=int)]
        tasks.extend(q)
    with ProcessPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(run,t) for t in tasks]):print(f.result(),flush=True)
