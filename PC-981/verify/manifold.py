"""STEP X1 (NOT rigorous; everything it produces is verified later by manifold_residual.py).  Polynomial approximations of the strong unstable manifold.
Stage A: Y(A,S,eta)=sum_m A^m y_m(S,eta), |A|<=A1, solution of nu A Y_A+Y_S+mu(eta-1)Y_eta=mu N(Y), y_0=critical solution, y_1=growing mode; stored on
  P panels in S as coefficients of (A/A1)^m T_l(S) T_n(eta).
Stage N (sign = +-1): orbits Z(t,S0,eta), Z(0,S0,.)=Y(+-A1,S0,.), in the gauge sigma'=-sigma:  Z_t+mu(eta-1)Z_eta=mu(-B kap q, B kap Psi), on boxes in (S0,t).
For every panel/box polynomials for q,H,p=phi_x,g,kappa are stored.
usage: manifold.py A bgqH.txt mode.txt out.npz n M L P nx nproc | manifold.py P mA_raw.npz patch.npz outA.npz nx nproc | manifold.py N outA.npz sign out.npz n dt L thr tmax/2pi nx nproc      (nx: degree in eta of p,g,k)"""
import sys,time,numpy as np
from multiprocessing import Pool
from numpy.polynomial import chebyshev as C
from scipy.integrate._ivp import dop853_coefficients as dc
B0=1.05; A1=.4
LD=np.longdouble; PI=np.arccos(LD(-1))
class Op:
    """Chebyshev-Lobatto operators on [0,b]: values <-> coefficients, derivative, integral from 0, averages; ty: float or long double"""
    def __init__(s,n,ty=float):
        b0=ty(21)/20; s.n=n; w=(-np.cos(PI*np.arange(n+1)/n)).astype(ty); w[0],w[-1]=-1,1; s.w=w; s.e=b0*(1+w)/2; s.e[0]=0; s.V=C.chebvander(w,n); m=np.arange(n+1); c=np.where((m==0)|(m==n),2.,1.); s.Vi=(ty(2)/n)*(s.V.T*(1/c)[:,None])*(1/c)[None,:]; Dc=np.zeros((n+1,n+1),ty); Ic=np.zeros((n+2,n+1),ty)
        for j in range(n+1):
            e=np.zeros(j+1,ty); e[j]=1; q=C.chebint(e,lbnd=-1)*b0/2; Ic[:len(q),j]=q
            if j: Dc[:j,j]=C.chebder(e)*2/b0
        s.Dc=Dc; s.D=s.V@Dc @ s.Vi; s.I=C.chebvander(w,n+1)@Ic @ s.Vi; s.I[0]=0; s.t1=C.chebvander(np.array([2/b0-1]),n)[0]@s.Vi; s.ei=np.where(s.e>0,1/np.where(s.e>0,s.e,1),0*w)
    def avg(s,F,m=0): r=((F*s.e**m)@s.I.T)*s.ei**(m+1); r[...,0]=F[...,0]/(m+1); return r
    def aux(s,q,H):
        a0=s.avg(q); x=s.e*a0; p=s.avg(a0*(H@s.D.T),1)/a0**2; g=np.exp((x*q*p**2)@s.I.T); k=s.avg(a0**2*p**2*g*q,2)*s.e/(2*a0**2); return a0,x,p,g,k
    def N(s,q,H,free=False):
        a0,x,p,g,k=s.aux(q,H); B=2*q[...,:1]; return -B*(k-(0 if free else (k@s.t1)[...,None]))*q,B*k*x*p
