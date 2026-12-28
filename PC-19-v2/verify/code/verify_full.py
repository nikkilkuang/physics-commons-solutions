"""Independent check of 2D solutions: only field VALUES are used.  Metric ghat=e^{2A}W(dS^2+dC^2)+Z^2e^{2B}dtheta^2 (A=B+Z^2E), phi=C.
Christoffel symbols and Ricci tensor by 6th-order finite differences of the metric components; tests
 (i) Ric(ghat)-(24/M)dphi^2-V ghat = 0 and Lap phi = V'(phi) M/48,   (ii) at M=4 also u(Ric_g-2g)-2Hess_g u=0 for g=e^{-4phi}ghat, u=e^phi/sqrt2.
usage: verify_full.py FILE.pkl [npts]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','2')
import sys, pickle, numpy as np
_a=sys.argv; sys.argv=['x']
from ddwedge import DD
sys.argv=_a
co=np.array([-1/60,3/20,-3/4,0,3/4,-3/20,1/60]); off=np.arange(-3,4)
def fields(D,c,S,C):
    o=D.at(c,S,C)[:,0]; ze=S+1j*C; K=D.K; y=np.cos(C)/np.cosh(S); L=-np.arctanh(y)/K; Z=-np.tanh(L); W=np.abs(1/(K*np.sinh(ze)))**2/np.cosh(L)**2      # rebuilt here from the definition w=tanh(zeta/2)=z^K
    B,ph,E=o; A=B+Z*Z*E; return np.stack([np.exp(2*A)*W,np.exp(2*A)*W,Z*Z*np.exp(2*B)]),ph
def tensors(D,c,S,C,h,frame,M):
    """diag metric G (3,n) and scalar f with first and second derivatives by finite differences"""
    def G_(s,k):
        g,ph=fields(D,c,s,k); return (np.exp(-4*ph)*g if frame=='phys' else g),ph
    n=len(S); st=np.zeros((7,7,4,n))
    for i,a in enumerate(off):
        for j,b in enumerate(off):
            if a*b==0 or True: g,ph=G_(S+a*h,C+b*h); st[i,j,:3]=g; st[i,j,3]=ph
    d1=[np.einsum('i,ijkn->jkn',co,st)[3]/h,np.einsum('j,ijkn->ikn',co,st)[3]/h]; c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90])
    d2={(0,0):np.einsum('i,ikn->kn',c2,st[:,3])/h**2,(1,1):np.einsum('j,jkn->kn',c2,st[3])/h**2,(0,1):np.einsum('i,j,ijkn->kn',co,co,st)/h**2}; return st[3,3],d1,d2
def ricci(g,d1,d2):
    """general Ricci tensor of a diagonal 3-metric depending on x0,x1; full index sums"""
    n=g.shape[1]; Gm=np.zeros((3,3,n)); dG=np.zeros((3,3,3,n)); ddG=np.zeros((3,3,3,3,n))
    for i in range(3):
        Gm[i,i]=g[i]
        for a in range(2):
            dG[a,i,i]=d1[a][i]
            for b in range(2): ddG[a,b,i,i]=d2[(min(a,b),max(a,b))][i]
    gi=np.zeros_like(Gm); 
    for i in range(3): gi[i,i]=1/g[i]
    dgi=-np.einsum('ipn,apqn,qjn->aijn',gi,dG,gi); low=0.5*(np.einsum('jkin->ijkn',dG)+np.einsum('kjin->ijkn',dG)-np.einsum('ijkn->ijkn',dG)); Ga=np.einsum('iln,ljkn->ijkn',gi,low)
    dlow=0.5*(np.einsum('ajkin->aijkn',ddG)+np.einsum('akjin->aijkn',ddG)-np.einsum('aijkn->aijkn',ddG)); dGa=np.einsum('ailn,ljkn->aijkn',dgi,low)+np.einsum('iln,aljkn->aijkn',gi,dlow)
    R=np.einsum('iijkn->jkn',dGa)-np.einsum('kijin->jkn',dGa)+np.einsum('iiln,ljkn->jkn',Ga,Ga)-np.einsum('ikln,ljin->jkn',Ga,Ga); return Gm,gi,Ga,R
def norm(T,gi): return np.sqrt(np.abs(np.einsum('ijn,kln,ikn,jln->n',T,T,gi,gi)))
def check(D,c,M,npts=400,h=4e-3,seed=0):
    rng=np.random.default_rng(seed); S=rng.uniform(-4,4,npts); C=rng.uniform(0.05,np.pi/2-0.05,npts); k=(np.abs(S+1j*C)>0.15); S,C=S[k],C[k]; out=[]
    v,d1,d2=tensors(D,c,S,C,h,'ein',M); g,gi,Ga,R=ricci(v[:3],[x[:3] for x in d1],{q:x[:3] for q,x in d2.items()}); p=v[3]; dp=np.stack([d1[0][3],d1[1][3],0*p]); V=2*(3*np.exp(-4*p)-2*np.exp(-6*p)); dV=2*(-12*np.exp(-4*p)+12*np.exp(-6*p)); b=24/M
    T=R-b*np.einsum('in,jn->ijn',dp,dp)-V*g; Hp=np.zeros_like(R)
    for a in range(2):
        for q in range(2): Hp[a,q]=d2[(min(a,q),max(a,q))][3]
    Hp=Hp-np.einsum('kijn,kn->ijn',Ga,dp); lap=np.einsum('ijn,ijn->n',gi,Hp); out+=[norm(T,gi)/np.maximum(norm(R,gi),1),np.abs(lap-dV/(2*b))/np.maximum(np.abs(V),1)]
    if abs(M-4)<1e-5:
        v,d1,d2=tensors(D,c,S,C,h,'phys',M); g,gi,Ga,R=ricci(v[:3],[x[:3] for x in d1],{q:x[:3] for q,x in d2.items()}); p=v[3]; u=np.exp(p)/np.sqrt(2); dp=np.stack([d1[0][3],d1[1][3],0*p]); H=np.zeros_like(R)
        for a in range(2):
            for q in range(2): H[a,q]=u*(d2[(min(a,q),max(a,q))][3]+dp[a]*dp[q])
        H=H-np.einsum('kijn,kn->ijn',Ga,u*dp); T=u*(R-2*g)-2*H; out.append(norm(T,gi)/np.maximum(u*norm(R,gi),1))
    return out
if __name__=='__main__':
    s=pickle.load(open(sys.argv[1],'rb')); s=s[0] if isinstance(s,list) else s; D=DD(**s['spec']); npts=int(sys.argv[2]) if len(sys.argv)>2 else 400
    for h in (8e-3,4e-3): print(os.path.basename(sys.argv[1]),'K %.5f M %.6f h %.0e'%(s['K'],s['M'],h),'max / median relative residuals:',' '.join('%.1e/%.1e'%(o.max(),np.median(o)) for o in check(D,s['c'],s['M'],npts,h)))
