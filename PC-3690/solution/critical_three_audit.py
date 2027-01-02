"""Verify the dimension-three zero incidences, distinctness and full and restricted indices."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
import sympy as sy
from flint import arb, arb_mat, fmpq, ctx

from ambient import bounds, certificate
from binary_support import am
from critical_three_cover import OUT, jobs, key, read, setup, write
from critical_three_jets import Fast
from critical_three_membership import membership_record
from flat_support import DATA
from lines import ball
from plane_hessians import surdball
from stratum_orbits import locus, read_points


def exact_float(x):
    n,d=float(x).as_integer_ratio()
    return fmpq(n,d)


def ldl(matrix,right):
    """Exact symmetric elimination of the dyadic shifted matrix."""
    n=len(matrix);A=[[exact_float(x) for x in row] for row in matrix]
    shift=exact_float(right)
    for i in range(n):A[i][i]+=shift
    neg=0
    for i in range(n):
        # All stored midpoint leading minors are regular for the shifts used.
        d=A[i][i];assert d
        neg+=int(d<0)
        for j in range(i+1,n):
            b=A[j][i]/d
            for k in range(j,n):A[k][j]-=b*A[k][i]
    return neg


def inertia_of(cert):
    c=cert['midpoint'];r=cert['operator_error'];assert r>=0
    assert np.array_equal(c,np.asarray(c).T)
    v=[ldl(c,r),ldl(c,-r)];assert v==cert['negative_interval']
    return v


def closed_inside(a,b):
    x,y=np.asarray(a);l,h=np.asarray(b)
    return bool(np.all(x>=l) and np.all(y<=h) and np.all(x<=y))


@lru_cache(10)
def matrices(ref):
    if isinstance(ref[0],int):return locus(*ref[:2]).basis
    space=setup(*ref[:3]);c=space.c
    if ref[0]=='flat':return c.raw[0][0]
    n,r=c.s,c.r;b=c.lattice;cross=sy.zeros(5)
    cross[n:n+r,n+r:]=c.K;cross[n+r:,n:n+r]=c.K
    ms=[sy.diag(c.K0,sy.zeros(2*r)),sy.diag(sy.zeros(n),c.K,sy.zeros(r)),cross,sy.diag(sy.zeros(n+r),c.K)]
    return [b.T*m*b for m in ms]


def metric(point):
    ref=point['ref'];box=point['box']
    if isinstance(ref[0],int):
        x=locus(*ref[:2]);g=sum(x.components,sy.zeros(5));d=sy.simplify(g.det());assert d.is_Rational and d>0
        scale=1/ball(d).root(5)
        return sum((arb_mat([[surdball(v,x.d) for v in row] for row in m.tolist()])*w*scale
                    for m,w in zip(x.components,x.scales(box))),arb_mat(5,5))
    sp=setup(*ref[:3]);c=sp.c
    p=[arb(x).union(arb(y)) for x,y in zip(*box)]
    if ref[0]=='binary':return c.metric(*p,0)
    p.append(-sum(x*k for x,k in zip(p,c.ranks))/c.ranks[-1])
    return sum((am(m)*t.exp()*c.raw[0][1] for m,t in zip(c.raw[0][0],p)),arb_mat(5,5))


def trace(x):return sum(x[i,i] for i in range(x.nrows()))


def parameters(ref,X):
    sp=setup(*ref[:3]);c=sp.c
    if ref[0]=='flat':
        m,scale=c.raw[0][:2];G=sum(m,sy.zeros(5)).inv()
        z=[(trace(am(G*b*G)*X)/(scale*r)).log() for b,r in zip(m[:3],c.ranks[:3])]
    else:
        T=am(c.lattice.inv());H=T.transpose()*X*T/c.scale
        n,r=c.s,c.r
        h=lambda i,j: H[n+i*r,n+j*r]/ball(c.K[0,0])
        a,x,b=h(0,0),h(0,1),h(1,1)
        z=[a.log(),(b-x*x/a).log(),x/a]
    return np.array([bounds(v) for v in z]).T.tolist()


def congruence(p,q,U):
    U=sy.Matrix(U);assert abs(U.det())==1 and all(x.is_Integer for x in U)
    src=matrices(tuple(p['ref'][:3]));dest=matrices(tuple(q['ref'][:3]))
    A=sy.Matrix.hstack(*(g.reshape(25,1) for g in dest))
    B=sy.Matrix.hstack(*((U.T*g*U).reshape(25,1) for g in src))
    assert A.rank()==A.row_join(B).rank()==4
    t=am(U)
    coords=parameters(q['ref'],t.transpose()*metric(p)*t)
    assert closed_inside(coords,q['unique']),(p['ref'],q['ref'],coords)


def check_index(task):
    obj,p,new,force=task
    ctx.prec=164;ref=p['ref'];m,i,j,path,k=ref;o=int(obj=='Wilson')
    out=OUT/'indices_audit'/key(m,i,j)/f'{o}_{path or "root"}_{k}.json.gz'
    if out.exists() and not force:
        r=read(out)
        if r['box']==p['box'] and r.get('membership') and (not new or r.get('ambient')) and r['restricted']==p['restricted']['index']:return ref,r
    sp=setup(m,i,j);g=Fast(sp);l,h=np.asarray(p['box']);ix=np.array([[3,4,5],[4,6,7],[5,7,8]])
    for v,a in ((12,5.5),(15,6.75),(18,8.25)):
        pack=g.packet(l,h,v,a);jet=g.eval(pack,l,h,2)[o]
        J=jet[ix];M=J.mean(axis=2)
        error=max(sum(max(abs(arb(x)-t),abs(arb(y)-t)).upper() for (x,y),t in zip(row,center))
                  for row,center in zip(J,M))
        r=bounds(error)[1];q=ldl(M,r);b=ldl(M,-r)
        if q==b:break
    assert q==b==p['restricted']['index']
    z=read(DATA/p['file']);a0,a1=inertia_of(z['hessian']);assert a0<=p['full']<=a1
    rec=dict(ref=ref,box=p['box'],restricted=q,restricted_error=r,original_range=[a0,a1],ambient=None)
    rec['membership']=membership_record(DATA/p['file'],force)
    hbox=z.get('hessian_box',p['box'])
    assert closed_inside(rec['membership']['image'],hbox) and closed_inside(hbox,p['box'])
    if new:
        t=sy.Matrix(z['gram_basis']);box=rec['membership']['image']
        if m=='flat':
            chart=sp.c
            w=[arb(x).union(arb(y)) for x,y in zip(*box)]
            w.append(-sum(s*x for s,x in zip(chart.ranks,w))/chart.ranks[-1])
            H=sum((w0.exp()*chart.raw[0][1]*am(t.T*B*t)
                   for w0,B in zip(w,matrices(tuple(ref[:3])))),arb_mat(5,5))
        else:
            H=metric(dict(ref=ref,box=box));T=am(t);H=T.transpose()*H*T
        for v,a in ((12,5.5),(14,6.5),(16,7.25),(18,8.25)):
            other=certificate(H,obj,v,a,binned=True,plucker=True)
            ix=inertia_of(other)
            if ix[0]==ix[1]:break
        assert ix==[p['full']]*2,(ref,ix,p['full'])
        rec['ambient']=dict(range=ix,cutoffs=[v,a],error=other['operator_error'])
    write(out,rec);return ref,rec


def audit(obj,complete,processes,force):
    old={tuple(p['ref']):p for p in read_points(obj,False)}
    f=OUT/('orbits_'+obj+('' if complete else '_partial')+'.json');z=json.loads(f.read_text())
    reps={tuple(t) for t in z['representatives']};new={t for t in reps if isinstance(t[0],str)}
    previous=json.loads((DATA/'incidence_orbits.json').read_text())[obj]
    assert {tuple(p) for p in previous['representatives']}==reps-new
    points={tuple(p['ref']):p for p in z['points']};allp=old|points
    assert len(points)==len(z['points']);mapping={}
    for t in z['matches']:
        src,dst=tuple(t['source']),tuple(t['target']);assert src in reps and dst in points and dst not in reps and dst not in mapping
        p,q=allp[src],allp[dst];assert p['full']==q['full'];congruence(p,q,t['U']);mapping[dst]=src
    assert set(points)==set(mapping)|new
    for i,a in enumerate(sorted(reps,key=str)):
        p=allp[a]
        for b in sorted(reps,key=str)[:i]:
            q=allp[b]
            assert p['full']!=q['full'] or p['value'][1]<q['value'][0] or q['value'][1]<p['value'][0],(a,b)
    print(obj,'exact joins',len(mapping),'new',len(new),flush=True)
    bychart=defaultdict(list)
    for t,p in points.items():bychart[t[:3]].append(p)
    chart_files=[];tallies=Counter();alias=0;incs=0;norms=[]
    for mode in ('flat','binary'):
        for ref in jobs(mode,[]):
            folder=OUT/key(*ref);man=read(folder.with_suffix('.json.gz'))
            patches={p[0] for p in man['records'] if p[1]=='patch'}
            if complete:
                aud=read(OUT/'replay'/(folder.name+'.json.gz'))['patches'];assert patches==set(aud)
            discovered={};saved={}
            for head in patches:
                f=folder/((head or 'root')+'.json.gz')
                if not f.exists():assert not complete;continue
                patch=read(f);assert not patch['open'] or not complete
                if complete:
                    re=aud[head]
                    if 'alias' in patch:
                        dst=patch['alias']['target'];assert re['alias']==dst and dst in patches and 'alias' not in aud[dst]
                        alias+=1;continue
                    assert len(re['root_norms'])==sum(map(len,patch['roots'])) and all(0<=n<1 for n in re['root_norms'])
                    norms.extend(re['root_norms']);tallies.update(re['tests'])
                for k,root in enumerate(patch['roots'][int(obj=='Wilson')]):discovered[head,k]=root
            for p in bychart[ref]:
                a=tuple(p['ref'][3:]);assert a==tuple(p['members'][0]) and a in discovered
                for path,k in p['members']:
                    member=path,k;assert member not in saved and member in discovered
                    assert closed_inside(discovered[member]['refined'],p['unique']);saved[member]=a
                root=discovered[a];assert p['unique']==[root['lo'],root['hi']]
                assert closed_inside(p['box'],root['refined'])
            if complete:assert set(saved)==set(discovered),(ref,len(saved),len(discovered))
            incs+=len(saved);chart_files.append(dict(ref=ref,roots=len(discovered),certified=len(saved),points=len(bychart[ref]),patches=len(patches)))
    assert incs==z['patch_root_incidences']
    if complete:assert norms and max(norms)<1
    tasks=[(obj,p,r in new,force) for r,p in points.items() if 'restricted' in p]
    if complete:assert len(tasks)==len(points)
    results=[]
    with ProcessPoolExecutor(processes) as pool:
        for f in as_completed([pool.submit(check_index,p) for p in tasks]):
            ref,row=f.result();results.append(row)
            if len(results)%25==0:print(obj,'index checks',len(results),len(tasks),flush=True)
    record=dict(objective=obj,complete=complete,orbits=len(reps),indices=dict(sorted(Counter(allp[i]['full'] for i in reps).items())),
                explicit_matches=len(mapping),ambient_recounts=len(new),index_checks=len(results),aliases=alias,
                patch_root_incidences=incs,root_maps=len(norms),maximum_contraction=max(norms,default=0.),tests=tallies,charts=chart_files)
    out=OUT/('audit_'+obj+('' if complete else '_partial')+'.json');out.write_text(json.dumps(record,indent=1)+'\n')
    print(obj,{k:v for k,v in record.items() if k not in ('charts','tests')},flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--objective',choices=('E3','Wilson'),required=True)
    p.add_argument('--require',action='store_true');p.add_argument('--jobs',type=int,default=1);p.add_argument('--force',action='store_true')
    a=p.parse_args();ctx.prec=164;audit(a.objective,a.require,a.jobs,a.force)
