"""Check the integer physical generators of each recentered vector and plane support."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
import sympy as sy
from flint import arb,ctx
from ewald import PAIRS,compound
from pivot_chart import base


def audit(folder):
    ctx.prec=160
    meta=json.loads((folder/'domain.json').read_text());m=base(meta['dimension'],meta['family'],meta['chart'])
    with (folder/'physical_charges.txt').open() as fp:
        total,s0,s1=fp.readline().split();raw=np.loadtxt(fp,dtype=np.int64,ndmin=2)
    labels=np.load(folder/'charges.npz')['rows'];assert len(raw)==int(total)==len(labels)
    assert raw.shape==(len(labels),12) and np.array_equal(raw[:,0],labels[:,0])
    assert np.all((1<=raw[:,1])&(raw[:,1]<65536)) and int(abs(raw[:,2:]).max())<256
    signs=[]
    for s,P in enumerate((m.b,m.b.inv().T)):
        den=int(sy.ilcm(1,*[r.q for r in P]));sc=arb(float((s0,s1)[s]));det=abs(m.b.det())**2
        assert det==m.det and sc>arb(int(det)).root(5)**(2*s-1)/den**2
        T=np.array(den*P,np.int64)
        selected=raw[raw[:,0]==s];assert np.all(selected[:,1]==1) and np.all(selected[:,7:]==0)
        v=labels[labels[:,0]==s,1:6];assert int(abs(v).max())*int(abs(T).max())*5<2**59
        assert np.array_equal(v@T.T,selected[:,2:7])
        sel=raw[raw[:,0]==s+2];q=labels[labels[:,0]==s+2,1:]
        F=compound(T);assert 2*int(abs(T).max())**2<2**59
        assert 10*int(abs(F).max())*int(abs(q).max())*int(sel[:,1].max())<2**59
        u,w=sel[:,2:7],sel[:,7:];i,j=PAIRS.T
        v1=u[:,i]*w[:,j]-u[:,j]*w[:,i];v2=(q@F.T)*sel[:,1,None]
        plus=(v1==v2).all(1);minus=(v1==-v2).all(1)
        assert np.all(plus^minus);signs.append([int(plus.sum()),int(minus.sum())])
    rec=dict(folder=folder.name,rows=len(raw),plane_signs=signs,vector_rows=int((raw[:,0]<2).sum()))
    (folder/'physical_audit.json').write_text(json.dumps(rec)+'\n');print(rec,flush=True);return rec


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folders',type=Path,nargs='+');p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:list(pool.map(audit,a.folders))
