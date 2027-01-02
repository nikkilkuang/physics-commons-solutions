"""Cover the stable part of each reduced binary chart by both D comparisons."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

import numpy as np

from binary_support import Chart, ball_test, low_bound, poly_out, tangent
from flat_support import DATA, REF

OUT=DATA/'higher_covers'


def cover(family, chart, replay=False):
    initial=perf_counter()
    rows=json.loads((DATA/'binary_factors.json').read_text())
    model=Chart(rows[family],chart)
    path=OUT/f'binary_{family:02d}_{chart:02d}.json.gz'
    if replay:
        with gzip.open(path,'rt') as src:
            old=json.load(src)
        assert model.candidates==old['candidates'] and model.box.tolist()==old['box']
        expected={l[0]:l[1] for l in old['leaves']}
    leaves=[];nodes=0;packets=0;tangents=0
    width_factors=np.array([np.sqrt(model.r+model.r**2/model.s)]*2+[np.sqrt(2*model.r)])
    def visit(lo,hi,code,packet=None,packet_width=1e10,old_supp=None):
        nonlocal nodes, packets, tangents
        nodes+=1
        face=poly_out(model,lo,hi)
        if face>=0:ev=['stable',int(face)]
        else:
            cand,radius=ball_test(model,lo,hi)
            at=np.array([radius<5/128,radius<6/128])
            if at.all():ev=['ball',cand,radius]
            else:
                lower=low_bound(model,old_supp,lo,hi) if old_supp is not None else np.full(2,-1e80)
                mid=(lo+hi)/2
                widths=(hi-lo)*width_factors
                width=widths.max()
                if not (at | (lower>REF)).all():
                    if packet is None or (width<=.65 and packet_width>1) or (width<=.13 and packet_width>.35):
                        packet=model.packet(mid)
                        packet_width=width;packets+=1
                    old_supp=tangent(model,packet,mid);tangents+=1
                    lower=low_bound(model,old_supp,lo,hi)
                if (at | (lower>REF)).all():
                    ev=['value',list(lower),int(cand) if at.any() else -1,radius if at.any() else 0.]
                else:
                    if len(code)>66:raise ArithmeticError((family,chart,code,mid,lower,at,cand,radius))
                    d=int(np.argmax(widths));b=hi.copy();b[d]=mid[d];a=lo.copy();a[d]=mid[d]
                    visit(lo,b,code+'0',packet,packet_width,old_supp)
                    visit(a,hi,code+'1',packet,packet_width,old_supp)
                    return
        if replay:assert expected.pop(code)==ev[0]
        else:leaves.append([code,*ev])
    if (model.box[0]<=model.box[1]).all():
        visit(*model.box,'')
    if replay:assert not expected
    else:
        OUT.mkdir(exist_ok=True)
        with gzip.open(path,'wt') as dest:
            json.dump(dict(id=model.name,chart=chart,candidates=model.candidates,box=model.box.tolist(),
                           leaves=leaves,nodes=nodes,packets=packets,tangents=tangents,
                           seconds=perf_counter()-initial),dest,separators=(',',':'))
    return family,chart,nodes,packets,tangents,len(model.candidates),perf_counter()-initial


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('families',type=int,nargs='*');ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--chart',type=int);ap.add_argument('--replay',action='store_true')
    a=ap.parse_args()
    rows=json.loads((DATA/'binary_factors.json').read_text())
    jobs=[(i,j) for i in (a.families or range(len(rows))) for j in range(len(rows[i]['orbit']))
          if (a.chart is None or a.chart==j) and (a.replay or not (OUT/f'binary_{i:02d}_{j:02d}.json.gz').exists())]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(cover,i,j,a.replay) for i,j in jobs]):
            print(f.result(),flush=True)
