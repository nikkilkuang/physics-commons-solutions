"""STEP X4 (rigorous).  Error majorants (majorant.py) along the unstable manifold: infinite past (contraction of the half-echo majorant), stage A up to |A|=A1,
stage N up to collapse / dispersal, then the end criteria of ends.py.   Grid: S0-cells and time steps of length del=2pi/(16 m) in stage A.
usage: fate.py mA.npz resA.json correction.json|- side(+|-) mN.npz resN.json out.pkl m n levels nproc [list of phase cells]
  m: phase cells per S-panel, n: label cells (stage A and past);  levels: list of (r,hf,ns,nN,rf,nf) for stage N: S0-cell divided into r parts, time steps <=hf*del and
  at least ns per box, nN label cells; end criterion on rf finer S0-cells and nf label cells (nf multiple of nN)"""
import sys,time,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np; from multiprocessing import Pool; from numpy.polynomial import chebyshev as C; from majorant import *
F4='qHpZ'
def dc(c,ax,L): return C.chebder(c,axis=ax)*2/L if c.shape[ax]>1 else 0*c
def rnd(c,h=None):
    """a priori bound of the rounding error (u=2^-53) in the evaluation of sum c_{aln} f_a g_l T_n(w), |f|,|g|<=1: contraction of the first two variables, Clenshaw's scheme
    b_k=2w b_{k+1}-b_{k+2}+a_k (<=4u of the terms per step, |b_k|<=sum_{j>=k}|a_j|(j-k+1), propagated by |U_k|<=k+1), arguments with errors <=4u; h: c was computed as d/deta of h"""
    a=abs(c); A=a.sum((0,1)); n=len(A); j=np.arange(n); B=np.append(np.cumsum(np.cumsum(A[::-1]))[::-1],[0.,0.]); sq=lambda ax:(np.moveaxis(a,ax,-1)*np.arange(c.shape[ax])**2.).sum()
    r=4*((j+1)*(2*B[1:n+1]+B[2:n+2]+A)).sum()+(c.shape[0]+c.shape[1]+8)*A.sum()+4*(sq(0)+sq(1)+sq(2))
    if h is not None: r+=(abs(h).sum((0,1))*np.arange(h.shape[2])**3.).sum()*2/B0
    return 1.01*2.**-53*float(r)
