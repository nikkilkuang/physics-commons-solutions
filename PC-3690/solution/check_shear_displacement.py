"""Join the Hessian and fibre certificates and verify the displacement inequalities."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb

DATA=Path(__file__).resolve().parent/'data'


def exact(value):
    q=F(str(value));return arb(q.numerator)/q.denominator


def read(stem):return json.loads((DATA/(stem+'.json')).read_text())


def census():
    rows=[]
    for key,obj,tag,radius,reference,ceil,cap in [
        ('W','Wilson','29_W',F(9,200),'26.231529092','26.27','18.001'),
        ('E','E3','37_E',F(17,640),'68.831070127','68.94','56.001')]:
        curvature=[]
        for prefix,strong in [('min',True),('shape',False)]:
            stem=f'{prefix}_hess_{key}_'+('tight' if strong else 'low')
            rec=read(stem);first=read(stem+'_checked' if strong else f'shape_hess_{key}_checked');second=read(stem+'_audit')
            assert rec['regular']==(not strong) and rec['objective']==obj and F(rec['ref'])==F(reference if strong else ceil)
            assert F(rec['q'])==(F(39,32) if strong else F(37,32)) and F(rec['area'])==(F(151,128) if strong else F(73,64))
            limit=F('9.901' if obj=='Wilson' else '29.701') if strong else F(cap)
            assert first['objective']==second['objective']==obj and F(str(first['upper']))<limit and F(str(second['upper']))<limit
            sectors={(s,k) for s in range(4) for k in ['axis','cross','outside']+(['inside'] if s>=2 else [])}
            assert {(u['slot'],u['sector']) for u in first['covers']}=={(u['slot'],u['sector']) for u in second['stats']}==sectors
            assert len(first['covers'])==len(second['stats'])==len(sectors) and second['tensor_tests']==210
            curvature.append(dict(source=stem,first=first['upper'],second=second['upper'],
                                  first_cells=sum(u['count'] for u in first['covers']),second_cells=sum(u['leaves'] for u in second['stats'])))
        t=read('section_'+tag+'_checked');g=read('section_'+tag+'_grid')
        assert t['objective']==g['objective']==obj and t['goal']==g['goal']
        assert not t['open'] and not g['open'] and g['slack']>0 and len(t['rows'])==64
        assert {v['mask'] for v in t['rows']}==set(range(64)) and all(v['open']==0 and v['nodes']==2*v['closed']-1 for v in t['rows'])
        assert g['nodes']==2*g['leaves']-4**6 and t['nodes']==sum(v['nodes'] for v in t['rows'])
        r=exact(radius); q=exact('39/32')*(-(arb(4)/5).sqrt()*r).exp();a=exact('151/128')*(-(arb(6)/5).sqrt()*r/2).exp()
        upper=exact(reference)+exact(cap)*r*r/2
        assert q>exact('37/32') and a>exact('73/64') and upper<exact(t['goal']) and upper<exact(ceil)
        rows.append(dict(objective=obj,radius=str(radius),endpoint_upper=str(upper),torus_lower=t['goal'],
                         floor_q=str(q),floor_area=str(a),curvature=curvature,half_circle_nodes=t['nodes'],periodic_nodes=g['nodes']))
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path);a=p.parse_args();z=census()
    if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
    for v in z:print(v['objective'],v['radius'],v['endpoint_upper'],v['curvature'])
