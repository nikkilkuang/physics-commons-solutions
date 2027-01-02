"""Check the fixed-locus chart cover and every link between recorded frontiers."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from flint import arb, ctx
import numpy as np
import sympy as sp

from check_real_blocks import compare_constraints, verify_family
from flat_support import DATA
from pivot_chart import OUT, base
from real_block_charts import factor_file


def read(path):
    return json.loads(path.read_text())


def check_input(inp, pack, dim, family, chart, radius):
    inp, pack = Path(inp).resolve(), Path(pack).resolve()
    assert inp.name == 'input.txt' and pack == inp.with_name('packets.txt')
    folder = inp.parent
    if radius:
        assert folder.name == f'tube_{radius}'
        folder = folder.parent
    meta = read(folder/'domain.json')
    assert (meta['dimension'], meta['family'], meta['chart'], meta['prefix'], meta['global_min']) == (dim, family, chart, '', False)
    audit = read(folder/'input_audit.json')
    assert audit['templates'] > 0 and audit['charge_rows'] > 0 and audit['centers'] == meta['centers']
    if radius:
        d = arb(radius)/1000
        co = (d/arb(2).sqrt()).cosh()
        assert arb(39)/32/co > arb(19)/16
        assert arb(151)/128/co.sqrt() > arb(19)/32*arb(3).sqrt()
        assert arb(19)/16 > (arb(513)/512)**2 and arb(19)/32*arb(3).sqrt() > arb(513)/512
        with inp.open('rb') as a, (folder/'input.txt').open('rb') as b:
            x, y = a.readline().split(), b.readline().split()
            assert x[:-1] == y and arb(float(x[-1])) < 6 + (arb(119)/25)/co
            assert a.read() == b.read()
        with pack.open('rb') as a, (folder/'packets.txt').open('rb') as b:
            x, y = a.readline().split(), b.readline().split()
            assert len(x) == len(y) == 3 and x[0] == y[0]
            if (folder/'reflection_heat.json').exists():
                from reflection_heat_input import checked_constants
                comparison=checked_constants()
            else:comparison=y[1:]
            for t, v, m in zip(x[1:], comparison, (399,149)):
                assert arb(float(t)) < arb(float(v)) - m*d**4/24
            assert a.read() == b.read()
    return str(folder)


def primary(path, dim, family, chart):
    r = read(path)
    exe, inp, depth, cap, count, samples, packet, table = r['command']
    assert Path(exe).name in ('certify','phase_cert') and Path(table).resolve() == OUT/'tangent_table.txt'
    assert Path(samples).stat().st_size == 0
    folder = check_input(inp, packet, dim, family, chart, 0)
    m = re.search(r'nodes (\d+) maxdepth (\d+) terminals((?: \d+){8}) objectives (\d+) (\d+) open (\d+) tangents (\d+) dynamic_closed (\d+)', path.with_suffix('.log').read_text())
    assert m is not None
    leaves = list(map(int,m[3].split()))
    assert int(m[1]) == r['nodes'] == 2*sum(leaves)-1
    assert r['maxdepth'] == int(m[2]) <= int(depth) and int(m[6]) == r['open'] == sum(leaves[6:]) == 0
    assert leaves == r['leaves'] and sum(leaves)>0
    return dict(nodes=r['nodes'], leaves=leaves, roots=1, files=[str(path)], inputs=[folder])


def joined(paths, dim, family, chart, radius):
    products, uses = {}, defaultdict(list)
    starts = set()
    inputs = {}
    records = []
    all_leaves = np.zeros(8, np.int64)
    nodes = 0
    roots = 0
    for p in paths:
        p = Path(p).resolve()
        assert p not in records
        records.append(p)
        rec = read(p)
        exe, inp, pack, table, src, first, stop, depth, cap, dest, _ = rec['command']
        assert Path(exe).name in ('batch_v2','batch_resume','batch_rational','batch_vertices')
        from reflection_heat_input import verify_table
        verify_table(inp,table)
        assert p == Path(dest).resolve().with_suffix('.json')
        if inp not in inputs: inputs[inp] = check_input(inp,pack,dim,family,chart,radius)
        if Path(exe).name in ('batch_rational','batch_vertices'):
            folder=Path(inputs[inp]);physical=read(folder/'physical_audit.json')
            assert physical['folder']==folder.name and physical['rows']==read(folder/'input_audit.json')['charge_rows']
        assert Path(pack).resolve() == Path(inp).resolve().with_name('packets.txt')
        a,b = int(first),int(stop)
        assert rec['first']==a and rec['stop']==b and a<b and int(depth)==rec['depth'] and int(cap)==rec['cap']
        x = np.loadtxt(p.with_suffix('.txt'),dtype=np.int64,ndmin=2)
        assert x.shape == (b-a,12) and np.array_equal(x[:,0],np.arange(a,b))
        assert (x[:,1:]>=0).all() and (x[:,3]>=x[:,2]).all()
        assert x[0,2]==0 and np.array_equal(x[1:,2],x[:-1,3])
        assert np.array_equal(x[:,3]-x[:,2],x[:,10:].sum(1)) and np.array_equal(x[:,1],2*x[:,4:].sum(1)-1)
        z = p.with_suffix('.bin')
        n = int(x[-1,3])
        assert z.stat().st_size == 16*(dim+1)*n and z not in products and rec['open']==n
        assert rec['nodes']==int(x[:,1].sum()) and rec['leaves']==x[:,4:].sum(0).tolist()
        if n:
            mat = np.memmap(z,dtype='=f8',mode='r',shape=(n,2,dim+1))
            assert np.all(np.isfinite(mat)) and np.all(mat[:,0]<=mat[:,1])
        parent = 'ROOT' if src=='ROOT' else Path(src).resolve()
        if parent=='ROOT':starts.add(z)
        uses[parent].append((a,b,z))
        products[z] = n
        nodes += rec['nodes']; roots += b-a; all_leaves += x[:,4:].sum(0)
    assert len(starts)==1
    visited=set()
    def verify(src, n):
        idx=0
        for a,b,z in sorted(uses.get(src,[])):
            assert a==idx and a<b<=n and z not in visited
            idx=b;visited.add(z)
            verify(z,products[z])
        assert idx==n, (src,idx,n)
    verify('ROOT',1)
    assert set(products)==visited and nodes==2*sum(all_leaves)-roots
    return dict(nodes=nodes, leaves=all_leaves.tolist(), roots=roots, files=list(map(str,records)),inputs=sorted(set(inputs.values())))


def evidence(dim, fam, chart, radius):
    folder = OUT/f'{dim}_{fam}_{chart}_all_cert'
    if (folder/'empty.json').exists():
        m=base(dim,fam,chart)
        compare_constraints(m)
        assert np.any(m.box[0]>m.box[1]) and read(folder/'input_audit.json')=={'empty':True}
        return dict(nodes=0,leaves=[0]*8,roots=0,files=[str(folder/'empty.json')],inputs=[])
    if not radius:
        for f in [folder,OUT/f'{dim}_{fam}_{chart}_all_repair']:
            for p in sorted(f.glob('d*_primary.json')):
                if read(p)['open']==0:return primary(p,dim,fam,chart)
    for s in [folder/f'route_union_{radius}.json',folder/f'completion_{radius}.json',folder/f'fast_completion_{radius}.json',folder/f'center_completion_{radius}.json',folder/f'vertex_completion_{radius}.json',folder/f'rational_completion_{radius}.json']:
        if not s.exists():continue
        row=read(s)
        assert (row['radius'],row['dim'],row['fam'],row['chart'])==(radius,dim,fam,chart)
        if row['open']==0:return joined(row['records'],dim,fam,chart,radius)
    if radius:
        for p in (folder/f'tube{radius}').glob('*.json'):
            r=read(p)
            if r['command'][4]=='ROOT' and r['open']==0:return joined([p],dim,fam,chart,radius)
    return None


def census(dim, radius, require=False):
    ctx.prec=128
    cat={x['id']:x for x in read(DATA/'strata_catalogue.json') if x['dim']==dim}
    rows=read(factor_file(dim))
    out=[];incomplete=[]
    for i,f in enumerate(rows):
        sizes=verify_family(f,cat[f['id']])
        assert len(f['maps'])==sizes[0] and len(set(f['representatives']))==len(f['representatives'])
        for j in f['representatives']:
            e=evidence(dim,i,j,radius)
            if e is None:incomplete.append([i,j])
            else:out.append(dict(family=i,chart=j,**e))
    split=sorted(set(cat)-{f['id'] for f in rows})
    assert len(split)==1
    proj=read(DATA/'split_classes.json')
    p=sp.Matrix(proj[split[0]]['projector'])
    assert p*p==p and 0<p.rank()<5 and all(v.is_Integer for v in p)
    assert all(p.T*sp.Matrix(g)==sp.Matrix(g)*p for g in cat[split[0]]['forms'])
    z=dict(dim=dim,radius=radius,nonsplit=[r['id'] for r in rows],split=split,representatives=[len(r['representatives']) for r in rows],closed=out,incomplete=incomplete)
    z['nodes']=sum(r['nodes'] for r in out);z['leaves']=np.sum([r['leaves'] for r in out],axis=0,dtype=np.int64).tolist()
    (OUT/f'census_{dim}_{radius}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(dim,radius,len(out),incomplete,z['nodes'],z['leaves'],flush=True)
    if require:assert not incomplete


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dim',type=int,choices=(8,10));p.add_argument('--radius',type=int,default=0);p.add_argument('--require',action='store_true')
    a=p.parse_args();census(a.dim,a.radius,a.require)
