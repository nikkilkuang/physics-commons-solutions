"""Search the rank-five global-minimizer length and area floors away from the D and A centers."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from time import perf_counter
import numpy as np
import sympy as sp
from scipy.optimize import minimize
from distance_search import nearby
from dual_peak import integral_match
from ewald import charges,compound,energy
from extension_neighbors import around
from flat_support import DATA
from optimize import FRAME
from reflection_distance import initial


@lru_cache(2048)
def class_ext(key):
    try:return integral_match(sp.Matrix(5,5,key))['lattice'] in ('A5plus2','A5plus3')
    except ValueError:return False


def centers(H,large):
    rD,rA=(1.075,.795) if large else (.98,.66)
    ds,_=nearby(H,rD);ats=around(H,rA)
    raw=[(c['H'],0) for c in ds]+[(c['H'],1) for c in ats if class_ext(tuple(t for row in c['gram'] for t in row))]
    return raw


def frechet(l,U,sg,dirs):
    z=np.exp(sg*l);gap=l[:,None]-l
    div=sg*(z[:,None]+z)/2
    np.divide(z[:,None]-z,gap,out=div,where=np.abs(gap)>1.e-8)
    return (U*z)@U.T,U@(div*(U.T@dirs@U))@U.T


def infinitesimal():
    # Mixed first coefficients, exact for finite differences of this quadratic.
    I=np.eye(5)
    return np.stack([(compound(I+s)-compound(I-s))/2 for s in FRAME])


EXT=infinitesimal()
PAIRS=np.array([(i,j) for i in range(5) for j in range(i+1,5)]).T
FLOOR=39/32
AREA=151/128


class Shape:
    def __init__(self,H,rng):
        self.B=np.linalg.cholesky(H).T;ih=np.linalg.inv(self.B).T
        self.bank=[];self.rng=rng
        for G,B in [(H,self.B),(np.linalg.inv(H),ih)]:
            v,p,_=charges(G,1.71,2.3)
            for n,V,M in [(1,v,B),(2,p,compound(B))]:
                v=V[np.gcd.reduce(abs(V),axis=1)==1]
                v=np.unique(v*np.sign(v[np.arange(len(v)),np.argmax(v!=0,axis=1)])[:,None],axis=0) if len(v) else v
                y=v@M.T
                self.bank.append(np.einsum('ki,kj->kij',y,y).reshape(-1,M.shape[0]**2))
        cc=centers(H,True);B=self.B
        self.left=np.array([B@np.linalg.inv(C)@B.T for C,k in cc]).reshape(-1,25)
        self.right=np.array([ih@C@ih.T for C,k in cc]).reshape(-1,25)
        self.den=np.array([(6725/256 if k else 463/16)-25 for C,k in cc]);self.last=None

    def evaluate(self,x):
        if self.last is not None and np.array_equal(self.last,x):return self.record
        l,U=np.linalg.eigh(np.einsum('i,ijk->jk',x,FRAME));UU=compound(U);ll=l[PAIRS].sum(axis=0)
        a=[];da=[];lhs=[];dl=[];output=None
        for du in range(2):
            sg=1-2*du;m,dm=frechet(l,U,sg,FRAME);mm,dmm=frechet(ll,UU,sg,EXT)
            if du==0:output=self.B.T@m@self.B
            for k,(G,der) in enumerate(((m,dm),(mm,dmm))):
                bank=self.bank[2*du+k]
                a.extend(bank@G.ravel()-(FLOOR if k==0 else AREA**2))
                da.extend(bank@der.reshape(14,-1).T)
            b=self.left if du==0 else self.right
            lhs.append(b@m.ravel());dl.append(b@dm.reshape(14,25).T)
        scores=(lhs[0]*lhs[1]-25)/self.den
        der=(dl[0]*lhs[1][:,None]+dl[1]*lhs[0][:,None])/self.den[:,None]
        self.record=(np.array(a),np.array(da),scores,der,output)
        self.last=x.copy();return self.record

    def run(self):
        start=np.zeros(15);start[:14]=self.rng.normal(size=14)*.003
        a,da,s,ds,H=self.evaluate(start[:14]);start[-1]=min(s,default=1.)
        def constraint(x,jac=False):
            a,d,s,ds,_=self.evaluate(x[:14]);trust=.30**2-x[:14]@x[:14]
            if not jac:return np.r_[a,s-x[-1],trust]
            return np.column_stack([np.vstack([d,ds,-2*x[:14]]),np.r_[np.zeros(len(a)),-np.ones(len(s)),0.]])
        r=minimize(lambda x:-x[-1],start,jac=lambda x:np.r_[np.zeros(14),-1.],bounds=[(-.30,.30)]*14+[(-20.,4.)],
                   constraints=[dict(type='ineq',fun=constraint,jac=lambda x:constraint(x,True))],method='SLSQP',options=dict(ftol=1.e-10,maxiter=150))
        a,d,s,ds,H=self.evaluate(r.x[:14]);return H,(float(np.min(a)),float(np.min(s,initial=4.)),bool(r.success))


def case(task):
    j,n=task;H=initial(j);rng=np.random.default_rng([3690,47,j]);history=[]
    for k in range(n):
        H,row=Shape(H,rng).run();history.append(row)
        if len(history)>1 and np.max(np.abs(np.array(history[-1][:2])-history[-2][:2]))<2.e-6:break
    cs=centers(H,False);t=np.array([(np.trace(np.linalg.solve(c,H))*np.trace(np.linalg.solve(H,c))-25)/((6725/256 if k else 463/16)-25) for c,k in cs])
    zz=dict(seed=j,ranks=len(t),minimum_ratio=float(t.min(initial=4.)),H=H.tolist(),history=history)
    if zz['minimum_ratio']>.85:zz['values']=energy(H,4.65,10.).tolist()
    p=DATA/'center_avoidance';p.mkdir(exist_ok=True);(p/f'{j:05d}.json').write_text(json.dumps(zz)+'\n')
    return j,history[-1],zz['minimum_ratio']


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--seeds',type=int,default=40);p.add_argument('--passes',type=int,default=5);p.add_argument('--jobs',type=int,default=2);a=p.parse_args()
    st=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:
        for v in as_completed([pool.submit(case,(j,a.passes)) for j in range(a.start,a.start+a.seeds)]):print(v.result(),perf_counter()-st,flush=True)
