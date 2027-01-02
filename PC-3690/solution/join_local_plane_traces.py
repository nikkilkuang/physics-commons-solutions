"""Check both shape traversals, both angular bounds, and exact coverage in each orientation."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
import json

from check_local_plane_traces import trace_identity
from rank23_heat import BLOCK_TRACE_ROWS, PlaneHeat


OUT = Path(__file__).resolve().parent / 'data' / 'plane_local_traces'


def load(path):
    return json.loads(path.read_text())


def check(file, i, side):
    z = load(file)
    assert z['objective'] == 'E3' and z['orientation'] == side and z['sign'] == 1
    assert z['block_trace'] and not z.get('mixed_lifts')
    lo, hi = Q(i,128), Q(i+1,128)
    assert [Q(str(z[k])) for k in ('lo','hi','q','cutv','cutp')] == [lo,hi,Q(73,64),4,Q(13,5)]
    m = PlaneHeat('E3',z['degree'],z['order'],z['mixed'],trace_order=z.get('trace_order',-1))
    assert len(z['coeff']) == len(m.labels) and len(m.hessian) == 4
    w = [Q(str(z['coeff'][j])) for j in m.hessian]
    cone = [sum(a*r[k] for a,r in zip(w,BLOCK_TRACE_ROWS)) for k in range(4)]
    assert min(cone) >= 0
    primary = load(file.with_stem(file.stem+'_sign'))
    second = load(OUT/'verified'/(file.stem+'_angles.json'))
    assert primary['source'] == second['source'] == file.name
    assert [s['slot'] for s in primary['slots']] == list(range(4)) and len(second['slots']) == 4
    assert primary['T'] == second['T'] == 72
    signs = [Q(primary['offset'][0])-Q(primary['loss']), Q(second['offset'])-Q(second['loss'])]
    nodes = [0,0]
    for d, count in ((2,1),(3,30)):
        name = f'{file.stem}_d{d}.json'
        a,b = load(OUT/'shapes'/name),load(OUT/'verified'/name)
        assert a['source'] == b['source'] == file.name and a['dim'] == b['dim'] == d
        assert a['version'] == 2 and b['ok'] and len(b['orders']) == count
        assert Q(a['goal']) == Q(str(z['parts'][d-2])) - (Q(17,100) if d == 2 else Q(26,100))
        assert Q(b['goal']) == Q(a['goal'])-Q(1,1600)
        assert [v['index'] for v in a['orders']] == list(range(count))
        for row in a['orders']:
            assert 'open' not in row and 2*(row['values']+row['geometry']) == row['nodes']+1
            assert not row['values'] or Q(row['lower'])>Q(a['goal'])
            nodes[0] += row['nodes']
        for n,g,k in b['orders']:
            assert k>=0 and (not g or Q(k,b['unit'])>Q(b['goal']))
            nodes[1] += n
        signs[0] += Q(a['goal'])
        signs[1] += Q(b['goal'])
    assert min(signs)>Q(147,2)
    return dict(source=file.name,lo=str(lo),hi=str(hi),side=side,hessian_weights=list(map(str,cone)),
                lower=list(map(str,signs)),shape_nodes=nodes,
                radial=[sum(v['radial'] for v in c['slots']) for c in (primary,second)])


def main(stop):
    assert 129<=stop<=168
    trace_identity()
    rows=[]
    for i in range(128,stop):
        for side in (0,1):
            cases=[f for f in sorted(OUT.glob(f'{side}_{i}_128_*_1_74.0_4*.json'))
                   if 'coeff' in load(f) and not load(f).get('mixed_lifts')]
            for f in cases:
                if all((OUT/'verified'/(f.stem+s)).is_file() for s in ('_angles.json','_d2.json','_d3.json')):
                    rows.append(check(f,i,side))
                    break
            else:raise FileNotFoundError((i,side))
    for side in (0,1):
        rs=[r for r in rows if r['side']==side]
        assert Q(rs[0]['lo'])==1 and Q(rs[-1]['hi'])==Q(stop,128)
        assert all(x['hi']==y['lo'] for x,y in zip(rs,rs[1:]))
    out=dict(endpoint=str(Q(stop,128)),bins=len(rows),lowest=[str(min(Q(r['lower'][j]) for r in rows)) for j in (0,1)],
             nodes=[sum(r['shape_nodes'][j] for r in rows) for j in (0,1)],rows=rows)
    (OUT/f'join_{stop}.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['endpoint'],out['bins'],[float(Q(x)) for x in out['lowest']],out['nodes'])


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('stop',type=int,help='include all closed 1/128 intervals ending at stop/128')
    main(p.parse_args().stop)