def auxpoly(opL,cq,cH,Lx,Mx,Nz=0):
    """coefficients (rounded to double) of polynomials approximating p,g,k for the polynomials with coefficients cq,cH (a,l,n); 80-bit arithmetic.
    Degrees of the result: opL.n in eta, Lx in S or S0, Mx in the first variable.  Nz>0 (stage A): first index = power of A/A1, Fourier transform
    over Nz=2Mx points of the circle |A|=A1;  Nz=0 (stage N): Chebyshev degree in t"""
    M,L,n=[v-1 for v in cq.shape]
    def nodes(K): w=-np.cos(PI*np.arange(K+1)/K); w[0],w[-1]=-1,1; V=C.chebvander(w,K); m=np.arange(K+1); c=np.where((m==0)|(m==K),2.,1.); return w,(LD(2)/K)*(V.T*(1/c)[:,None])*(1/c)[None,:]
    wl,VLi=nodes(Lx); Vl=C.chebvander(wl,L); Vn=opL.V[:,:n+1].T; td=np.tensordot
    if Nz: zc=np.exp(2j*PI*np.arange(Mx+1)/Nz); E=zc[:,None]**np.arange(M+1)[None,:]; wz=np.where((np.arange(Mx+1)==0)|(np.arange(Mx+1)==Mx),1.,2.)[:,None]; G=np.exp(-2j*PI*(np.arange(Mx+1)[:,None]*np.arange(Mx+1)[None,:]%Nz)/Nz)*wz.T/Nz
    else: wt,Ei=nodes(Mx); E=C.chebvander(wt,M)
    ev=lambda f:td(E,td(Vl,td(f.astype(LD),Vn,(2,0)),(1,1)),(1,1)); p,g,k=opL.aux(ev(cq),ev(cH))[2:]; out=[]       # (z,l,node)
    for f in (p,g,k):
        if Nz: fa=td(G,f,(1,0)).real; fa[Mx]/=2                     # inverse real DFT, Nyquist coefficient halved
        else: fa=td(Ei,f,(1,0))
        out.append(td(td(VLi,fa,(1,1)),opL.Vi,(2,1)).transpose(1,0,2).astype(float))
    return out
def auxjob(nx,cq,cH,Lx,Mx,Nz): return auxpoly(Op(nx,LD),cq,cH,Lx,Mx,Nz)
def rk8(f,t,y,h):
    K=[]
    for i in range(12): K.append(f(t+dc.C[i]*h,y+h*sum((dc.A[i,j]*K[j] for j in range(i) if dc.A[i,j]),0*y)))
    return y+h*sum(b*k for b,k in zip(dc.B,K) if b)
