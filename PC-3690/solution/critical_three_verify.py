"""Reconstruct the chart domains and verify the stored gradient proof trees."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb, arb_mat, ctx

from ambient import bounds
from binary_fast import midrad
from binary_model import subdivide
from binary_model_cover import cast_bound
from critical_flat_cover import newton
from critical_three_certificates import inside
from critical_three_cover import OUT, jobs, key, read, setup, write
from critical_three_jets import Fast
from critical_three_models import model
from flat_derivatives import interval


def children(lo, hi):
    axis = int(np.argmax(hi-lo))
    middle = (lo[axis]+hi[axis])*.5
    left, right = hi.copy(), lo.copy()
    left[axis] = middle
    right[axis] = middle
    return axis, ((lo,left),(right,hi))


def geometry(sp, box, certificate):
    result = sp.geometry(*box)
    assert result is not None, (certificate,box)
    assert result[0] in ('empty','pure','linear','short')
    if result[0]=='short':
        assert result[1] in (0,1) and any(result[2]) and result[3]<=sp.floor


def manifest(mode,i,j,out):
    name=key(mode,i,j)
    record=read(out/(name+'.json.gz'))
    sp=setup(mode,i,j)
    assert record['floor']==sp.floor==.875
    assert record['name']==sp.name and np.array_equal(record['domain'],sp.box)
    assert (record['mode'],record['i'],record['j'])==(mode,i,j)
    rows={r[0]:r[1:] for r in record['records']}
    assert len(rows)==len(record['records'])
    patches={}
    events=Counter()
    def visit(path,lo,hi):
        if path not in rows:
            assert len(path)<64
            _,pairs=children(lo,hi)
            for bit,b in enumerate(pairs):visit(path+str(bit),*b)
            return
        data=rows.pop(path);events[data[0]]+=1
        if data[0]=='patch':
            assert np.array_equal(data[1:],[lo,hi]) and max(hi-lo)<=record['span']
            assert np.all(lo<=hi)
            patches[path]=(lo,hi)
        else:geometry(sp,(lo,hi),data)
    visit('',*sp.box)
    assert not rows
    return sp,patches,events


def root_image(center, jac, box, mid, C):
    """Krawczyk inclusion using the exact binary64 entries of a fixed inverse."""
    lo,hi=box
    g=arb_mat([[interval(a,b)] for a,b in center[:3]])
    J=arb_mat(3,3);k=3
    for i in range(3):
        for j in range(i,3):
            J[i,j]=J[j,i]=interval(*jac[k]);k+=1
    A=arb_mat(C)
    assert abs(A.det())>0
    R=arb_mat([[int(i==j) for j in range(3)] for i in range(3)])-A*J
    x=arb_mat([[arb(v)] for v in mid])
    step=arb_mat([[interval(a,b)-arb(v)] for a,b,v in zip(lo,hi,mid)])
    im=x-A*g+R*step
    bound=max(bounds(sum(abs(R[i,j]) for j in range(3)))[1] for i in range(3))
    return np.array([bounds(im[i,0]) for i in range(3)]).T,bound


def verify_root(sp,fg,r,o):
    lo,hi=np.array([r['lo'],r['hi']])
    midpoint=(lo+hi)/2
    # Choose a tighter cutoff than the proposal. The second evaluation folds
    # each signed kernel only after applying its own monotone interval bounds.
    for vc,rc in ((16,7.),(18,8.)):
        packet=sp.packet(lo,hi,vc,rc)
        im,norm=root_image(sp.eval(packet,midpoint,midpoint,1)[o],sp.eval(packet,lo,hi,2)[o],
                           (lo,hi),midpoint,r['C'])
        if norm<1 and np.all(im[0]>lo) and np.all(im[1]<hi):
            break
    else:
        fp=fg.packet(lo,hi,18,8.)
        im,norm=root_image(fg.eval(fp,midpoint,midpoint,1)[o],fg.eval(fp,lo,hi,2)[o],
                           (lo,hi),midpoint,r['C'])
        assert norm<1 and np.all(im[0]>lo) and np.all(im[1]<hi),('uniqueness',r,norm,im)
    # Once uniqueness in the outer box is known, isolate the same zero inside
    # the *stored refined* box, which is used when different leaves are joined.
    a,b=im
    for cut,area in ((16,7.),(18,8.),(20,9.)):
        if inside((a,b),r['refined']):return norm
        fine=fg.packet(a,b,cut,area)
        for _ in range(7):
            m=(a+b)/2
            narrowed,_=root_image(fg.eval(fine,m,m,1)[o],fg.eval(fine,a,b,2)[o],
                                  (a,b),m,r['C'])
            a,b=np.maximum(a,narrowed[0]),np.minimum(b,narrowed[1])
            assert np.all(a<=b)
            if inside((a,b),r['refined']):return norm
    raise ArithmeticError(('refinement',r['refined'],a,b))


def verify_patch(job):
    mode,i,j,head,l,h,out,roots=job
    ctx.prec=128
    sp=setup(mode,i,j);fg=Fast(sp)
    name=key(mode,i,j);path=out/name/((head or 'root')+'.json.gz')
    z=read(path)
    assert (z['mode'],z['i'],z['j'],z['head'])==(mode,i,j,head)
    assert z['floor']==.875 and np.array_equal(z['box'],[l,h]) and not z['open']
    if 'alias' in z:
        assert mode=='flat' and z['format']==5 and z['roots']==[[],[]] and z['records']==[[],[]]
        s=read(out/'symmetry'/(name+'.json.gz'))
        dst,k=s['aliases'][head];assert dst<head and dst not in s['aliases']
        assert z['alias']==dict(target=dst,matrix=k)
        perm=s['matrices'][k]['perm']
        return head,dict(alias=dst,box=[l[perm].tolist(),h[perm].tolist()])
    stage={};tally=Counter();rootnorm=[]
    for o,group in enumerate(z['roots']):
        for r in group:
            assert inside(r['refined'],[r['lo'],r['hi']])
            if roots:rootnorm.append(verify_root(sp,fg,r,o))
    primary=next((m for m in z['models'] if 'path' not in m),None)
    local={(m['objective'],m['path']):m for m in z['models'] if 'path' in m}
    primary_data=sp.small(l,h,11,5.25,6.5,3.)
    if primary:
        assert primary['cutoffs']==[11,5.25,6.5,3.]
        B,E,_=model(sp,primary_data,l,h,primary['n'])
    def rough():
        ds=[]
        for a,b,w,pos,floor in primary_data[0]:
            c,e=midrad(a,b);ds.append((c,abs(c),e,w,pos,floor))
        return fg.eval((ds,np.stack([primary_data[1]]*2,axis=1)),l,h,1)
    for o in (0,1):
        rows={r[0]:r[1:] for r in z['records'][o]}
        assert len(rows)==len(z['records'][o])
        root=z['roots'][o]
        def matches(a,b,k):
            assert 0<=k<len(root)
            return inside((a,b),[root[k]['lo'],root[k]['hi']])
        def direct(p,a,b,packet=None):
            assert len(p)<100
            d=rows.pop(p,None)
            if d is None:
                _,pairs=children(a,b)
                if packet is None:packet=fg.packet(a,b,*z.get('direct_cutoffs',(11,5.)))
                for bit,(u,v) in enumerate(pairs):direct(p+str(bit),u,v,packet)
                return
            kind,*v=d;tally[kind]+=1
            if kind=='geometry':geometry(sp,(a,b),v[0]);return
            if kind=='root':assert matches(a,b,v[0]);return
            if packet is None:packet=fg.packet(a,b,*z.get('direct_cutoffs',(11,5.)))
            jet=fg.eval(packet,a,b,2)[o]
            if kind=='jet_sign':
                u,w=jet[v[0]];assert u>0 or w<0;return
            mid=(a+b)*.5
            im=newton(a,b,fg.eval(packet,mid,mid,1)[o],jet)
            assert im is not None
            x,y=np.maximum(a,im[0]),np.minimum(b,im[1])
            if kind=='Newton_empty':assert np.any(x>y);return
            assert np.all(x<=y)
            if kind=='Newton_root':assert matches(x,y,v[0]);return
            assert kind=='contract' and inside((x,y),v)
            direct(p+'c',*map(np.asarray,v),packet)
        def poly(p,a,b,A,err):
            assert len(p)<100
            d=rows.pop(p,None)
            if d is None:
                axis,pairs=children(a,b)
                assert (arb(a[axis])+arb(b[axis]))/2==arb(pairs[0][1][axis])
                V,W,de=subdivide(A,axis);er=np.nextafter(err+de,np.inf)
                for bit,((x,y),P) in enumerate(zip(pairs,(V,W))):poly(p+str(bit),x,y,P,er)
                return
            kind,*v=d;tally[kind]+=1
            if kind=='model_sign':
                k=v[0];assert A[...,k].min()>err[k] or A[...,k].max() < -err[k]
                return
            x,y=cast_bound(A,err,a,b)
            if kind=='model_geometry':geometry(sp,(x,y),v[0]);return
            if kind=='model_root':assert matches(x,y,v[0]);return
            assert kind in ('fine_model','direct') and inside((x,y),v) and np.all(x<=y)
            low,high=map(np.asarray,v)
            if kind=='direct':
                direct(p+'d',low,high)
            else:
                desc=local.pop((o,p))
                finite=sp.small(low,high,*desc['cutoffs'])
                Q,D,_=model(sp,finite,low,high,desc['n'])
                poly(p+'f',low,high,Q[:,:,:,o,:],D[o])
        if rows.get('',[''])[0]=='coarse_sign':
            k=rows.pop('')[1];u,v=rough()[o,k]
            assert u>0 or v<0
            tally['coarse_sign']+=1
        else:
            assert primary is not None
            poly('',l,h,B[:,:,:,o,:],E[o])
        assert not rows
    assert not local
    return head,dict(tests=dict(tally),roots=[len(v) for v in z['roots']],root_norms=rootnorm)


def verify_members(mode,i,j,out,workers,limit,roots,required):
    name=key(mode,i,j)
    sp,patches,events=manifest(mode,i,j,out)
    target=out/'replay'/(name+'.json.gz')
    prior=read(target) if target.exists() else {}
    checks=prior.get('patches',{})
    assert set(checks)<=set(patches)
    todo=[]
    for head,(l,h) in patches.items():
        f=out/name/((head or 'root')+'.json.gz')
        if not f.exists():
            if required:raise FileNotFoundError(f)
            continue
        old=checks.get(head)
        if old and (not roots or 'alias' in old or len(old.get('root_norms',[]))==sum(old['roots'])):continue
        todo.append((mode,i,j,head,l,h,out,roots))
    if limit:todo=todo[:limit]
    def save():
        for head,z in checks.items():
            if 'alias' in z:
                assert z['alias'] in patches and np.array_equal(z['box'],patches[z['alias']])
        write(target,dict(name=sp.name,mode=mode,i=i,j=j,manifest_tests=dict(events),patches=checks))
    try:
        with ProcessPoolExecutor(workers) as pool:
            for done,f in enumerate(as_completed([pool.submit(verify_patch,t) for t in todo]),1):
                head,z=f.result();checks[head]=z
                if done%32==0:save()
    finally:save()
    if required:assert len(checks)==len(patches)
    return name,len(checks),len(patches),sum('alias' in c for c in checks.values())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['flat','binary']);p.add_argument('ids',type=int,nargs='*')
    p.add_argument('--out',type=Path,default=OUT);p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--limit',type=int,default=0);p.add_argument('--skip-roots',action='store_true')
    p.add_argument('--require',action='store_true')
    a=p.parse_args()
    for m,i,j in jobs(a.mode,a.ids):
        print(*verify_members(m,i,j,a.out,a.jobs,a.limit,not a.skip_roots,a.require),flush=True)
