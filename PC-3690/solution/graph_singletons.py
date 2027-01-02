"""Six required charges and the trace budget in the A5 chart."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from pathlib import Path
from time import perf_counter
from flint import ctx
from flat_support import DATA
from graph_certificate import A,BoxProof,Curves,bounds,cut_groups,frac,marked


def source(f):
    if f.name=='Wilson_0_316_320.json':
        return DATA/'graph_repl_Wilson_margin.json'
    if f.name=='E3_1_316_320.json':
        return DATA/'graph_repl_E3.json'
    if f.name in ('E3_0_332_336.json','E3_1_332_336.json'):
        return DATA/f'graph_six_E3_{f.name.split("_")[1]}high.json'
    return f


def certify(task):
    f,d=task;z=json.loads(source(f).read_text());ctx.prec=190;start=perf_counter()
    m=BoxProof(z);lo,hi,q=map(frac,(z['lo'],z['hi'],z['other']))
    signs=[m.signs(i) for i in range(4)]
    g=[t for t in cut_groups() if t[1]==1]
    slopes=[frac(t[1]) for t in z['lines']]
    if not z.get('singletons'):slopes=[b for t,b in zip(cut_groups(),slopes) if t[1]==1]
    assert len(slopes)==len(g)==2 and [t[2] for t in g]==[1,0]
    table=Curves(m,q,lo,160)
    out=[]
    for j in range(16):
        l=lo+(hi-lo)*j/16;h=lo+(hi-lo)*(j+1)/16
        ints=table.intercepts(l,h,slopes,g)
        v=marked(m,l,h)+sum(t[0]*(c+b*q) for t,c,b in zip(g,ints,slopes))
        v+=min(Q(0),*slopes)*(10/l-6*q)
        out.append(dict(l=str(l),h=str(h),ints=list(map(str,ints)),value=bounds(A(v))[0]))
    row=dict(spec=z,slopes=list(map(str,slopes)),signs=signs,parts=out,lower=min(x['value'] for x in out),seconds=perf_counter()-start)
    (d/f.name).write_text(json.dumps(row,separators=(',',':'))+'\n')
    return f.name,row['lower'],row['seconds']


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--source',type=Path,default=DATA/'graph_survey');p.add_argument('--target',type=Path,default=DATA/'graph_six_certificates')
    p.add_argument('--indices',type=str,nargs='*');a=p.parse_args();a.target.mkdir(exist_ok=True)
    files=[f for f in a.source.glob('*.json') if not (a.target/f.name).exists() and (a.indices is None or f.stem in a.indices)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(certify,(f,a.target)) for f in files]):
            try:print(t.result(),flush=True)
            except ArithmeticError as e:print(str(e),flush=True)
