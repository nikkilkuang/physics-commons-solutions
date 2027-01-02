"""Verify every stored auxiliary trace tensor against signed integral basis changes."""
from itertools import permutations, product
import json
from pathlib import Path
import struct

from flint import arb, ctx
import numpy as np
import sympy as sp

from pivot_chart import OUT


def audit():
    ctx.prec=160
    data=OUT.parent
    refs=json.loads((data/'basis_chambers/center_bases.json').read_text())
    forms=json.loads((data/'certificates.json').read_text())['forms']
    dtype=np.dtype([('type','<i4'),('g','<i2',(15,)),('a','<i2',(15,)),('where','<f8',(15,))])
    with (OUT/'aux_centers.bin').open('rb') as f:
        kinds,n=struct.unpack('<II',f.read(8))
        scale=np.fromfile(f,'<f8',count=2*kinds).reshape(-1,2)
        rows=np.fromfile(f,dtype)
    assert n==len(rows) and len(refs)==kinds==4
    assert np.all((rows['type']>=0)&(rows['type']<kinds)) and np.isfinite(rows['where']).all()
    tri=np.tril_indices(5)
    p=np.asarray(list(permutations(range(5))))
    signs=np.asarray(list(product((-1,1),repeat=5)))
    count={}
    for k,record in enumerate(refs):
        name=record['name']; g=sp.Matrix(record['raw'])
        assert g==sp.Matrix(forms[name]['shells'][0]['gram'])
        det=g.det()
        seen=set()
        for base in record['representatives']:
            u=sp.Matrix(base['basis'])
            assert abs(u.det())==1
            v=np.array((u*g*u.T).tolist(),dtype=np.int64)
            assert np.max(abs(v))<32000
            for sign in signs:
                z=v*sign[:,None]*sign[None,:]
                images=z[p[:,tri[0]],p[:,tri[1]]].astype('<i2')
                seen.update(row.tobytes() for row in images)
        target=rows[rows['type']==k]
        assert all(row.tobytes() in seen for row in target['g'])
        assert len({row.tobytes() for row in target['g']})==len(target)
        def unpack(key):
            x=np.zeros((len(target),5,5),dtype=np.int64)
            x[:,tri[0],tri[1]]=x[:,tri[1],tri[0]]=target[key]
            return x
        a,b=unpack('g'),unpack('a')
        assert np.array_equal(a@b,np.broadcast_to(int(det)*np.eye(5,dtype=np.int64),a.shape))
        factor=arb(1) if name.startswith('D') else arb(1076)/1025
        root=arb(int(det)).root(5)
        for actual,want,ints in [(scale[k,0],factor*root/int(det),b),(scale[k,1],factor/root,a)]:
            assert arb(float(actual))>=want
            num,den=float(actual).as_integer_ratio()
            assert num>0 and den.bit_count()==1 and num*int(abs(ints).max())<2**53
        count[name]=dict(rows=len(target),basis_witnesses=len(record['representatives']),determinant=int(det))
    assert set(count)=={'D5','D5dual','A5plus2','A5plus3'}
    result=dict(total=n,classes=count)
    (OUT/'14_0_0_least/auxiliary_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)


if __name__=='__main__':
    audit()
