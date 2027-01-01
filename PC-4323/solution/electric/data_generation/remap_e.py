"""change of coordinates: new solution = pull-back by phi(x)=(x+sum_i f(x.v_i) v_i)/|...|, f(u)=a exp(c(u-1)), v_i the five minima of Gamma.
usage: remap_e.py in.npz a,c n out.npz (or: remap_e.py in.npz scan n a1,c1 a2,c2 ...)"""
import sys,time; from data3 import *; import numba as nb
@nb.njit(parallel=True,cache=True,fastmath=False)
def evalpts(M,N,nl,al,be,v,lx,ly,t,lnB,t1,t2):
    """sum over charges c and j of v[c,j] T_{M,N,j}(x_p) e^{i(al t1+be t2)}"""
    P=len(t); nth=64; Re=np.zeros((nth,P)); Im=np.zeros((nth,P)); nc=len(M)
    for h in nb.prange(nth):
        p0=np.zeros(P); p1=np.zeros(P); g=np.zeros(P)
        for c in range(h,nc,nth):
            a=float(M[c]); b=float(N[c]); ab=a+b; L=nl[c]; bl=0.0; mx=0.
            for l in range(L): mx=max(mx,abs(v[c,l]))
            if mx<1e-13: continue
            for i in range(P): p0[i]=0.; g[i]=0.; p1[i]=np.exp(.5*(a*ly[i]+b*lx[i]-lnB[c]))
            for l in range(L):
                vv=v[c,l]
                for i in range(P): g[i]+=vv*p1[i]
                if l+1<L:
                    q0=(b*b-a*a)/((2*l+ab)*(2*l+ab+2)) if (l>0 or ab>0) else 0.0
                    k=l+1.0; bn=2/(2+ab)*np.sqrt((1+a)*(1+b)/(3+ab)) if l==0 else 2/(2*k+ab)*np.sqrt(k*(k+a)*(k+b)*(k+ab)/((2*k+ab-1)*(2*k+ab+1)))
                    for i in range(P): q=((t[i]-q0)*p1[i]-bl*p0[i])/bn; p0[i]=p1[i]; p1[i]=q
                    bl=bn
            for i in range(P): w=al[c]*t1[i]+be[c]*t2[i]; Re[h,i]+=g[i]*np.cos(w); Im[h,i]+=g[i]*np.sin(w)
    return Re,Im
def at(F,X):
    """component vector of a Field at points X (P,4)=(x1,x2,x3,x4), z1=x1+i x2, z2=x3+i x4, in the left-invariant frame E_a (not rotated)"""
    z1=X[:,0]+1j*X[:,1]; z2=X[:,2]+1j*X[:,3]; x=np.clip(abs(z2)**2,1e-300,1); y=np.clip(abs(z1)**2,1e-300,1); p1,p2=np.angle(z1),np.angle(z2); t1,t2=2*p1-p2,p1+2*p2; o=np.zeros((F.nc,len(X)))
    for (q,c),T,v in zip(F.parts,F.T,F.v):
        lnB=gammaln(abs(T.m)+1)+gammaln(abs(T.nn)+1)-gammaln(abs(T.m)+abs(T.nn)+2); R,I=evalpts(abs(T.m),abs(T.nn),T.nl,T.al.astype(float),T.be.astype(float),v,np.log(x),np.log(y),2*x-1,lnB,t1,t2); put(o,c,(R.sum(0)+1j*I.sum(0))*np.exp(-1j*q*(p1+p2)))
    return o
# E_a x = J_a x : E3=(i z1,i z2), (E1-iE2) z1=-2i conj z2, (E1-iE2) z2=2i conj z1
JF=np.zeros((3,4,4))
for k in range(4):
    X=np.eye(4)[k]; z1=X[0]+1j*X[1]; z2=X[2]+1j*X[3]
    # W z1=-2i conj(z2), Wbar z1=0 (holomorphic) ; E1=(W+Wbar)/2, E2=i(W-Wbar)/2
    for a,(u1,u2) in enumerate(((-1j*np.conj(z2),1j*np.conj(z1)),(np.conj(z2),-np.conj(z1)),(1j*z1,1j*z2))): JF[a,:,k]=[u1.real,u1.imag,u2.real,u2.imag]
