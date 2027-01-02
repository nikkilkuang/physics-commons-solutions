"""Audit the marked least-plane coordinates, physical charges, and both energy orientations."""
import argparse
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess

import numpy as np
from flint import arb, ctx
import sympy as sp

from audit_rational_tangents import compare
from check_pivot_inputs import center, check_charge_packet
from check_rational_pivot import audit as physical
from pivot_chart import OUT, base


def audit_root(path, model):
    assert model.b == sp.eye(5) and model.det == 1
    a, amin, amax = arb(39)/32, arb(151)/128, arb(327)/250
    root = arb(3).sqrt()
    lower = [a, 3*a/4, arb(1), arb(3)/4, arb(9)/16]
    upper = [2*amax/root, amax**2/a, (arb(4)/3)/amin.root(3)**2,
             2/(root*amin), 1/a]
    cuts = {3: amin**2, 28: 1/amax**2, 4: arb(1), 12: a/amax**2}
    axes = list(combinations(range(5),2))
    with (path/'input.txt').open() as fp:
        shear,nc,nk,nv,ng,ns = map(int,fp.readline().split())
        assert (shear,nc,ns) == (10,4,0)
        lo,hi = [[arb(float(x)) for x in fp.readline().split()] for _ in range(2)]
        assert all(l <= L and U <= h for l,h,L,U in zip(lo,hi,lower,upper))
        assert lo[5:] == [0 if j==i+1 else -.5 for i,j in axes] and hi[5:] == [.5]*10
        assert [tuple(map(int,fp.readline().split())) for _ in axes] == axes
        for _ in range(nc):
            mask,val=fp.readline().split()
            assert 0 < arb(float(val)) <= cuts.pop(int(mask))
        assert not cuts
        for _ in range(nk):
            i,*v=map(int,fp.readline().split())
            assert 0 <= i < 4 and any(v) and all(t in (-1,0,1) for t in v)
            assert all(t==0 or j>=i and j//2==0 for j,t in enumerate(v)) if i<2 else all(t==0 or j>=i for j,t in enumerate(v))
        for _ in range(nv):
            s,cut,*v=fp.readline().split();u=np.array(v,int)
            assert int(s) in (0,1) and len(u)==5 and np.gcd.reduce(abs(u))==1 and arb(float(cut))<=a
        rows=json.loads((path/'centers.json').read_text());assert len(rows)==ng
        for r in rows:center(r,np.fromstring(fp.readline(),sep=' ').reshape(2,5,5),model)
        assert not fp.read().strip()
    return dict(axes=shear,length_probes=nv,projected_probes=nk,centers=ng)


def audit_tangents(path, model, samples, exe):
    data=np.load(path/'charges.npz'); lab=data['rows']; offsets=data['offsets']
    points=np.load(path/'support_points.npy')
    selected=points[np.linspace(0,len(points)-1,samples,dtype=int)]
    piv=np.exp(np.c_[selected[:,:4],-selected[:,:4].sum(1)])
    points=np.column_stack((piv,selected[:,4:]))
    with (path/'packets.txt').open() as f:offset=list(map(float,f.readline().split()[1:]))
    rec=[]
    with TemporaryDirectory(dir=OUT.parents[2]/'.build'/'scratch') as tmp:
        inp=Path(tmp)/'probes.txt';np.savetxt(inp,points,fmt='%.17g')
        for orientation in (0,1):
            out=subprocess.check_output([exe,path/'input.txt',path/'packets.txt',OUT/'tangent_table.txt',
                path/'physical_charges.txt',inp,str(orientation)],text=True)
            it=iter(out.splitlines())
            for point in points:
                packet,n=map(int,next(it).split())
                ref=[list(map(int,next(it).split())) for _ in range(2)]
                knots=np.fromstring(next(it),dtype=np.int64,sep=' ')
                obj=[(float(next(it)),[np.fromstring(next(it),sep=' ').reshape(5,5) for _ in range(2)]) for _ in range(2)]
                labels=lab[offsets[packet]:offsets[packet+1]]
                assert n==len(labels)==len(knots)
                z=compare(labels,knots,ref,obj,model,offset,reciprocal=bool(orientation))
                rec.append(dict(orientation=orientation,packet=packet,point=point.tolist(),**z))
            assert next(it,None) is None
    return rec


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--samples',type=int,default=3)
    p.add_argument('--exe',type=Path,default=OUT.parents[2]/'.build'/'pivot'/'marked_witness')
    args=p.parse_args();ctx.prec=192
    folder=OUT/'14_0_0_least';model=base(14,0,0)
    result=audit_root(folder,model)
    result['templates'],result['charge_rows']=check_charge_packet(folder,model,[np.eye(5,dtype=np.int64)]*2,[1,1])
    result['physical']=physical(folder)
    result['supports']=audit_tangents(folder,model,args.samples,args.exe)
    (folder/'marked_input_audit.json').write_text(json.dumps(result)+'\n')
    print({k:v for k,v in result.items() if k!='supports'},'support checks',len(result['supports']))
