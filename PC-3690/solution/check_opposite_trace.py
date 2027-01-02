"""Audit the twelve opposite-systole bands, their gate directions and the fourth A annulus."""
import json
from fractions import Fraction as F
from pathlib import Path

from flint import arb, ctx
from check_matrix_physical import spectrum_test, geometry
from flat_support import DATA
from matrix_verify import TARGET
from ambient import bounds
from verify_spectral import A


def audit():
    ctx.prec = 184
    output = {}
    gamma = arb(8).root(5)
    for name, target in TARGET.items():
        for rev in (0, 1):
            records = []
            end = F(17, 25)
            for left, right in [('.68', '.76'), ('.76', '.84'), ('.84', '.905')]:
                weak = '1.405' if left == '.84' and name == 'Wilson' else '1.414125'
                floors = [str(75/64 if name == 'Wilson' else 37/32), weak]
                if rev:
                    floors.reverse()
                tag = f'D5_{name}_{rev}_{float(left):g}_{float(right):g}_' + '_'.join(floors) + '_dual'
                folder = DATA/'matrix_survey'
                z = json.loads((folder/(tag+'.json')).read_text())
                folder = folder/'certified'
                get = lambda k: json.loads((folder/(tag+'_'+k+'.json')).read_text())
                assert z['chart'] == 'D5' and z['objective'] == name and z['reverse'] == rev and not z['sector']
                assert list(map(lambda v: F(str(v)), z['floors'])) == list(map(F, floors))
                assert F(weak) <= F('1.414125') and F(str(z['floors'][1^rev])) == F(weak)
                assert end == F(left) and list(map(lambda v: F(str(v)), z['shape'])) == [end, F(right)]
                end = F(right)
                result, scalar, moment = (get(k) for k in ['all', 'scalar', 'moment'])
                assert result['witness'] == tag+'.json'
                assert len(scalar['tails']) == 4 and all(len(t) == 2 and all(len(v) == 2 and v[1] > 0 for v in t) for t in scalar['tails'])
                assert F(float(scalar['lower'])) <= sum(F(float(t['lower'])) for t in scalar['shells'])
                assert F(moment['lower']) == F(moment['constant']) - F(moment['loss'])
                spectral = next(s for p in sorted(folder.glob(tag+'_spectrum_*.json'))
                                if not (s := json.loads(p.read_text()))['open'] and s['lower'] == result['spectral_lower'])
                assert spectral['nodes'] == 2*(spectral['positive']+spectral['outside'])-1
                assert spectral['depth'] <= 39
                lower = F(float(scalar['base'][0]))+F(float(scalar['lower']))+F(moment['lower'])+F(spectral['lower'])
                assert lower == F(result['lower']) and lower > target
                records.append(dict(witness=tag, bound=bounds(A(lower))[0], nodes=spectral['nodes'], trace_terms=spectrum_test(z)))
            ext = f'A5plus2_{name}_{rev}_6_8_16_0.json'
            src = json.loads((DATA/'annular'/'proposals'/ext).read_text())
            out = json.loads((DATA/'annular'/'outward'/ext).read_text())
            assert src['chart']=='A5plus2' and src['objective']==name and src['reverse']==rev and src['sense']=='energy'
            assert not src.get('spectral_cell') and list(map(F,src['annulus']))==[F(3,8),F(1,2)]
            assert all(F(str(v))==F(75 if name=='Wilson' else 74,64) for v in src['floors'])
            assert len(out['tails'])==4 and all(len(t)==2 and all(len(u)==2 and u[1]>0 for u in t) for t in out['tails'])
            assert out['source']==ext and src['annulus']==out['annulus'] and F(float(out['lower']))>target
            output[f'{name}_{rev}'] = dict(D=records, extension_value=out['lower'])
    d,e=geometry(F(181,200),F(1,2))
    assert all(F(float(x))<F('1.414125') for x in d+e)
    # Independent overdetermined check by rational isolation of powers of
    # z=exp(t/5); the two eigenvalues are z^(-(5-k)) and z^k.
    direct=[]
    for k in range(1,5):
        low, high = F(1), F(2)
        def means(z):
            a,b=z**(k-5),z**k
            return (k*a+(5-k)*b)/5,(k/a+(5-k)/b)/5
        for _ in range(80):
            m=(low+high)/2
            if 5*(sum(means(m))-2)<F(181,200):
                low=m
            else:
                high=m
        upper=bounds(gamma/A(means(low)[0]))[1]
        assert abs(upper-d[k-1])<2e-14
        direct.append(upper)
    assert F('1.414125')**2<2
    return dict(cases=output, D_caps=d, extension_caps=e, direct_rational_D_caps=direct, excluded_at_or_above='1.414125')


if __name__=='__main__':
    z=audit()
    (DATA/'opposite_trace.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z['D_caps'], z['extension_caps'], sum(t['nodes'] for v in z['cases'].values() for t in v['D']))