w5=np.exp(2j*np.pi/5); VV=np.array([[(w5**-j).real,(w5**-j).imag,(w5**(-2*j)).real,(w5**(-2*j)).imag] for j in range(5)])/np.sqrt(2)
def phimap(X,a,c):
    """phi(X) and J[p,a,b]=<dphi(E_a),E_b(phi)>"""
    u=X@VV.T; f=a*np.exp(c*(u-1)); N=X+f@VV; r=np.linalg.norm(N,axis=1); Yy=N/r[:,None]; D=np.zeros((len(X),3,3)); Eb=np.einsum('bkl,pl->pbk',JF,Yy)
    for i in range(3): d=X@JF[i].T; dN=d+((c*f)*(d@VV.T))@VV; D[:,i]=np.einsum('pk,pbk->pb',dN,Eb)/r[:,None]
    return Yy,D
def nodes(G):
    A,B=np.meshgrid(G.t1,G.t2,indexing='ij'); p1=(2*A+B)/5; p2=(2*B-A)/5; z1=np.sqrt(1-G.x)[:,None,None]*np.exp(1j*p1)[None]; z2=np.sqrt(G.x)[:,None,None]*np.exp(1j*p2)[None]; return np.stack([z1.real,z1.imag,z2.real,z2.imag],-1).reshape(-1,4),np.broadcast_to((p1+p2)[None],G.shape).ravel()
def remap(D,a,c,n,G=None):
    G=G or Grid(2*n+16); X,ch=nodes(G); Z,J=phimap(X,a,c); Yo=mat(at(D.Y,Z)); z=at(D.z,Z)[0]; Ri=np.linalg.inv(np.moveaxis(Yo,2,0)); g=np.einsum('pac,pcd,pbd->pab',J,Ri@Ri,J)
    C,S,O,I=np.cos(ch),np.sin(ch),0*ch,1+0*ch; RF=np.array([[C,S,O],[-S,C,O],[O,O,I]]); g=np.einsum('acp,pcd,bdp->pab',RF,g,RF); w,Q=np.linalg.eigh(g); Y=np.einsum('pab,pb,pcb->acp',Q,w**-.5,Q); sh=lambda a: a.reshape(a.shape[:-1]+G.shape); return Data(n).fit(G,sh(Y),sh(z),np.zeros((3,)+G.shape)),G,w
def tail(F,n0): return np.sqrt(sum((v[(T.deg>n0)&T.mask]**2).sum() for T,v in zip(F.T,F.v)))
if __name__=='__main__':
    D=Data.load(sys.argv[1]); t0=time.time()
    if sys.argv[2]=='scan':
        n=int(sys.argv[3]); G=Grid(2*n+16)
        for s in sys.argv[4:]:
            a,c=[float(x) for x in s.split(',')]; E,_,w=remap(D,a,c,n,G); print('a %.2f c %.2f'%(a,c),'tails (Y;z) beyond',[n-24,n-16,n-8],['%.1e'%tail(E.Y,n-k) for k in (24,16,8)],['%.1e'%tail(E.z,n-k) for k in (24,16,8)],'eig g/4 %.2f %.2f aniso %.2f'%(w.min()/4,w.max()/4,(w[:,2]/w[:,0]).max()),'[%.0f s]'%(time.time()-t0),flush=True)
    else:
        a,c=[float(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[3]); E,G,w=remap(D,a,c,n); E.save(sys.argv[4]); print(E.spec()); q=G2(E,G); s1=es('abN,bcN,cdN,daN->N',q.g,q.g,q.g,q.g)**.125; R=rows(q,q.residual(),s1,3.,.35); W=G.W.ravel(); print('weighted residual |F| = %.3e'%np.sqrt(((R**2).sum(0)*W).sum()),'max %.1e'%np.sqrt((R**2).sum(0)).max(),'V',(np.exp(-3*q.phi)*q.sg*W).sum())
