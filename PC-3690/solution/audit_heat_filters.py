"""Check the interval-zero operation across the working heat certificates.

The selected axial proofs are run in full. The other modes rebuild exactly the
radials used by the independent enclosure, and count any positive-width interval
containing zero. The numerical part of a legacy record is reusable when that
operation never occurred. Positive counts are reported for further checking.
"""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from flint import arb, ctx

from ambient import bounds
from check_axis_functional import Radial
from flat_support import DATA

OUT=DATA/'interval_filter_audit'/'heat'


def read(f):return json.loads(f.read_text())


def jobs(group):
    if group=='axial':
        for r in read(DATA/'local_minimum_domain.json')['records']:
            yield (r['source'],r['piece'])
    if group=='critical':
        from check_critical_floor import selection
        yield from selection()
    if group=='extremal':
        from check_extremal_systoles import ENDS
        for obj,(lo,hi,goal) in ENDS.items():
            for side in (0,1):
                for i in range(lo,hi):yield (obj,side,i)
    if group=='polar':
        paths={f for rule in ('polar_survey_*/*.json','local_ceiling_*/*.json','pointwise_floor/*.json',
                              'stationary_floor/*.json','graph_six_certificates/*.json') for f in DATA.glob(rule)}
        for f in sorted(paths):
            z=read(f).get('spec',{})
            if all(t in z for t in ('coeff','obj','order','mixed','lo','hi','orientation')):
                yield (str(f.relative_to(DATA)),)
    if group=='quotient':
        census=read(DATA/'quotient_heat/census.json')
        for r in census['witnesses']:yield ('quotient_heat/'+r['source'],)
    if group=='plane':
        from check_least_plane import records
        for mode in ('broad','local','extended'):
            for _,_,f,*rest in records(mode):yield (str(f.relative_to(DATA)),)
    if group=='matrix':
        for folder in ('matrix_sector','matrix_survey','center_matrix','equal_matrix','frame_matrix'):
            for f in sorted((DATA/folder).glob('*.json')):
                z=read(f)
                if isinstance(z,dict) and all(k in z for k in ('heat','derivative','gradient','shells','shape','sector')):
                    yield (str(f.relative_to(DATA)),)
    if group=='annular':
        for f in sorted((DATA/'annular/outward').glob('*.json')):
            yield ('annular/proposals/'+f.name,)


def operate(group,arg):
    if group=='axial':
        import replay_axial
        replay_axial.CACHE=OUT/'axial_replays'
        replay_axial.CACHE.mkdir(parents=True,exist_ok=True)
        z=replay_axial.test_piece((DATA/arg[0],arg[1]),fresh=True)
        return dict(minimum=z['minimum'],nodes=z['leaves'])
    if group=='critical':
        from check_critical_floor import audit
        return audit(arg)
    if group=='extremal':
        from check_extremal_systoles import verify_arg
        return verify_arg(arg)
    path=DATA/arg[0];z=read(path)
    if group=='polar':
        from polar_proof import Proof
        ctx.prec=190 if 'graph_six_certificates' in path.parts else 192
        m=Proof(z['spec']);m.combination(m.o,[arb(1)]*(m.S+1))
        return dict(degree=m.degree,order=m.order)
    if group=='quotient':
        from audit_quotient_heat import Replay
        ctx.prec=184;m=Replay(z['witness']);b=m.b;b.combination(b.o,[arb(1)]*(b.S+1))
        return dict(degree=b.degree,order=b.order)
    if group=='plane':
        from check_plane_angles import rows
        from plane_angle_check import ProjectedProof
        ctx.prec=184;m=ProjectedProof(z)
        for s in range(4):
            for tag in ([0] if s<2 else [1,3] if m.o==s%2 else [0,2]):rows(m,s,tag)
        ctx.prec=176;m=ProjectedProof(z)
        for s in (m.o, m.o+2):
            p=1+s//2;f=m.pure(s);f.dilation(p).scale(arb(1)/p)
        return dict(degree=m.degree,order=m.order)
    if group=='matrix':
        from matrix_scalar_bound import setup, A, ins
        from matrix_sector import rate_supports
        ctx.prec=160;_,kernels=setup(z);hi=A(ins(z['shape'][1]))
        v=2*(4*hi/5).sqrt().sinh()+hi/5
        supports=rate_supports(z.get('physical_sector'),z['sector'],*z['shape'])
        for s,(f,g) in enumerate(kernels):
            p=1+s//2;side=s%2^z['reverse']
            f.dilation(p);g.dilation(p).plus(g.scale(-p))
            supp=supports[2*(p-1)+side] if supports else None
            for t in (max(-v,A(supp.rate_lo)/p),min(v,A(supp.rate_hi)/p)) if supp else (-v,v):f.plus(g.scale(t))
        return dict(degree=z['degree'])
    if group=='annular':
        from geodesic_verify import config
        from verify_spectral import A
        ctx.prec=176;_,kernels=config(z,path)
        for s,(f,g) in enumerate(kernels):
            p=1+s//2;bp=(arb(p*(5-p))/5).sqrt()
            d=f.dilation(p);d.dilation(p).plus(d.scale(-p))
            d=g.dilation(p).plus(g.scale(-p));d.dilation(p).plus(d.scale(-2*p))
            from angular_spectrum import slot_domain
            for k in slot_domain(z,s):f.plus(g.scale(k*bp))
        return dict(degree=z['degree'])
    raise ValueError(group)


def run(task):
    group,arg=task
    name=sha256(json.dumps(arg).encode()).hexdigest()[:24]
    out=OUT/group/(name+'.json');out.parent.mkdir(parents=True,exist_ok=True)
    version=2 if group in ('polar','quotient','plane','annular') else 1
    if out.exists():
        old=read(out)
        if old.get('version',1)==version:return old
    initial=Radial.__init__;count=0;widest=0.;start=perf_counter()
    def track(self,poly=None,terms=None):
        nonlocal count,widest
        initial(self,poly,terms)
        for c in self.k.values():
            x=arb(c)
            if x.contains(0) and not x.is_zero():
                count+=1;widest=max(widest,bounds(abs(x))[1])
    Radial.__init__=track
    try:
        answer=operate(group,arg)
    finally:Radial.__init__=initial
    result=dict(version=version,group=group,arguments=arg,overlaps=count,widest=widest,result=answer,seconds=perf_counter()-start)
    temp=out.with_suffix('.new');temp.write_text(json.dumps(result,separators=(',',':'))+'\n');temp.replace(out)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('groups',nargs='+',choices=('axial','critical','extremal','polar','quotient','plane','matrix','annular'))
    p.add_argument('--jobs',type=int,default=1);args=p.parse_args()
    for g in args.groups:
        tasks=[(g,j) for j in jobs(g)];assert tasks and len({json.dumps(x) for x in tasks})==len(tasks)
        print('begin',g,len(tasks),flush=True)
        checked=[];hits=Counter()
        with ProcessPoolExecutor(args.jobs) as pool:
            for f in as_completed([pool.submit(run,t) for t in tasks]):
                r=f.result();checked.append(r);hits['records']+=1;hits['overlap_cases']+=bool(r['overlaps']);hits['overlaps']+=r['overlaps']
                if len(checked)%50==0:print(g,dict(hits),flush=True)
        print('finished',g,dict(hits),flush=True)
        res=dict(summary=dict(hits),widest=max(r['widest'] for r in checked),records=sorted(checked,key=lambda r:r['arguments']))
        (OUT/(g+'.json')).write_text(json.dumps(res,separators=(',',':'))+'\n')
