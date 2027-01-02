"""Enclose objective values at every certified fixed-line and fixed-plane root."""
import argparse
import json
import os
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

import numpy as np
from flint import arb
from ambient import bounds, line_ball
from certify import X2,X4,X5,PI,CFP,XI2DER
from lines import DATA, line
from plane_hessians import reduced_ball
from plane_sums import Flat,factors,whole
from planespace import models
from validated_value import evaluate_ball,value_sum


def spectral_value(flat,box,ob):
    p,err=flat.packet(box,15,6.5)
    v1=-arb(1)/5-CFP
    v3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    for lo,hi,counts,es,du,rank_two in p:
        a=np.zeros(len(lo));b=a.copy()
        for j,e in enumerate(factors(es,box)):
            l,r=bounds(e)
            a=np.nextafter(a+np.nextafter(lo[:,j]*l,-np.inf),-np.inf)
            b=np.nextafter(b+np.nextafter(hi[:,j]*r,np.inf),np.inf)
        kinds=np.array([5 if du else 4]) if rank_two else np.array([1,2,0 if du else 3])
        vals=[whole(*z) for z in value_sum(flat.table,a,b,counts,kinds)]
        if rank_two:v3+=vals[0]
        else:
            v3+=(vals[1]-vals[0]/4) if du else (vals[0]-vals[1]/4)
            v1+=vals[2]
    v3/=X4*X5
    val=v3 if ob=='E3' else arb(5).zeta()*(v1/X5+PI*v3/15)
    return bounds(val+arb(0,float(err[int(ob=='Wilson'),0])))


def run(job):
    dimension, index = job
    tic = perf_counter()
    directory = DATA / ('lines' if dimension == 1 else 'planes')
    name = f'{index:02d}.json'
    rows = json.loads((DATA / 'strata_catalogue.json').read_text())
    row = [r for r in rows if r['dim'] == dimension][index]
    roots = json.loads((directory / ('roots_' + name)).read_text())
    hs = json.loads((directory / ('hess_' + name)).read_text())
    records = []
    if dimension == 1:
        model = line(row)
        work = [(r['objective'], r['index'], r['interval'], h['negative_interval'])
                for r,h in zip(roots,hs)]
        metric = lambda box: line_ball(model, *box)
    else:
        model = models(row)
        flat = Flat(model)
        work = [(['E3','Wilson'][s['ob']], s['root'],
                 s.get('refined',roots['roots'][s['ob']][s['root']]['refined']), s['negative_interval'])
                for s in hs['certificates']]
        metric = lambda box: reduced_ball(model, flat, box)
    for objective, root, box, inertia in work:
        if inertia[0] != inertia[1]:
            raise ArithmeticError((dimension, index, objective, root, inertia))
        h = metric(box)
        result, _ = evaluate_ball(h, 14, 6)
        index_in_result = 1 if objective == 'E3' else 2
        enclosure=list(bounds(result[index_in_result]))
        rec=dict(objective=objective,root=root,box=box,generic=enclosure)
        if dimension==2:
            tight=list(spectral_value(flat,box,objective))
            rec['spectral']=tight
            enclosure=[max(enclosure[0],tight[0]),min(enclosure[1],tight[1])]
            assert enclosure[0]<=enclosure[1]
        records.append(dict(**rec,value=enclosure))
    out = dict(id=row['id'], dimension=dimension, records=records,
               vector=14, area=6, seconds=perf_counter()-tic)
    target=directory/('values_'+name)
    pending=target.with_suffix(f'.{os.getpid()}.tmp')
    pending.write_text(json.dumps(out, separators=(',', ':'))+'\n')
    pending.replace(target)
    return dimension, index, len(records), out['seconds']


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=3)
    args=ap.parse_args()
    jobs=[]
    for dimension,total in [(1,22),(2,39)]:
        directory=DATA/('lines' if dimension==1 else 'planes')
        for i in range(total):
            source=directory/f'hess_{i:02d}.json'
            target=directory/f'values_{i:02d}.json'
            if not source.exists() or (target.exists() and target.stat().st_mtime>=source.stat().st_mtime):
                if not (dimension==2 and source.exists() and target.exists() and
                        'spectral' not in json.loads(target.read_text())['records'][0]):
                    continue
            data=json.loads(source.read_text())
            records=data if dimension==1 else data['certificates']
            if all(s['negative_interval'][0]==s['negative_interval'][1] for s in records):
                jobs.append((dimension,i))
    with ProcessPoolExecutor(args.jobs) as pool:
        for item in pool.map(run,jobs):
            print(*item,flush=True)
