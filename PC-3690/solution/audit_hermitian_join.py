"""Check completed four-dimensional families from the two independent polynomial representations."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
import gzip
import json
from pathlib import Path

import sympy as sp

from hermitian_chebyshev import rebase

OUT=Path(__file__).resolve().parent/'data/hermitian_local'


def get(path):
    raw=path.read_bytes()
    if path.suffix=='.gz':raw=gzip.decompress(raw)
    return json.loads(raw)


def main(families, streamed=False):
    tag=''.join(map(str,families));joined=get(OUT/f'joined_{tag}.json')
    mirror_prefix='exceptional_mirrors_' if streamed else 'mirror_check_'
    mirrors={(v['mode'],v['family'],v['chart'],v['patch'],v['key']):v for v in get(OUT/f'{mirror_prefix}{tag}.json')}
    seen=set();n=points=coeff_tests=0;degree=set();summary=[]
    for f,doc in zip(families,joined):
        assert doc['family']==f
        total=[0,0];npiece=0
        for j in doc['reps']:
            name=f'chart_{f:02}_{j:02}'
            manifest=get(OUT/(name+'.json.gz'));base={v[0]:v[2:] for v in manifest['rows'] if v[1]=='patch'}
            audit=get(OUT/'domain_audit'/(name+'.json'))
            assert set(base)==set(audit['patches']);npiece+=len(base)
            physical=get(OUT/'physical_audit'/(name+'.json'))
            for v in physical['samples']:
                for j0 in range(4):
                    lo,hi=v['direct'][j0];intervals=[v['jet'][j0],*(z['ranges'][j0] for z in v['models'])]
                    assert max(lo,*[r[0] for r in intervals])<=min(hi,*[r[1] for r in intervals])
                points+=1
            for ix,mode in enumerate(['models','bernstein']):
                files=sorted((OUT/mode/name).glob('*.json.gz'))
                assert {(p.name[:-8] if p.name!='root.json.gz' else '') for p in files}==set(base)
                for p in files:
                    z=get(p);assert z['box']==base[z['head']]
                    actual=Counter(v[1] for v in z['records']);assert actual==z['tally'] and not actual['open']
                    total[ix]+=z['nodes'];n+=1
                    for a in z['models']:degree.update(a['degrees'])
                    for key,kind,*args in z['records']:
                        if kind!='mirror':continue
                        ident=(mode,f,j,z['head'],key);v=mirrors[ident];seen.add(ident)
                        assert args[0]==v['mirror'] and len(v['direction'])>=1
                        low=min(r[1] for r in v['cells']);high=max(r[2] for r in v['cells'])
                        assert v['interval']==[low,high] and (low>0 or high<0)
        assert total==doc['nodes'] and npiece==doc['manifest']['patch'];summary.append([f,npiece,*total])
    assert seen==set(mirrors)
    x=sp.symbols('x');dmax=max(degree)
    for sign in (-1,1):
        t=rebase(dmax,sign)
        for k in range(dmax):
            actual=sum(sp.Rational(Fraction(float(t[h,k])))*sp.chebyshevt(h,x) for h in range(dmax))
            assert sp.expand(actual-sp.chebyshevt(k,(x+sign)/2))==0;coeff_tests+=1
    result=dict(families=summary,patch_outputs=n,physical_gradient_points=points,mirrors=len(seen),exact_basis_changes=coeff_tests)
    prefix='join_audit_stream_' if streamed else 'join_audit_'
    (OUT/f'{prefix}{tag}.json').write_text(json.dumps(result,indent=2)+'\n');print(result)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('families',type=int,nargs='+');p.add_argument('--streamed',action='store_true')
    a=p.parse_args();main(a.families,a.streamed)
