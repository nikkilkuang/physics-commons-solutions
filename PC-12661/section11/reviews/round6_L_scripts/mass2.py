# As mass.py, but with f != 0 in a ring R0<r<R (N=1): f=t p(r)[1-s(r)(1-cos 2n phi)/2], solved with coupled harmonics (all harmonics kept).
import numpy as np, sys, time
import mass; from mass import *; import ring; from scipy.linalg import solve_banded
def S(y): y=np.clip(y,0,1); return y**3*(10-15*y+6*y*y),30*y*y*(1-y)**2,60*y*(1-y)*(1-2*y)
def prof(R0,R,w,s):
    ell=np.log(R/R0); tau=(s-np.log(R0))/ell; a=S((tau-1+w)/w); b=S(tau/w); k=1/(w*ell)
    p,p1,p2=1-a[0],-a[1]*k,-a[2]*k*k; q,q1,q2=b[0],b[1]*k,b[2]*k*k
    g1=(p*q/2,(p1*q+p*q1)/2,(p2*q+2*p1*q1+p*q2)/2); g0=(p-g1[0],p1-g1[1],p2-g1[2]); return g0,g1
class R2(ring.Ring):
    def full(s,m):
        P,N,L=s.P,s.N,s.L; b=2*P; K=(m+2*s.n*np.arange(-L,L+1)).astype(float); sg=np.sign(K)
        M=np.empty_like(s.Qi); M[:,:,:P]=s.Qi[:,:,P:]*K; M[:,:,P:]=-s.Qi[:,:,:P]*K
        I=np.eye(b); B0=-(I/s.h[:,None,None]+M/2); B1=I/s.h[:,None,None]-M/2
        n=b*(N+1); lo=up=2*b; ab=np.zeros((lo+up+1,n)); rhs=np.zeros((n,2))
        def put(r,c,v): ab[up+r-c,c]+=v
        ot=[l for l in range(P) if l!=L]; row=0
        for l in ot: put(row,l,sg[l]); put(row,P+l,1.0); row+=1
        put(row,L,1.0); rhs[row,0]=1; row+=1
        rr=row+b*np.arange(N)[:,None,None]+np.arange(b)[None,:,None]; cc=b*np.arange(N)[:,None,None]+np.arange(b)[None,None,:]
        sc=np.abs(np.concatenate([B0,B1],2)).max(2)[:,:,None]; rr=np.broadcast_to(rr,B0.shape); cc=np.broadcast_to(cc,B0.shape)
        ab[up+rr-cc,cc]=B0/sc; ab[up+rr-cc-b,cc+b]=B1/sc; row+=b*N; c0=b*N
        for l in ot: put(row,c0+l,-sg[l]); put(row,c0+P+l,1.0); row+=1
        put(row,c0+L,float(m)); put(row,c0+P+L,-float(m)); rhs[row,1]=1
        y=solve_banded((lo,up),ab,rhs).reshape(N+1,b,2); s.Y[m]=y[:,:P,:]; e=y[0,P+L]; return np.array([-m*e[0],-m*e[1],y[N,L,0],y[N,L,1]])