class StageA:
    def __init__(s,f,res,m,n):
        d=np.load(f); s.mu,s.nu,s.P,s.A1=float(d['mu']),float(d['nu']),int(d['P']),float(d['A1']); s.m=m; s.G=s.P*m; s.de=2*np.pi/s.G; s.LS=2*np.pi/s.P; s.c=[]; s.n=[]; s.rn=[]; s.E=np.linspace(0,B0,n+1); s.w=np.diff(s.E); s.cache={}
        for i in range(s.P):
            c={k:d[k+str(i)] for k in 'qHp'}; c['Z']=dc(c['H'],2,B0); s.c.append(c); N={}
            for k in F4:
                f=c[k]; L=lambda g:s.nu*np.arange(g.shape[0])[:,None,None]*g+np.concatenate([dc(g,1,s.LS),0*g[:,:1]],1); a=lambda g:abs(g).sum((1,2))*(1+1e-9); fs=dc(f,1,s.LS); N[k]=np.array([a(f),a(dc(dc(f,2,B0),2,B0)),a(L(L(f))),a(dc(fs,1,s.LS)),a(L(fs))]).T      # f, f_eta,eta, LLf, f_SS, Lf_S  (per power of A), L=nu A d_A+d_S
            s.n.append(N); s.rn.append({k:rnd(c[k],c['H'] if k=='Z' else None) for k in F4})
        s.qmin=1.
        for v in s.c:                                               # q_0-sum_{m>=1}|q_m|>0: Re q>0 for complex |A|<=A1, so x/eta has no zeros and its minimum over |A|=A1 (min_a0) bounds it for all |A|<=A1
            f=v['q']; V=np.tensordot(np.tensordot(f,C.chebvander(np.linspace(-1,1,65),f.shape[1]-1),(1,1)),C.chebvander(np.linspace(-1,1,801),f.shape[2]-1),(1,1)); a=abs(f).sum(0); s.qmin=min(s.qmin,float((V[0]-abs(V[1:]).sum(0)).min()-(a.sum(1)@np.arange(f.shape[1])**2.)/64-(a.sum(0)@np.arange(f.shape[2])**2.)/800-1e-12))
        assert s.qmin>0; R=json.load(open(res)); s.ep=[R[str(i)]['e_p'] for i in range(s.P)]; s.eps=np.array([[R[str(i)][k] for k in('eps_q','eps_H','eps_z')] for i in range(s.P)]); s.jump=np.array([[R[str(i)][k] for k in('jump_q','jump_H','jump_z')] for i in range(s.P)]); o=[R[str(i)] for i in range(s.P)]; a0=min(v['min_a0'] for v in o); jq,jH,jZ=s.jump.max(0); s.jk=dict(q=jq,H=jH,Z=jZ,p=(max(max(v['cells']['a0hi']) for v in o)*jZ+max(v['sup_He'] for v in o)*jq)/(2*a0*a0)+2*max(v['sup_p'] for v in o)*jq/a0)      # jumps between the polynomials of neighbouring S-panels (p: from x^2p=int x H_eta)
    def pan(s,g): return (g//s.m)%s.P
    def epsA(s,g):
        """residual at |A|=A1 of the polynomial whose orders 0 and 1 in A are replaced by the exact ones (step g*del..(g+2)*del); scales like A^2"""
        return 3*np.maximum(s.eps[s.pan(g)],s.eps[s.pan(g+1)])+s.jump.max(0)*2/s.de+G['corr']
    def value(s,k,g,A):
        """values of function k at S=g*del (absolute phase, with parity), amplitude A, on the mesh"""
        i=s.pan(g); sg=1 if k=='q' else (-1)**(g//s.G); f=s.c[i][k]; w=2*((g%s.m)/s.m)-1
        if A==0:
            if (k,g) not in s.cache: s.cache[k,g]=sg*C.chebval(2*s.E/B0-1,f[0].T @ C.chebvander(np.array([w]),f.shape[1]-1)[0])
            return s.cache[k,g]
        return sg*C.chebval(2*s.E/B0-1,np.tensordot((A/s.A1)**np.arange(f.shape[0]),np.tensordot(f,C.chebvander(np.array([w]),f.shape[1]-1)[0],(1,0)),1))
    def enclose(s,g,A,rad=None):
        """S0-cell x step: phases between g*del and (g+2)*del, amplitude A[0]->A[1] during the step; or rad: all |A|<=rad"""
        out={}; h=s.de; ps={s.pan(g),s.pan(g+1)}
        for k in F4:
            Am=max(abs(A[0]),abs(A[1])) if rad is None else rad; V=np.array([s.value(k,g,A[0]),s.value(k,g+1,A[0]),s.value(k,g+1,A[1]),s.value(k,g+2,A[1])]); a=np.zeros(5); r2=0.
            for i in ps: N=s.n[i][k]; pw=(Am/s.A1)**np.arange(len(N)); a=np.maximum(a,pw@N if rad is None else N[0]+0*pw[0]); r2=max(r2,float(pw[1:]@N[1:,0]))
            rem=h*h/8*(a[2]+a[3]+2*a[4])+s.w[0]**2/8*a[1]+G['delta'][k]+1e-14+max(s.rn[i][k] for i in ps)+(r2 if rad is not None else 0)+(max(s.ep[i] for i in ps) if k=='p' else 0)+s.jk[k]*(1+1e-9); out[k]=corners(V,rem)      # linear interpolation on the two triangles S0+t<(g+1)del, >(g+1)del
        return out
def corners(V,rem): return hull(np.minimum(V.min(0)[1:],V.min(0)[:-1])-rem,np.maximum(V.max(0)[1:],V.max(0)[:-1])+rem)
class StageN:
    """boxes [a,b]x[t0,t1] of manifold.py; res: residual bounds of manifold_residual.py"""
    def __init__(s,f,res,n):
        z=np.load(f); d=s.d={k:z[k] for k in z.files if k[:2] in('q_','H_','p_','g_','k_','bo')}; s.mu,s.nu,s.sign=float(z['mu']),float(z['nu']),int(z['sign']); s.R=json.load(open(res)) if res else None; s.E=np.linspace(0,B0,n+1); s.w=np.diff(s.E); s.box=d['box']; s.cache={}
    def chain(s,lo,hi):
        """boxes containing the S0-interval (fractions of 2pi), in the order of time"""
        i,=np.where((s.box[:,5]==1)&(s.box[:,0]<=lo+1e-12)&(s.box[:,1]>=hi-1e-12)); assert len(i)==1,(lo,hi,i); c=[int(i[0])]
        while s.box[c[-1],4]>=0: c.append(int(s.box[c[-1],4]))
        return c[::-1]
    def panel(s,i):
        if i in s.cache: return s.cache[i]
        a,b,t0,t1,par,_=s.box[i]; Lt=t1-t0; LS=2*np.pi*(b-a); c={k:s.d['%s_%d'%(k,i)] for k in 'qHp'}; c['Z']=dc(c['H'],2,B0); N={}
        n1=lambda g:float(abs(g).sum())*(1+1e-9); c['x']=C.chebint(c['q'],lbnd=-1,axis=2)*B0/2; c['g'],c['k']=s.d['g_%d'%i],s.d['k_%d'%i]
        for k in 'qHpZxgk': f=c[k]; e,t,u=dc(f,2,B0),dc(f,0,Lt),dc(f,1,LS); N[k]=[n1(f),n1(dc(e,2,B0)),n1(dc(t,0,Lt)),n1(dc(u,1,LS)),n1(e),n1(t),n1(u),rnd(f,c['H'] if k=='Z' else None)]        # sup, f_ee, f_tt, f_SS, f_e, f_t, f_S, rounding
        x,k=N['x'],N['k']; N['b']=[N['g'][0]+2*x[0]*k[0]]+[N['g'][i]+2*(x[i]*k[0]+2*x[i+3]*k[i+3]+x[0]*k[i]) for i in(1,2,3)]+[0.]*3+[N['g'][7]+2*(x[0]*k[7]+k[0]*x[7]+2e-15*x[0]*k[0])+1e-15*N['g'][0]]      # gbar=g-2xk
        s.cache={i:dict(c=c,N=N,Lt=Lt,LS=LS,a=a,b=b,R=s.R[str(i)] if s.R else dict(e_p=1e-9),t0=t0,t1=t1)}; return s.cache[i]
    def enclose(s,pn,lo,hi,x0,x1,E=None):
        """S0 in 2pi[lo,hi], time cell [x0,x1] in box coordinates [-1,1]"""
        E=s.E if E is None else E; w=np.diff(E); h=(x1-x0)*pn['Lt']/2; ds=2*np.pi*(hi-lo); out={}; ws=2*(np.array([lo,hi])-pn['a'])/(pn['b']-pn['a'])-1; tt=np.array([x0,x1]) if x1>x0 else np.array([x0])
        ev=lambda f:C.chebval(2*E/B0-1,np.einsum('sl,tm,mln->tsn',C.chebvander(ws,f.shape[1]-1),C.chebvander(tt,f.shape[0]-1),f,optimize=True).reshape(-1,f.shape[2]).T); V={k:ev(pn['c'][k]) for k in 'qHpZxgk'}; V['b']=V['g']-2*V['x']*V['k']
        for k in 'qHpZgkb': a=pn['N'][k]; out[k]=corners(V[k],h*h/8*a[2]+ds*ds/8*a[3]+w*w/8*a[1]+1e-14+a[7]+(pn['R']['e_p'] if k=='p' else 0))
        return out
def move(e,W,muh,w0):
    """edges after the step; first and last cell stay attached to 0 and b, cells that would leave are merged with their neighbours"""
    ex=np.exp(muh)
    while 1+ex*(e[1]-1)<.3*w0: e=np.delete(e,1); W=np.concatenate([np.maximum(W[:,:1],W[:,1:2]),W[:,2:]],1)
    while 1+ex*(e[-2]-1)>B0-.3*w0: e=np.delete(e,-2); W=np.concatenate([W[:,:-2],np.maximum(W[:,-2:-1],W[:,-1:])],1)
    e1=1+ex*(e-1); e1[0],e1[-1]=0,B0; return e,W,e1
def over(lo,hi,E):
    """index range of the cells of E meeting [lo,hi]"""
    n=len(E)-1; return np.clip(np.searchsorted(E,lo-1e-13,'right')-1,0,n-1),np.clip(np.searchsorted(E,hi+1e-13,'left')-1,0,n-1)
def rmax(X,a,b):
    r=X[...,a].copy()
    for o in range(1,int((b-a).max())+1): r=np.maximum(r,X[...,np.minimum(a+o,b)])
    return r
def finer(t,E):
    """values on the cells of a finer mesh E of a majorant given on len(t) equal cells: maximum over the (at most two) cells met by a cell of E"""
    n=len(t); return np.maximum(t[np.clip(np.floor(E[:-1]/B0*n+1e-9).astype(int),0,n-1)],t[np.clip(np.ceil(E[1:]/B0*n-1e-9).astype(int)-1,0,n-1)])
def remesh(e,W,w0): n=int(np.ceil(B0/w0)); en=np.linspace(0,B0,n+1); a,b=over(en[:-1],en[1:],e); return en,rmax(W,a,b)      # `over' enlarges by 1e-13: covers the rounding of the moving edges
def advance(en,W,T,e0,e1,E,muh,mu,h,eps,scale,ea=None):
    """one step of length h.  W: majorants on the moving cells e0->e1; T: tube radii (4,n) on the fixed cells for q,H,Z,p"""
    q,H,p,Z=[en[k] for k in F4]; q,H,Z,p=[Iv(v.m,v.r+t) for v,t in zip((q,H,Z,p),T)]; wE=np.diff(E); K=Cells(q,H,p,Z,wE,wE,aux=(en['g'],en['k'],en['b'],*ea,T[0],T[3],T[1]) if ea else None); sc=0.
    if scale: i=(E[1:]>=1-1e-9)&(E[:-1]<=1+1e-9); sc=mu*K.Bk.hi[i].max()
    lo,hi=np.minimum(e0[:-1],e1[:-1]),np.maximum(e0[1:],e1[1:]); a,b=over(lo,hi,E); c,d=np.searchsorted(hi,E[:-1]-1e-13),np.searchsorted(lo,E[1:]+1e-13,'right')-1; c,d=np.clip(c,0,len(lo)-1),np.clip(d,0,len(lo)-1); dg=rmax(np.array([-mu*K.Bk.lo+sc,mu*K.Bk.hi,mu*(K.Bk.hi-1)]),a,b); g=np.maximum(1,np.exp(dg*h))*(1+1e-12); X=W.copy()
    for it in range(30):
        XE=rmax(X,c,d); f1,f2,f3,Dp=K.rates(*XE); f=rmax(mu*np.array([f1,f2,f3]),a,b)+eps[:,None]; Y=g*(W+h*f)*(1+1e-11)
        if (Y<=X).all(): break
        X=np.maximum(X,Y)*(1+1e-6)
    else: raise RuntimeError('step not closed')
    if not((XE<=np.array(T[:3])).all() and (Dp<=T[3]).all()): raise AssertionError('tube too small')
    return (np.exp(dg*h)*W+g*h*f)*(1+1e-11),XE,Dp,K
G={}
def toE(W,e0,e1,E):
    """values of the piecewise constant majorant (cells moving from e0 to e1) on the fixed cells E: maximum over the cells met during the step"""
    lo,hi=np.minimum(e0[:-1],e1[:-1]),np.maximum(e0[1:],e1[1:]); c,d=np.searchsorted(hi,E[:-1]-1e-13),np.searchsorted(lo,E[1:]+1e-13,'right')-1; return rmax(W,np.clip(c,0,len(lo)-1),np.clip(d,0,len(lo)-1))
def step(en,W,Dp,e,e1,E,muh,mu,h,eps,scale,floor=1e-12,ea=None):
    """advance with automatic tubes"""
    WE=np.maximum(toE(W,e,e1,E),floor); D0=np.maximum(Dp,floor)
    for gr in (1.5,2.5,6.,20.,100.,1e3):
        try: return advance(en,W,[gr*WE[0],gr*WE[1],gr*WE[2],gr*D0],e,e1,E,muh,mu,h,eps,scale,ea)
        except AssertionError as ex:
            if 'tube' not in str(ex): raise
    raise RuntimeError('tube')
def half_echo(A,W,epsf,w0,rad,sub=1,T0=(1e-6,1e-6,1e-4,1e-3),rec=None):
    """majorant over one half echo starting at the phase cell [0,del], all |A|<=rad; W on the uniform mesh of width w0; T0: tube radii for q,H,Z,p.
    rec=(lam,list): W belongs to amplitude rad/lam at the start; the rescaled majorants for |A|<=rad at every phase cell are checked against the tubes and stored"""
    e=np.linspace(0,B0,W.shape[1]+1); T=[np.full(len(A.w),t) for t in T0]; muh=A.mu*A.de/sub
    for j in range(A.G):
        en=A.enclose(j,(0.,0.),rad); sc=1.
        if rec: sc=(rec[0]*np.exp(-A.nu*j*A.de))**2*(1+1e-9); st=remesh(e,W*sc,w0)[1]
        for _ in range(sub):
            e,W,e1=move(e,W,muh,w0); W,XE,Dp,K=advance(en,W,T,e,e1,A.E,muh,A.mu,A.de/sub,epsf(j),True); e=e1
            if rec and not((XE*sc<=np.array(T[:3])).all() and (Dp*sc<=T[3]).all()): raise AssertionError('tube too small (rescaled)')
            if np.diff(e).max()>1.3*w0: e,W=remesh(e,W,w0)
        if rec: rec[1].append((st,[v*sc for v in K.tb],Dp*sc))
    return remesh(e,W,w0)[1]
def past(A,w0,lam,sub=1,its=5):
    """contraction in the infinite past: majorant W at |A|=A_c=A1/lam in the phase cell [0,del], such that |delta|<=(A/A_c)^2 W for all |A|<=A_c.
    The final inequality  half_echo(W/lam^2)<=W  (with the residuals of order (A/A1)^2, and with the tube conditions) is checked for the returned W itself."""
    n=int(np.ceil(B0/w0)); W=np.ones((3,n)); W[2]*=30; z=lambda j:np.zeros(3); rad=A.A1/lam; hist=[]
    for it in range(its): V=half_echo(A,W*1e-15,z,w0,rad,sub)*1e15; hist.append(float(np.log((V/W).max()))); W=V/V[:2].max(); W=np.maximum(W,1e-3*W.max(1)[:,None])
    V=half_echo(A,W*1e-15,z,w0,rad,sub)*1e15; th=float((V/W).max()); assert th<.95*lam**2,(np.log(th),2*np.log(lam))
    # inhomogeneous part: residuals of order (A/A1)^2.  W_z does not enter the equations of W_q,W_H.
    ef=lambda j:A.epsA(j)*np.exp(2*A.nu*((j+1)*A.de-2*np.pi))/lam**2; Fv=half_echo(A,0*W,ef,w0,rad,sub); c=float((Fv[:2]/W[:2]).max())/(1-th/lam**2)*1.01; W=c*W; W[2]+=1.2*Fv[2]
    for it in range(12):                                          # orbits from |A|<=A_c/lam to |A|<=A_c=rad
        V=half_echo(A,W/lam**2,ef,w0,rad,sub)
        if (V<=W).all(): break
        W=np.maximum(W,1.05*V)
    else: raise RuntimeError('past: no invariant majorant')
    rec=[]; V=half_echo(A,W/lam**2,ef,w0,rad,sub,rec=(lam,rec)); assert (V<=W).all()
    return W,rec,dict(log_theta=float(np.log(th)),two_log_lambda=float(2*np.log(lam)),growth=hist,sup=[float(v) for v in W.max(1)],check=float((V/W).max()),its=it)
def orbitA(k,sg):
    """stage A (one half echo, from |A|=A_c to |A|=A1) for the orbits through A=sg*A1, S0 in [k del,(k+1) del]"""
    A,w0=G['A'],G['w0']; W,_,Dp=G['past'][k]; e=np.linspace(0,B0,W.shape[1]+1); h=A.de; muh=A.mu*h; ed=[]
    for j in range(A.G):
        A0,A1_=[sg*A.A1*np.exp(A.nu*(-2*np.pi+i*h)) for i in(j,j+1)]; en=A.enclose(k+j,(A0,A1_)); e,W,e1=move(e,W,muh,w0); W,XE,Dp,K=step(en,W,Dp,e,e1,A.E,muh,A.mu,h,A.epsA(k+j)*(A1_/A.A1)**2,True); e=e1; ed.append([-2*np.pi+j*h,-2*np.pi+(j+1)*h,-1,*K.tb])
        if np.diff(e).max()>1.3*w0: e,W=remesh(e,W,w0)
    return e,W,Dp,ed
def finals(N,pn,lo,hi,WE,Dp,rf,nf):
    """end criterion (ends.py) at the end of box pn on rf finer S0-cells and nf label cells: list of (lo,hi,ok,info)"""
    import ends
    n=len(N.w); Ef=np.linspace(0,B0,nf+1); wf=np.diff(Ef); ix=np.minimum(((Ef[1:]+Ef[:-1])/2/B0*n).astype(int),n-1); assert nf%n==0; out=[]
    for j in range(rf):
        l0,h0=lo+(hi-lo)*j/rf,lo+(hi-lo)*(j+1)/rf; en=N.enclose(pn,l0,h0,1.,1.,Ef); q,H,p,Z=[en[c] for c in F4]; q,p,Z=[Iv(v.m,v.r+t[ix]) for v,t in ((q,WE[0]),(p,Dp),(Z,WE[2]))]
        try: b,inf=ends.search(Cells(q,H,p,Z,wf,wf,kern=False),wf)
        except AssertionError: b,inf=None,{}
        out.append((l0,h0,b is not None,b or inf))
        if b is None: break
    return out
def stageN(N,sg,e,W,Dp,lo,hi,lev,ed):
    """stage N for S0 in 2pi[lo,hi]; lev=(hf,ns,nN,rf,nf): steps <=hf*del and at least ns per box; side -: stops as soon as the end criterion holds"""
    hf,ns0,nN,rf,nf=lev; w1=B0/nN*1.05; hN=G['A'].de*hf; e,W=remesh(e,W,w1); Dp=np.full(nN,Dp.max()); ch=N.chain(lo,hi); log=[]; ed=list(ed); used=[]
    for c,ib in enumerate(ch):
        pn=N.panel(ib); R=pn['R']; used.append(ib); W=W+np.array([[R['jump_q']],[R['jump_H']],[R['jump_z']]]); ns=max(int(np.ceil(pn['Lt']/hN)),ns0); h=pn['Lt']/ns; muh=N.mu*h; eps=np.array([R['eps_q'],R['eps_H'],R['eps_z']])
        for j in range(ns):
            en=N.enclose(pn,lo,hi,-1+2*j/ns,-1+2*(j+1)/ns); e,W,e1=move(e,W,muh,w1); W,XE,Dp,K=step(en,W,Dp,e,e1,N.E,muh,N.mu,h,eps,False,ea=(R['e_g'],R['e_k'])); e=e1; ed.append([pn['t0']+j*h,pn['t0']+(j+1)*h,ib,*K.tb])
            if np.diff(e).max()>1.3*w1: e,W=remesh(e,W,w1)
        log.append((float(pn['t1']),*[float(v) for v in W.max(1)])); WE=toE(W,e,e,N.E)
        if sg<0 and c>=len(ch)-6:
            r=finals(N,pn,lo,hi,WE,Dp,rf,nf)
            if all(v[2] for v in r) and len(r)==rf: return dict(ok=True,t_end=float(pn['t1']),log=log,W=WE,Dp=Dp,ends=r,boxes=used,ed=np.array(ed),fin=None)
    if sg<0: return dict(ok=False,log=log,ends=r,t_end=float(pn['t1']))
    en=N.enclose(pn,lo,hi,1.,1.); q,H,p,Z=[en[c] for c in F4]; q,p,Z=[Iv(v.m,v.r+t) for v,t in ((q,WE[0]),(p,Dp),(Z,WE[2]))]; K=Cells(q,H,p,Z,N.w,N.w,kern=False); y=K.gb*inv(K.g)
    return dict(ok=True,t_end=float(pn['t1']),log=log,W=WE,Dp=Dp,ends=None,boxes=used,ed=np.array(ed),fin=dict(x_hi=K.x.hi,hx=(Z*inv(q)).sup,y_lo=y.lo,xb=(float(K.x.lo[-1]),float(K.x.hi[-1])),B=(float(2*q.lo[0]),float(2*q.hi[0]))))      # fin: exact solution on the cone t_end
def orbit(a):
    """error majorants along the orbits through S0 in 2pi[k,k+1]/G: stage A, then stage N; an S0-cell on which stage N fails is refined (levels: subdivision r of the S0-cell, ...)"""
    k,sg=a; A=G['A']; t0=time.time(); eA,WA,DA,edA=orbitA(k,sg); WA=WA+np.array([[G['delta'][c]] for c in 'qHZ']); out=[]; todo=[(0,1,0)]
    while todo:
        i,r,l=todo.pop(); lev=G['levels'][sg][l]; lo,hi=(k+i/r)/A.G,(k+(i+1)/r)/A.G; N=G['N'][sg][lev[3]]
        try: v=stageN(N,sg,eA,WA,DA,lo,hi,(*lev[1:3],lev[3],*lev[4:]),edA)
        except (RuntimeError,AssertionError) as ex: v=dict(ok=False,log=[(0.,9.,9.,9.)],why=str(ex))
        if not v['ok'] and l+1<len(G['levels'][sg]): r2=G['levels'][sg][l+1][0]; m=r2//r; todo+=[(i*m+c,r2,l+1) for c in range(m)][::-1]; continue
        v.update(k=k,i=i,r=r,level=l,sg=sg,lo=lo,hi=hi,WA=[float(x) for x in WA.max(1)]); out.append(v)
    return k,out,time.time()-t0
if __name__=='__main__':
    import pickle; a=sys.argv; fA,rA,cj,side,fn,rn,out=a[1:8]; m,n=int(a[8]),int(a[9]); lv=eval(a[10]); npr=int(a[11]); ks=eval(a[12]) if len(a)>12 else None; t0=time.time(); say=lambda *x:print(*x,'%.0fs'%(time.time()-t0),flush=True); sg=1 if side=='+' else -1
    J=json.load(open(cj)) if cj!='-' else dict(corr=[0,0,0],delta=dict(q=1e-12,H=1e-12,p=1e-12,Z=1e-12)); G['corr']=np.array(J['corr']); G['delta']=J['delta']; A=StageA(fA,rA,m,n); w0=B0/n*1.05; pf=os.path.join(os.path.dirname(out),'fate_past_%d_%d.npz'%(m,n)); lam=float(np.exp(2*np.pi*A.nu)*(1-1e-12))
    if os.path.exists(pf): d=np.load(pf); assert (d['corr']==G['corr']).all(); past_=[(d['W'][i],None,d['Dp'][i]) for i in range(len(d['W']))]
    else:
        W,rec,info=past(A,w0,lam); say('past:',info); past_=[(v[0],None,v[2]) for v in rec]; np.savez(pf,W=np.array([v[0] for v in rec]),tb=np.array([v[1] for v in rec]),Dp=np.array([v[2] for v in rec]),info=json.dumps(info),corr=G['corr'],mu=A.mu)
    N0=StageN(fn,rn,lv[0][3]); Ns={lv[0][3]:N0}
    for l in lv[1:]:
        if l[3] not in Ns: c=Ns[l[3]]=object.__new__(StageN); c.__dict__.update(N0.__dict__); c.E=np.linspace(0,B0,l[3]+1); c.w=np.diff(c.E); c.cache={}
    G.update(A=A,past=past_,w0=w0,N={sg:Ns},levels={sg:lv}); assert abs(N0.mu-A.mu)<1e-15 and N0.sign==sg
    ks=list(range(A.G)) if ks is None else ks; res=[]
    with Pool(npr) as p:
        for i,(k,o,tm) in enumerate(p.imap_unordered(orbit,[(k,sg) for k in ks])):
            res+=o; bad=[(v['i'],v['r'],v.get('why','')) for v in o if not v['ok']]
            if bad or i%max(1,len(ks)//32)==0: say('k=%d (%.0fs): %d cells, levels %s; W at |A|=A1 %s, at the end (t/2pi=%.4f) %s  %s'%(k,tm,len(o),sorted(set(v['level'] for v in o)),' '.join('%.1e'%x for x in o[0]['WA']),o[0]['log'][-1][0]/2/np.pi,' '.join('%.1e'%max(u['log'][-1][c] for u in o) for c in(1,2,3)),'' if not bad else 'NOT OK %s'%bad))
    res.sort(key=lambda v:v['lo']); pickle.dump(dict(res=res,args=a[1:],m=m,n=n),open(out,'wb')); L0=np.array([v['WA'] for v in res]); L1=np.array([v['log'][-1][1:] for v in res]); nb=sum(not v['ok'] for v in res); cov=max([abs(u['hi']-v['lo']) for u,v in zip(res,res[1:])]+[0.]) if len(ks)==A.G else 0.
    say('%d S0-cells (%s per level), sign %s: sup error at |A|=A1: q %.2e H %.2e H_eta %.2e; at the end: q %.2e H %.2e H_eta %.2e; gaps in the covering %.0e; %s'%(len(res),[sum(v['level']==l for v in res) for l in range(len(lv))],side,*L0.max(0),*L1.max(0),cov,'ALL CELLS OK' if nb==0 else '%d CELLS FAILED'%nb))
    if sg<0 and nb==0: T=[u[3] for v in res for u in v['ends']]; say('end criterion: %d S0-cells, t/2pi in [%.4f,%.4f]; tz/tau<=%.3f, y0 in [%.3f,%.3f], |f1|<=%.3f, |F1|<=%.3f, tau in [%.3f,%.3f], r1/sigma in [%.4f,%.4f]'%(len(T),min(v['t_end'] for v in res)/2/np.pi,max(v['t_end'] for v in res)/2/np.pi,max(u['tz']/u['tau'] for u in T),min(u['y0'] for u in T),max(u['y0'] for u in T),max(u['f1'] for u in T),max(u['F1'] for u in T),min(u['tau'] for u in T),max(u['tau'] for u in T),min(u['r1'] for u in T),max(u['r1'] for u in T)))
