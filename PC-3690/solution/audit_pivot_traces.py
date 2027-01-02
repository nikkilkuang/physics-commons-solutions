"""Exact whole-box comparison at samples from the finite pivot traversal."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from itertools import product
from math import lcm
import json
from pathlib import Path
import subprocess

from flint import arb
import sympy as sp

from pivot_chart import OUT


def floats(line):
    return [F.from_float(float(v)) for v in line.split()]


def integral(values):
    denominator=lcm(*(x.denominator for x in values))
    return denominator,[x.numerator*(denominator//x.denominator) for x in values]


def max_vertex(lo,hi,axes,matrices,threshold):
    # Intersect an axis-aligned log box with the exact determinant hyperplane.
    pivots=set()
    for j in range(5):
        others=[k for k in range(5) if k!=j]
        for bits in product((0,1),repeat=4):
            p=[F(1)]*5
            for k,b in zip(others,bits):
                p[k]=(lo,hi)[b][k];p[j]/=p[k]
            if lo[j]<=p[j]<=hi[j]:
                pivots.add(tuple(p+[1/x for x in p]))
    assert pivots
    corners=[integral(list(q)) for q in pivots]
    coeff=[]
    for m in matrices:
        s=sp.Matrix(m)
        assert s==s.T and s.is_positive_semidefinite
        coeff.append([x for row in m for x in row])
    md,mm=integral(coeff[0]+coeff[1])
    largest=None
    for chosen in product((0,1),repeat=len(axes)):
        n=sp.eye(5)
        for t,(i,j) in enumerate(axes):n[i,j]=(lo,hi)[chosen[t]][5+t]
        # Explicit nilpotent polynomial differs from the production inverse recurrence.
        a=n-sp.eye(5)
        it=(sp.eye(5)-a+a**2-a**3+a**4).T
        assert it.T*n==sp.eye(5)
        raw=[F(x) for mat in (n,it) for x in mat]
        nd,nm=integral(raw)
        h=[]
        for s in range(2):
            for i in range(5):
                row=nm[25*s+5*i:25*s+5*i+5]
                h.append(sum(x*y*mm[25*s+5*j+k] for j,x in enumerate(row) for k,y in enumerate(row)))
        dn=md*nd**2
        for cd,cp in corners:
            z=F(sum(x*y for x,y in zip(h,cp)),dn*cd)
            largest=z if largest is None else max(z,largest)
    assert largest<threshold,(float(largest),float(threshold))
    return dict(shears=2**len(axes),pivot_vertices=len(corners),margin=float(threshold-largest))


def audit_job(job):
    folder,radius,cap,exe = job
    root=folder if radius==0 else folder/f'tube_{radius}'
    out=folder/f'trace_sample_{radius}.txt'
    rec=folder/f'trace_audit_{radius}.json'
    packet=root/'packets.txt'
    assert packet.exists()
    if rec.exists():return json.loads(rec.read_text())
    scalar=OUT/'tangent_table.txt'
    if (folder/'reflection_heat.json').exists():
        from reflection_heat_input import TABLE, verify_table
        scalar=TABLE/'table.txt';verify_table(root/'input.txt',scalar)
    subprocess.run([str(exe),str(root/'input.txt'),str(packet),str(scalar),str(cap),str(out),'1'],check=True)
    with out.open() as f:
        nd,nodes,*hits=map(int,f.readline().split())
        aa=list(map(int,f.readline().split()))
        axes=list(zip(aa[::2],aa[1::2]))[:nd]
        results=[]
        for k,hit in enumerate(hits):
            if not hit:continue
            ix,val=f.readline().split();assert int(ix)==k
            threshold=F.from_float(float(val));lo,hi=[floats(f.readline()) for _ in range(2)]
            m=[[floats(f.readline()) for _ in range(5)] for _ in range(2)]
            results.append(dict(kind=k,**max_vertex(lo,hi,axes,m,threshold)))
        assert not f.read().strip()
    obj=dict(input=str(folder.resolve()),radius=radius,first_nodes=nodes,hits=hits,traces=results)
    rec.write_text(json.dumps(obj)+'\n')
    return obj


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folders',type=Path,nargs='+');p.add_argument('--radius',type=int,default=0)
    p.add_argument('--nodes',type=int,default=3500);p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--exe',type=Path,default=OUT.parents[2]/'.build'/'pivot'/'trace')
    a=p.parse_args()
    jobs=[(f,a.radius,a.nodes,a.exe) for f in a.folders if (f/'charges.npz').exists() and (a.radius==0 or (f/f'tube_{a.radius}'/'packets.txt').exists())]
    with ProcessPoolExecutor(a.jobs) as pool:
        for r in pool.map(audit_job,jobs):print(Path(r['input']).name,r['first_nodes'],r['hits'],[t['margin'] for t in r['traces']],flush=True)
