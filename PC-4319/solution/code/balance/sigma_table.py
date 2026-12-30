"""sigma_P = sum_{q != p} 1/(2|p-q|) for the configurations of Lemma 1.1; also checks independence of p and the stabiliser condition (A2)."""
import numpy as np, itertools
g=(1+5**.5)/2
def rotgroup(P):
    """all proper rotations preserving the finite set P (spanning R^3 or a plane)"""
    P=np.array(P); a=P[0]; b=next(p for p in P if abs(np.linalg.norm(np.cross(a,p)))>1e-9); F=np.column_stack([a,b,np.cross(a,b)]); out=[]
    for i,j in itertools.permutations(range(len(P)),2):
        if abs(P[i]@P[j]-a@b)<1e-9 and np.linalg.norm(np.cross(P[i],P[j]))>1e-9:
            Q=np.column_stack([P[i],P[j],np.cross(P[i],P[j])])@np.linalg.inv(F)
            if np.allclose(Q@Q.T,np.eye(3)) and all(np.min(np.linalg.norm(P-Q@p,axis=1))<1e-9 for p in P): out.append(Q)
    return out
C={f'{n}-gon':[(np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n),0) for k in range(n)] for n in(3,4,5,6,7)}
C['tetrahedron']=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]; C['octahedron']=[tuple(s*np.eye(3)[i]) for i in range(3) for s in(1,-1)]; C['cube']=list(itertools.product((1,-1),repeat=3))
C['icosahedron']=[p for a in(1,-1) for b in(g,-g) for p in((0,a,b),(a,b,0),(b,0,a))]
C['dodecahedron']=list(itertools.product((1,-1),repeat=3))+[p for a in(1/g,-1/g) for b in(g,-g) for p in((0,a,b),(a,b,0),(b,0,a))]
print(f"{'P':13s} n  |G|  sigma_P      dim Fix(G_p)  transitive")
for k,P in C.items():
    P=np.array(P,float); P/=np.linalg.norm(P,axis=1)[:,None]; s=[sum(.5/np.linalg.norm(p-q) for j,q in enumerate(P) if j!=i) for i,p in enumerate(P)]
    G=rotgroup(P); St=[Q for Q in G if np.allclose(Q@P[0],P[0])]; Av=sum(St)/len(St)
    tr=all(any(np.allclose(Q@P[0],p) for Q in G) for p in P); assert np.ptp(s)<1e-12
    print(f'{k:13s} {len(P):2d} {len(G):3d}  {s[0]:.8f}   {np.linalg.matrix_rank(Av,tol=1e-9)}             {tr}')
    assert tr and np.linalg.matrix_rank(Av,tol=1e-9)==1, 'not admissible: '+k
