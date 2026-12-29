# Mass formula (2.8)+(11.4) in genus 1 with a REAL interface: f=0 on r=R but f_r(R)!=0, depending on theta, and the critical point placed exactly on r=R.
# surface of attack 1: a1=e^{0.9i} (radius .09), a2=.5-.05i (radius .4444), R0=1.12; metric flat and b=rho for r>=R0.
import numpy as np, sys, time
from handle import Handle, roots
from scipy.linalg import solve_banded
al=.9; A=np.array([np.exp(1j*al),0.5-0.05j]); RH=np.array([0.09,0.04/0.09]); TG=[(1.02,1.15),(1.005,1.06)]; TT=[(1.15,1.32),(1.06,1.12)]; b0=float(__import__("os").environ.get("B0",".6")); C0=.04
R0=1.12; NR=60; NA=1200
def S(y): y=np.clip(y,0,1); return y**3*(10-15*y+6*y*y),30*y*y*(1-y)**2,60*y*(1-y)*(1-2*y)
def prof(R,w,s):                      # f=t(g0+g1 cos 2n phi); p=1-tau^3 (slope -3/ell at R), q=S(tau/w)
    ell=np.log(R/R0); tau=(s-np.log(R0))/ell; p,p1,p2=1-tau**3,-3*tau**2/ell,-6*tau/ell**2; b=S(tau/w); k=1/(w*ell); q,q1,q2=b[0],b[1]*k,b[2]*k*k
    g1=(p*q/2,(p1*q+p*q1)/2,(p2*q+2*p1*q1+p*q2)/2); return (p-g1[0],p1-g1[1],p2-g1[2]),g1
class Ring:
    def __init__(s,R,n,t,L,N,w,Npsi=1024):
        s.R,s.n,s.L,s.N=R,n,L,N; s.t=t; s.w=w; ell=np.log(R/R0); x=np.linspace(0,1,N+1); sg=np.log(R0)+ell*(x-0.9*np.sin(2*np.pi*x)/(2*np.pi)); s.h=np.diff(sg); s.sm=sm=.5*(sg[1:]+sg[:-1]); r=np.exp(sm)
        g0,g1=prof(R,w,sm); psi=2*np.pi*(np.arange(Npsi)+.5)/Npsi; c=np.cos(psi)[None]; sn=np.sin(psi)[None]; P=s.P=2*L+1
        Fs=t*(g0[1][:,None]+g1[1][:,None]*c)/r[:,None]; Fp=-2*n*t*g1[0][:,None]*sn/r[:,None]; J=np.sqrt(1+Fs**2+Fp**2); e=J/(1+Fs**2); gg=-Fs*Fp/(1+Fs**2)
        lag=np.arange(-2*L,2*L+1); E=np.exp(-1j*np.outer(psi,lag))/Npsi; el=(e@E).real; ga=(1j*(gg@E)).real; idx=np.arange(P)[:,None]-np.arange(P)[None,:]
        Te=el[:,idx+2*L]; Tg=ga[:,idx+2*L]; s.Qi=np.linalg.inv(np.concatenate([np.concatenate([Te,-Tg],2),np.concatenate([Tg,-Te],2)],1)); s.mod=np.sum(s.h/el[:,2*L]); s.Y={}
    def full(s,m):
        P,N,L=s.P,s.N,s.L; b=2*P; K=(m+2*s.n*np.arange(-L,L+1)).astype(float); sg=np.sign(K); M=np.empty_like(s.Qi); M[:,:,:P]=s.Qi[:,:,P:]*K; M[:,:,P:]=-s.Qi[:,:,:P]*K
        I=np.eye(b); B0=-(I/s.h[:,None,None]+M/2); B1=I/s.h[:,None,None]-M/2; n=b*(N+1); lo=up=2*b; ab=np.zeros((lo+up+1,n)); rhs=np.zeros((n,2))
        def put(r,c,v): ab[up+r-c,c]+=v
        ot=[l for l in range(P) if l!=L]; row=0
        for l in ot: put(row,l,sg[l]); put(row,P+l,1.0); row+=1
        put(row,L,1.0); rhs[row,0]=1; row+=1
        rr=row+b*np.arange(N)[:,None,None]+np.arange(b)[None,:,None]; cc=b*np.arange(N)[:,None,None]+np.arange(b)[None,None,:]; sc=np.abs(np.concatenate([B0,B1],2)).max(2)[:,:,None]; rr=np.broadcast_to(rr,B0.shape); cc=np.broadcast_to(cc,B0.shape)
        ab[up+rr-cc,cc]=B0/sc; ab[up+rr-cc-b,cc+b]=B1/sc; row+=b*N; c0=b*N
        for l in ot: put(row,c0+l,-sg[l]); put(row,c0+P+l,1.0); row+=1
        put(row,c0+L,float(m)); put(row,c0+P+L,-float(m)); rhs[row,1]=1
        y=solve_banded((lo,up),ab,rhs,overwrite_ab=True,check_finite=False).reshape(N+1,b,2); s.Y[m]=y[:,:P,:]; e=y[0,P+L]; return np.array([-m*e[0],-m*e[1],y[N,L,0],y[N,L,1]])
