"""Join the angular and compact-shape proofs; check the closed area census exactly."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

DATA=Path(__file__).resolve().parent/'data'


def read(path):
    return json.loads(path.read_text())


def records(mode):
    group='broad' if mode=='broad' else 'local' if mode=='local' else 'extended'
    shapes={'broad':'plane_shape_global_v2','local':'plane_shape_local_v2','extended':'plane_shape_extended'}[group]
    for obj in (['E3'] if mode=='local' else ['E3','Wilson']):
        for o in range(2):
            if mode=='broad':
                cases=[(DATA/('plane_bern_'+('f' if obj=='E3' else 'w')+str(o)+'a.json'),F('1.0554'),F(9,8))]
            else:
                source=DATA/('minimum_area_local' if mode=='local' else 'minimum_area_'+obj.lower())
                ids=range(124,128) if mode=='local' else range(144,151)
                cases=[(source/f'{obj}_{o}_{i}_128.json',F(i,128),F(i+1,128)) for i in ids]
            for path,low,high in cases:
                yield group,DATA/shapes,path,obj,o,low,high


def summarize(require_audit=True):
    rows=[]
    for mode in ['broad','local','extended']:
        for group,directory,path,obj,o,lo,hi in records(mode):
            z=read(path)
            q=F(9,8) if mode=='local' else F(39,32)
            assert (z['objective'],z['orientation'],z['sign'])==(obj,o,1)
            assert list(map(lambda k:F(str(z[k])),('lo','hi','q','cutv','cutp')))==[lo,hi,q,F(4),F(13,5)]
            sg=read(path.with_name(path.stem+'_sign.json'))
            assert sg['source']==path.name and len(sg['slots'])==4
            signs=[F.from_float(sg['offset'][0])-F.from_float(sg['loss'])]
            angular=[sum(c['radial'] for c in sg['slots'])]
            if require_audit:
                other=read(DATA/'plane_angle_audit'/(path.stem+'_angles.json'))
                assert other['source']==path.name and len(other['slots'])==4
                signs.append(F.from_float(other['offset'])-F.from_float(other['loss']))
                angular.append(sum(c['radial'] for c in other['slots']))
            counts=[]; recount=[]
            for d,n in [(2,1),(3,30)]:
                name=path.stem+f'_d{d}.json'
                r=read(directory/name)
                assert (r['version'],r['source'],r['dim'])==(2,path.name,d)
                assert [order['index'] for order in r['orders']]==list(range(n))
                assert all('open' not in t and 2*(t['values']+t['geometry'])==t['nodes']+1
                           and (t['values']==0 or F.from_float(t['lower'])>F(r['goal']))
                           for t in r['orders'])
                signs[0]+=F(r['goal']);counts.append(sum(t['nodes'] for t in r['orders']))
                if require_audit:
                    a=read(DATA/f'plane_shape_{group}_check'/name)
                    assert (a['dim'],a['ok'],a['source'])==(d,True,path.name)
                    assert len(a['orders'])==n
                    assert all(b>=0 and (g==0 or F(b,a['unit'])>F(a['goal'])) for _,g,b in a['orders'])
                    signs[1]+=F(a['goal']);recount.append(sum(t[0] for t in a['orders']))
            ref=F('73.5' if mode=='local' else '68.831070127' if obj=='E3' else '26.231529092')
            assert min(signs)>ref,(path.name,list(map(float,signs)))
            rows.append(dict(group=group,source=path.name,objective=obj,side=o,lo=str(lo),hi=str(hi),
                             reference=str(ref),lower=[str(v) for v in signs],angular=angular,
                             shape_nodes=counts,audit_nodes=recount))
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--primary-only',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args();rows=summarize(not a.primary_only)
    for group,obj in sorted({(z['group'],z['objective']) for z in rows}):
        s=[z for z in rows if z['group']==group and z['objective']==obj]
        print(group,obj,len(s),[float(min(F(z['lower'][i]) for z in s)) for i in range(len(s[0]['lower']))],
              sum(sum(z['shape_nodes']) for z in s),sum(sum(z['audit_nodes']) for z in s))
    if a.out:a.out.write_text(json.dumps(rows,indent=2)+'\n')
