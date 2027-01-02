"""Paired projective trace, ray and tensor inequalities at a competing rank-five minimum."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from time import perf_counter
import numpy as np
import sympy as sp
from scipy.optimize import linprog

from check_simultaneous_charts import FOLDER
from chart_intersection import base
from chart_lenses import data
from certify import lattices
from check_frame_domain import reference_vertices
from marked_products import chart_data,proposal


@lru_cache(4)
def references(name):
    if name=='D5':
        B=lattices()['D5'].inv()
        return [(B*sp.Matrix(v)*B.T,1 if k>40 else 0) for k,v in enumerate([4*np.eye(5,dtype=int),*reference_vertices()])]
    g,d,*_=base(name)
    return [((sp.Matrix(g)/d).inv(),1)]


@lru_cache(32)
def products(s,t,i):
    tag=s+'_'+t;W=sp.Matrix(json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors'][i]['basis'])
    V,Z,banks=chart_data(s,t,i)
    vv,zz=sp.Matrix(V),sp.Matrix(Z)
    centers=[(C,k,0,j) for j,(C,k) in enumerate(references(s))]
    centers.extend((W.T*C.inv()*W,k,1,j) for j,(C,k) in enumerate(references(t)))
    pp=[];seen=set()
    for C,k,side,j in centers:
        key=tuple(C/C[0,0])
        if key in seen:continue
        seen.add(key)
        rr=(vv*C.inv()*vv.T).diagonal();ss=(zz*C*zz.T).diagonal()
        a,b=[np.array(x,float).ravel() for x in [rr,ss]]
        # Coordinate normalization affects only the separate trace estimates.
        f=float(C.det())**.2
        pp.append((a,b,28.9375 if not k else 6725/256,a*f,b/f,side,j,k))
    return pp


SWAP=np.eye(25).reshape(5,5,25).transpose(1,0,2).reshape(25,25)


class Refine:
    def __init__(self,s,t,i,mark):
        self.V,self.Z,uv=chart_data(s,t,i)
        self.x=np.array(mark['x']);self.y=np.array(mark['y'])
        self.r=(self.V@self.x)**2;self.s=(self.Z@self.y)**2
        self.p=self.r[:,None]*self.s
        self.P=products(s,t,i)
        self.uv=uv
        self.tensor=np.einsum('ik,jl->ijkl',self.V,self.Z).reshape(self.p.size,25)
        self.direct=np.stack([t[3] for t in self.P]);self.reverse=np.stack([t[4] for t in self.P])
        # Lower forward and reverse traces on the four possible spectral rays.
        self.floor=np.array([5.30 if k[-1]==0 else 5.09 for k in self.P])
        self.ids=[]
    def initialize(self,push):
        for a,b,t,_,_,side,j,k in self.P:
            push(['center_product',side,j],a[:,None]*b,-t)
        for n,(a,b,t,rr,ss,side,j,k) in enumerate(self.P):
            for flag,g in enumerate((rr[:,None]*self.s,self.r[:,None]*ss)):
                floor=self.floor[n]
                push(['trace_mark',side,j,flag],g,-39/32*floor)
                push(['trace_p',side,j,flag],g-self.p*(floor/1.414125))
    def update(self,push,g,it):
        G=self.tensor.T@(g.ravel()[:,None]*self.tensor)
        for sign in (1,-1):
            e,U=np.linalg.eigh(G-sign*SWAP)
            for val,u in zip(e[:4],U.T[:4]):
                if val>=-2.e-7:break
                raw=np.rint(u*4096).astype(np.int64).reshape(5,5)
                push(['tensor',sign,raw.ravel().tolist()],(self.V@raw@self.Z.T)**2,-sign*int(np.trace(raw@raw)))
        cross=self.direct@g@self.reverse.T-self.floor[:,None]*self.floor
        for idx in np.argsort(cross.ravel())[:10]:
            k,j=np.unravel_index(idx,cross.shape)
            if cross[k,j]>=-1.e-6:break
            v=self.P[k];w=self.P[j];push(['center_cross',v[5],v[6],w[5],w[6]],v[3][:,None]*w[4],-self.floor[k]*self.floor[j])


def work(arg):
    s,t,i,j,mark,rounds=arg
    f=Refine(s,t,i,mark);return i,j,proposal(s,t,i,mark,rounds,58,f)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('pair',nargs=2);p.add_argument('--cap',type=int);p.add_argument('--ids',type=int,nargs='*');p.add_argument('--jobs',type=int,default=1);p.add_argument('--rounds',type=int,default=48);a=p.parse_args()
    s,t=a.pair;tag='_'.join(a.pair);marks=json.loads((FOLDER/(tag+'_marks.json')).read_text())
    rem=json.loads((FOLDER/(tag+'_marked_check.json')).read_text())['cases']
    dest=FOLDER/(tag+'_refined_product');dest.mkdir(exist_ok=True)
    tasks=[(s,t,int(i),j,marks[i]['reps'][j],a.rounds) for i,k in rem.items() if a.ids is None or int(i) in a.ids for j in k['remaining'] if not (dest/f'{i}_{j}.json').exists()]
    if a.cap:tasks=tasks[:a.cap]
    st=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,k) for k in tasks]):
            i,j,z=f.result();path=dest/f'{i}_{j}.json';tmp=path.with_suffix('.part');tmp.write_text(json.dumps(z,separators=(',',':'))+'\n');tmp.replace(path)
            print(i,j,z['status'],z.get('margin'),z.get('iterations'),round(perf_counter()-st,2),flush=True)
