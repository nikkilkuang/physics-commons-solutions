"""Re-evaluate the analytic inequalities at every leaf of every fixed-plane cover."""
import argparse
import json
from collections import defaultdict, Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from time import perf_counter

from plane_cover import OUT,rows,rectangle,point,middle,size,taylor_tighten
from plane_roots import hull,inside,intersect,kraw
from plane_sums import Flat,derivative
from planespace import all_ends,models,r_vertices,DATA


def verify(index):
    tic=perf_counter()
    coarse=json.loads((OUT/f'coarse_{index:02d}.json').read_text())
    fine=json.loads((OUT/f'roots_{index:02d}.json').read_text())
    model=models(rows()[index]);f=Flat(model);ends=all_ends(model)
    initial=coarse['box']
    packets=defaultdict(lambda:defaultdict(list))
    pending=defaultdict(lambda:defaultdict(list))
    cusp=defaultdict(list)
    counts=Counter()
    for ob,cover in enumerate(coarse['cover']):
        for code,kind,ev in cover:
            if kind=='c':
                cusp[(code,tuple(ev[0]))].append(ob);continue
            parent=code
            limit=.15 if kind=='?' else .49
            while parent and size(rectangle(initial,parent[:-1]))<=limit:
                parent=parent[:-1]
            if kind=='?':pending[parent][code].append(ob)
            else:
                assert kind=='g'
                packets[parent][code].append((ob,ev[0]))
    for (code,split),obs in cusp.items():
        vs=r_vertices(model[3],rectangle(initial,code))
        low=ends[split].test(vs)
        for o in obs:assert low[o]>0
        counts['cusp']+=len(obs)
    for parent,units in packets.items():
        p=f.packet(rectangle(initial,parent),8,3.5)
        for code,tests in units.items():
            vals=derivative(f.table,p,rectangle(initial,code),1)
            for o,i in tests:
                a,b=vals[o,i];assert a>0 or b<0
            counts['coarse_gradient']+=len(tests)
    coarse_prefix={code:parent for parent,us in pending.items() for code in us}
    grouped=defaultdict(list)
    for o,cover in enumerate(fine['cover']):
        for code,k,ev in cover:
            prefixes=[code[:j] for j in range(len(code)+1) if code[:j] in coarse_prefix]
            assert len(prefixes)==1
            u=prefixes[0];p=coarse_prefix[u]
            assert o in pending[p][u]
            grouped[p].append((o,u,code,k,ev))
    for parent,jobs in grouped.items():
        broad=hull([rectangle(initial,c) for c in pending[parent]])
        pack=f.packet(broad,12,5)
        d=derivative(f.table,pack,broad)
        g=derivative(f.table,pack,point(*middle(broad)),1)
        taylor_tighten(d,g,broad);K=[kraw(broad,d[o],g[o]) for o in (0,1)]
        deeper=defaultdict(lambda:defaultdict(list))
        for o,u,code,key,ev in jobs:
            box=rectangle(initial,code)
            if key=='in':
                assert inside(box,fine['roots'][o][ev]['rectangle'])
            elif key=='parent_g':
                assert inside(box,broad);i=ev[1][0]
                assert d[o,i,0]>0 or d[o,i,1]<0
            elif key=='parent_empty':
                assert inside(box,broad) and K[o] and intersect(box,K[o][0]) is None
            else:
                sub=code[:len(u)+4] if len(code)>len(u)+4 else ''
                deeper[sub][code].append((o,key,ev));continue
            counts[key]+=1
        for sub,units in deeper.items():
            p=f.packet(rectangle(initial,sub),16,7) if sub else pack
            for code,tests in units.items():
                box=rectangle(initial,code)
                only=all(k=='g' for _,k,_ in tests)
                dx=derivative(f.table,p,box,1 if only else 2)
                center=None
                for o,key,ev in tests:
                    if key=='g':
                        i=ev[0];assert dx[o,i,0]>0 or dx[o,i,1]<0
                if not only:
                    center=derivative(f.table,p,point(*middle(box)),1)
                    taylor_tighten(dx,center,box)
                for o,key,ev in tests:
                    if key=='t':
                        i=ev[0];assert dx[o,i,0]>0 or dx[o,i,1]<0
                    elif key in ['root','empty']:
                        test=kraw(box,dx[o],center[o])
                        intersection=intersect(test[0],box) if test else box
                        if key=='empty':assert intersection is None
                        else:
                            assert intersection is None or inside(intersection,fine['roots'][o][ev[0]]['rectangle'])
                    else:assert key=='g'
                    counts[key]+=1
    expected=sum(len(c) for c in fine['cover'])+sum(sum(k!='?' for _,k,_ in c) for c in coarse['cover'])
    assert sum(counts.values())==expected
    result=dict(id=coarse['id'],index=index,leaves=expected,checks=dict(counts),seconds=perf_counter()-tic)
    (OUT/f'inequalities_{index:02d}.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    return index,expected,result['seconds']


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('indices',nargs='*',type=int);ap.add_argument('--jobs',type=int,default=5)
    a=ap.parse_args();ids=a.indices or [i for i in range(39) if not (OUT/f'inequalities_{i:02d}.json').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        futures=[pool.submit(verify,i) for i in ids]
        for fut in as_completed(futures):print(fut.result(),flush=True)
