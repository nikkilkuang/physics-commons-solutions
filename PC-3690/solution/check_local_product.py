"""Verify arbitrary-height product comparisons with exact clipping and Arb on every vertex."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json

from flint import arb,ctx,fmpq as Q,fmpq_mat
from check_product_cover import decode, exact_vertex, nested_tuple, ordinate, simplex_halves, vertex_lists
from product_geometry import centers


ROOT=Path(__file__).resolve().parent


@lru_cache(maxsize=5000)
def row(chart,p,hi,rd,ra,args):
    kind=args[0]
    if kind in ('vector','dual'):
        return decode(chart,p,args)
    if kind=='away':
        j=args[1];c,kind_radius=centers(chart)[j]
        assert 0<=j<len(centers(chart)) and kind_radius in (Q(9,16),Q(1,2))
        minimum=rd if kind_radius==Q(9,16) else ra
        return kind,c,c.inv(),(5+minimum*minimum/2)**2
    if kind=='volume':return kind,arb(4).root(5)*arb(hi/p)
    assert kind=='det_lower'
    side=args[1];assert side in (0,1)
    w=fmpq_mat(args[2])/2**20
    assert w==w.transpose() and all(fmpq_mat([[w[a,b] for b in range(k)] for a in range(k)]).det()>0 for k in range(1,6))
    return kind,side,w,5*arb(w.det()*((p/hi)**5/4 if side else 4/hi**5)).root(5)


def replay(path):
    z=json.loads(path.read_text());chart=z['chart'];idx=z['index']
    cap=Q(z['cap']);p=Q(z['floor']);rd,ra=map(Q,z['radii'])
    assert cap==Q(7267,5000) and Q(5,3)<p<2 and 0<rd<=Q(17,32)
    local=json.loads((ROOT/'data/extension_local/audit_8.json').read_text())
    assert all(Q(r['r'])>=ra>0 and r['upper']<0 for r in local['bounds'])
    s=Counter();worst=arb(-100)
    def visit(v,poly,d):
        nonlocal worst
        if 'split' in v:
            kind,i,t=v['split']
            assert len(v['children'])==2
            if kind=='coordinate':
                t=Q(t);assert chart=='D' and min(y[i] for y in poly.v)<t<max(y[i] for y in poly.v)
                shapes=[(poly.cut(i,t,si),d) for si in (1,-1)]
            elif kind=='m':
                assert chart=='Aext'
                shapes=[(u,d) for u in simplex_halves(poly,i,t)]
            else:
                assert kind=='d'
                shapes=[(poly,u) for u in simplex_halves(d,i,t)]
            for c,(a,b) in zip(v['children'],shapes):visit(c,a,b)
            return
        assert 'open' not in v and len(v['w'])>0
        rows=[]
        for w,u in v['w']:
            assert type(w) is int and w>0
            rows.append((w,row(chart,p,cap,rd,ra,nested_tuple(u))));s[u[0]]+=1
        total=sum(w for w,r in rows)
        for m in (poly.v if chart=='D' else poly):
            for a in d:
                V,S,dt=exact_vertex(chart,m,a)
                score=sum((w*arb(ordinate(V,S,dt,r,p)) for w,r in rows),arb(0))
                assert score<0,(chart,idx,score)
                worst=max(worst,(score/total).upper());s['tests']+=1
        s['leaves']+=1
    visit(z['tree'],*vertex_lists(chart,idx,p))
    assert z['counts']=={'closed':s['leaves']}
    from ambient import bounds
    return dict(chart=chart,index=idx,floor=str(p),radii=z['radii'],counts=s,worst=bounds(worst)[1])


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('folder',type=Path);a.add_argument('--jobs',type=int,default=1);a.add_argument('--out',type=Path)
    args=a.parse_args();ctx.prec=168
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=args.jobs) as ex:
        out=[]
        for z in ex.map(replay,sorted(args.folder.glob('*.json'))):
            out.append(z);print(z['chart'],z['index'],z['counts'],z['worst'],flush=True)
    assert sorted((r['chart'],r['index']) for r in out)==[('Aext',-1)]+[('D',i) for i in range(7)]
    assert len(set(r['floor'] for r in out))==1
    if args.out:args.out.write_text(json.dumps(out,indent=1)+'\n')
