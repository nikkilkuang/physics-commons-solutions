"""Numerical Wilson comparison on the flag of two orthogonal shortest directions."""
import argparse
import json
from itertools import product
from math import gcd
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from flat_support import DATA
from paired_fibres import Fibres
from spectral_bound import laguerres


class Orthogonal(Fibres):
    def __init__(self,obj,qs,heat,der,angular,projection,ter,area):
        self.ter=ter
        super().__init__(obj,qs,0,heat,der,angular,projection,6)
        self.pre=len(self.rhs)
        self.rhs=np.r_[self.rhs,(((-1.)**np.arange(ter+1))-1)/2]
        self.bounds += [(None,None)]*(ter+1)
        self.areas=np.maximum(self.areas,area)

    def pieces(self,s,x,own,other,fx,fy):
        M=super().pieces(s,x,own,other,fx,fy)
        return np.column_stack([M[:,:-1],np.zeros((len(x),self.ter+1)),M[:,-1]])

    def fibre_kernel(self,s,B,t,k):
        M=super().fibre_kernel(s,B,t,k)
        if self.ter<0:return M
        use=k==0
        q,r=self.q[s],self.q[1-s]
        norm=(q/r)**(1/3);z=np.pi*norm*B[use]
        ref=np.minimum(np.pi*B[use],2*np.pi*np.sqrt(q*B[use]))
        block=np.zeros((len(z),self.ter+1))
        for h in range(1,8):
            x=h*h*z
            block+=np.exp(ref-x)[:,None]*laguerres(x,self.ter,1.5)
        if s==1:block*=-(-1.)**np.arange(self.ter+1)
        M[use,self.pre:-1]=block
        return M


def gram(shape):
    if shape=='fcc':M=np.eye(3)+np.ones((3,3))
    elif shape=='bcc':M=np.linalg.inv(np.eye(3)+np.ones((3,3)))
    elif shape=='mcc':
        s=np.sqrt(2)-1;a=(1+np.sqrt(2))/2
        N=np.array([[1.,s,-s],[0.,1.,s],[0.,0.,1.]])
        M=N.T@np.diag([a,1.,1/a])@N
    else:
        data=json.loads((DATA/'orthogonal_shapes.json').read_text())
        M=np.array(data[int(shape)]['T'])
    return M/np.linalg.det(M)**(1/3)


def directions(M,cap):
    K=np.ceil(np.sqrt(np.diag(np.linalg.inv(M))*cap)).astype(int)
    z=np.array([u for u in product(*(range(-k,k+1) for k in K)) if any(u) and next(i for i in u if i)>0 and gcd(*u)==1])
    q=np.einsum('vi,ij,vj->v',z,M,z)
    keep=q<=cap+1.e-9
    return z[keep],q[keep]


