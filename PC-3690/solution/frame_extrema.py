"""Numerical extremes left by the geometric frame and all-center exclusions."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import product
import json
from time import perf_counter
import numpy as np
from scipy.optimize import minimize
from frame_intersection import AXES,ROWS,DER,ALPHA,HIGH,LOW,P,INV,SHAPE,ROOTS,root_constraints
from flat_support import DATA
from single_gram import normalize


class Model:
    def __init__(self,name):
        self.name=name;self.last=None
        self.lin=root_constraints()
    def eval(self,x):
        if self.last is not None and np.array_equal(x,self.last):return self.result
        pt=np.r_[1.,x];B=pt@ROWS.reshape(15,25);B=B.reshape(5,5)
        eig=np.linalg.eigvalsh(B);mine=eig.min()
        if mine<.015:
            B=B+np.eye(5)*(.015-mine)
        d=np.linalg.det(B);M=np.linalg.inv(B);X=B/d**.2;Y=M*d**.2
        trace=np.einsum('kij,ij->k',DER,M)
        DX=(DER-B*trace[:,None,None]/5)/d**.2
        DY=-Y@DX@Y
        sp=np.einsum('kij,ij->k',INV,X)+np.einsum('kij,ij->k',P,Y)-10
        zp=np.diag(X)*ALPHA
        zz=np.einsum('ki,ij,kj->k',ROOTS,Y,ROOTS)/ALPHA
        ds=INV.reshape(-1,25)@DX.reshape(-1,25).T+P.reshape(-1,25)@DY.reshape(-1,25).T
        dz=np.diagonal(DX,axis1=1,axis2=2).T*ALPHA
        dd=np.einsum('ki,hij,kj->kh',ROOTS,DY,ROOTS)/ALPHA
        constraints=np.r_[self.lin@pt,sp-SHAPE,zp[0]-LOW,HIGH-zp[0],zz-LOW]
        jac=np.vstack([self.lin[:,1:],ds,dz[0],-dz[0],dd])
        if self.name=='spread':val=zp[-1]-zp[0];dv=dz[-1]-dz[0]
        elif self.name=='upper':val=zp[-1];dv=dz[-1]
        elif self.name=='lower':val=-zp[0];dv=-dz[0]
        elif self.name=='shape':val=sp[0];dv=ds[0]
        else:raise KeyError(self.name)
        self.last=x.copy();self.result=(-val,-dv,constraints,jac,zp,zz,sp,X)
        return self.result


def initial(k):
    rng=np.random.default_rng([3690,39,k])
    examples=json.loads((DATA/'five_frame_trial.json').read_text())['examples']
    R=np.array(examples[k%len(examples)]['physical'])
    B=R/R[4,4];sg=np.sign(B[0]);sg[sg==0]=1;B=B*sg[:,None]*sg[None,:]
    if k%5==0:
        t=rng.dirichlet(np.full(57,.035));B=np.einsum('i,ijk->jk',t,P/P[:,4,4,None,None])
        sg=np.sign(B[0]);sg[sg==0]=1;B=B*sg[:,None]*sg[None,:]
    if k>3:
        S=rng.normal(size=(5,5));S=(S+S.T)/2
        S[np.diag_indices(5)]=np.sort(np.diag(S))-max(np.diag(S))
        B+=S*rng.uniform(.001,.085)
    return np.array([B[i,j] for i,j in AXES])


def run(task):
    name,seed=task;M=Model(name);pt=initial(seed)
    res=minimize(lambda x:M.eval(x)[:2],pt,jac=True,method='SLSQP',
                 bounds=[(.2,1.)]*4+[(-.5,.5)]*10,
                 constraints=[dict(type='ineq',fun=lambda x:M.eval(x)[2],jac=lambda x:M.eval(x)[3])],
                 options={'maxiter':280,'ftol':3e-11})
    f,_,cons,_,p,q,s,X=M.eval(res.x)
    return dict(target=name,seed=seed,value=float(-f),violation=float(min(cons)),success=bool(res.success),
                message=res.message,primal=p.tolist(),dual=float(min(q)),shape=[float(s[0]),float(min(s[1:41])),float(min(s[41:]))],X=X.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seeds',type=int,default=48);p.add_argument('--jobs',type=int,default=2)
    a=p.parse_args();out=[];at=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(run,t) for t in product(['spread','lower','upper','shape'],range(a.seeds))]):
            out.append(f.result())
    (DATA/'frame_extrema.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    for name in ['spread','lower','upper','shape']:
        r=sorted([z for z in out if z['target']==name and z['violation']>-1.e-8],key=lambda k:k['value'],reverse=True)
        print(name,len(r),({k:v for k,v in r[0].items() if k!='X'} if r else None),flush=True)
    print('seconds',perf_counter()-at,flush=True)
