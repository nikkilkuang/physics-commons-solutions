"""Sample the five-coordinate gluing case of a successive-minimal frame."""
from itertools import combinations,product
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigvalsh
from ewald import charges,energy
from distance_search import nearby
from flat_support import DATA


def vertices():
    out=[]
    for X in combinations(range(5),3):
        for s in product([-1,1],repeat=2):
            A=np.eye(5)
            v=[1,*s]
            for i,j in combinations(range(3),2):A[X[i],X[j]]=A[X[j],X[i]]=.5*v[i]*v[j]
            out.append(A)
    for sg in product([-1,1],repeat=4):
        v=np.array([1,*sg]);out.append(.75*np.eye(5)+np.outer(v,v)/4)
    return np.array(out)


def sample(seed,count):
    rng=np.random.default_rng(seed);vs=vertices()
    # Sum or half the last integer coordinate lattice.
    B=np.eye(5);B[:,4]=.5
    ds=[];best=[];survivors=0;regions=0
    for j in range(count):
        d=np.sort(rng.exponential(size=4))[::-1];D=rng.beta(.65,1.6)
        d*=D/d.sum()
        k=rng.integers(1,9);a=rng.dirichlet(np.full(k,.55));X=np.tensordot(a,vs[rng.choice(56,k,replace=False)],axes=1)
        A=(1-D)*X+D*np.eye(5)-np.diag(np.r_[d,0.]);q5=(4/np.linalg.det(A))**.2
        A*=q5;H=B.T@A@B;G=np.linalg.inv(H)
        # All e_i are successive by construction only after all longer integer
        # combinations have also passed. The unconditional search rechecks below.
        from ewald import lattice_vectors
        Q=[]
        for h in (H,G):
            z=lattice_vectors(np.linalg.cholesky(h).T,np.sqrt(min(np.diag(h)))+.000001)
            Q.append(float(np.einsum('ij,ij->i',z@h,z).min()))
        if min(Q)<=39/32 or max(Q)>=11313/8000 or Q[0]*Q[1]>=49/25:continue
        survivors+=1
        r=np.linalg.norm(np.log(np.linalg.eigvalsh(A/4**.2)))
        if r<=9/16:continue
        centers,_=nearby(H,9/16+.000001)
        if centers:continue
        regions+=1
        val=energy(H,3.7,8)
        if len(best)<8 or val[2]<best[-1]['Wilson']:
            q,z,_=charges(H,1.42,2.6)
            gg,gz,_=charges(G,1.42,2.6)
            a1=[float(np.sqrt(np.min(np.einsum('ij,ij->i',b@compound(a),b)))) if len(b) else 1.43 for a,b in ((H,z),(G,gz))]
            best.append(dict(seed=j,Wilson=val[2],E3=val[1],q=Q,areas=a1,H=H.tolist(),A=A.tolist(),frame=q5,radius=r))
            best.sort(key=lambda i:i['Wilson']);best=best[:8]
        ds.append([r,*val[1:]])
    return dict(seed=seed,count=count,gates=survivors,outside=regions,centers=best,range=None if not ds else [np.min(ds,axis=0).tolist(),np.max(ds,axis=0).tolist()])


if __name__=='__main__':
    import argparse
    from ewald import compound
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=12000);p.add_argument('--seed',type=int,default=113690)
    a=p.parse_args();z=sample(a.seed,a.count);(DATA/'index_two_survey.json').write_text(json.dumps(z,indent=2)+'\n');print(z['gates'],z['outside'],z['range'])
