"""Join enclosing thresholds at the root of the absolute-minimizer comparisons."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import file_digest
from pathlib import Path
import json
from flint import arb,ctx,fmpq

DATA = Path(__file__).resolve().parent/'data'
P = DATA/'pivot_charts'
M = DATA/'marked_tree'


def A(q):
    r=Q(q)
    return arb(fmpq(r.numerator,r.denominator))


class Records:
    def __init__(self):
        self.hashes={}

    def read(self, name):
        path=DATA/name
        with path.open('rb') as f:
            self.hashes[name]=file_digest(f,'sha256').hexdigest()
        return json.loads(path.read_text())


def closed(intervals, low, high):
    """Prove coverage as a union of closed rational intervals."""
    reachable=Q(low)
    for a,b in sorted((Q(a),Q(b)) for a,b in intervals):
        assert a<=b
        if a<=reachable:
            reachable=max(reachable,b)
    assert reachable>=Q(high)


def check(name):
    ctx.prec=180
    r=Records()
    e3=name=='E3'
    lim = Q('68.831070127' if e3 else '26.231529092')
    anchor, other = ('D5dual','D5') if e3 else ('D5','D5dual')
    exact=r.read('marked_tree/comparison_anchors.json')['levels']
    shells=r.read('marked_tree/comparison_anchor_shells.json')['forms']
    for ref in (anchor,other):
        assert arb(exact[ref][name]).overlaps(arb(shells[ref][name][0]))
    assert arb(exact[anchor][name])<A(lim)<arb(exact[other][name])
    stat=r.read('stationary_systole_76.json')
    assert Q(stat['squared_floor'])==Q(19,16) and Q(stat['objectives'][name]['least'])>lim
    polar=r.read(f'polar_floor_{name}.json')
    floor=Q(79,64) if e3 else Q(159,128)
    qh=r.read('quotient_heat/census.json')
    assert qh['complete'] and Q(qh['lengths'][name])==floor
    area_rows=r.read('least_plane_census.json')
    qtally = atally = 0
    for side in (0,1):
        rows=[v for v in polar['witnesses'] if v['orientation']==side]
        assert all(v['obj']==name and Q(v['other'])<=Q(v['lo']) and Q(v['value'])>lim for v in rows)
        closed([(v['lo'],v['hi']) for v in rows],Q(19,16),Q(39,32))
        rows=[v for v in qh['witnesses'] if v['objective']==name and v['side']==side
              and Q(v['other_floor'])<=Q(v['interval'][0]) and Q(v['lower'])>lim]
        closed([v['interval'] for v in rows],Q(39,32),floor)
        qtally+=len(rows)
        rows=[v for v in area_rows if v['objective']==name and v['side']==side and v['group'] in ('broad','extended')]
        assert all(Q(v['reference'])==lim and min(map(Q,v['lower']))>lim for v in rows)
        closed([(v['lo'],v['hi']) for v in rows],Q(5277,5000),Q(151,128))
        atally+=len(rows)
    assert (Q(39,32)**2)*3/4>Q(5277,5000)**2

    centers=r.read('stationary_center_census_8.json')
    for side in (0,1):
        rows=[v for v in centers['records'] if v['orientation']==side and v['objective']==name]
        assert all(Q(v['lower'])>lim for v in rows)
        closed([v['band'] for v in rows],Q(39,1000),Q(19,25))
    ct=r.read('opposite_trace.json')
    cap=Q(11313,8000)
    for side in (0,1):
        case=ct['cases'][f'{name}_{side}']
        assert len(case['D'])==3 and min(Q(v['bound']) for v in case['D'])>lim
        assert Q(case['extension_value'])>lim
    assert all(Q(t)<cap for a in ('D_caps','extension_caps','direct_rational_D_caps') for t in ct[a])
    products=r.read('product196_check.json')
    assert {(v['chart'],v['index']) for v in products}=={('Aext',-1)}|{('D',k) for k in range(7)}
    assert all(Q(v['floor'])==Q(49,25) and v['largest_normalized_upper']<0 for v in products)

    sections=r.read('paired_sections_census.json')
    a=Q(327,250)
    assert Q(sections['area'])==a and sections['orthogonal_integer']['closed']
    assert sections['orthogonal_arb']['nodes']==2*sum(sections['orthogonal_arb']['leaves'].values())-1
    h0=4*a**4/9
    maxrad=Q(0)
    for v in sections['unit_pairs']:
        l,h,rho,f=map(Q,(v['low_q'],v['high_q'],v['radius'],v['area']))
        assert f**4*h<=a**4 and A(rho)<arb(3).sqrt()*A(l).log()/2
        maxrad=max(maxrad,rho)
    closed([(v['low_q'],v['high_q']) for v in sections['unit_pairs']],h0,cap)
    assert 2*A(maxrad)+arb(3).sqrt()*A(Q(49,25)).log()/2<arb(2).acosh()
    assert a**6>Q(121,100)**3*Q(49,25)*cap

    lift=r.read('frame_lift_bounds_detailed.json')
    assert lift['nodes']==2*(lift['empty']+lift['closed'])-1
    lift2=r.read('frame_lift_bounds_audit.json')
    assert lift2['nodes']==2*(lift2['empty']+lift2['length_bounds'])-1
    limits=[Q(*v) for v in lift['thresholds']]
    assert limits==[Q(283,200),Q(53,32),Q(111,64),Q(111,64),Q(16,9)]
    assert all(Q(value)<end for value,end in zip(lift['upper'],limits))
    integral=r.read('frame_projective/census.json')
    assert integral['nodes']==2*integral['leaves']-integral['pieces'] and integral['pieces']==612

    quartic=531 if e3 else 200
    thick=399 if e3 else 149
    hess=30 if e3 else 10
    cubic=394 if e3 else 133
    htag='E' if e3 else 'W'
    for method in ('primary','independent'):
        for tag,bound in ((name,quartic),(f'thick_{name}',thick),(f'min_hess_{htag}_tight',hess)):
            cert=r.read(f'interval_filter_audit/{tag}_{method}.json')['result']
            assert cert['objective']==name and Q(cert['upper'])<bound
    radius=Q(3,10)
    cosh=(A(radius)/arb(2).sqrt()).cosh()
    assert A(Q(39,32))/cosh>A(Q(19,16))
    assert A(Q(151,128))/cosh.sqrt()>arb(3).sqrt()*19/32
    assert A(lim)+quartic*A(Q(1,2))**4/24<A(Q('70.3' if e3 else '26.77'))
    assert 4*cosh>arb('4.09033749999')
    assert A(Q(39,32))*(-1/(4*arb(2).sqrt())).exp()>1
    assert A(Q(151,128))*(-1/(8*arb(2).sqrt())).exp()>1
    assert 12*hess+Q(quartic,16)<cubic
    adjust=r.read('pivot_charts/radius300_input_checks/reflection_transfer.json')['scalar']
    assert Q(adjust['correction'][int(not e3)])==thick*radius**4/24
    assert A(Q.from_float(float(adjust['trace_threshold'])))<=6+A(Q(119,25))/cosh
    return dict(objective=name,reference=anchor,comparison_ceiling=str(lim),systole_floor=str(floor),
                systole_upper=str(cap),least_area=['151/128',str(a)],length_rows=qtally,
                area_rows=atally,upper_second=hess,upper_third_at_minimum=cubic,
                fourth_bounds=[quartic,thick],mirror_allowance=str(thick*radius**4/24),
                antecedents=r.hashes)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('objectives',nargs='*',default=['Wilson','E3'])
    a=p.parse_args()
    for name in a.objectives:
        assert name in ('Wilson','E3')
        result=check(name)
        (M/f'hypotheses_{name}.json').write_text(json.dumps(result,indent=2)+'\n')
        print({k:v for k,v in result.items() if k!='antecedents'},'sources',len(result['antecedents']))
