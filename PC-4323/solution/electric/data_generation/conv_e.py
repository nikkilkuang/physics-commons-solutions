"""convert a solution of gsolc.py (simplex group, quaternion coordinates) to data (Y,z) of degree n in the coordinates (z1,z2) in which the five minima of Gamma are (w^-j,w^-2j)/sqrt2, w=exp(2 pi i/5).
usage: conv_e.py state.npz n out.npz"""
import sys
from data3 import *; import gsolc
from gsolc import GSC,basis_L,grp,qm,qc,rot3,Dj,pot_beta
from itertools import permutations
st,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; d=np.load(st); N=int(d['N']); Gr=grp('simplex'); z=d['z']; t0=time.time() if 'time' in globals() else 0
sc=[];t2=[];ns=nt=0
for L in range(N+1):
    S,T=basis_L('simplex',Gr,L)
    if len(S): sc.append((L,ns,S)); ns+=len(S)
    if len(T): t2.append((L,nt,T)); nt+=len(T)
def values(X):
    """phi, g_ab (gsol frame) at unit quaternions X (P,4)"""
    P=len(X); F=np.zeros((7,P)); s={L:(o,M) for L,o,M in sc}; t={L:(o,M) for L,o,M in t2}
    for L in range(N+1):
        if L not in s and L not in t: continue
        d_=L+1; Q=np.zeros((7,d_,d_),complex)
        if L in s: o,M=s[L]; Q[0]=np.tensordot(z[o:o+len(M)],M,1); Q[1]=np.tensordot(z[ns+o:ns+o+len(M)],M,1)
        if L in t: o,M=t[L]; Q[2:]=np.tensordot(z[2*ns+o:2*ns+o+len(M)],M,1)
        D=Dj(L,X)*np.sqrt(d_); F+=np.einsum('pji,cij->cp',D,Q,optimize=True).real
    g=np.einsum('cab,cp->abp',gsolc.T2,F[2:]); g[np.arange(3),np.arange(3)]+=F[1]; return F[0],g
# alignment
def toq(z1,z2): return np.stack([z2.imag,z1.real,z1.imag,z2.real],-1)      # frames E_a of wigner/s3 = frames of gsol in x=(q0,q1,q2,q3)
w=np.exp(2j*np.pi/5); j=np.arange(5); Vs=toq(w**-j,w**(-2*j))/np.sqrt(2)
Vg=np.load('simplex_m.npy'); f0=values(Vg)[0].mean(); f1=values(-Vg)[0].mean(); Vg=Vg if f0<f1 else -Vg; print('phi at the two orbits',f0,f1)
for p in permutations(range(5)):
    O=.8*Vs.T@Vg[list(p)]
    if np.linalg.det(O)>0 and abs(O@O.T-np.eye(4)).max()<1e-6: break
# clean O : nearest orthogonal matrix, x_std=O x_gsol = a x b^-1
u_,_,v_=np.linalg.svd(O); O=u_@v_; c=O[:,0]/np.linalg.norm(O[:,0]); R=np.array([qm(O@np.eye(4)[i+1],qc(c))[1:] for i in range(3)]).T      # a i_k a^-1 = R_ck i_c
K=np.array([[R[0,0]+R[1,1]+R[2,2],R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]],[0,R[0,0]-R[1,1]-R[2,2],R[0,1]+R[1,0],R[0,2]+R[2,0]],[0,0,R[1,1]-R[0,0]-R[2,2],R[1,2]+R[2,1]],[0,0,0,R[2,2]-R[0,0]-R[1,1]]]); K=K+np.triu(K,1).T; ww,U=np.linalg.eigh(K); a=U[:,-1]; b=qm(qc(c),a)
x=np.random.default_rng(0).standard_normal(4); assert abs(qm(qm(a,x),qc(b))-O@x).max()<1e-10; Rp=rot3(qc(b))          # g_std = R'^T g R'
G=Grid(2*n+16); th=G.x; T1,T2_=np.meshgrid(G.t1,G.t2,indexing='ij'); p1=(2*T1+T2_)/5; p2=(2*T2_-T1)/5; z1=np.sqrt(1-G.x)[:,None,None]*np.exp(1j*p1)[None]; z2=np.sqrt(G.x)[:,None,None]*np.exp(1j*p2)[None]; X=toq(z1,z2).reshape(-1,4)@O      # x_gsol=O^T x_std
phi=np.empty(len(X)); g=np.empty((3,3,len(X))); st_=4096
for i in range(0,len(X),st_): f,h=values(X[i:i+st_]); phi[i:i+st_]=f; g[:,:,i:i+st_]=np.einsum('ca,cdp,db->abp',Rp,h,Rp)
ch=(p1+p2)[None]*np.ones(G.shape); ch=ch.ravel(); C_,S_=np.cos(ch),np.sin(ch); O_=0*ch; I_=1+O_; RF=np.array([[C_,S_,O_],[-S_,C_,O_],[O_,O_,I_]]); g=np.einsum('acp,cdp,bdp->abp',RF,g,RF)      # frame rotated by phi1+phi2 about E3 (convention of s3.py)
wv,Q=np.linalg.eigh(np.moveaxis(g,2,0)); Y=np.moveaxis(np.einsum('pab,pb,pcb->pac',Q,wv**-.5,Q),0,2); sh=lambda a: a.reshape(a.shape[:-1]+G.shape); print('nodes',G.shape,'Gamma',np.exp(phi.min()),np.exp(phi.max()),'eig g',wv.min(),wv.max())
D=Data(n).fit(G,sh(Y),sh(np.exp(-phi)),np.zeros((3,)+G.shape)); D.save(out); print(D.spec())
y=D.Y.jets(G,0)[0]; zz=D.z.jets(G,0)[0]; print('reproduction error at the nodes: Y %.1e z %.1e'%(abs(mat(y)-sh(Y)).max(),abs(zz[0]-sh(np.exp(-phi))).max()))
q=G2(D,G); s1=es('abN,bcN,cdN,daN->N',q.g,q.g,q.g,q.g)**.125; E=rows(q,q.residual(),s1,3.,.35); W=G.W.ravel(); print('weighted residual |F| = %.3e'%np.sqrt(((E**2).sum(0)*W).sum()),'max %.1e'%np.sqrt((E**2).sum(0)).max(),'V',(np.exp(-3*q.phi)*q.sg*W).sum())
