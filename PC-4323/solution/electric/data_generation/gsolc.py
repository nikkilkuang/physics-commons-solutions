"""gsol.GS with the invariant tensors cached per degree (files basis/<group>_<L>.npz)"""
from gsol import *
import gsol
os.makedirs('basis',exist_ok=True)      # in the working directory
def basis_L(name,G,L,R2=None):
    f='basis/%s_%d.npz'%(name,L)
    if os.path.exists(f): d=np.load(f); return d['S'],d['T']
    if R2 is None: R2=rot2(G)
    d=L+1; Dp=Dj(L,G[:,:4]); Dq=Dj(L,G[:,4:]); chi=lambda D: np.trace(D,axis1=1,axis2=2); n0=int(round(np.mean(chi(Dp)*chi(Dq).conj()).real)); n2=int(round(np.mean(chi(Dp)*chi(Dq).conj()*np.trace(R2,axis1=1,axis2=2)).real)); JJ=Dj(L,np.array([[0,0,1.,0]]))[0]; Ji=np.linalg.inv(JJ); rng=np.random.default_rng(L)
    real=lambda M: .5*(M+Ji@M.conj()@JJ)
    def orth(Ms,n):
        A=Ms.reshape(len(Ms),-1); A=np.concatenate([A.real,A.imag],1); w,U=np.linalg.eigh(A@A.T); assert n==0 or (w[-n]>1e-10*w[-1] and (len(w)==n or w[-n-1]<1e-15*w[-1]*len(w)**2)),(L,n,w); V=(U[:,-n:]/np.sqrt(w[-n:])).T@A; q,r=np.linalg.qr(V.T); V=q.T; k=V.shape[1]//2; return (V[:,:k]+1j*V[:,k:]).reshape((n,)+Ms.shape[1:])
    S=np.zeros((0,d,d),complex); T=np.zeros((0,5,d,d),complex)
    if n0: M=real(rng.standard_normal((n0+1,d,d))+1j*rng.standard_normal((n0+1,d,d))); S=orth(sum(Dq[g].conj().T@M@Dp[g] for g in range(len(G)))/len(G),n0)
    if n2:
        M=real(rng.standard_normal((n2+1,5,d,d))+1j*rng.standard_normal((n2+1,5,d,d))); Y=0
        for g in range(len(G)): Y=Y+np.einsum('nm,knab->kmab',R2[g],Dq[g].conj().T@M@Dp[g])
        T=orth(Y/len(G),n2)
    np.savez(f,S=S,T=T); return S,T
def rot2(G):
    o=[]
    for h in G: R=rot3(h[4:]); o.append(np.einsum('mab,ac,bd,ncd->mn',T2,R,R,T2))
    return np.array(o)
class GSC(GS):
    def __init__(B,name,N,P,verbose=True,weightpts=None,fold=True):
        t0=time.time(); G=B.G=grp(name); B.name=name; B.N=N
        g=1.2207440846057596; al=np.array([1/g,1/g**2,1/g**3]); u=(.5+np.outer(np.arange(1,P+1),al))%1; x=u[:,0]; X=np.stack([np.sqrt(1-x)*np.cos(2*np.pi*u[:,1]),np.sqrt(1-x)*np.sin(2*np.pi*u[:,1]),np.sqrt(x)*np.cos(2*np.pi*u[:,2]),np.sqrt(x)*np.sin(2*np.pi*u[:,2])],1); B.X=X if weightpts is None else weightpts; B.P=len(B.X)
        R2=rot2(G); B.sc=[]; B.t2=[]; ns=nt=0
        for L in range(N+1):
            S,T=basis_L(name,G,L,R2)
            if len(S): B.sc.append((L,ns,S)); ns+=len(S)
            if len(T): B.t2.append((L,nt,T)); nt+=len(T)
        B.ns,B.nt=ns,nt; B.n=2*ns+nt; t1=time.time()
        B.S=np.zeros((13,B.P,ns)); B.T=np.zeros((5,13,B.P,nt)); S={L:(o,M) for L,o,M in B.sc}; T={L:(o,M) for L,o,M in B.t2}
        for L in range(N+1):
            if L not in S and L not in T: continue
            d=L+1; D=Dj(L,B.X).transpose(0,2,1).reshape(B.P,-1)*np.sqrt(d); Xa=gen_X(L); ops=[np.eye(d)]+[-Xa[a] for a in range(3)]+[Xa[a]@Xa[b] for a in range(3) for b in range(3)]; D=np.concatenate([D.real,-D.imag],1)
            for dic,tab in ((S,B.S[None]),(T,B.T)):
                if L not in dic: continue
                o,M=dic[L]; M=M.reshape(len(M),-1,d,d)
                Q=np.array([O@M for O in ops]).reshape(-1,d*d); V=(D@np.concatenate([Q.real,Q.imag],1).T).reshape(B.P,13,len(M),-1)
                for c in range(V.shape[3]): tab[c,:,:,o:o+len(M)]=V[...,c].transpose(1,0,2)
        if verbose: print('group order (mod -1) %d, N=%d: scalars %d, tensors %d, unknowns %d, points %d, basis %.1f tables %.1f'%(len(G),N,ns,nt,B.n,B.P,t1-t0,time.time()-t1),flush=True)
        B.z0=np.zeros(B.n); B.z0[B.ns]=4.0/B.S[0,0,0]; B.setref(B.z0)
    def embed_file(B,f):
        d=np.load(f); A=GS.__new__(GS); A.sc=[]; A.t2=[]; ns=nt=0; N=int(d['N'])
        if 'cached' not in d: A=GS(grp(B.name),N,50,verbose=False); return B.embed(A,d['z'])
        for L in range(N+1):
            S,T=basis_L(B.name,B.G,L)
            if len(S): A.sc.append((L,ns,S)); ns+=len(S)
            if len(T): A.t2.append((L,nt,T)); nt+=len(T)
        A.ns,A.nt=ns,nt; return B.embed(A,d['z'])
