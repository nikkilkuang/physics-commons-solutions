"""Census of the four D-ball exclusion proofs and their squared-systole consequence."""
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
from ambient import bounds
from flat_support import DATA
from verify_spectral import A


def result(radius=F(9,16)):
    ctx.prec=176
    assert radius>=F(3,16)
    rr={}
    for obj,target in [('E3','68.831070127'),('Wilson','26.231529092')]:
        for orientation in (0,1):
            pieces=[]
            for p in sorted((DATA/'annular'/'outward').glob(f'D5_{obj}_{orientation}_*.json')):
                a=json.loads(p.read_text());rec=json.loads((DATA/'annular'/'proposals'/p.name).read_text())
                assert a['source']==p.name and a['annulus']==rec['annulus'] and rec['reverse']==orientation
                assert rec['objective']==obj and rec['chart']=='D5' and rec['sense']=='energy'
                from geodesic_shell import indices
                assert rec['features']==[list(k) for k in indices(rec['power'])]
                if rec.get('spectral_cell') is not None or not arb(a['lower'])>arb(target):continue
                l,h=[F(str(x)) for x in a['annulus']]
                pieces.append((l,h,a['lower'],a['nodes'],p.name))
            end=F(3,16);kept=[]
            while end<radius:
                possible=[p for p in pieces if p[0]<=end<p[1]]
                if not possible:raise ArithmeticError((obj,orientation,str(end)))
                use=max(possible,key=lambda p:p[1])
                end=use[1];kept.append(use)
            rr[f'{obj}_{orientation}']=dict(files=[p[4] for p in kept],nodes=sum(p[3] for p in kept),
                                             least=min(p[2] for p in kept),through=str(end))
    r=A(radius);mz=min(((arb(k)*(-r*(arb(5-k)/(5*k)).sqrt()).exp()+
                        (5-k)*(r*(arb(k)/(5*(5-k))).sqrt()).exp())/5).lower() for k in range(1,5))
    threshold=arb(8).root(5)/mz
    out=dict(radius=str(radius),cases=rr,least_mean=bounds(mz)[0],threshold_upper=bounds(threshold)[1])
    return out


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--radius',type=F,default=F(9,16));p.add_argument('--out',type=Path,default=DATA/'annular_balls.json')
    a=p.parse_args();v=result(a.radius);a.out.write_text(json.dumps(v,separators=(',',':'))+'\n')
    print(v['radius'],v['threshold_upper'],[(k,len(r['files']),r['nodes'],r['least']) for k,r in v['cases'].items()])
