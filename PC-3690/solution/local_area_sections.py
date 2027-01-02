"""Quaternary D4 bounds for pairs of shortest sections at a third-weight local minimum."""
from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
import json
import subprocess

from flint import arb, ctx

from paired_four_sections import run


OUT=Path(__file__).resolve().parent/'data'/'plane_local_sections'
AREA=F(21,16)
CAP=F(7267,5000)
PRODUCT=F(199,100)


def a(x):
    return arb(x.numerator)/x.denominator


def boundaries():
    return [4*AREA**4/9, *(F(j,200) for j in range(264,291) if F(j,200)>4*AREA**4/9), CAP]


def orthogonal():
    from check_orthogonal_pair import ternary_test
    from check_paired_sections import alternate_ternary
    target=F(1209,1000)
    primary=ternary_test(target)
    assert primary['closed']
    alternate=alternate_ternary(target)
    (OUT/'orthogonal.json').write_text(json.dumps(dict(target=str(target),integer=primary,arb=alternate))+'\n')


def replay(binary):
    for file in sorted(OUT.glob('bin_*_integer.json')):
        saved=json.loads(file.read_text())
        params=[str(saved['area_millionths']),str(saved['radius_millionths'])]
        assert json.loads(subprocess.check_output([binary,*params]))==saved


def cover(ids, exact=False):
    bins=boundaries()
    for i in ids:
        h=bins[i+1]
        low=int((10**6*a(AREA)/a(h).root(4)).lower().floor().unique_fmpz())
        assert a(AREA)**4>=a(h)*a(F(low,10**6))**4
        dest=OUT/f'bin_{i:02}_float.json'
        if not dest.exists():
            # These radii propose the size to test. The complete interval
            # traversal alone determines whether a particular ball suffices.
            x=low/1e6
            start=max(8000,1000*int(1000*13.1*(1.224745-x))+8000)
            for rad in range(start,start+104000,4000):
                doc=run(x,1.224744872,rad/1e6,3000000,110)
                print(i,low,rad,doc['closed'],doc['nodes'],flush=True)
                if doc['closed']:
                    dest.write_text(json.dumps(dict(lo=str(bins[i]),hi=str(h),area=low,r=rad,cover=doc))+'\n')
                    break
        if exact and dest.exists():
            z=json.loads(dest.read_text())
            p=OUT/f'bin_{i:02}_integer.json'
            if not p.exists():
                cmd=[str(OUT.parents[2]/'.build/four_sections'),str(z['area']),str(z['r'])]
                res=subprocess.run(cmd,capture_output=True)
                print('integer',i,res.returncode,res.stderr.decode().strip(),flush=True)
                if res.returncode==0:p.write_bytes(res.stdout)


def join():
    bins=boundaries()
    assert bins==sorted(set(bins)) and bins[-1]==CAP
    rows=[]
    for i,(l,h) in enumerate(zip(bins,bins[1:])):
        x=json.loads((OUT/f'bin_{i:02}_float.json').read_text())
        y=json.loads((OUT/f'bin_{i:02}_integer.json').read_text())
        assert (F(x['lo']),F(x['hi']))==(l,h)
        area=F(x['area'],10**6);r=F(x['r'],10**6)
        assert AREA**4>=h*area**4 and area>F(119,100)
        assert (y['area_millionths'],y['radius_millionths'])==(x['area'],x['r'])
        assert y['nodes']==2*sum(y['counts'])-1
        c=x['cover']
        assert c['closed'] and not any(c['counts'][7:]) and 2*sum(c['counts'])==c['nodes']+1
        assert c['amin']==float(area) and c['radius']==float(r) and F.from_float(c['amax'])**2>F(3,2)
        rows.append((l,h,r))
    worst_same=arb(5);worst_other=arb(5);pairs=0
    for i,(l,h,r) in enumerate(rows):
        for u,v,s in rows[i:]:
            if l*u>PRODUCT:continue
            sep=arb(3).sqrt()/2*a(l*u).log()
            top=arb(3).sqrt()/2*a(min(h*v,PRODUCT)).log()
            margin1=sep-a(r+s); margin2=arb(2).acosh()-top-a(r+s)
            assert margin1>0 and margin2>0,(l,u,margin1,margin2)
            worst_same=min(worst_same,margin1.lower());worst_other=min(worst_other,margin2.lower());pairs+=1
    orth=json.loads((OUT/'orthogonal.json').read_text())
    t=F(orth['target']);assert AREA**6>t**3*PRODUCT*CAP
    assert orth['integer']['target']==str(t) and orth['integer']['closed']
    assert orth['arb']['nodes']==2*sum(orth['arb']['leaves'].values())-1
    from ambient import bounds
    res=dict(area=str(AREA),systole_cap=str(CAP),product=str(PRODUCT),bins=len(rows),pairs=pairs,
             same_margin=bounds(worst_same)[0],distinct_margin=bounds(worst_other)[0],
             integer_nodes=sum(json.loads(f.read_text())['nodes'] for f in OUT.glob('bin_*_integer.json')),
             alternate_nodes=sum(json.loads(f.read_text())['cover']['nodes'] for f in OUT.glob('bin_*_float.json')))
    (OUT/'join.json').write_text(json.dumps(res,indent=2)+'\n')
    print(res,flush=True)


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--indices',type=int,nargs='*');ap.add_argument('--exact',action='store_true')
    ap.add_argument('--join',action='store_true')
    ap.add_argument('--orthogonal',action='store_true')
    ap.add_argument('--replay',type=Path)
    opt=ap.parse_args();ctx.prec=160
    if opt.replay:replay(opt.replay.resolve())
    elif opt.orthogonal:orthogonal()
    elif opt.join:join()
    else:cover(opt.indices if opt.indices else range(len(boundaries())-1),opt.exact)
