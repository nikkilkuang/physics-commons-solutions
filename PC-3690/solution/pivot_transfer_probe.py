"""Evaluate the centers of saved reflection-chart frontiers independently of their linear supports."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from ewald import energy,lattice_vectors
from flat_support import REF
from pivot_chart import OUT,base
from stationary_blocks import dgram

def actual(m,x):
    H=m.floating_metric(np.r_[np.log(x[:4]),x[5:]],0)
    G=np.linalg.inv(H)
    value=energy(H,4.2,10.)[1:]
    ss=[];areas=[]
    for A in (H,G):
        v=lattice_vectors(np.linalg.cholesky(A).T,np.sqrt(5.))
        q=np.einsum('ai,ij,aj->a',v,A,v)
        unit=v[q<=3.];P=unit@A@unit.T
        D=(np.diag(P)[:,None]*np.diag(P)[None,:]-P*P)
        ss.append(float(q.min()));areas.append(float(np.sqrt(D[D>1.e-6].min())))
    return H,value,ss,areas

def run(j,n):
    m=base(10,0,j);d=OUT/f'10_0_{j}_all_cert';t=d/'resume_300'
    files=sorted(t.glob('*.json'),key=lambda p:p.stat().st_mtime,reverse=True)
    selected=[]
    for f in files:
        r=json.loads(f.read_text())
        if r.get('open',0)>0 and f.with_suffix('.samples').stat().st_size:
            selected.append(f)
        if len(selected)>=n:break
    out=[]
    for f in selected:
        meta=json.loads(f.read_text());src=Path(meta['command'][1]).parent.parent
        centers=json.loads((src/'centers.json').read_text())
        C=[];D=[]
        for row in centers:
            H=np.asarray(row['raw'])*4**(-.2);G=np.linalg.inv(H)
            C.append(G if row['dual'] else H);D.append(H if row['dual'] else G)
        rows=np.loadtxt(f.with_suffix('.samples'),ndmin=2)
        for x in rows[np.linspace(0,len(rows)-1,min(12,len(rows)),dtype=int)]:
            H,val,ss,area=actual(m,x);G=np.linalg.inv(H)
            J=np.einsum('kij,ij->k',D,H)+np.einsum('kij,ij->k',C,G)
            out.append(dict(file=f.name,p=x.tolist(),gap=(val-REF).tolist(),systoles=ss,areas=area,d_center=float(J.min())))
    target=REF+np.array([399,149])*.3**4/24
    local=[r for r in out if min(r['systoles'])>=19/16 and min(r['areas'])>=np.sqrt(3)*19/32 and r['d_center']>=6+4.76/np.cosh(.3/np.sqrt(2))]
    result=dict(j=j,rows=out,weak=len(local),actual_possible=sum(bool(np.any(np.array(r['gap'])<=target-REF)) for r in local))
    (OUT/f'reflection_probe_{j}.json').write_text(json.dumps(result)+'\n')
    if out:print(j,len(out),len(local),result['actual_possible'],*[np.min([r[k] for r in out],axis=0).tolist() for k in ('gap','d_center','areas')],flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('charts',type=int,nargs='+');a.add_argument('--files',type=int,default=4);p=a.parse_args()
    for j in p.charts:run(j,p.files)