def go(n,t,L,N,Mc,w=.5,nphi=6000,grid=(60,240,24)):
    assert n%2==0; R0=1.9; R=3.8; H=mass.H; rg=R2(R0,R,n,t,L,N,Npsi=1024,w=w); rg.Y={}
    T=[rg.full(m) for m in range(1,Mc+1)]; H.solve(Mc=Mc,R0=R0,ring=T,source=R); u0=H.U@H.x
    lag=np.arange(-L,L+1); Ks=[];Us=[];par=[]
    for m in range(1,Mc+1):
        y=rg.Y[m]; u=y[:,:,0]*u0[m-1]+(y[:,:,1]*2*R if m==1 else 0); Ks.append(m+2*n*lag); Us.append(u); par.append(np.full(2*L+1,m%2))
    K=np.concatenate(Ks); U_=np.concatenate(Us,1); par=np.concatenate(par)      # rho = sum U_(s) cos/sin(K phi)
    # ring: s-midpoints, phi midpoints
    ell=np.log(R/R0); x=np.linspace(0,1,N+1); sg=np.log(R0)+ell*(x-0.97*np.sin(2*np.pi*x)/(2*np.pi)); h=np.diff(sg); sm=.5*(sg[1:]+sg[:-1])
    um=.5*(U_[1:]+U_[:-1]); us=np.diff(U_,axis=0)/h[:,None]
    ph=-np.pi/2+np.pi*(np.arange(nphi)+.5)/nphi; C=np.where(par[:,None]==1,np.cos(np.outer(K,ph)),np.sin(np.outer(K,ph))); dC=np.where(par[:,None]==1,-np.sin(np.outer(K,ph)),np.cos(np.outer(K,ph)))*K[:,None]
    g0,g1=prof(R0,R,w,sm); c=np.cos(2*n*ph)[None]; sn=np.sin(2*n*ph)[None]; col=lambda a:a[:,None]
    fs=t*(col(g0[1])+col(g1[1])*c); fp=-2*n*t*col(g1[0])*sn; fss=t*(col(g0[2])+col(g1[2])*c); fpp=-4*n*n*t*col(g1[0])*c; fsp=-2*n*t*col(g1[1])*sn
    r=np.exp(sm)[:,None]; Fs,Fp=fs/r,fp/r; J=np.sqrt(1+Fs**2+Fp**2); Ass=(1+Fp**2)/J; Asp=-Fs*Fp/J; App=(1+Fs**2)/J
    rho=um@C; rs=us@C; rp=um@dC; wt=h[:,None]*np.pi/nphi; X=r*np.cos(ph)[None]; Us_=rs/rho-1; Up=rp/rho+np.tan(ph)[None]
    IUr=4*np.pi*np.sum(wt*rho*(Ass*Us_**2+2*Asp*Us_*Up+App*Up**2))
    # f_r=fs/r, f_rr=(fss-fs)/r^2 ; det Hess f
    frr=(fss-fs)/r**2; tt=fs/r**2+fpp/r**2; rt_=fsp/r**2-fp/r**2; det=frr*tt-rt_**2
    IK=4*np.pi*np.sum(wt*r**2*rho*det/J**3)
    Yq=rho/X; Xs=X; Xp=-r*np.sin(ph)[None]; IB=4*np.pi*np.sum(wt*Yq*(Us_*(Ass*Xs+Asp*Xp)+Up*(Asp*Xs+App*Xp)))-4*np.pi*np.pi/nphi*np.sum((U_[-1]-U_[0])@C)
    # part of the integration by parts on the axis phi=+-pi/2 (there f_phi=0, X_s=0, X_phi=-+r): +4 pi int Y sqrt(1+f_r^2) dr
    IA=0.0
    for sgn_ in (1,-1):
        pa=sgn_*np.pi/2; dCa=np.where(par==1,-np.sin(K*pa),np.cos(K*pa))*K; ca=np.cos(2*n*pa)
        fsa=t*(g0[1]+g1[1]*ca)/np.exp(sm); IA+=4*np.pi*np.sum(h*(-sgn_)*(um@dCa)*np.sqrt(1+fsa**2))
    IB+=IA
    # core with the extra harmonics, exterior
    ex=np.array([i for i in range(len(K)) if i%(2*L+1)!=L]); cR0,cR=U_[0],U_[-1]
    def grad_terms(Z,coef,sgn,Rb,sel):     # sum coef * tau_K(phi) (r/Rb)^{sgn|K|}: value and complex derivative
        val=np.zeros(Z.shape); D=np.zeros(Z.shape,complex)
        for i in sel:
            if abs(coef[i])<1e-13: continue
            k=abs(K[i]); s_=1.0 if (par[i]==1 or K[i]>0) else -1.0
            z=(Z/Rb)**(k if sgn>0 else -k); g=(1.0 if par[i]==1 else (-1j if sgn>0 else 1j))*coef[i]*s_
            val+=(g*z).real; D+=g*(k if sgn>0 else -k)*z/Z
        return val,D
    old=mass.H.W
    def Wtot(Z):
        W,D=old(Z); v,d=grad_terms(Z,cR0,+1,R0,ex); return W+v,D+d
    class HH: pass
    mass.H=HH(); mass.H.W=Wtot
    nr,nph,k=grid; Sx=np.zeros(2)
    for j,a in enumerate(A):
        rr,w_=gl(rh,1.95*rh,nr); p=2*np.pi*(np.arange(nph)+.5)/nph; Z=a+rr[:,None]*np.exp(1j*p)[None]; W_=pou(Z)[j]*(w_*rr)[:,None]*2*np.pi/nph
        for i,I in enumerate(dens(Z.ravel())): Sx[i]+=np.sum(I.reshape(Z.shape)*W_)
    p,wp=[],[]
    for u in range(k): a_,b_=gl(-np.pi/2+np.pi*u/k,-np.pi/2+np.pi*(u+1)/k,12); p.append(a_); wp.append(b_)
    p=np.concatenate(p); wp=np.concatenate(wp); ed=np.linspace(0,R0,k+1)
    for i in range(k):
        rr,w_=gl(ed[i],ed[i+1],10); Z=rr[:,None]*np.exp(1j*p)[None]; W_=(1-sum(pou(Z)))*(w_*rr)[:,None]*wp[None]; z=Z.ravel(); ok=(W_.ravel()>1e-14)&np.all([np.abs(z-a)>rh for a in A],0)
        I=dens(z[ok])
        for q in range(2): Sx[q]+=np.sum(I[q]*W_.ravel()[ok])
    mass.H=H; b=cR.copy(); i1=[i for i in range(len(K)) if K[i]==1 and par[i]==1 and i//(2*L+1)==0][0]; b[i1]-=R; Ue=0
    for lo_,hi_ in ((1/1.3,1.),(1/2.,1/1.3),(1e-6,1/2.)):
        q,wq=gl(lo_,hi_,14); rr=R/q; Z=rr[:,None]*np.exp(1j*p)[None]; v,D=grad_terms(Z,b,-1,R,range(len(K))); rho_=Z.real+v; D=D+1
        Ue+=np.sum(4*np.pi*rho_*((D.real/rho_-1/Z.real)**2+(D.imag/rho_)**2)*(wq*R/q**2*rr)[:,None]*wp[None])
    F=lambda Z:H.W(Z)[1]; cp=[z for z in roots(H,rmax=1.88,n=2500) if abs(z)<R0]; P2=8*np.pi**2*sum(H.W(z)[0].real for z in cp)
    parts=dict(core_R=Sx[0],core_U=Sx[1],ring_K=IK,ring_b=IB,ring_U=IUr,ext_U=Ue,twoP=P2)
    print("n %d t %.3f L %d N %d Mc %d: max|df| in the ring %.2f;"%(n,t,L,N,Mc,np.sqrt(Fs**2+Fp**2).max())," ".join("%s %.5f"%(a,v) for a,v in parts.items()),"| critical points",len(cp),"| SUM (=16 pi m=0): %.2e"%sum(parts.values()),flush=True)
if __name__=="__main__":
    for a in sys.argv[1:]:
        n,t,L,N,Mc=a.split(":"); t0=time.time(); go(int(n),float(t),int(L),int(N),int(Mc)); print("   %.0f s"%(time.time()-t0))
