"""Find a small rational reflection-fixed test shape in the comparison region."""
from pathlib import Path
import argparse,json
from time import perf_counter

import numpy as np
from scipy.linalg import eigvalsh
from ewald import energy,lattice_vectors
from flat_support import DATA
from reflection_distance import initial,vectors


def run(count):
    best=[];start=perf_counter();passes=0
    for k in range(count):
        h=initial(k);g=np.linalg.inv(h)
        rows=[vectors(t,5.4) for t in (h,g)]
        ds=[np.einsum('ni,ij,nj->n',v,t,v) for t,v in zip((h,g),rows)]
        i,j=np.nonzero(rows[0]@rows[1].T==2)
        i2,j2=np.nonzero(rows[0]@rows[1].T==-2)
        if not len(i)+len(i2):continue
        m=np.r_[ds[0][i]*ds[1][j],ds[0][i2]*ds[1][j2]].argmin()
        if m<len(i):v,w=rows[0][i[m]],rows[1][j[m]]
        else:m-=len(i);v,w=rows[0][i2[m]],-rows[1][j2[m]]
        R=np.eye(5,dtype=np.int64)-np.outer(v,w)
        K0=np.rint(16*h).astype(np.int64);K=K0+R.T@K0@R
        assert np.array_equal(R.T@K@R,K)
        if np.linalg.eigvalsh(K)[0]<=0:continue
        M=K/np.linalg.det(K)**.2;I=np.linalg.inv(M)
        q=[((r@t)*r).sum(1).min() for r,t in zip(rows,(M,I))]
        if min(q)<1.18:continue
        passes+=1;value=energy(M,3.3,8)
        if value[2]<26.7 or value[1]<70.:continue
        rank=(min(q),min(26.95,value[2]),-int(abs(K).max()))
        best.append((rank,dict(seed=k,K=K.tolist(),R=R.tolist(),u=v.tolist(),v=w.tolist(),q=q,value=value.tolist())))
        best.sort(key=lambda pair:pair[0],reverse=True);best=best[:6]
        if best[0][0][0]>39/32 and best[0][1]['value'][2]>26.85:break
    print(k,passes,[(z['seed'],z['q'],z['value']) for _,z in best],perf_counter()-start,flush=True)
    if best:(DATA/'reflection_quartic'/'examples.json').write_text(json.dumps([z for _,z in best],indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=1400);run(p.parse_args().count)
