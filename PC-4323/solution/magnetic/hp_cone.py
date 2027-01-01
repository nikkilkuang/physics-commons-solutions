"""Numerical solution of the reduced equations of Section 8.8 (e=0, one U(1), orbit space = sphere with 2k holes on the equator, dihedral symmetry).  NOT part of a proof.
Unknowns phi=ln Gam, P=ln|d theta|^2 on the fundamental rectangle 0<=theta<=pi/2, 0<=chi<=c1 (R=1, V=sin theta, gam_B=e^-P(d theta^2+e^(-2phi) d chi^2)); equations (8.16),(8.17):
 (1) (1/s)(s phi_t)_t+(e^(2phi)phi_c)_c=1-2e^(-phi-P)     (2) s(P_t/s)_t+(e^(2phi)P_c)_c=3phi_t^2+2phi_t P_t,    s=sin theta
 P=0 at theta=0, Neumann conditions on the other sides, P~2(1-1/k) ln|zeta| at the corner O=(pi/2,0) (the pole): point source of strength pi(1-1/k)Gam(O).
hp finite elements (tensor GLL elements, geometric grading at O), Newton iteration.  The half spacing c1 is fixed by C11=0 at one point; then the constraints C11, C12 are evaluated everywhere.
usage: hp_cone.py start                         start solution (weak source), s0.npz
       hp_cone.py root k p nt nc start.npz out.npz   root c1 for given k and mesh (continuation in k from the stored solution)"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, sys, time
from numpy.polynomial import legendre as Lg
def gll(p):
    c=np.zeros(p+1); c[p]=1; r=np.sort(np.real(Lg.legroots(Lg.legder(c)))); return np.concatenate([[-1],r,[1]])
def lagr(xn,x):       # value and derivative matrices of the Lagrange basis on nodes xn at x
    V=Lg.legvander(xn,len(xn)-1); Vi=np.linalg.inv(V); A=Lg.legvander(x,len(xn)-1)@Vi
    D=np.stack([Lg.legval(x,Lg.legder(np.eye(len(xn))[j])) if j else 0*x for j in range(len(xn))],1)@Vi; return A,D
class Line:
    def __init__(s,edges,p,q):
        s.e=np.array(edges,float); s.p=p; xn=gll(p); g,w=Lg.leggauss(q); A,D=lagr(xn,g); ne=len(edges)-1; s.n=ne*p+1; B=np.zeros((ne*q,s.n)); Dm=B.copy(); s.x=np.zeros(ne*q); s.w=s.x.copy(); s.nodes=np.zeros(s.n)
        for i in range(ne):
            h=s.e[i+1]-s.e[i]; r=slice(i*q,(i+1)*q); c=slice(i*p,i*p+p+1); B[r,c]=A; Dm[r,c]=D*2/h; s.x[r]=s.e[i]+h*(g+1)/2; s.w[r]=w*h/2; s.nodes[c]=s.e[i]+h*(xn+1)/2
        s.B,s.D=sp.csr_matrix(B),sp.csr_matrix(Dm); s.xn=xn
    def ev(s,x,d=0):   # evaluation matrix at arbitrary points, derivative order d
        i=np.clip(np.searchsorted(s.e,x,side='right')-1,0,len(s.e)-2); M=np.zeros((len(x),s.n)); V=np.linalg.inv(Lg.legvander(s.xn,s.p))
        for a,(xx,j) in enumerate(zip(x,i)):
            h=s.e[j+1]-s.e[j]; t=2*(xx-s.e[j])/h-1; row=np.array([Lg.legval(t,Lg.legder(np.eye(s.p+1)[m],d)) if m>=d else 0. for m in range(s.p+1)]); M[a,j*s.p:j*s.p+s.p+1]=(row@V)*(2/h)**d
        return M
class HP:
    def __init__(s,c1,p,nt,nc,ratio=.22):
        q=p+3; s.c1=c1; L=np.pi/2; et=[0,.45*L,.75*L]+[L-L*.25*ratio**j for j in range(1,nt-2)]+[L]; ec=[0]+[c1*ratio**j for j in range(nc-1,0,-1)]+[c1]
        s.T,s.C=Line(et,p,q),Line(ec,p,q); T,C=s.T,s.C; s.N=T.n*C.n
        s.B=sp.kron(T.B,C.B,'csr'); s.Bt=sp.kron(T.D,C.B,'csr'); s.Bc=sp.kron(T.B,C.D,'csr'); s.w=np.kron(T.w,C.w); s.S=np.sin(np.repeat(T.x,len(C.x)))
        s.O=(T.n-1)*C.n; s.E=s.N-1; s.A=0; s.Dn=C.n-1; s.bd=np.arange(C.n)
    def asm(s,u,lam):
        f,p=u[:s.N],u[s.N:]; B,Bt,Bc,w,S=s.B,s.Bt,s.Bc,s.w,s.S; F,P,ft,fc,pt,pc=B@f,B@p,Bt@f,Bc@f,Bt@p,Bc@p; e2=np.exp(2*F); E=2*np.exp(-F-P); dg=sp.diags
        r1=Bt.T@(w*S*ft)+Bc.T@(w*S*e2*fc)+B.T@(w*S*(1-E)); r2=Bt.T@(w/S*pt)+Bc.T@(w/S*e2*pc)+B.T@(w/S*(3*ft**2+2*ft*pt)); c=np.pi*lam*np.exp(f[s.O]); r2[s.O]+=c
        J11=Bt.T@dg(w*S)@Bt+Bc.T@dg(w*S*e2)@Bc+Bc.T@dg(2*w*S*e2*fc)@B+B.T@dg(w*S*E)@B; J12=B.T@dg(w*S*E)@B
        J21=Bc.T@dg(2*w/S*e2*pc)@B+B.T@dg(w/S*(6*ft+2*pt))@Bt; J22=Bt.T@dg(w/S)@Bt+Bc.T@dg(w/S*e2)@Bc+B.T@dg(2*w/S*ft)@Bt
        J21=J21.tolil(); J21[s.O,s.O]+=c; r2[s.bd]=p[s.bd]; D=np.ones(s.N); D[s.bd]=0; D=dg(D); I=dg(1-D.diagonal())
        return np.concatenate([r1,r2]),sp.bmat([[J11,J12],[D@J21.tocsr(),D@J22+I]],format='csc')
    def newton(s,u,lam,it=25,tol=1e-12):
        for i in range(it):
            R,J=s.asm(u,lam); nr=np.abs(R).max()
            if not np.isfinite(nr): return u,False
            if nr<tol: return u,True
            d=sl.spsolve(J,-R); m=np.abs(d).max()
            if not np.isfinite(m): return u,False
            u=u+min(1,1.5/m)*d
            if m<1e-11: return u,True
        return u,False
    def fields(s,u,th,ch):
        f=u[:s.N].reshape(s.T.n,s.C.n); p=u[s.N:].reshape(s.T.n,s.C.n); A=[s.T.ev(th,d) for d in (0,1,2)]; B=[s.C.ev(ch,d) for d in (0,1,2)]; g=lambda M,i,j:A[i]@M@B[j].T
        return {k:g(M,i,j) for M,nm in ((f,'f'),(p,'p')) for k,i,j in ((nm,0,0),(nm+'t',1,0),(nm+'c',0,1),(nm+'tt',2,0),(nm+'cc',0,2),(nm+'tc',1,1))}
    def C11E(s,u):      # constraint C11 at a point in the large elements (theta=0.5, chi=0.6 c1); derivatives inside the tiny elements would amplify roundoff
        x=np.array([.5]); y=np.array([.6*s.c1]); return constraints(s.fields(u,x,y),x)[0][0,0]
def constraints(F,th):
    ct=(1/np.tan(th))[:,None]; e2=np.exp(2*F['f']); C11=F['ftt']+.5*F['pt']*F['ft']+.75*F['ft']**2+ct*F['ft']+.5*ct*F['pt']-.25+.25*e2*F['fc']**2-.5*e2*F['fc']*F['pc']+np.exp(-F['f']-F['p'])
    C12=(F['ftc']+1.5*F['ft']*F['fc']+.5*(F['pt']*F['fc']+F['pc']*F['ft'])+.5*ct*F['pc'])*np.exp(-F['f']); return C11,C12
def transfer(H0,u,H):
    A=H0.T.ev(H.T.nodes); B=H0.C.ev(H.C.nodes*H0.c1/H.c1*(1-1e-15)); f=lambda v:(A@v.reshape(H0.T.n,H0.C.n)@B.T).ravel(); return np.concatenate([f(u[:H0.N]),f(u[H0.N:])])
def root(c,u,lam):   # secant iteration for C11(E)=0
    H=HP(c,p,nt,nc); u,ok=H.newton(u,lam); assert ok; a,fa=c,H.C11E(u); b=c*1.002; H=HP(b,p,nt,nc); u,ok=H.newton(u,lam); assert ok; fb=H.C11E(u)
    for it in range(12):
        if abs(b-a)<1e-11*b or fb==fa: break
        cn=b-fb*(b-a)/(fb-fa); H=HP(cn,p,nt,nc); u,ok=H.newton(u,lam); assert ok; a,fa,b,fb=b,fb,cn,H.C11E(u)
        if abs(fb)<1e-12: break
    return H,b,fb,u
if __name__=='__main__' and sys.argv[1]=='start':
    p,nt,nc=5,8,6; c=.4652; lam=.0439; H=HP(c,p,nt,nc); u=np.concatenate([np.full(H.N,np.log(3.)),np.zeros(H.N)])
    for x in np.linspace(.004,lam,11): u,ok=H.newton(u,x); assert ok
    np.savez('s0.npz',u=u,c1=c,k=1/(1-lam),p=p,nt=nt,nc=nc)
elif __name__=='__main__':
    k=float(sys.argv[2]); p,nt,nc=map(int,sys.argv[3:6]); z=np.load(sys.argv[6]); t0=time.time(); tgt=1-1/k
    H0=HP(float(z['c1']),int(z['p']),int(z['nt']),int(z['nc'])); c=float(z['c1']); lam=1-1/float(z['k']); H=HP(c,p,nt,nc); u=transfer(H0,z['u'],H)
    h=[]; step=.03
    while True:
        H,c,fb,u=root(c,u,lam); h.append((lam,c))
        if abs(lam-tgt)<1e-12: break
        ln=lam+np.sign(tgt-lam)*min(step,abs(tgt-lam)); s=(h[-1][1]-h[-2][1])/(h[-1][0]-h[-2][0]) if len(h)>1 else 16.; c+=s*(ln-lam); lam=ln
    th=np.linspace(.1,np.pi/2-.05,41); ch=np.linspace(.02*c,.98*c,41); C11,C12=constraints(H.fields(u,th,ch),th); G=np.exp(u[:H.N]); X=np.exp(u[H.N:]); q=abs(C11).max(1)
    print('k=%g p=%d %dx%d N=%d: c1=%.9f C11(E)=%.0e max|C11|=%.2e (th<1.2: %.1e) max|C12|=%.2e Gam O,E,A,D= %.8f %.8f %.8f %.8f X(E)=%.8f [%.0fs]'%(k,p,nt,nc,2*H.N,c,fb,abs(C11).max(),q[th<1.2].max(),abs(C12).max(),G[H.O],G[H.E],G[H.A],G[H.Dn],X[H.E],time.time()-t0))
    np.savez(sys.argv[7],u=u,c1=c,k=k,p=p,nt=nt,nc=nc)
