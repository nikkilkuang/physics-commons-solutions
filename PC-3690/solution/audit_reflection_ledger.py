"""Bind the rank-one reflection, the accepted chart files and their directed input checks."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from hashlib import file_digest
import json
from pathlib import Path

from flint import arb, ctx
import sympy as sp

from audit_pivot_traces import floats, max_vertex
from audit_rational_tangents import work as test_support
from check_pivot_census import check_input
from check_pivot_inputs import audit as check_labels
from check_rational_pivot import audit as check_physical
from check_real_blocks import verify_family
from pivot_chart import OUT
from real_block_charts import centering, factor_file


HERE=OUT/'radius300_input_checks'


def read(p):
    return json.loads(Path(p).read_text())


def digest(path):
    with Path(path).open('rb') as f:return file_digest(f,'sha256').hexdigest()


def save(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix('.new')
    tmp.write_text(json.dumps(obj,separators=(',',':'))+'\n');tmp.replace(path)


def rank_one():
    row,=read(factor_file(10))
    ident=row['id']
    cat=next(r for r in read(OUT.parent/'strata_catalogue.json') if r['id']==ident)
    B=centering(cat);R=B.inv()*sp.diag(1,1,1,1,-1)*B
    assert R==sp.diag(sp.eye(3),sp.Matrix([[0,-1],[-1,0]]))
    assert (sp.eye(5)-R).rank()==1 and R**2==sp.eye(5)
    assert all(R.T*sp.Matrix(f)*R==sp.Matrix(f) for f in cat['forms'])
    assert sp.Matrix([list(sp.Matrix(f)) for f in cat['forms']]).rank()==11
    charts,actions=verify_family(row,cat)
    assert row['groups']==[[0,1,2,3],[4]] and len(row['representatives'])==15
    return dict(catalogue=ident,centering=B.tolist(),reflection=R.tolist(),
                linear_rank=11,charts=charts,integral_actions=actions,
                representatives=row['representatives'])


def trace_again(folder,chart):
    given=read(folder/'trace_audit_300.json')
    assert Path(given['input']).resolve()==folder and given['radius']==300
    with (folder/'trace_sample_300.txt').open() as f:
        n,count,*hits=map(int,f.readline().split())
        line=list(map(int,f.readline().split()))
        axes=list(zip(line[::2],line[1::2]))[:n]
        assert n==6 and count==given['first_nodes'] and hits==given['hits']
        assert axes==[(i,j) for i in range(4) for j in range(i+1,4)]
        traces=[]
        for k,h in enumerate(hits):
            if not h:continue
            raw=f.readline().split();assert int(raw[0])==k
            t=Fraction.from_float(float(raw[1]))
            lo,hi=floats(f.readline()),floats(f.readline())
            m=[[floats(f.readline()) for _ in range(5)] for _ in range(2)]
            traces.append(dict(kind=k,**max_vertex(lo,hi,axes,m,t)))
        assert not f.read().strip()
    assert traces==given['traces']
    return traces


def audit_folder(args):
    folder,physical=args;folder=Path(folder).resolve();dest=HERE/(folder.name+'.json')
    domain=read(folder/'domain.json');j=domain['chart']
    fields=['input.txt','packets.txt','centers.json','domain.json','charges.npz',
            'tube_300/input.txt','tube_300/packets.txt','trace_sample_300.txt']
    if physical:fields+=['physical_charges.txt']
    marks={k:digest(folder/k) for k in fields}
    if dest.exists():
        z=read(dest)
        if z['files']==marks and z['physical']==physical:return z
    assert domain['dimension']==10 and domain['family']==0
    old=read(folder/'input_audit.json')
    _,rows=check_labels(folder);assert old==rows
    tube=folder/'tube_300'
    assert check_input(tube/'input.txt',tube/'packets.txt',10,0,j,300)==str(folder)
    if physical:
        before=read(folder/'physical_audit.json')
        check_physical(folder)
        assert read(folder/'physical_audit.json')==before
        alt=[]
        if (folder/'reflection_heat.json').exists():
            from reflection_heat_input import TABLE
            alt=[TABLE/'table.txt']
        if not (folder/'rational_support_audit_300.json').exists():test_support((folder.name,300,2,*alt))
        samples=read(folder/'rational_support_audit_300.json')
        assert samples['folder']==folder.name and samples['radius']==300 and samples['samples']
        if alt:assert Path(samples['replacement_table']).resolve()==alt[0].resolve()
        assert all(v['least_cholesky_pivot']>0 and min(v['intercept_slack'])>0 for v in samples['samples'])
    else:samples={'samples':[]}
    traces=trace_again(folder,j)
    assert marks=={k:digest(folder/k) for k in fields}
    z=dict(folder=folder.name,chart=j,files=marks,physical=physical,rational_supports=len(samples['samples']),
           labels=rows,traces=traces)
    save(dest,z);return z


def roots(c,provisional):
    uses=defaultdict(bool);active=Counter()
    for r in c['closed']:
        for f in r['files']:
            rec=read(f)
            if 'command' not in rec:
                assert r['nodes']==0;continue
            cmd=rec['command'];k=Path(cmd[0]).name
            folder=Path(cmd[1]).resolve().parent.parent
            uses[folder]|=k in ('batch_vertices','batch_rational')
            active[k]+=1
    if provisional:
        for fam,j in c['incomplete']:
            origin=OUT/f'10_{fam}_{j}_all_cert'
            for f in [origin/'fronts_300/coarse.json',*(origin/'rational_300').glob('*.json'),
                      *(origin/'vertices_300').glob('*.json'),*(origin/'center_300').glob('*.json'),*(origin/'heatonly_300').glob('*.json')]:
                if not f.is_file():continue
                r=read(f)
                if not isinstance(r,dict) or 'command' not in r:continue
                cmd=r['command'];folder=Path(cmd[1]).resolve().parent.parent
                uses[folder]|=Path(cmd[0]).name in ('batch_vertices','batch_rational')
    return uses,active


def main():
    p=argparse.ArgumentParser();p.add_argument('--provisional',action='store_true')
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    ctx.prec=176;c=read(OUT/'census_10_300.json')
    assert c['radius']==300 and c['dim']==10
    if not a.provisional:assert not c['incomplete'] and len(c['closed'])==15
    uses,active=roots(c,a.provisional);files=[]
    with ProcessPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(audit_folder,(path,phys)) for path,phys in uses.items()]):
            z=f.result();files.append(z);print(z['folder'],z['physical'],len(z['traces']),flush=True)
    assert {z['folder'] for z in files}=={p.name for p in uses}
    proof=rank_one()
    # All entries are integral, including the nontrivial conjugated reflection.
    for key in ('centering','reflection'):
        proof[key]=[[int(x) for x in row] for row in proof[key]]
    records=[v for z in files for v in z['traces']]
    doc=dict(provisional=a.provisional,chart_proof=proof,terminal_records=dict(active),
             folders=sorted(z['folder'] for z in files),physical_folders=sum(z['physical'] for z in files),
             total_charge_rows=sum(z['labels']['charge_rows'] for z in files),
             rational_supports=sum(z['rational_supports'] for z in files),traces=len(records),
             exact_vertices=sum(v['shears']*v['pivot_vertices'] for v in records),
             smallest_trace_margin=min(v['margin'] for v in records))
    save(HERE/('provisional.json' if a.provisional else 'complete.json'),doc)
    print(doc,flush=True)


if __name__=='__main__':main()
