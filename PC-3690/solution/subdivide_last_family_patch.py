"""Independent dyadic subpatch calculation for the final four-dimensional root."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from collections import Counter
import numpy as np
from flint import ctx

from critical_three_cover import read,write
from hermitian_local_cover import OUT, name
from hermitian_local_space import model
from hermitian_model_cover import run

CHART=name(7,5)
KEY='111000100000'
SPLIT_DIR=OUT/'subpatches'


def worker(args):
    bits,lo,hi,folder,mode=args
    target=SPLIT_DIR/'children'/folder
    run((7,5,bits,lo,hi,8,target,False,12000,'sparse',mode,'fine-roots'))
    d=read(target/CHART/(bits+'.json.gz'))
    assert not d['tally'].get('open',0)
    return bits,folder


def main():
    ctx.prec=144
    spec=read(OUT/(CHART+'.json.gz'))
    a,b=next(args for key,kind,*args in spec['rows'] if key==KEY and kind=='patch')
    chart=model(7,5)
    boxes=[('',np.array(a),np.array(b))]
    stem=[]
    for _ in range(3):
        fresh=[]
        for k,lo,hi in boxes:
            stem.append([k,'box_split'])
            for bit,(l,h) in enumerate(chart.split(lo,hi)):
                assert np.all(l<=h)
                fresh.append((k+str(bit),l,h))
        boxes=fresh
    tasks=[(k,l.tolist(),h.tolist(),folder,mode) for folder,mode in [('models','chebyshev'),('bernstein','bernstein')] for k,l,h in boxes]
    with ProcessPoolExecutor(12) as pool:
        for f in as_completed([pool.submit(worker,t) for t in tasks]):
            print(*f.result(),flush=True)
    for folder,mode in [('models','chebyshev'),('bernstein','bernstein')]:
        rec=stem.copy();models=[];dirs=[];count=0
        for k,l,h in boxes:
            d=read(SPLIT_DIR/'children'/folder/CHART/(k+'.json.gz'))
            assert d['box']==[l.tolist(),h.tolist()]
            for key,kind,*args in d['records']:
                if kind=='ambient':args=[len(dirs)+args[0]]
                rec.append([k+key,kind,*args])
            models.extend(dict(m,path=k+m['path']) for m in d['models'])
            dirs.extend(d['directions'])
            count+=d['nodes']
        write(SPLIT_DIR/folder/CHART/(KEY+'.json.gz'),dict(i=7,j=5,head=KEY,box=[a,b],basis=mode,nodes=count+len(stem),
              records=rec,models=models,directions=dirs,tally=dict(Counter(v[1] for v in rec))))
    print('both covers complete',flush=True)


if __name__=='__main__':
    main()
