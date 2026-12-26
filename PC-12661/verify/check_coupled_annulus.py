"""Proposition 11.4 (boundary term) for the coupled system on an orbit surface that is NOT simply connected. Finite elements, fixed-point iteration.
O = half plane minus a disc; the inner boundary circle consists of sigma (|theta|<ths) and of an axis arc Gamma_1 (the rest), so the two poles of Sigma
are joined by a part of the axis that does not go to infinity (M has a handle).  The outer boundary is the axis through infinity.
Conformal coordinate omega=s+i theta=log((Z-d)/(Z+d)), symmetric in theta (computed for 0<=theta<=pi).
Metric g=e^{-2Ug}[(|d rhohat|^2+h^2)|d omega|^2+rhohat^2 dphi^2], K=phiK(3 nu nu-g), theta_+<=-0.4, H>0 on part of Sigma.  The constraint equations
are not imposed (they are not used in Section 11.5).  Printed: rhobar at the critical points y in sigma and x in the interior, energy E, flat area A of
{f>T-1}, int_sigma rhobar H^+ dl, X_0, D and the right-hand side of (11.12) with delta''=0.05 Lambda.
Written by an AI reviewer of Sections 10-11, independently of the other codes; merged by the author (header and last lines only).
usage: python3 check_coupled_annulus.py T1,T2,...  (default 8,16,32,64; about 50 s)"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import os, numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spl, sys, time
t0=time.time()
rc,a=3.0,1.4; d=np.sqrt(rc**2-a**2); r0=(rc+a-d)/(rc+a+d); s0=np.log(r0); ths=float(sys.argv[2]) if len(sys.argv)>2 else 1.7
Ts=[float(x) for x in (sys.argv[1] if len(sys.argv)>1 else '8,16,32,64').split(',')]
gH=float(sys.argv[3]) if len(sys.argv)>3 else 1.0; epsK=float(sys.argv[4]) if len(sys.argv)>4 else 0.4
delta=float(sys.argv[5]) if len(sys.argv)>5 else 0.02
wK=float(sys.argv[6]) if len(sys.argv)>6 else 0.35
Mcal=30.0; gam=10.0; c=1+1/gam; R=14.0
nf=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
def graded(a_,b_,n,h0):  # grid on [a_,b_], first spacing h0, geometric
    L=b_-a_
    from scipy.optimize import brentq
    q=brentq(lambda q: h0*(q**n-1)/(q-1)-L,1+1e-9,3) if h0*n<L else 1.0
    x=h0*(q**np.arange(n+1)-1)/(q-1); x*=L/x[-1]; return a_+x
H0=float(os.environ.get('H0',2e-4/nf)); NS1=int(os.environ.get('NS1',80*nf))
sg=np.concatenate([graded(s0,s0*0.45,NS1,H0),np.linspace(s0*0.45,0,int(36*nf)+1)[1:]])
tl=ths-(graded(0,ths,int(60*nf),2e-4/nf))[::-1]; tl[0]=0; tr=graded(ths,np.pi,int(50*nf),2e-4/nf) if ths<np.pi else np.zeros(1)
tg=np.concatenate([tl,tr[1:]]) if ths<np.pi else np.linspace(0,np.pi,int(110*nf)+1)
ns,nt=len(sg),len(tg); S_,T_=np.meshgrid(sg,tg,indexing='ij'); xs,xt=S_.ravel(),T_.ravel(); nn=ns*nt
idx=np.arange(nn).reshape(ns,nt)
A_=idx[:-1,:-1].ravel();B_=idx[1:,:-1].ravel();C_=idx[1:,1:].ravel();D_=idx[:-1,1:].ravel()
tri=np.vstack([np.c_[A_,B_,C_],np.c_[A_,C_,D_]])
P=np.c_[xs,xt]; p0,p1,p2=P[tri[:,0]],P[tri[:,1]],P[tri[:,2]]
det=(p1[:,0]-p0[:,0])*(p2[:,1]-p0[:,1])-(p2[:,0]-p0[:,0])*(p1[:,1]-p0[:,1]); ar=np.abs(det)/2
G=np.empty((len(tri),3,2))
for k,(u,v) in enumerate(((p1,p2),(p2,p0),(p0,p1))):
    G[:,k,0]=(u[:,1]-v[:,1])/det; G[:,k,1]=(v[:,0]-u[:,0])/det
epsinf=1e-9
keep=~(np.abs((P[tri][:,:,0]+1j*P[tri][:,:,1])).max(1)<=epsinf)
keep&=~(np.abs((P[tri][:,:,0]+1j*P[tri][:,:,1])).min(1)<1e-9)
tri=tri[keep];G=G[keep];ar=ar[keep];p0,p1,p2=p0[keep],p1[keep],p2[keep]
cen=(p0+p1+p2)/3; w=cen[:,0]+1j*cen[:,1]
def Zf(w): e=np.exp(w); return d*(1+e)/(1-e),2*d*e/(1-e)**2
Zc,Z1c=Zf(w); ReZ=Zc.real; gReZ=np.c_[Z1c.real,-Z1c.imag]
wn=xs+1j*xt; far=np.abs(wn)<1e-12; Zn=np.where(far,1e9,0)+0j; Zn[~far]=Zf(wn[~far])[0]
inner=np.isclose(xs,s0); sig=inner&(xt<ths-1e-12); gam1=inner&(xt>=ths-1e-12); gam0=np.isclose(xs,0)
I=np.repeat(tri,3,axis=1).ravel(); J=np.tile(tri,(1,3)).ravel()
def assemble(aten=None,conv=None,mass=None):
    if aten is None: M=np.einsum('eid,ejd->eij',G,G)
    elif aten.ndim==1: M=aten[:,None,None]*np.einsum('eid,ejd->eij',G,G)
    else: M=np.einsum('eid,edf,ejf->eij',G,aten,G)
    M=M*ar[:,None,None]
    if conv is not None: M=M+(ar[:,None]*np.einsum('ed,ejd->ej',conv,G))[:,None,:]/3
    if mass is not None: M=M+(ar*mass)[:,None,None]*(np.ones((3,3))+np.eye(3))/12
    return sps.csr_matrix((M.ravel(),(I,J)),shape=(nn,nn))
# boundary load on sigma for d_n Re Z  (outer normal of O on s=s0 is -s)
ib=idx[0]; hb=np.diff(tg); mid=(tg[1:]+tg[:-1])/2; onsig=mid<ths
nser=np.arange(1,70); aser=r0**nser/(r0**nser-r0**(-1.0*nser))
def gD(w):      # exact harmonic function, 0 on both circles, ~Re Z at omega=0 ; value and gradient
    e=np.exp(w); val=np.zeros(w.shape,complex); der=np.zeros(w.shape,complex)
    for a0 in range(0,w.size,20000):
        sl=slice(a0,a0+20000); E=np.exp(np.multiply.outer(w[sl],nser)); Em=1/E
        val[sl]=d*(1+e[sl])/(1-e[sl])-d*w[sl]/s0-2*d*((E-Em)@aser); der[sl]=2*d*e[sl]/(1-e[sl])**2-d/s0-2*d*((E+Em)@(aser*nser))
    return val.real,np.c_[der.real,-der.imag]
gc,ggc=gD(w); gn=np.zeros(nn); oknode=np.abs(wn)>1e-9; gn[oknode]=gD(wn[oknode])[0]; gn[~oknode]=1e9; gn[inner|(gam0&oknode)]=0
gsb=gD(s0+1j*mid)[1][:,0]
def rho_solve(aten):
    K=assemble(aten); rhs=np.zeros(nn)
    if aten is not None:
        D=aten-np.eye(2)[None]; act=np.abs(D).max(axis=(1,2))>1e-15; v=np.einsum('edf,ef->ed',D,ggc)
        loc=-(ar[:,None]*np.einsum('ed,ejd->ej',v,G)); loc[~act]=0; np.add.at(rhs,tri.ravel(),loc.ravel())
    val=gsb*hb/2*onsig; np.add.at(rhs,ib[:-1],val); np.add.at(rhs,ib[1:],val)
    u=np.zeros(nn); fix=gam0|gam1; fr=~fix; u[fr]=spl.spsolve(K[fr][:,fr].tocsc(),rhs[fr]); return u
uh=rho_solve(None); eu=lambda u:u[tri].mean(1); gu=lambda u:np.einsum('ei,eid->ed',u[tri],G)
rhat=gc+eu(uh); grh=ggc+gu(uh); g2=(grh**2).sum(1)
print("rhohat>0:",rhat.min()>0," elements",len(tri))
# background
th1=float(os.environ.get('TH1',0.75*ths)); pb=lambda t: np.where(t<th1,np.cos(np.pi*t/(2*th1))**2,0.); ws=0.5
mUg=gH*(w.real-s0)*np.exp(-((w.real-s0)/ws)**2)*pb(w.imag)      # = -Ug
x_=w.real-s0
dms=gH*(1-2*x_**2/ws**2)*np.exp(-(x_/ws)**2)*pb(w.imag); dmt=gH*x_*np.exp(-(x_/ws)**2)*np.where(w.imag<th1,-np.pi/(2*th1)*np.sin(np.pi*w.imag/th1),0)
gmU=np.c_[dms,dmt]
h2=0.8**2*rhat**2*np.exp(-rhat**2/2.0**2)
e2s=np.exp(2*mUg)*(g2+h2); es=np.sqrt(e2s); b=rhat*np.exp(mUg); gb=grh*np.exp(mUg)[:,None]+b[:,None]*gmU
# direction nu: angle of grad zhat (rotated grad rhohat), blended with d_s
gz=np.c_[-grh[:,1],grh[:,0]]; ang=np.arctan2(gz[:,1],gz[:,0])
ang=np.where(ang>np.pi/2,ang-np.pi,np.where(ang<-np.pi/2,ang+np.pi,ang))     # line field, angle in (-pi/2,pi/2]
bl=np.clip((w.imag-0.5*ths)/(0.35*ths),0,1); bl=bl*bl*(3-2*bl)
# continuous branch: on Gamma_1 angle = -pi/2 (sign fixed by continuity from sigma)
sgn=np.sign(np.median(ang[(w.imag>ths-0.02)&(w.imag<ths+0.02)&(x_<0.03)])) if ths<np.pi else 1.0; ang=np.where((w.imag>0.8*ths)&(ang*sgn<0)&(np.abs(ang)>1.2),ang+sgn*np.pi,ang)
ab=bl*ang; nu=np.c_[np.cos(ab),np.sin(ab)]
# sigma data: q-length element, H
ehs=None
def sig_es():   # e^{sigmabar} at sigma midpoints, from the first layer of elements
    e_=np.zeros(nt-1); first=np.arange(nt-1); # triangle 2 (A,C,D) of cell (0,j) has edge A-D on sigma
    k=np.array([np.where((tri[:,0]==idx[0,j])&(tri[:,2]==idx[0,j+1]))[0][0] for j in first]); return es[k],rhat[k]
es_b,_=sig_es(); H=2*gH*pb(mid)/es_b*onsig
Hmax=H.max(); phi0=0.5*(Hmax+epsK)
phi0=0.5*(np.interp(w.imag,mid,H)+epsK) if os.environ.get('LOC') else phi0
phiK=phi0*np.exp(-(x_/wK)**2)*np.where(w.imag>ths,np.exp(-((w.imag-ths)/0.5)**2),1)
print("H on sigma: max",Hmax," theta_+ max", (H-2*(0.5*(H+epsK) if os.environ.get('LOC') else phi0))[onsig].max(),"  |sigma|_q",2*(es_b*hb*onsig).sum())
def Nfun(Y):
    ct=lambda y: np.where(y<=Mcal,y,np.where(y>=2*Mcal,1.5*Mcal,Mcal+(y-Mcal)-(y-Mcal)**2/(2*Mcal)))
    Gg=(Y/delta)**gam   # Y<=Mcal in all runs (checked)
    t=Gg-1; vp=np.where(t<=0,0,np.where(t>=1,t-0.5,t*t/2)); return delta*(1+vp)**(1/gam)
def wfac(Y):
    Gg=(Y/delta)**gam;t=Gg-1; vp=np.where(t<=0,0,np.where(t>=1,t-0.5,t*t/2)); vpp=np.clip(t,0,1); return vpp*Gg/(1+vp)
inB=np.abs(Zn)<R; ffix=sig|(~inB)
f=np.zeros(nn); f[sig]=Ts[0]; f[inB&~sig]=Ts[0]*np.exp(-(xs[inB&~sig]-s0)/0.4)
ub=uh.copy()
import os
rst=os.environ.get('RST'); sav=os.environ.get('SAV')
if rst:
    dd=np.load(rst); f=dd['f']; ub=dd['ub']; T_r=float(dd['T'])
def geom(f):
    gf=gu(f); return gf,np.sqrt((gf**2).sum(1))
def aten_of(gf,N):
    S=N*np.sqrt((gf**2).sum(1))/es; CS=np.sqrt(1+S**2); nrm=np.sqrt((gf**2).sum(1))+1e-300; e=gf/nrm[:,None]
    return (CS)[:,None,None]*np.eye(2)[None]+((1/CS-CS))[:,None,None]*np.einsum('ed,ef->edf',e,e),S,CS
lin=lambda u:u
Tprev=T_r if rst else Ts[0]; rec=[]
for T in Ts:
    f=f*T/Tprev; Tprev=T; eps1=0.2; kap=eps1/(2*T)
    def step(f,ub):
        rb=gc+eu(ub); grb=ggc+gu(ub); Y=rb/b; N=Nfun(Y); wf=wfac(Y); gU=grb/rb[:,None]-gb/b[:,None]; gN=(N*wf)[:,None]*gU
        gf=gu(f); S=N*np.sqrt((gf**2).sum(1))/es; CS=np.sqrt(1+S**2); W=np.sqrt(1+S**2/c); k=1/W**2
        fnu=(gf*nu).sum(1)
        conv=-(CS/W*N**2/(c+S**2)*phiK*b)[:,None]*(3*fnu[:,None]*nu-gf)-(b*k/W)[:,None]*gN
        K=assemble(b*N/W,conv,b*e2s*CS/W*kap); fn=np.where(sig,T,0.); fr=~ffix
        rhs=-(K@fn); fn[fr]=spl.spsolve(K[fr][:,fr].tocsc(),rhs[fr]); fn=np.clip(fn,0,T)
        at,_,_=aten_of(gu(0.5*f+0.5*fn),N); un=rho_solve(at); return fn,un
    sc=np.sqrt(np.concatenate([np.full(nn,1/T),np.full(nn,1.0)])**2)
    x=np.concatenate([f,ub]); Xh=[];Rh=[]; best=1e99
    for it in range(260):
        fn,un=step(x[:nn],x[nn:]); gx=np.concatenate([fn,un]); rr=gx-x
        df=np.abs(rr[:nn]).max(); du=np.abs(rr[nn:]).max()
        if df<3e-6*T and du<3e-6: break
        Xh.append(x.copy());Rh.append(rr.copy()); Xh=Xh[-9:];Rh=Rh[-9:]
        beta=0.5
        if len(Xh)>2:
            dR=np.array([(Rh[i+1]-Rh[i])*sc for i in range(len(Rh)-1)]).T; dX=np.array([Xh[i+1]-Xh[i] for i in range(len(Xh)-1)]).T
            gm=np.linalg.lstsq(dR,rr*sc,rcond=1e-8)[0]
            xn=x+beta*rr-(dX+beta*(dR/sc[:,None]))@gm
            if np.any((gc+eu(xn[nn:]))<=0) or np.abs(gm).sum()>50: xn=x+beta*rr; Xh=[];Rh=[]
        else: xn=x+beta*rr
        x=xn; x[:nn]=np.clip(x[:nn],0,T); x[:nn][sig]=T
    f=x[:nn].copy(); ub=x[nn:].copy()
    if sav: np.savez(sav,f=f,ub=ub,T=T)
    # diagnostics
    rb=gc+eu(ub); grb=ggc+gu(ub); Y=rb/b; N=Nfun(Y); gU=grb/rb[:,None]-gb/b[:,None]
    gf=gu(f); S=N*np.sqrt((gf**2).sum(1))/es; CS=np.sqrt(1+S**2); W=np.sqrt(1+S**2/c)
    # factor 2 everywhere for the reflected half
    Ec=2*2*np.pi*np.sum(ar*rb*(gU**2).sum(1)); fc=f[tri].mean(1); on=fc>T-1
    Aflat=2*np.sum(ar[on]*(grb[on]**2).sum(1))
    # rhobar on sigma
    rs=(gn+ub)[idx[0]]; rsm=(rs[1:]+rs[:-1])/2
    I_=2*np.sum((rsm*H*es_b*hb)[onsig]); ry=rs[0]
    # interior critical point on theta=pi line
    line=(gn+ub)[idx[:,-1]]; rx=line[1:-1].max()
    # critical value on theta=0 between sigma and infinity: rhobar on that line monotone?
    l0=(gn+ub)[idx[:-1,0]]; mono=np.all(np.diff(l0[:-8])>0)
    Lam=max(1,rx,rs.max())
    out=[]
    U=np.log(Y); gfl2=(gf**2).sum(1); at_,_,_=aten_of(gf,N)
    ts=T/4; Mp=np.exp(3.0); u1=np.clip((fc-ts)/(T-ts),0,1); u2=np.clip(4*U/np.log(Mp)-1,0,1); u_=np.maximum(u1,u2)
    d1=(u1>=u2)&(u1>0)&(u1<1); d2=(u2>u1)&(u2<1)
    dens=np.where(d1,np.einsum('ed,edf,ef->e',gf,at_,gf)/(T-ts)**2,0)+np.where(d2,np.einsum('ed,edf,ef->e',gU,at_,gU)*16/np.log(Mp)**2,0)
    epsc=2*2*np.pi*np.sum(ar*rb*dens); Ahalf=2*np.sum((ar*np.einsum('ed,edf,ef->e',grb,at_,grb))[u_>=0.5])
    Aflat=2*np.sum((ar*np.einsum('ed,edf,ef->e',grb,at_,grb))[on])
    Ec=2*2*np.pi*np.sum(ar*rb*np.einsum('ed,edf,ef->e',gU,at_,gU))
    vol=2*np.pi*2*np.sum((ar*b*e2s)[on])
    for eta in (0.05,):
        dpp=eta*Lam; thc=np.clip((rb-0.75*dpp)/(0.25*dpp),0,1)
        X0=2*np.sum((ar*e2s*S**2/(N*W)*thc)[on])
        # bound D of (11.12): W_sigma const along s, cutoff
        Wn=np.concatenate([[0],np.cumsum(H*es_b*hb)]); Wt=np.interp(w.imag,tg,Wn); dW=np.interp(w.imag,mid,H*es_b)
        cut=np.clip(1-(x_)/0.3,0,1); dcut=np.where((x_>0)&(x_<0.3),-1/0.3,0); F1=np.clip(fc-T+1,0,1)
        gFW=(np.where(on,1,0)*Wt*cut)[:,None]*gf+(F1*Wt*dcut)[:,None]*np.array([1,0])+(F1*dW*cut)[:,None]*np.array([0,1])
        at,_,_=aten_of(gf,N); atinv=at
        Dn=np.einsum('ed,edf,ef->e',gFW,atinv,gFW); Dval=2*np.sum((ar*Dn)[on&(rb>dpp)])
        out+= [X0,Dval,dpp*2*np.sum(H*es_b*hb)+np.sqrt(Dval*Aflat)]
        ratio9=X0/(1+Aflat/dpp**2+(Ec+1)/dpp)
    print("T=%6.1f it %3d df %.1e du %.1e | rhobar(y)=%.4f rhobar(x)=%.4f Lam=%.3f mono %s | Smax %.1f Ymin %.4f | E=%.3f A=%.5f | int rb H+ dl=%.5f | X0=%.3f D=%.3f bound(11.12)=%.4f  [%.0fs]"%(T,it,df,du,ry,rx,Lam,mono,S.max(),Y.min(),Ec,Aflat,I_,*out,time.time()-t0),flush=True)
    ax=(np.abs(xs)<1e-12)&inB; ax1=gam1&(xt>ths+1e-9)
    print('        max f/T on outer axis Gamma_0: %.4f ; on Gamma_1: %.4f'%((f[ax].max()/T),(f[ax1].max()/T if ax1.any() else -1)))
    print('        eps_c=%.4f A{u>=1/2}=%.4f  ratio(11.8)=%.4f  ratio(11.9)=%.4f  vol{f>T-1}=%.3f max U=%.3f'%(epsc,Ahalf,Ahalf/(Lam*epsc+epsc**3/Lam),ratio9,vol,U.max()),flush=True); rec.append((I_,out[2],df/T))
print("boundary term decreases:",all(y[0]<x[0] for x,y in zip(rec,rec[1:]))," (11.12) holds:",all(x[0]<=x[1] for x in rec)," converged:",max(x[2] for x in rec)<1e-5)
