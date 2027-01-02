"""Compare the merged charge labels and fresh support values against the source arrays."""
import json
import subprocess
from math import gcd

from flint import arb, ctx
import numpy as np

from audit_marked_energy import reproduce
from check_marked_forest import BOX, DATA, DOMAIN
from pivot_chart import OUT


def check():
    ctx.prec=180
    labels=np.load(DOMAIN/'charges.npz')['rows']
    with (DOMAIN/'physical_charges.txt').open() as f:
        head=f.readline().split()
        raw=np.loadtxt(f,dtype=np.int64)
    assert len(raw)==len(labels)==int(head[0])
    first={}
    for j,row in enumerate(labels):
        x=row[1:]
        sign=np.sign(x[np.flatnonzero(x)[0]])
        first.setdefault((int(row[0]),*map(int,sign*x)),j)
    deep=DATA/'continuation/parts/a3/a3a919722d62bcc0ae2aadf792f01d29cb86bcf7e661afe8f42902f7ac32d2f5/part_0000200.bin'
    boxes=np.fromfile(deep,dtype=BOX)
    b=boxes[boxes['depth'].argmax()]
    coords=[(b['lo']+b['hi'])/2]
    profile=np.loadtxt(DOMAIN/'global_pair_3_331.boxes')
    for k in [0,43,87,139,176,205,231]:
        x=profile[k]
        coords.append((x[1:16]+x[16:31])/2)
    tri=np.tril_indices(5);queries=[];lines=[]
    for c in coords:
        n=np.eye(5);n[np.triu_indices(5,1)]=c[5:]
        g=n.T@np.diag(c[:5])@n
        pair=[g,np.linalg.inv(g)]
        packed=np.concatenate([m[tri] for m in pair])
        for rev in (0,1):
            lines.append(' '.join(map(str,[rev,*packed])))
            queries.append((rev,pair))
    exe=OUT.parents[2]/'.build/pivot/marked_pool_witness'
    msg=subprocess.check_output([exe,DOMAIN,OUT/'tangent_table.txt'],input='\n'.join(lines)+'\n',text=True)
    it=iter(msg.splitlines());n=int(next(it));assert n==len(first)
    order=[]
    for i in range(n):
        *k,den,weight=map(int,next(it).split());j=first[tuple(k)]
        assert den==raw[j,1]
        div=gcd(*k[1:]) if k[0]>=2 else 1
        assert weight==sum(d for d in range(1,div+1) if div%d==0)
        order.append(j)
    assert np.all(np.diff(order)>0)
    with (DOMAIN/'packets.txt').open() as f:
        offsets=list(map(float,f.readline().split()[1:]))
    order=np.array(order);records=[]
    for rev,pair in queries:
        count=int(next(it));selected=np.fromstring(next(it),sep=' ',dtype=int)
        assert 0<count<=9999 and len(selected)==count and np.all(np.diff(selected)>0)
        assert 0<=selected[0]<=selected[-1]<n
        output=[(float(next(it)),[np.fromstring(next(it),sep=' ').reshape(5,5) for _ in range(2)]) for _ in range(2)]
        used=order[selected]
        checked=reproduce(raw[used],labels[used],pair,[arb(1)]*2,[1.,1.],offsets,output,rev)
        gap=[c-sum(np.sum(t*m) for t,m in zip(tensors,pair)) for c,tensors in output]
        records.append(dict(orientation=rev,charges=count,lower_gaps=gap,**checked))
    assert next(it,None) is None
    result=dict(union=n,records=records,contributions=sum(r['charges'] for r in records))
    (DOMAIN/'pool_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(n,len(records),result['contributions'],records[0]['lower_gaps'],records[1]['lower_gaps'])


if __name__=='__main__':
    check()
