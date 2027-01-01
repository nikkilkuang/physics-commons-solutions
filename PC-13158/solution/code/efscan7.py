"""How much do the results next to the close-packed end depend on the two-level analysis (twolevel7.py)?  Reference fit at xi=.001, .005, .02 with the error of the shift S multiplied by 1, 3, 10, 100.  With the factor 100 the energy levels of all sizes near the crossing have practically no weight.
The same with the relations (A)-(D) imposed (chi2_AT): how much of the rise of chi2 depends on these levels (Section 5.3).
usage: efscan7.py   -> data/record7/check_efscan.json (and a line per fit on stdout)"""
import sys,os,json
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
from at7 import *
from atdata import load_diag,load_row
def one(a):
    x,ef=a; D,R=load_diag(),load_row(); S=dict(START); S[x]=from_result(json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['ref']); b=fit(D,R,x,start=S,nit=40,ef=ef)
    S[x]=from_result(json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['AT imposed']); q=fit(D,R,x,start=S,nit=40,ef=ef,fix=('s','t','pl','c'))
    return dict(xi=x,ef=ef,chiAT=q['chi'],convAT=bool(q['conv']),chi=b['chi'],n=b['n'],conv=bool(b['conv']),rt=[float(v) for v in b['rt']],rp=[float(v) for v in b['rp']],xp=[float(v) for v in b['xp']],c=[1+float(b['d']['c'][0]),float(b['d']['c'][1])],xs=[.125+float(b['d']['s'][0]),float(b['d']['s'][1])])
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as P: F=P.map(one,[(x,ef) for x in (.001,.005,.02) for ef in (1.,3.,10.,100.)],chunksize=1)
    for b in F: print(f"xi={b['xi']:<5} error of S x {b['ef']:<4g} chi2 {b['chi']:.1f}/{b['n']}{'' if b['conv'] else '*'} x_t/4x_p={b['rt'][0]:.6f}({1e6*b['rt'][1]:.0f}) 4x_p*x_plaq={b['rp'][0]:.6f}({1e6*b['rp'][1]:.0f}) x_p={b['xp'][0]:.5f}({1e5*b['xp'][1]:.0f}) | chi2_AT {b['chiAT']:.1f}{'' if b['convAT'] else '*'}, rise {b['chiAT']-b['chi']:.1f}")
    json.dump(F,open(os.path.join(DATA,'record7/check_efscan.json'),'w'))
