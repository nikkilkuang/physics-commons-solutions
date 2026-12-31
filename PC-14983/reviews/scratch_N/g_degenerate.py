# Attack on Lemma 9: quadratic fields with quadratic part (2.1), l_i>0, and a zero of multiplicity 2 (index 0) or 3 (index -1).
# Every orbit tending to a zero in forward time is followed backwards and vice versa; build the directed graph of connections and look for a cycle.
# Genericity: cycles of connections have codimension >=1, so scan one/two-parameter subfamilies for changes of sign of all gaps around a possible cycle:
# necessary condition for a closed path is that the unstable and stable separatrices of the zeros bound a region with total index >=1; test by the index formula
# directly: for a cycle to exist some region bounded by it must contain index >=1, but all zeros have index <=0.  Here we only verify the indices/multiplicities numerically.
import numpy as np
rng=np.random.default_rng(4)
def Qpart(l,phi):
    a=np.array([[-np.sin(p),np.cos(p)] for p in phi]); P=np.zeros(3);Q=np.zeros(3)
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        pr=np.array([a[j,0]*a[k,0],a[j,0]*a[k,1]+a[j,1]*a[k,0],a[j,1]*a[k,1]]); P+=l[i]*pr*a[i,1]; Q+=-l[i]*pr*a[i,0]
    return P,Q
def ind(f,z,r):
    t=np.linspace(0,2*np.pi,4001); X=z[0]+r*np.cos(t);Y=z[1]+r*np.sin(t); u,v=f(X,Y); a=np.unwrap(np.arctan2(v,u)); return int(round((a[-1]-a[0])/2/np.pi))
cnt={}
for trial in range(400):
    l=np.exp(rng.uniform(-1,1,3)); phi=np.sort(rng.uniform(0,np.pi,3))
    if min(phi[1]-phi[0],phi[2]-phi[1],np.pi-phi[2]+phi[0])<.3: continue
    P2,Q2=Qpart(l,phi)
    # zero at 0 with 1-jet B of rank 1: B = u v^T.  multiplicity 2 generic; multiplicity 3 if in addition  the 2nd order coefficient along the kernel vanishes
    th=rng.uniform(0,2*np.pi); k=np.array([np.cos(th),np.sin(th)])  # kernel direction
    qk=np.array([P2@[k[0]**2,k[0]*k[1],k[1]**2],Q2@[k[0]**2,k[0]*k[1],k[1]**2]])
    v=np.array([-k[1],k[0]])*rng.uniform(.3,2)
    for m in (2,3):
        u=rng.normal(size=2) if m==2 else qk/np.linalg.norm(qk)*rng.choice([-1,1])*rng.uniform(.5,1.5)
        B=np.outer(u,v)
        f=lambda X,Y:(B[0,0]*X+B[0,1]*Y+P2[0]*X*X+P2[1]*X*Y+P2[2]*Y*Y, B[1,0]*X+B[1,1]*Y+Q2[0]*X*X+Q2[1]*X*Y+Q2[2]*Y*Y)
        tot=ind(f,(0,0),1e4); loc=ind(f,(0,0),1e-3)
        cnt[(m,'index at the multiple zero',loc,'total',tot)]=cnt.get((m,'index at the multiple zero',loc,'total',tot),0)+1
for k,v in sorted(cnt.items(),key=str): print(k,v)
