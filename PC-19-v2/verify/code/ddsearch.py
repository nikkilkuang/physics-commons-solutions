"""Direct search with the patch solver.  usage: ddsearch.py K seed tmax MODE   MODE=phys (M=4 fixed) | free (M free, depth of one point prescribed) | near (M starts in 3.2-5.2) | deep (as near, tip at T1 of depth 0.5-2.1)
Start data: random depth at T1, T2, on the axis circle, on the dual circle O and on a random interior circle, plus random smooth terms."""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
_a=sys.argv; sys.argv=['x']
from ddwedge import *
from disp_ring import drow
sys.argv=_a
def lmD(D,c,M,rows,targets,free,tmax=8.,maxit=60,cap=0.5,rc=1e-12,good=3e-3,k=1.,m=2.):
    t0=time.time(); n=3*D.nb; Wc=10.; H=[]; R=np.array(rows).reshape(len(rows),n) if len(rows) else np.zeros((0,n)); tg=np.array(targets,float)
    full=lambda c,M: np.concatenate([D.residual(c,k,m,M),Wc*(R@c-tg)])
    f=full(c,M); nf=np.linalg.norm(f); mu=1e-3
    for it in range(maxit):
        H.append(nf)
        if time.time()-t0>tmax or not np.isfinite(nf): return c,M,H,False
        r,J=D.jac(c,k,m,M); Q=np.hstack([J[:,:n]]+([J[:,n+2:n+3]] if free else [])); ex=np.zeros((len(R),Q.shape[1])); ex[:,:n]=Wc*R; Q=np.vstack([Q,ex]); rhs=-np.concatenate([r,Wc*(R@c-tg)])
        sc=np.sqrt((Q**2).sum(0)); sc[sc==0]=1; Q/=sc; w,U=sla.eigh(Q.T@Q,check_finite=False,overwrite_a=True,driver='evd'); w=np.maximum(w,0); gu=U.T@(Q.T@rhs); acc=False
        for tr in range(8):
            dx=(U@(np.where(w>rc*w[-1],gu,0)/(w+mu*w[-1]*1e-3+rc*w[-1])))/sc; mx=max(np.abs(D.M[0]@dx[f_*D.nb:(f_+1)*D.nb]).max() for f_ in range(2)); t=min(1.,cap/max(mx,1e-300))
            if free: t=min(t,1.0/max(abs(dx[n]),1e-300))
            cn=c+t*dx[:n]; Mn=M+t*dx[n] if free else M; nn=np.linalg.norm(full(cn,Mn)) if 1.<Mn<60 else np.inf
            if np.isfinite(nn) and nn<nf*(1-1e-4*t): acc=True; break
            mu=max(mu*10,1e-6)
        if not acc: return c,M,H,nf<0.03
        red=nn/nf; c,M,nf=cn,Mn,nn; mu=mu/6 if t==1. else mu
        if mu<1e-9: mu=0.
        if nf<good or (t==1. and mx<1e-3 and red>0.98): return c,M,H,nf<0.03
        if it>25 and nf>0.5*H[-15]: return c,M,H,nf<0.03
    return c,M,H,nf<0.03
def start(D,rng,K,deep=None,shift=0.,ends=False):
    """random physical-looking data (phi, B); returns fields on the grid and a description"""
    S_,C_=(np.array([40.,-40.]),np.array([1e-6]*2)) if ends else (D.S+shift,D.C)
    G,(L,psi,g,dg,r)=D.geom(S_,C_); Z=G[0]; ph=0*r+rng.uniform(-0.1,0.2); B=0*r; d=[]
    prof=lambda d2,de: np.minimum(0.5*np.log((d2+de**2)/(1+de**2)),0.25)
    def tip(ps,depth):
        nonlocal ph,B
        de=np.exp(-1.7*depth); q=0*r
        for sg in ([1] if ps in (0,np.pi) else [1,-1]): q=q+prof(2-2*r*np.cos(np.clip((psi-sg*ps)/K,-np.pi,np.pi)),de)
        ph=ph+0.577*rng.uniform(0.7,1.2)*q; B=B-0.42*rng.uniform(0.6,1.2)*q
    if deep is not None: ph=ph+0.577*prof(2-2*r*np.cos(np.clip(psi/K,-np.pi,np.pi)),np.exp(-1.73*deep)); B=B-0.42*rng.uniform(0.8,1.1)*prof(2-2*r*np.cos(np.clip(psi/K,-np.pi,np.pi)),np.exp(-1.73*deep)); d.append('T1 %.2f'%deep)
    elif rng.random()<0.65: e=rng.uniform(0.1,1.8); tip(0,e); d.append('T1 %.2f'%e)
    if rng.random()<0.4: e=rng.uniform(0.1,1.8); tip(np.pi,e); d.append('T2 %.2f'%e)
    if rng.random()<0.2: e=rng.uniform(0.1,1.0); a=rng.uniform(0.8,2.3); tip(a,e); d.append('tip@%.2f %.2f'%(a,e))
    if rng.random()<0.3: e=rng.uniform(-0.4,1.0); de=np.exp(-1.7*abs(e)); ph=ph+np.sign(e)*0.577*prof(Z**4,de); d.append('axis %.2f'%e)
    if rng.random()<0.35: e=rng.uniform(-0.4,1.0); de=np.exp(-1.7*abs(e)); ph=ph+np.sign(e)*0.577*prof(r**4,de); d.append('O %.2f'%e)
    if rng.random()<0.25:
        e=rng.uniform(-0.4,1.2); r0=rng.uniform(0.3,0.9); pc=rng.choice([0.,np.pi])/K; de=np.exp(-1.7*abs(e)); x=r*np.cos(psi/K)-r0*np.cos(pc); y=r*np.sin(psi/K)-r0*np.sin(pc); ph=ph+np.sign(e)*0.577*prof(x*x+y*y,de); d.append('circle %.2f@%.2f,%.1f'%(e,r0,pc))
    amp=rng.choice([0.,0.1,0.25])
    for i in range(4):
        for q in range(3):
            if i+q: f=r**(i*K+2*q)*np.cos(i*psi)/(i+q); B=B+0.4*amp*rng.normal()*f; ph=ph+amp*rng.normal()*f
    if shift: B=B+np.log(Z/D.G[0])
    return ph,B,' '.join(d)