def solve(R,n,t,L,N,Mc,w):
    H=Handle(A[0],A[1],0.2,0.09,np.exp(2j*al),Md=30); rg=Ring(R,n,t,L,N,w); T=[rg.full(m) for m in range(1,Mc+1)]; H.solve(Mc=Mc,R0=R0,ring=T,source=R); u0=H.U@H.x; lag=np.arange(-L,L+1); Ks=[];Us=[];par=[]
    for m in range(1,Mc+1):
        y=rg.Y[m]; Us.append(y[:,:,0]*u0[m-1]+(y[:,:,1]*2*R if m==1 else 0)); Ks.append(m+2*n*lag); par.append(np.full(2*L+1,m%2))
    return H,rg,np.concatenate(Ks),np.concatenate(par),np.concatenate(Us,1)
def terms(Z,coef,sgn,Rb,sel,K,par):
    val=np.zeros(Z.shape); D=np.zeros(Z.shape,complex); lz=np.log(Z/Rb)
    for i in sel:
        if abs(coef[i])<1e-12: continue
        k=abs(K[i]); s_=1.0 if (par[i]==1 or K[i]>0) else -1.0; z=np.exp((k if sgn>0 else -k)*lz); g=(1.0 if par[i]==1 else (-1j if sgn>0 else 1j))*coef[i]*s_; val+=(g*z).real; D+=g*(k if sgn>0 else -k)*z/Z
    return val,D
def crit_ext(R,K,par,UR,z0):         # critical point from the exterior series (all harmonics)
    b=UR.copy(); i1=[i for i in range(len(K)) if K[i]==1 and par[i]==1][0]; b[i1]-=R; f=lambda Z:1+terms(Z,b,-1,R,range(len(K)),K,par)[1]; Z=np.array([z0])
    for _ in range(25):
        h=1e-7; d=(f(Z+h)-f(Z-h))/(2*h); st=f(Z)/d; st=st*np.minimum(1,.02/np.abs(st)); Z=Z-st
        if abs(st[0])<1e-12: break
    return complex(Z[0]),float(Z[0].real+terms(Z,b,-1,R,range(len(K)),K,par)[0][0]),abs(f(Z))[0],b
def bump(t,t0,t1):
    x=np.clip((t-t0)/(t1-t0),1e-9,1-1e-9); e=lambda y:np.exp(-1/y); f,g=e(1-x),e(x); v=f/(f+g); u=1/(1-x)**2+1/x**2; du=2/(1-x)**3-2/x**3; v1=-v*(1-v)*u; v2=-(v1*(1-2*v)*u+v*(1-v)*du); L=t1-t0; ins=(t>t0)&(t<t1)
    return np.where(t<=t0,1.,np.where(t>=t1,0.,v)),np.where(ins,v1/L,0),np.where(ins,v2/L**2,0)
def geom(Z):
    x=Z.real; b=x.copy(); bx=np.ones_like(x); by=np.zeros_like(x); Lb=np.zeros_like(x); Lq=np.zeros_like(x)
    for j,a in enumerate(A):
        d=Z-a; r=np.abs(d); rh=RH[j]; c,c1,c2=bump(r/rh,*TG[j]); c1=c1/rh; c2=c2/rh**2; cx=c1*d.real/r; cy=c1*d.imag/r; Lc=c2+c1/r
        b=b+c*(b0-x); bx=bx-c+cx*(b0-x); by=by+cy*(b0-x); Lb=Lb+Lc*(b0-x)-2*cx; h=C0/r**2; hr=-2*h/r; hrr=6*h/r**2; q=1+c*(h-1); qr=c1*(h-1)+c*hr; qrr=c2*(h-1)+2*c1*hr+c*hrr; Lq=Lq+(qrr+qr/r)/q-(qr/q)**2
    return b,bx,by,Lb,Lq