def fit(model,shape,mesh,step,angles,cut,goal=None):
    # The generic sectors retain the full two shortest-vector constraints;
    # a known zero-pairing middle line is treated in the joint three-phase row.
    groups=[];costs=[]
    shape_rows=[];summary=[]
    for s in (0,1):
        B,t,k=model.fibre_mesh(s,step,angles)
        if shape is not None:
            M=(shape if not s else np.linalg.inv(shape))*(model.q[1-s]/model.q[s])**(1/3)
            dirs,lens=directions(M,cut)
            if min(lens)*model.q[s]<model.areas[s]**2-1.e-7:return dict(empty='middle plane')
            discard=(k==0)&(B<cut-1.e-7)
            B,t,k=B[~discard],t[~discard],k[~discard]
            # A smooth cutoff in B is unnecessary for a fixed shape.
            x=(np.indices((mesh,mesh,mesh)).reshape(3,-1).T+.5)/mesh-.5
            ph=np.abs(x@dirs.T-np.rint(x@dirs.T))
            valid=np.all(lens[None]+model.q[s]*ph**2>=model.q[s]-1.e-8,axis=1)
            ph=ph[valid]
            if not len(ph):return dict(empty='middle phase grid',slot=s)
            Z=np.zeros((len(ph),len(model.rhs)+1))
            for i,a in enumerate(lens):
                us,jx=np.unique(np.round(ph[:,i],12),return_inverse=True)
                a0=np.full(len(us),a);t0=us;k0=np.zeros(len(us))
                ZZ=model.fibre_kernel(s,a0,t0,k0)
                ref=min(np.pi*a,2*np.pi*np.sqrt(a*model.q[s]))
                Z+=np.exp(-ref)*ZZ[jx]
            shape_rows.append(Z)
            summary.append(dict(lines=len(lens),phases=len(ph),unique=len(np.unique(np.round(Z,8),axis=0))))
        groups.append(model.fibre_kernel(s,B,t,k))
    groups.extend(model.other_planes(s,step,angles) for s in (0,1))
    groups.extend(model.large(s) for s in range(4))
    n=len(model.rhs);extended=len(shape_rows)
    A=[];b=[]
    for i,g in enumerate(groups+shape_rows):
        m=np.zeros((len(g),n+extended));m[:,:n]=g[:,:-1]
        if i>=len(groups):m[:,n+i-len(groups)]=1.
        mag=np.maximum(1.,np.max(np.abs(m),axis=1))
        A.append(m/mag[:,None]);b.append((g[:,-1]-.0001)/mag-2e-9)
    mat=np.vstack(A);rhs=np.concatenate(b);c=np.r_[model.rhs,np.ones(extended)]
    lim=2000.
    bounds=[(-lim if a is None else a,lim) for a,h in model.bounds]+[(-20,20)]*extended
    opts=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9,threads=1)
    if goal is None:
        obj=-c
    else:
        eye=sparse.eye(len(c),format='csr')
        mat=sparse.vstack([mat,-c[None,:]],format='csr')
        mat=sparse.vstack([sparse.hstack([mat,sparse.csr_matrix(mat.shape)]),sparse.hstack([eye,-eye]),sparse.hstack([-eye,-eye])],format='csr')
        rhs=np.r_[rhs,model.base-goal,np.zeros(2*len(c))];bounds+= [(0,None)]*len(c);obj=np.r_[np.zeros(len(c)),np.ones(len(c))]
    out=linprog(obj,A_ub=mat,b_ub=rhs,bounds=bounds,method='highs',options=opts)
    if not out.success:return dict(error=out.message,shapes=summary)
    z=out.x[:len(c)]
    return dict(proposal=model.base+c@z,coeff=z.tolist(),shapes=summary,constraint_count=len(rhs))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=float);p.add_argument('r',type=float)
    p.add_argument('--objective',default='Wilson');p.add_argument('--shape',default='free')
    p.add_argument('--heat',type=int,default=9);p.add_argument('--der',type=int,default=4)
    p.add_argument('--angular',type=int,default=4);p.add_argument('--projection',type=int,default=3)
    p.add_argument('--ternary',type=int,default=7);p.add_argument('--area',type=float,default=151/128)
    p.add_argument('--mesh',type=int,default=12);p.add_argument('--cut',type=float,default=4.6)
    p.add_argument('--step',type=float,default=.25);p.add_argument('--angles',type=int,default=6);p.add_argument('--goal',type=float)
    p.add_argument('--name',default='orthogonal_trial');a=p.parse_args()
    at=perf_counter();m=Orthogonal(a.objective,[a.q,a.r],a.heat,a.der,a.angular,a.projection,a.ternary,a.area)
    g=gram(a.shape) if a.shape!='free' else None
    z=fit(m,g,a.mesh,a.step,a.angles,a.cut,a.goal);z.update(args=vars(a),seconds=perf_counter()-at)
    print({k:v for k,v in z.items() if k!='coeff'},flush=True)
    (DATA/(a.name+'.json')).write_text(json.dumps(z)+'\n')
