"""P1 FEM sanity check on the known propellers. No floating-point proof step."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from benchmark import POINT,LINE,involutions
from propeller_geometry import triangles

def mesh(perms,n):
    ids={};coords=[];elements=[];outer=set()
    for t,vs in enumerate(triangles(perms)):
        v=np.array(vs,dtype=object)
        local={}
        for j in range(n+1):
            for k in range(n-j+1):
                weights=(n-j-k,j,k)
                # Integer barycentric sums have the same rational global value
                # on both sides of each seam; dividing by n can be deferred.
                xy=tuple(sum(w*x for w,x in zip(weights,column)) for column in v.T)
                if xy not in ids:
                    ids[xy]=len(coords);coords.append([float(z/n) for z in xy])
                i=ids[xy];local[j,k]=i
                if any(w==0 and perms[c][t]==t for c,w in enumerate(weights)):outer.add(i)
        for j in range(n):
            for k in range(n-j):
                elements.append((local[j,k],local[j+1,k],local[j,k+1]))
                if j+k<n-1:elements.append((local[j+1,k],local[j+1,k+1],local[j,k+1]))
    return np.array(coords),np.array(elements),np.array(sorted(set(range(len(coords)))-outer))

def values(perms,n,cotangent):
    xy,els,free=mesh(perms,n)
    t=xy[els];e=t[:,1]-t[:,0];f=t[:,2]-t[:,0]
    area=np.abs(e[:,0]*f[:,1]-e[:,1]*f[:,0])/2
    if cotangent:
        ke=np.zeros((len(els),3,3))
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            u=t[:,j]-t[:,i];v=t[:,k]-t[:,i]
            w=np.sum(u*v,axis=1)/(4*area)
            ke[:,j,k]=ke[:,k,j]=-w;ke[:,j,j]+=w;ke[:,k,k]+=w
    else:
        # Inverse nodal Vandermonde matrices give the basis gradients.
        a=np.concatenate([np.ones((len(els),3,1)),t],axis=2)
        grads=np.linalg.inv(a)[:,1:,:]
        ke=(grads.transpose(0,2,1)@grads)*area[:,None,None]
    me=area[:,None,None]*(1+np.eye(3))[None,:,:]/12
    rows=np.repeat(els,3,axis=1).ravel();cols=np.tile(els,(1,3)).ravel()
    def assemble(local):
        mat=coo_matrix((local.ravel(),(rows,cols)),shape=(len(xy),len(xy))).tocsr()
        return mat[free][:,free]
    K,M=map(assemble,(ke,me))
    ev=eigsh(K,k=3,M=M,sigma=0,which='LM',return_eigenvectors=False,
             v0=np.random.default_rng(631).normal(size=len(free)),tol=1e-12)
    return np.sort(ev)
if __name__=='__main__':
    for n in (8,16,32):
        a=values(involutions(7,POINT),n,False)
        b=values(involutions(7,LINE),n,True)
        print(n,'point',*(f'{x:.7f}' for x in a),'line',*(f'{x:.7f}' for x in b),
              'max difference',f'{np.max(np.abs(a-b)):.2e}')
        assert np.allclose(a,b,atol=2e-9,rtol=0)