def harmonics(F,w,K): N=min(F.N,150); c=np.array([[complex(float(F.a[k,n].real),float(F.a[k,n].imag)) for n in range(N+1)] for k in range(min(F.K,K)+1)]); return c @ C.chebvander(w,N).T
def at(c,par,S): j=par+2*np.arange(len(c)); return np.tensordot(np.exp(1j*j*S/2)*np.where(j==0,1,2),c,1).real
def dSh(c,par): return c*(.5j*(par+2*np.arange(len(c))))[:,None]
def stageA(bgf,modef,out,n,M,L,P,nx,npr,MS=128,ns=384,nh=8):
    import certify_background as cb,flint; from flint import arb,arb_mat
    t0=time.time(); op=Op(n); b,mu,qa,Ha=cb.approx(bgf,(85,1000),480); MU=float(mu); qc,Hc=harmonics(qa,op.w,60),harmonics(Ha,op.w,60); T=open(modef).read().split('\n'); Mm,Nm,*_=map(int,T[0].split()); NU=float(arb(T[1]).mid()); flint.ctx.prec=250; Ea=cb.dft(arb_mat([[arb(t).mid() for t in l.split()] for l in T[2:2+Nm]]),Mm,Nm,1); Ec=harmonics(Ea,op.w,50)
    S=2*np.pi*np.arange(MS)/MS; tw=np.exp(-1j*S/2)[:,None]; q,H=np.array([at(qc,0,s) for s in S]),np.array([at(Hc,1,s) for s in S]); E=np.array([at(Ec,1,s) for s in S]); a0,x,p,g,k=op.aux(q,H); B=2*q[:,:1]; e=E-op.avg(E*q)/a0; Lf=(2*p*q*e)@op.I.T; G=op.avg(g*q*Lf)/a0; F=np.fft.fft(-MU*B/(2*q)*G,axis=0)/MS @ op.Vi.T
    # beta_S+mu(eta-1)beta_eta+(nu-mu)beta=-mu B/(2q) G[E]  (phi_x and E antiperiodic => G and beta periodic)
    kf=np.fft.fftfreq(MS,1/MS); Tr=MU*(op.Vi@((op.e-1)[:,None]*op.D)@op.V); be=np.array([np.linalg.solve(np.diag(np.full(n+1,1j*kk+NU-MU))+Tr,f) for kk,f in zip(kf,F)]); beta=np.real(np.fft.ifft(be@op.V.T,axis=0)*MS)
    qS,HS=np.array([at(dSh(qc,0),0,s) for s in S]),np.array([at(dSh(Hc,1),1,s) for s in S]); a_=beta[:,:1]; bt=beta+(op.e-1)*a_; dqb=(q*bt)@op.D.T; c=(dqb@op.t1)[:,None]; Y1=np.stack([dqb+a_*qS/MU-c*q,E+a_*HS/MU+bt*(H@op.D.T)],1); d0=Y1[0,1]-Y1[0,1,0]; sc=1/d0[abs(d0).argmax()]; Y1*=sc; K=MS//2; c1q,c1H=np.fft.fft(Y1[:,0],axis=0)[:K]/MS,np.fft.fft(Y1[:,1]*tw,axis=0)[:K]/MS
    print('beta tail %.1e scale %.17g  %.0fs'%(abs(be[:,-6:]).max(),sc,time.time()-t0),flush=True)
    # orders m>=2: all at once, fixed step RK8 from S=-2pi nh, only the transients e^{-(m-1) nu S} are lost
    Na=2*M+8; zA=np.exp(2j*np.pi*np.arange(Na//2+1)/Na); pw=zA[:,None]**np.arange(M+1)[None,:]; ma=np.arange(2,M+1)[:,None,None]; h=2*np.pi/ns;
    cache={}
    def low(S):
        S=S%(4*np.pi); k_=round(S,11)
        if k_ not in cache: cache[k_]=np.array([[at(qc,0,S),at(Hc,1,S)],[A1*at(c1q,0,S),A1*at(c1H,1,S)]])
        return cache[k_]
    def rhs(S,y):
        Z=np.tensordot(pw[:,2:],y,1)+np.tensordot(pw[:,:2],low(S),1); R=np.stack(op.N(Z[:,0],Z[:,1]),1); return MU*np.fft.irfft(np.conj(R),n=Na,axis=0)[2:M+1]-MU*(op.e-1)*(y@op.D.T)-NU*ma*y
    y=np.zeros((M-1,2,n+1)); out_=np.empty((MS,M+1,2,n+1)); r=ns//MS; old=y
    for hh in range(nh):
        for i in range(ns):
            if i%r==0: out_[i//r,2:]=y
            y=rk8(rhs,i*h,y,h)
        y[:,1]*=-1; print('half echo %d change %.1e  %.0fs'%(hh,abs(y-old).max(),time.time()-t0),flush=True); old=y.copy()
    for i in range(MS): out_[i,:2]=low(S[i])
    F=np.stack([np.fft.fft(out_[:,:,0],axis=0)[:K],np.fft.fft(out_[:,:,1]*tw[:,:,None],axis=0)[:K]])/MS      # harmonics of y_m A1^m
    print('tails in S-harmonics',['%.0e'%abs(F[:,k:]).max() for k in range(8,K,8)],' in m',['%.0e'%abs(F[:,:,m]).max() for m in range(0,M+1,8)],flush=True)
    wl=-np.cos(np.pi*np.arange(L+1)/L); VL=np.linalg.inv(C.chebvander(wl,L)); jj=[2*np.arange(K),1+2*np.arange(K)]; Mx=M+8; Nz=2*Mx; res={}; jobs=[]
    for ip in range(P):
        Sn=2*np.pi*(ip+.5*(1+wl))/P; Yn=[np.tensordot(np.exp(.5j*np.outer(Sn,jj[c]))*np.where(jj[c]==0,1,2),F[c],1).real for c in(0,1)]                           # (L+1,M+1,n+1)
        res['q%d'%ip],res['H%d'%ip]=[np.einsum('lk,kmn,Nn->mlN',VL,v,op.Vi,optimize=True) for v in Yn]; jobs.append((ip,res['q%d'%ip],res['H%d'%ip]))
    with Pool(npr) as pool:
        for (ip,*_),v in zip(jobs,pool.starmap(auxjob,[(nx,a_,b_,L+3,Mx,Nz) for _,a_,b_ in jobs],chunksize=1)): res['p%d'%ip],res['g%d'%ip],res['k%d'%ip]=v
    f=lambda A,ax:abs(np.take(A,[-2,-1],ax)).max(); print('panel coefficient tails (m,l,n):',{k_:'%.0e %.0e %.0e'%tuple(max(f(res[k_+str(i)],ax) for i in range(P)) for ax in range(3)) for k_ in 'qHpgk'}); np.savez(out,mu=MU,nu=NU,A1=A1,P=P,n=n,M=M,L=L,scale=sc,beta=be,F=F,**res); print('saved',out,'%.0fs'%(time.time()-t0))
def patchA(raw,patch,out,nx,npr):
    """replaces the orders 0,1 in A of q,H by the rounded exact ones (correction.py patch) and recomputes the polynomials for p,g,kappa"""
    d=dict(np.load(raw)); z=np.load(patch); P,L,M=int(d['P']),int(d['L']),int(d['M']); df=0.
    for k in z.files: nm,m=k.split('_'); c=d[nm]=np.array(d[nm]); df=max(df,abs(c[int(m)]-z[k]).max()); c[int(m)]=z[k]
    with Pool(npr) as pool:
        for i,v in enumerate(pool.starmap(auxjob,[(nx,d['q%d'%i],d['H%d'%i],L+3,M+8,2*(M+8)) for i in range(P)],chunksize=1)): d['p%d'%i],d['g%d'%i],d['k%d'%i]=v
    np.savez(out,**d); print('patched: largest change of a coefficient %.1e; saved'%df,out)
def crit(op,q,H):
    """min over labels of y(1+f^2), y=gbar/g=1-2m/r, f=dphi/dln r along ingoing rays (see solution.md, trapped surface lemma), and sup y^-1"""
    a0,x,p,g,k=op.aux(q,H); gb=g-2*x*k; f=-((gb*(p*q))@op.I.T)/gb; y=gb/g; return (y*(1+f*f)).min(-1),y.min(-1)
def stageN(fA,sign,out,n,dt,L,thr,tmax,nx,npr):
    """Boxes [a,b]x[t0,t1] (a,b fractions of 2pi) in (S0,t), each with a polynomial of degree (dt,L,n) in (t,S0,eta); 'par' = previous box (or -1: stage A).
    thr: a branch ends when max over its S0-interval of crit <= thr (collapse); tmax: end time (dispersal).  An S0-interval is halved when the resolution in S0 is lost."""
    t0=time.time(); d=np.load(fA); MU,NU,P=float(d['mu']),float(d['nu']),int(d['P']); op=Op(n); nA,M=int(d['n']),int(d['M']); wl=-np.cos(np.pi*np.arange(L+1)/L); VL=np.linalg.inv(C.chebvander(wl,L)); wt=-np.cos(np.pi*np.arange(dt+1)/dt); Vt=np.linalg.inv(C.chebvander(wt,dt)); res={}; box=[]
    f=lambda t,y:np.stack([MU*v-MU*(op.e-1)*(z@op.D.T) for v,z in zip(op.N(y[0],y[1],True),y)])
    def go(y,t1,hm):                                              # integrate over length t1
        m=max(1,int(np.ceil(t1/hm)));
        for _ in range(m): y=rk8(f,0,y,t1/m)
        return y
    hm=1.4*2*np.pi/384*(88/n)**2; Rs=[C.chebvander((wl+c)/2,L)@VL for c in(-1,1)]      # restriction to the left/right half
    for ip in range(P):
        pw=float(sign)**np.arange(M+1); y=np.stack([np.einsum('m,ka,man->kn',pw,C.chebvander(wl,int(d['L'])),d[c+str(ip)])@C.chebvander(op.w,nA).T for c in 'qH']); st=[(ip/P,(ip+1)/P,0.,y,-1,.5 if sign>0 else .2)]; ends=[]
        while st:
            a,b,t,y,par,ln=st.pop()
            while True:
                Y=[y]
                with np.errstate(all='ignore'):
                    for u,v in zip(wt[:-1],wt[1:]): Y.append(go(Y[-1],ln*(v-u)/2,hm))
                    Y=np.array(Y); cf=np.einsum('at,tckn,lk,Nn->clNa',Vt,Y,VL,op.Vi,optimize=True) if np.isfinite(Y).all() else None
                if cf is None or abs(cf[...,-2:]).max()>3e-13*max(1,abs(cf).max()) or not (Y[:,0].min()>0): ln*=.7; assert ln>1e-5; continue
                tS=abs(cf[:,-2:]).max()
                if sign<0 and tS>2e-11 and b-a>1/1024:                # split and redo
                    m=(a+b)/2; st+=[(m,b,t,Rs[1]@y,par,ln),(a,m,t,Rs[0]@y,par,ln)]; break
                i=len(box); 
                for c,v in zip('qH',Y.transpose(1,0,2,3)): res['%s_%d'%(c,i)]=np.einsum('at,tkn,lk,Nn->alN',Vt,v,VL,op.Vi,optimize=True)
                box.append((a,b,t,t+ln,par,0)); par=i; t+=ln; y=Y[-1]; c1,c2=crit(op,y[0],y[1])
                if (sign<0 and c1.max()<=thr) or (sign>0 and t>=tmax-1e-9): box[i]=box[i][:5]+(1,); ends.append((b-a,t,c1.min(),c1.max(),c2.min(),abs(cf[:,:,-3:]).max(),tS)); break
                if sign<0 and c1.max()<thr+.25: ln=min(ln,max(.35*c1.min()*.5,.17*(c1.max()-thr)+.004))
                if sign>0: ln=min(ln*1.2,tmax-t,.6)
        E=np.array(ends); print('S-panel %2d: %d final S0-intervals (smallest 2pi/%d), boxes so far %d, t_end/2pi in [%.4f,%.4f]  crit in [%.3f,%.3f], min y %.4f, tails n %.0e S0 %.0e   %.0fs'%(ip,len(E),round(1/E[:,0].min()),len(box),E[:,1].min()/2/np.pi,E[:,1].max()/2/np.pi,E[:,2].min(),E[:,3].max(),E[:,4].min(),E[:,5].max(),E[:,6].max(),time.time()-t0),flush=True)
    keys=range(len(box))
    with Pool(npr) as pool:
        for k,v in zip(keys,pool.starmap(auxjob,[(nx,res['q_%d'%k],res['H_%d'%k],L+8,dt+4,0) for k in keys],chunksize=1)): res['p_%d'%k],res['g_%d'%k],res['k_%d'%k]=v
    print('tails of p,g,k in (t,S0,eta):',['%.0e'%max(abs(np.take(res['%s_%d'%(c,k)],[-2,-1],ax)).max() for k in keys for c in 'pgk') for ax in range(3)]); np.savez(out,mu=MU,nu=NU,A1=A1,sign=sign,n=n,L=L,dt=dt,box=np.array(box),**res); print('saved',out,'%d boxes %.0fs'%(len(box),time.time()-t0))
if __name__=='__main__':
    a=sys.argv
    if len(a)>1 and a[1]=='A': stageA(a[2],a[3],a[4],*map(int,a[5:11]))
    if len(a)>1 and a[1]=='P': patchA(a[2],a[3],a[4],int(a[5]),int(a[6]))
    if len(a)>1 and a[1]=='N': stageN(a[2],int(a[3]),a[4],*map(int,a[5:8]),float(a[8]),float(a[9])*2*np.pi,*map(int,a[10:12]))
