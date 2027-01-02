"""Screen four-dimensional gradient boxes with a smaller interpolated charge sum."""
from argparse import ArgumentParser
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from collections import Counter
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx

from critical_three_cover import read, write
from hermitian_chebyshev import bisect, contract, ranges
from hermitian_interpolation import interpolant, root_box, split_coeff
from hermitian_local_cover import OUT, charts, name
from hermitian_local_space import model
from hermitian_packets import LocalPackets


def screen(job):
    i, j, head, lo_list, hi_list, nodes, inner_vector, inner_area, depth, pilot = job
    directories = [OUT / mode / name(i, j) for mode in ('models', 'bernstein')]
    filename = (head or 'root') + '.json.gz'
    paths = [d / filename for d in directories]
    if not pilot and all(f.exists() for f in paths):
        return 'saved', 0., []
    ctx.prec = 144
    start = perf_counter()
    chart = model(i, j)
    if getattr(chart, 'charge_manager', None) is None:
        chart.charge_manager = LocalPackets(chart, False)
    chart.charge_manager.select_parent(head[:-2])
    lo = np.floor(np.asarray(lo_list)*2**20) / 2**20
    hi = np.ceil(np.asarray(hi_list)*2**20) / 2**20
    assert np.all(lo <= lo_list) and np.all(hi >= hi_list)
    prefix = 'e' if (np.any(lo != lo_list) or np.any(hi != hi_list)) else ''
    try:
        pair = interpolant(chart, lo, hi, (nodes,)*4, (9., 4.5), (inner_vector, inner_area), both=True)
    except AssertionError as error:
        if not error.args or not isinstance(error.args[0], tuple) or len(error.args[0]) != 2:
            raise
        return 'wide', perf_counter()-start, []
    reports = []
    for cheb, mode in ((True, 'chebyshev'), (False, 'bernstein')):
        B, err, doc = pair[int(cheb)]
        records = [['', 'enlarge', lo.tolist(), hi.tolist()]] if prefix else []
        margins = []
        visits = 0

        def visit(key, coeff, error, low, high, level):
            nonlocal visits
            visits += 1
            if cheb:
                l, h = ranges(coeff, error)
            else:
                l = np.nextafter(coeff.min(axis=(0,1,2,3))-error, -np.inf)
                h = np.nextafter(coeff.max(axis=(0,1,2,3))+error, np.inf)
            margin = np.maximum(l, -h)
            k = int(np.argmax(margin))
            if margin[k] > 0:
                records.append([key, 'polynomial_sign', k])
                margins.append(float(margin[k]))
                return True
            a,b = (contract if cheb else root_box)(coeff,error,low,high)
            if np.any(a>b):
                records.append([key,'polynomial_empty'])
                return True
            geom=chart.geometry(a,b)
            if geom:
                records.append([key,'polynomial_geometry',geom])
                return True
            if level==depth:
                return False
            axis=int(np.argmax((high-low)*chart.width_weights))
            m=(high[axis]+low[axis])/2
            assert arb(m)==(arb(high[axis])+arb(low[axis]))/2
            records.append([key,'polynomial_split',axis])
            if cheb:
                halves=bisect(coeff,axis)
            else:
                left,right,extra=split_coeff(coeff,axis)
                halves=((left,extra),(right,extra))
            for bit,(values,extra) in enumerate(halves):
                a=low.copy();b=high.copy()
                if bit:a[axis]=m
                else:b[axis]=m
                if not visit(key+str(bit),values,np.nextafter(error+extra,np.inf),a,b,level+1):
                    return False
            return True

        if not visit(prefix,B,err,lo,hi,0):
            return 'retry', perf_counter()-start, [visits]
        reports.append(dict(i=i,j=j,head=head,box=[lo_list, hi_list],n=nodes,nodes=visits,
                            records=records,models=[dict(path=prefix,**doc)],directions=[],
                            tally=dict(Counter(row[1] for row in records)),seconds=perf_counter()-start,
                            packet_policy='sparse',basis=mode,
                            minimum_component_margin=(min(margins) if margins else None)))
    if not pilot:
        for folder, path, z in zip(directories, paths, reports, strict=True):
            if not path.exists():
                folder.mkdir(parents=True, exist_ok=True)
                write(path,z)
    return 'closed', perf_counter()-start, [z['minimum_component_margin'] for z in reports]


def examine(item):
    job, finish = item
    result = screen(job)
    verdict, elapsed, status = result
    if not finish or verdict not in ('wide', 'retry'):
        return result
    from paired_hermitian_cover import pair
    t=perf_counter()
    i,j,head,lo,hi=job[:5]
    both=pair((i,j,head,lo,hi,8,2600,False))
    return 'full', elapsed+perf_counter()-t, both[3]


def main():
    p=ArgumentParser()
    p.add_argument('families',nargs='+',type=int)
    p.add_argument('--nodes',type=int,default=6)
    p.add_argument('--inner-vector',type=float,default=5.5)
    p.add_argument('--inner-area',type=float,default=2.55)
    p.add_argument('--depth',type=int,default=4)
    p.add_argument('--finish',action='store_true')
    p.add_argument('--pilot',type=int,default=0)
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--workers-file',type=Path)
    a=p.parse_args()
    todo=[]
    for i,j in charts(a.families):
        folder=name(i,j)
        for key,kind,*box in read(OUT/(folder+'.json.gz'))['rows']:
            if kind=='patch' and not all((OUT/m/folder/((key or 'root')+'.json.gz')).exists()
                                         for m in ('models','bernstein')):
                todo.append((i,j,key,*box,a.nodes,a.inner_vector,a.inner_area,a.depth,bool(a.pilot)))
    if a.pilot and len(todo)>a.pilot:
        todo=[todo[k] for k in np.linspace(0,len(todo)-1,a.pilot,dtype=int)]
    jobs=iter(todo);live={};done=0;counts={}
    with ProcessPoolExecutor(16 if a.workers_file else a.jobs) as pool:
        while True:
            workers=int(a.workers_file.read_text()) if a.workers_file else a.jobs
            assert 1<=workers<=16
            while len(live)<workers:
                job=next(jobs,None)
                if job is None:break
                live[pool.submit(examine,(job,a.finish))]=job[:3]
            if not live:break
            for fut in wait(live,return_when=FIRST_COMPLETED).done:
                verdict,seconds,margins=fut.result()
                identity=live.pop(fut);done+=1;counts[verdict]=counts.get(verdict,0)+1
                print(done,len(todo),identity,verdict,round(seconds,3),margins,counts,flush=True)


if __name__=='__main__':
    main()