def gl(a,b,n): x,w=np.polynomial.legendre.leggauss(n); return .5*(b-a)*x+.5*(a+b),.5*(b-a)*w
pou=lambda Z:[bump(np.abs(Z-a)/RH[j],*TT[j])[0] for j,a in enumerate(A)]
def mass(R,n,t,L,N,Mc,w,nphi,k,z0,out=True):
    H,rg,K,par,U_=solve(R,n,t,L,N,Mc,w); zc,rc_,er,b=crit_ext(R,K,par,U_[-1],z0); sm,h=rg.sm,rg.h; um=.5*(U_[1:]+U_[:-1]); us=np.diff(U_,axis=0)/h[:,None]
    act=np.where(np.abs(U_).max(0)>1e-12)[0]; ph=-np.pi/2+np.pi*(np.arange(nphi)+.5)/nphi; dp=np.pi/nphi
    cs,sn_=np.cos(np.outer(K[act],ph)),np.sin(np.outer(K[act],ph)); od=par[act][:,None]==1; C=np.where(od,cs,sn_); dC=np.where(od,-sn_,cs)*K[act][:,None]; del cs,sn_
    g0,g1=prof(R,w,sm); c=np.cos(2*n*ph)[None]; sn=np.sin(2*n*ph)[None]; IUr=IK=IB=0.
    for i in range(0,N,200):
        j=slice(i,min(N,i+200)); col=lambda a:a[j][:,None]; r=np.exp(sm[j])[:,None]; wt=h[j][:,None]*dp
        fs=t*(col(g0[1])+col(g1[1])*c); fp=-2*n*t*col(g1[0])*sn; fss=t*(col(g0[2])+col(g1[2])*c); fpp=-4*n*n*t*col(g1[0])*c; fsp=-2*n*t*col(g1[1])*sn
        Fs,Fp=fs/r,fp/r; J=np.sqrt(1+Fs**2+Fp**2); Ass=(1+Fp**2)/J; Asp=-Fs*Fp/J; App=(1+Fs**2)/J; rho=um[j][:,act]@C; rs=us[j][:,act]@C; rp=um[j][:,act]@dC; X=r*np.cos(ph)[None]; Us_=rs/rho-1; Up=rp/rho+np.tan(ph)[None]
        IUr+=4*np.pi*np.sum(wt*rho*(Ass*Us_**2+2*Asp*Us_*Up+App*Up**2)); det=((fss-fs)*(fs+fpp)-(fsp-fp)**2)/r**4; IK+=4*np.pi*np.sum(wt*r**2*rho*det/J**3); Xp=-r*np.sin(ph)[None]; Yq=rho/X; IB+=4*np.pi*np.sum(wt*Yq*(Us_*(Ass*X+Asp*Xp)+Up*(Asp*X+App*Xp)))
    IB-=4*np.pi*dp*np.sum((U_[-1]-U_[0])[act]@C)
    for s_ in (1,-1):
        pa=s_*np.pi/2; dCa=np.where(par==1,-np.sin(K*pa),np.cos(K*pa))*K; fsa=t*(g0[1]+g1[1]*np.cos(2*n*pa))/np.exp(sm); IB+=4*np.pi*np.sum(h*(-s_)*(um@dCa)*np.sqrt(1+fsa**2))
    e0,e1=prof(R,w,np.array([np.log(R)])); fR=t*(e0[1][0]+e1[1][0]*np.cos(2*n*ph))/R; JR=np.sqrt(1+fR**2); rhoR=U_[-1][act]@C; IC=4*np.pi*dp*np.sum(rhoR*(1/JR-1)); IX=4*np.pi*dp*np.sum(rhoR*(1/JR-1))   # corner of K; the jump of dX/dnu (contained in IB) has the same size since X_s=X
    ex=[i for i in range(len(K)) if i%(2*L+1)!=L]
    def dens(Z):
        W,D=H.W(Z); v,d=terms(Z,U_[0],+1,R0,ex,K,par); rho=W.real+v; D=D+d; gx,gy=D.real,-D.imag; bb,bx,by,Lb,Lq=geom(Z); return 2*np.pi*rho*(-Lq-2*Lb/bb),4*np.pi*rho*((gx/rho-bx/bb)**2+(gy/rho-by/bb)**2)
    Sx=np.zeros(2)
    for j,a in enumerate(A):
        gs=[gl(x_*RH[j],y_*RH[j],NR) for x_,y_ in ((1.,TG[j][0]),TG[j],TT[j])]; rr=np.concatenate([g_[0] for g_ in gs]); w_=np.concatenate([g_[1] for g_ in gs]); p=2*np.pi*(np.arange(NA)+.5)/NA; Z=a+rr[:,None]*np.exp(1j*p)[None]; W_=pou(Z)[j]*(w_*rr)[:,None]*2*np.pi/NA
        for i,I in enumerate(dens(Z.ravel())): Sx[i]+=np.sum(I.reshape(Z.shape)*W_)
    p,wp=[],[]
    for u in range(k): a_,b_=gl(-np.pi/2+np.pi*u/k,-np.pi/2+np.pi*(u+1)/k,10); p.append(a_); wp.append(b_)
    p=np.concatenate(p); wp=np.concatenate(wp); ed=np.linspace(0,R0,k//2+1)
    for i in range(k//2):
        rr,w_=gl(ed[i],ed[i+1],10); Z=rr[:,None]*np.exp(1j*p)[None]; W_=((1-sum(pou(Z)))*(w_*rr)[:,None]*wp[None]).ravel(); z=Z.ravel(); ok=(np.abs(W_)>1e-15)&np.all([np.abs(z-a)>RH[j] for j,a in enumerate(A)],0)
        I=dens(z[ok])
        for q in range(2): Sx[q]+=np.sum(I[q]*W_[ok])
    Ue=0
    for lo_,hi_ in ((1/1.05,1.),(1/1.3,1/1.05),(1/2.,1/1.3),(1e-6,1/2.)):
        q,wq=gl(lo_,hi_,14); rr=R/q; Z=rr[:,None]*np.exp(1j*p)[None]; v,D=terms(Z,b,-1,R,range(len(K)),K,par); rho_=Z.real+v; D=D+1; Ue+=np.sum(4*np.pi*rho_*((D.real/rho_-1/Z.real)**2+(D.imag/rho_)**2)*(wq*R/q**2*rr)[:,None]*wp[None])
    cp=[z for z in roots(H,rmax=1.0,n=1200) if abs(z)<.95]; r1=[H.W(z)[0].real for z in cp]
    P2=8*np.pi**2*(sum(r1)+rc_); RR=Sx[0]+IK+IB+IC-IX; UU=Sx[1]+IUr+Ue; tot=RR+IX+UU+P2
    print("R %.4f n %d t %.6f L %d N %d Mc %d nphi %d k %d: modulus %.4f; core critical points %s; other one at r/R=%.7f angle %.4f (|D|=%.0e) rho_bar %.5f; |f_r(R)|<=%.2f\n   curvature without interface %.5f, interface terms (K and mean curvature jump) %.5f, grad U %.5f, 2P %.5f [part of the critical point at dB_R: %.4f], SUM %.2e"%(R,n,t,L,N,Mc,nphi,k,rg.mod,[complex(np.round(z,4)) for z in cp],abs(zc)/R,np.angle(zc),er,rc_,np.abs(fR).max(),RR-IC,IC+IX,UU,P2,8*np.pi**2*rc_,tot),flush=True)
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="scan":
        for a in sys.argv[2:]:
            R,n,t,L,N,Mc=a.split(":"); t0=time.time(); H,rg,K,par,U_=solve(float(R),int(n),float(t),int(L),int(N),int(Mc),.5); z,rh,er,_=crit_ext(float(R),K,par,U_[-1],float(R)*1.01*np.exp(.93j)); print(a,"modulus %.4f (log ratio %.4f, needed %.4f) crit r/R %.6f angle %.4f res %.0e  %.0fs"%(rg.mod,np.log(float(R)/R0),np.log(1.18394/R0),abs(z)/float(R),np.angle(z),er,time.time()-t0),flush=True)
    if mode=="mass":
        for a in sys.argv[2:]:
            R,n,L,N,Mc,nphi,k,ta,tb=a.split(":"); R=float(R);n,L,N,Mc,nphi,k=map(int,(n,L,N,Mc,nphi,k)); t0=time.time()
            def F(t):
                H,rg,K,par,U_=solve(R,n,t,L,min(N,400),Mc,.5); z,rh,er,_=crit_ext(R,K,par,U_[-1],R*np.exp(.9345j)); return abs(z)/R-1,z
            ta,tb=float(ta),float(tb)
            if ta!=tb:
                fa,_=F(ta); fb,_=F(tb)
                for it in range(6):
                    tc=tb-fb*(tb-ta)/(fb-fa); ta,fa=tb,fb; tb=tc; fb,z=F(tb)
                    if abs(fb)<1e-10: break
                print("crossing at t=%.8f (r/R-1=%.1e), %.0f s"%(tb,fb,time.time()-t0),flush=True)
            mass(R,n,tb,L,N,Mc,.5,nphi,k,R*np.exp(.9345j)); print("   %.0f s"%(time.time()-t0),flush=True)
