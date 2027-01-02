"""Assemble all three certificates of exclusion on a closed five-dimensional spectral band."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

from flint import arb
from matrix_moment_bound import run as moments
from matrix_scalar_bound import run as scalar
from matrix_spectrum_bound import run as spectrum

TARGET={'Wilson':F('26.231529092'),'E3':F('68.831070127')}


def verify(args):
    path,cap,barriers=args
    z=json.loads(path.read_text())
    diag=path.with_name(path.name.replace('_dual','_gaps'))
    if not diag.exists():return path.name,'no proposals for scalar residuals'
    ds=json.loads(diag.read_text())
    dest=path.parent/'certified';dest.mkdir(exist_ok=True)
    rec={'witness':path.name}
    def piece(key,calc):
        name=dest/(path.stem+'_'+key+'.json')
        if name.exists():v=json.loads(name.read_text())
        else:v=calc();name.write_text(json.dumps(v)+'\n')
        return v
    try:
        at=perf_counter()
        R=piece('scalar',lambda:scalar(z,ds['marked'],.000012,19))
        if any(isinstance(t,dict) for t in R['tails']):
            return path.name,'tail',R['tails']
        M=piece('moment',lambda:moments(z))
        subt=F(float(R['base'][0]))+F(M['lower'])+F(float(R['lower']))
        goal0=TARGET[z['objective']]-subt
        goal=F((goal0*1000000).__ceil__()+20,1000000)
        if float(goal)>ds['spectral']+.00005:return path.name,'insufficient',float(subt)+ds['spectral']
        for w in barriers:
            S=piece('spectrum_'+str(w).replace('/','o')+'_'+str(cap),lambda:spectrum(z,goal,cap,w))
            assert F(S['lower'])==goal
            if not S['open']:break
        if S['open']:return path.name,'open spectrum',S
        lower=subt+goal
        assert lower>TARGET[z['objective']]
        rec.update(chart=z['chart'],obj=z['objective'],rev=z['reverse'],shape=z['shape'],
                   subtotal=str(subt),spectral_lower=str(goal),spectral_barrier=S['barrier'],lower=str(lower))
        (dest/(path.stem+'_all.json')).write_text(json.dumps(rec)+'\n')
        return path.name,'passed',float(lower),S['nodes'],round(perf_counter()-at,2)
    except (ArithmeticError,ValueError,AssertionError,KeyError) as ex:return path.name,type(ex).__name__,str(ex)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('witness',nargs='+',type=Path)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--cap',type=int,default=1500000)
    p.add_argument('--barrier',type=F,nargs='+',default=[F(3,4),F(3),F(0)])
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(verify,(w,a.cap,a.barrier)) for w in a.witness]):print(f.result(),flush=True)