def grid(K,t1,t2,lev=0,M=4.):
    f=lambda t: (int(round(13+3.0*0.62*tipexp(M)*max(-t,0)))+2*lev,6+lev,1.0,max(0.6,0.47*tipexp(M)*max(-t,0)))
    ap=((5+lev,8+2*lev,0) if abs(K-round(K))<1e-9 else (4,5+lev,1)) if K!=1 else (3,4,0)
    return dict(base=(12+3*lev,6+lev),apex=ap,tip1=f(t1),tip2=f(t2),na=(ap[1]+4,2*ap[0]+6))
def describe(D,c,M):
    ph=D.M[0]@c[D.nb:2*D.nb]; E=D.M[0]@c[2*D.nb:]; return dict(T1=float(D.row(np.inf,0,1)@c),T2=float(D.row(-np.inf,0,1)@c),O=float(D.row(0.,1e-9,1)@c),mn=float(ph.min()),mx=float(ph.max()),Z2E=float(np.abs(D.G[0]**2*E).max()))
if __name__=='__main__':
    K=float(sys.argv[1]); seed=int(sys.argv[2]); tmax=float(sys.argv[3]); mode=sys.argv[4]; rng=np.random.default_rng([seed,int(100*K),['phys','free','near','deep'].index(mode)]); t0=time.time(); n=nc=0; sols=[]; out='../scratch/ds_%s_%g_%d.pkl'%(mode,K,seed)
    while time.time()-t0<tmax:
        n+=1; D=DD(K,**(grid(K,-1.5,-1.5) if mode in('near','deep') else grid(K,-0.9,-0.9))); st=rng.bit_generator.state; dp=float(rng.uniform(0.5,2.1)) if mode=='deep' else None; st2=rng.bit_generator.state; sh=0.
        if K==1: e_=start(D,rng,K,dp,ends=True)[1]; sh=float(e_[0]-e_[1])/2; rng.bit_generator.state=st if dp is None else st2       # Moebius shift to B(T1)=B(T2)
        ph,B,txt=start(D,rng,K,dp,sh); w=D.w[:,None]; c=np.zeros((3,D.nb))
        for i,(a,b) in enumerate(D.idx):
            u,v=D.off[i],D.off[i+1]; c[:2,u:v]=qrp(D.M[0][a:b,u:v]*w[a:b],np.stack([B[a:b],ph[a:b]],1)*w[a:b],1e-9).T
        c=c.ravel(); rows,tg,M=[],[],4.0
        if K==1: rows.append(D.row(np.inf,0,0)-D.row(-np.inf,0,0)); tg.append(0.)          # Moebius gauge B(T1)=B(T2), always attainable
        if mode=='free':
            M=rng.uniform(3.,9.); rO=D.row(0.,1e-9,1); r1=D.row(np.inf,0,1); r_=r1 if rng.random()<0.6 else rO; e=float(np.clip(r_@c,-1.8,0.8)); e=e if abs(e)>0.05 else -0.3; rows.append(r_); tg.append(e); txt+=' | fix %s=%.3f'%('T1' if r_ is r1 else 'O',e)
        if mode=='near':       # M starts near the physical value, phi at T1 (or the smallest value on the axis circle) prescribed
            M=rng.uniform(3.2,5.2); r_=D.row(np.inf,0,1) if rng.random()<0.8 else D.row(0.,1e-9,1); e=rng.uniform(-2.2,-0.15); f=r_@c
            if abs(e-f)>0.5: e=float(np.clip(f,-2.2,-0.15))
            rows.append(r_); tg.append(e); txt+=' | near %.3f'%e
        if mode=='deep': M=rng.uniform(3.2,5.2); r_=D.row(np.inf,0,1); rows.append(r_); tg.append(float(r_@c)); txt+=' | deep %.3f'%tg[-1]
        fr=mode!='phys'
        try:
            c,M,h,ok=lmD(D,c,M,rows,tg,fr,tmax=20. if mode in('near','deep') else 8.)
            if not ok: continue
            D,c,M,h2,ok=newtonD(D,c,M,rows,tg,free='lam' if fr else None,maxit=7,cap=0.7)
        except Exception as ex: print('exc',repr(ex)[:80],flush=True); continue
        q=describe(D,c,M)
        if h2[-1]<2e-2 and np.isfinite(h2[-1]) and q['mn']>-3:
            nc+=1; hom=max(abs(q['mn']),abs(q['mx']))<5e-3
            print('K %g s%d n%d M %.5f T1 %.4f T2 %.4f O %.4f min %.4f max %.4f Z2E %.1e res %.1e it %d+%d %s [%s]'%(K,seed,n,M,q['T1'],q['T2'],q['O'],q['mn'],q['mx'],q['Z2E'],h2[-1],len(h),len(h2),'HOM' if hom else '*',txt),flush=True)
            if not hom: sols.append(dict(K=K,c=c,M=M,phi=q['T1'],spec=D.spec,q=q,res=h2[-1])); pickle.dump(sols,open(out,'wb'))
    print('END K %g seed %d mode %s tries %d converged %d nontrivial %d'%(K,seed,mode,n,nc,len(sols)))
