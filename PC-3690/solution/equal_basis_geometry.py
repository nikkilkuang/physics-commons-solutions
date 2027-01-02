"""Projective shape comparisons on the well-rounded basis section in dimension five."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path
from time import perf_counter
import argparse,json
import numpy as np
from flint import fmpz_mat
from equal_basis_domain import FOLDER,EDGES
from extension_neighbors import around
from distance_search import nearby
from ewald import energy,charges,compound
from rank23_survey import shortest


@lru_cache(1)
def face_data():
    vs=np.load(FOLDER/'vertices.npz')['points'];records=json.loads((FOLDER/'domain.json').read_text());rows=[]
    for w in records['absolute_facets']:
        v=w['vector']
        from itertools import permutations
        for r in set(permutations(v)):
            ids=[k for k,n in enumerate(r) if n]
            for signs in product((-1,1),repeat=len(ids)-1):
                u=np.array(r);u[ids[1:]]*=signs
                s=4*(u@u-1)+2*vs@np.array([u[i]*u[j] for i,j in EDGES])
                assert s.min()==0
                rows.append((tuple(u),int.from_bytes(np.packbits(s==0,bitorder='little').tobytes(),'little')))
    return vs,rows


def maximal(face,rows):
    sub=sorted({r&face for _,r in rows}-{face,0},key=int.bit_count,reverse=True)
    kept=[]
    for v in sub:
        if not any(v&w==v for w in kept):kept.append(v)
    return kept


def bits(a):
    while a:
        b=a&-a;yield b.bit_length()-1;a-=b


def make_puller(tol):
    vs,rows=face_data()
    @lru_cache(600000)
    def pull(face):
        if face.bit_count()==1:return (1,face.bit_length()-1)
        ff=maximal(face,rows)
        xy=list(bits(face));weight=[f.bit_count()**.75 for f in ff]
        largest=-1;choose=None
        for v in xy:
            score=sum(w for f,w in zip(ff,weight) if (f>>v)&1)
            if score>largest:largest=score;choose=v
        n=0
        for f in ff:
            if (f>>choose)&1:continue
            sub,_=pull(f);n+=sub
            if n>tol:break
        return n,choose
    return pull


def faces(index):
    vs,rows=face_data()
    ux=json.loads((FOLDER/'domain.json').read_text())['absolute_facets'][index]['vector']
    return next(r for u,r in rows if tuple(ux)==u)


def sample(n):
    rng=np.random.default_rng(369048)
    vs,rows=face_data()
    mats=np.tile(np.eye(5),(len(vs),1,1))
    for k,(i,j) in enumerate(EDGES):mats[:,i,j]=mats[:,j,i]=vs[:,k]/4
    ds=np.linalg.det(mats);counts=Counter();left=[]
    F=[np.array(list(bits(faces(k)))) for k in range(5)]
    for j in range(n):
        f=j%5;a=F[f];pool=rng.choice(a,int(rng.integers(1,7)));w=rng.dirichlet(np.full(len(pool),.65))
        t=rng.uniform(.57,1.);M=np.einsum('k,kij->ij',w,mats[pool])*t+(1-t)*np.eye(5)
        q=np.linalg.det(M)**-.2
        if not 39/32<q<1.414125:continue
        H=q*M;G=np.linalg.inv(H)
        r=shortest(G)[0]
        if not 39/32<r<1.414125 or q*r>=49/25:continue
        counts['length']+=1
        ar=[]
        for g in (H,G):
            _,p,_=charges(g,1.32,2.5);ar.append(np.sqrt(np.min(np.einsum('ij,ij->i',p@compound(g),p))) if len(p) else 1.32)
        if not 151/128<min(ar)<327/250:continue
        counts['area']+=1
        cc,_=nearby(H,.872)
        if any(np.trace(np.linalg.solve(c['H'],H))+np.trace(np.linalg.solve(H,c['H']))<10.76 for c in cc):continue
        counts['D']+=1
        if any(c['dist']<=.5 for c in around(H,.5)):continue
        counts['after_extension']+=1
        if len(left)<16:left.append(dict(j=j,face=f,vertices=list(map(int,pool)),t=t,weights=w.tolist(),q=q,r=r,areas=ar,values=energy(H,4.25,9).tolist()))
    return dict(total=n,counts=dict(counts),left=left)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pull',nargs='*',type=int);p.add_argument('--cap',type=int,default=150000);p.add_argument('--sample',type=int)
    a=p.parse_args();t=perf_counter()
    if a.sample:
        z=sample(a.sample);(FOLDER/'survey.json').write_text(json.dumps(z)+'\n');print(z['counts'],perf_counter()-t,flush=True)
    if a.pull:
        pull=make_puller(a.cap)
        for i in a.pull:print(i,pull(faces(i)),pull.cache_info(),perf_counter()-t,flush=True)
