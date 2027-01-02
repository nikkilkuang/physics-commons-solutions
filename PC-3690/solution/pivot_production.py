"""Build directed pivot charts and run finite comparisons, first in dimensions 8 and 10."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from itertools import product
import json
import os
from pathlib import Path
import re
import subprocess
from time import perf_counter

import numpy as np
from flint import arb
from scipy.optimize import linprog
from scipy.stats import qmc
import sympy as sp

from flat_support import DATA
from lines import ball
from pivot_chart import (OUT, add_centers, base, kz_tests, probe_data, read_centers,
                         start_box, subgroup_tests)
from pivot_packets import export as make_packets, representatives
from real_block_charts import factor_file
from stationary_blocks import dgram

CERT = DATA.parent.parent / '.build' / 'pivot' / 'certify'


def supply_points(m, lo, hi, cuts, num, seed):
    # All rejection and LP choices in this routine propose packet centers only.
    rows, rhs = [], []
    for mask, val in cuts:
        rows.append(-sum((m.slopes[i] for i in range(5) if (mask >> i) & 1), np.zeros(4)))
        rhs.append(-np.log(val))
    for i, j in m.axes:
        if j == i+1:
            rows.append(m.slopes[i]-m.slopes[j])
            rhs.append(-np.log(.75))
    rows.extend([m.slopes[-1], -m.slopes[-1]])
    rhs.extend([np.log(hi[4]), -np.log(lo[4])])
    A, b = np.array(rows), np.array(rhs)
    bd = list(zip(np.log(lo[:4]), np.log(hi[:4])))
    starts, ends = np.log(lo[:4]).copy(), np.log(hi[:4]).copy()
    for i in range(4):
        for s in [1, -1]:
            lp = linprog(s*np.eye(4)[i], A_ub=A, b_ub=b, bounds=bd, method='highs')
            if not lp.success:
                return [np.r_[(starts+ends)/2, (lo[5:]+hi[5:])/2]]
            if s==1: starts[i]=lp.x[i] - 1.e-9
            else: ends[i]=lp.x[i] + 1.e-9
    sample = qmc.Sobol(d=4+len(m.axes), scramble=True, seed=seed)
    points = []
    for _ in range(80):
        u = sample.random(256)
        w = starts+(ends-starts)*u[:, :4]
        keep = np.all(w@A.T <= b+1.e-10, axis=1)
        for ww, us in zip(w[keep], u[keep, 4:]):
            a = lo[5:].copy()
            W = m.slopes@ww
            for k, (i,j) in enumerate(m.axes):
                if j==i+1:
                    a[k]=max(a[k],np.sqrt(max(0.,1.-np.exp(W[j]-W[i]))))
            if np.any(a>hi[5:]):continue
            points.append(np.r_[ww, a + (hi[5:] - a)*us])
            if len(points)==num:return points
    return points or [np.r_[(starts+ends)/2,(lo[5:]+hi[5:])/2]]


def center_upper(m, row):
    raw = sp.Matrix(row['raw'])
    change = sp.Matrix(row['basis'])
    assert abs(change.det())==1 and change.T*raw*change==dgram()
    out=[]
    den=1<<31
    for s,P in enumerate((m.b, m.b.inv().T)):
        same = s==row['dual']
        C = P*(raw.inv() if same else raw)*P.T
        sc=m.scale**(1-2*s)*arb(4).root(5)**(1 if same else -1)
        Z=np.empty((5,5),np.int64)
        for i,j in product(range(5), repeat=2):
            e=ball(C[i,j])*sc*den
            z=round(float(e.mid()))
            assert abs(e-z)<1
            Z[i,j]=z
        Z[np.diag_indices(5)]+=5
        assert np.max(abs(Z))<2**52 and np.array_equal(Z,Z.T)
        out.append(Z.astype(float)/den)
    return out


def prepare(dim, fam, j, prefix, tag, n, templates, vector, area, additional, through):
    folder=OUT/f'{dim}_{fam}_{j}_{prefix or "all"}_{tag}';folder.mkdir(parents=True,exist_ok=True)
    m=base(dim,fam,j)
    lo,hi=start_box(m,prefix,dim==14)
    if np.any(lo > hi):
        from check_real_blocks import compare_constraints
        multipliers=compare_constraints(m)
        (folder/'empty.json').write_text(json.dumps(dict(dimension=dim,family=fam,chart=j,prefix=prefix,
                                     log_box=m.box.tolist(),coordinate_certificates=multipliers))+'\n')
        return folder
    cuts=subgroup_tests(m,dim==14);tests=probe_data(m,dim==14);kz=kz_tests(m)
    points=supply_points(m,lo,hi,cuts,n,369508+311*j+179*fam+dim)
    basissize=len(points)
    for f in additional:
        if f.stat().st_size==0: continue
        samples=np.loadtxt(f,ndmin=2)
        points.extend(np.column_stack((np.log(samples[:,:4]),samples[:,5:])))
    centers=read_centers(dim,fam,j)
    for f in OUT.glob(f'{dim}_{fam}_{j}_*/centers.json'):
        for row in json.loads(f.read_text()):
            centers[(int(row['dual']),tuple(v for line in row['raw'] for v in line))]=row
    for i,z in enumerate(points):
        add_centers(centers,m.floating_metric(z,0),through or i>=n)
    rows=list(centers.values())
    inp=folder/'input.txt'
    def ln(f,seq):
        f.write(' '.join(format(float(x),'.17g') if isinstance(x,(float,np.floating)) else str(int(x)) for x in seq)+'\n')
    with inp.open('w') as f:
        ln(f,[len(m.axes),len(cuts),len(kz),len(tests),len(rows),0])
        ln(f,lo);ln(f,hi)
        for ij in m.axes:ln(f,ij)
        for c in cuts:ln(f,c)
        for k,v in kz:ln(f,[k,*v])
        for s,fl,v in tests:ln(f,[s,fl,*v])
        for row in rows:ln(f,np.array(center_upper(m,row)).ravel())
    np.save(folder/'support_points.npy',np.array(points))
    (folder/'centers.json').write_text(json.dumps(rows)+'\n')
    meta=dict(dimension=dim,family=fam,chart=j,prefix=prefix,global_min=dim==14,
              probes=len(tests),centers=len(rows),point_count=len(points),
              shape_tests=cuts,pivot_bounds=[lo.tolist(),hi.tolist()])
    (folder/'domain.json').write_text(json.dumps(meta)+'\n')
    if len(points)>basissize:
        n_extra=max(1,templates//2)
        choices=representatives(np.array(points[:basissize]), templates-n_extra)
        choices+=representatives(np.array(points[basissize:]),n_extra)
        np.save(folder/'template_points.npy',np.array(choices))
    make_packets(folder,templates,vector,area,[])
    return folder


def run(folder, depth, cap, repeat, exe=CERT):
    name=f'd{depth}_n{cap}_{repeat}'
    start=perf_counter()
    cmd=[exe,folder/'input.txt',str(depth),str(cap),'220',folder/f'{name}_open.txt',
         folder/'packets.txt',folder.parent/'tangent_table.txt']
    out=subprocess.run([str(x) for x in cmd],capture_output=True,text=True)
    seconds=perf_counter()-start
    (folder/f'{name}.log').write_text(out.stdout+out.stderr)
    if out.returncode:raise RuntimeError((folder,out.returncode,out.stderr))
    u=re.search(r'(?:^|\n)nodes (\d+) maxdepth (\d+) terminals((?: \d+){8}) objectives (\d+) (\d+) open (\d+) tangents (\d+) dynamic_closed (\d+)\s*',out.stderr)
    assert u
    leaves=list(map(int,u[3].split()))
    data=dict(nodes=int(u[1]),maxdepth=int(u[2]),leaves=leaves,objectives=[int(u[4]),int(u[5])],
              open=int(u[6]),tangents=int(u[7]),dynamic_closed=int(u[8]),seconds=seconds,
              command=[str(x) for x in cmd],mode=repeat)
    assert sum(leaves)*2-1==data['nodes'] and sum(leaves[6:])==data['open']
    (folder/f'{name}.json').write_text(json.dumps(data)+'\n')
    return data


def task(spec):
    dim,fam,j,a=spec
    folder=OUT/f'{dim}_{fam}_{j}_{a.prefix or "all"}_{a.tag}'
    path=folder/f'd{a.depth}_n{a.cap}_{a.run}.json'
    if path.exists():
        r=json.loads(path.read_text())
        return dim,fam,j,r['nodes'],r['open'],r['seconds']
    if not (folder/'charges.npz').exists() and not (folder/'empty.json').exists():
        folder=prepare(dim,fam,j,a.prefix,a.tag,a.points,a.templates,a.vector,a.area,a.additional,a.thorough)
    if (folder/'empty.json').exists():return dim,fam,j,0,0,0.
    rec=run(folder,a.depth,a.cap,a.run,a.exe)
    return dim,fam,j,rec['nodes'],rec['open'],rec['seconds']


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('dim',type=int,choices=(8,10,14));p.add_argument('--families',nargs='+',type=int);p.add_argument('--charts',nargs='+',type=int)
    p.add_argument('--prefix',default='');p.add_argument('--tag',default='cert');p.add_argument('--run',default='primary')
    p.add_argument('--points',type=int,default=100);p.add_argument('--templates',type=int,default=8)
    p.add_argument('--vector',type=float,default=5.75);p.add_argument('--area',type=float,default=2.5)
    p.add_argument('--additional',nargs='*',default=[],type=Path);p.add_argument('--thorough',action='store_true')
    p.add_argument('--depth',type=int,default=40);p.add_argument('--cap',type=int,default=4000000)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--exe',type=Path,default=CERT)
    a=p.parse_args()
    catalogue = [dict(representatives=[0])] if a.dim==14 else json.loads(factor_file(a.dim).read_text())
    specs=[(a.dim,f,j,a) for f,row in enumerate(catalogue) if a.families is None or f in a.families
           for j in row['representatives'] if a.charts is None or j in a.charts]
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for finished in as_completed([pool.submit(task,s) for s in specs]):print('result',*finished.result(),flush=True)
