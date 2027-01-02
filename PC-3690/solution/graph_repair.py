"""Repair collocation tolerances against the full half-line sign checker."""
import argparse,json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
from flint import ctx
from graph_marks import DATA,fit
from polar_cells import BoxProof


def test(arg):
    f,source=arg;ctx.prec=192
    z=json.loads(f.read_text());fail=[]
    for k in (0,.00005,.0003,.001,.003,.008,.02):
        spec=dict(z)
        spec['coeff']=[v*(1-k) if abs(v)>1.e-9 else 0. for v in z['coeff']]
        try:
            m=BoxProof(spec)
            counts=[m.signs(i)['radial_cells'] for i in range(4)]
        except ArithmeticError as e:
            fail.append([k,str(e)[:120]]);continue
        spec['coefficient_repair_fraction']=k
        (source/f.name).write_text(json.dumps(spec)+'\n')
        return f.name,k,counts
    return f.name,fail


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=3);p.add_argument('--source',type=Path,default=DATA/'graph_survey')
    p.add_argument('--verified',type=Path,default=DATA/'graph_certificates')
    a=p.parse_args();files=[f for f in a.source.glob('*.json') if not (a.verified/f.name).exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(test,(f,a.source)) for f in files]):print(t.result(),flush=True)
