"""Congruence witnesses and trace coefficients for auxiliary rank-five comparison centers."""
from itertools import permutations, product
import json
from pathlib import Path
import struct
import numpy as np
import sympy as sp
from flint import arb,ctx

from basis_chamber_packet import CENTER, unpack, signed_images
from flat_support import DATA
from pivot_chart import OUT

TRI=np.tril_indices(5)
STRICT=np.triu_indices(5,1)
UNIT=2**38


def build():
    ctx.prec=128
    raw=np.load(CENTER)
    ref=json.loads((CENTER.parent/'center_bases.json').read_text())
    source=json.loads((DATA/'certificates.json').read_text())['forms']
    names=[];blocks=[];scales=[]
    for i,desc in enumerate(ref):
        name=desc['name'];G=np.array(desc['raw'],np.int64)
        assert G.tolist()==source[name]['shells'][0]['gram']
        det=int(sp.Matrix(G).det())
        assert det>0
        # Enumerate congruences independently up to duplicate signed images.
        valid=set()
        perms=np.array(list(permutations(range(5))))
        signs=np.array([(1,*sg) for sg in product((-1,1),repeat=4)])
        iu=np.triu_indices(5)
        for rec in desc['representatives']:
            U=np.array(rec['basis'],np.int64)
            assert abs(sp.Matrix(U).det())==1
            V=U@G@U.T
            arranged=V[perms[:,iu[0]],perms[:,iu[1]]]
            signed=arranged[:,None,:]*(signs[:,iu[0]]*signs[:,iu[1]])[None]
            valid.update(a.tobytes() for a in signed.astype(np.int16).reshape(-1,15))
        available=raw['packed'][raw['types']==i]
        assert valid=={v.astype(np.int16).tobytes() for v in available}
        S=unpack(available.astype(np.int64))
        J=np.rint(np.linalg.inv(S)*det).astype(np.int64)
        assert np.all(S@J==det*np.eye(5,dtype=np.int64)) and np.max(abs(J))<32767
        factor=arb(1) if name.startswith('D') else arb(1076)/1025
        a=arb(det).root(5)
        sc=[]
        for target in (factor*a/det,factor/a):
            q=int((target*UNIT).upper().ceil().unique_fmpz())
            assert arb(q)/UNIT>=target
            sc.append(q/UNIT)
        assert all(round(t*UNIT)*max(int(abs(S).max()),int(abs(J).max()))<2**53 for t in sc)
        scales.append(sc)
        H=S/det**.2
        R=np.transpose(np.linalg.cholesky(H),(0,2,1))
        piv=np.diagonal(R,axis1=1,axis2=2)
        shear=(R/piv[:,:,None])[:,STRICT[0],STRICT[1]]
        feat=np.column_stack((2.*np.log(piv),1.3*shear))
        # Purely optional filter. Each retained row has its own integral congruence.
        lo=np.r_[np.log([1.21,.82,.68,.57,.41]),np.where(STRICT[1]==STRICT[0]+1,0.,-.5)*1.3]
        hi=np.r_[np.log([1.42,1.65,1.52,1.41,1.10]),np.full(10,.65)]
        residual=np.maximum(0.,np.maximum(lo-feat,feat-hi))
        keep=(residual**2).sum(1)<1.1**2
        rows=np.zeros(keep.sum(),dtype=[('kind','<i4'),('S','<i2',(15,)),('adj','<i2',(15,)),('features','<f8',(15,))])
        rows['kind']=i;rows['S']=S[keep][:,TRI[0],TRI[1]]
        rows['adj']=J[keep][:,TRI[0],TRI[1]];rows['features']=feat[keep]
        blocks.append(rows);names.append(dict(name=name,reference_determinant=det,all=len(S),retained=int(keep.sum())))
    with (OUT/'aux_centers.bin').open('wb') as f:
        f.write(struct.pack('<II',len(blocks),sum(len(b) for b in blocks)))
        np.array(scales,dtype='<f8').tofile(f)
        for b in blocks:b.tofile(f)
    (OUT/'aux_centers.json').write_text(json.dumps(names)+'\n')
    print(names,flush=True)


if __name__=='__main__':build()
