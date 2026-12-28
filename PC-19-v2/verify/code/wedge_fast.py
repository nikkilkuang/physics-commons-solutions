"""R3b: block version of the wedge solver ddwedge.py (same strip coordinate, unknowns, equations and apex functions).  The strip is cut into many patches in S; the normal equations are block tridiagonal, Levenberg-Marquardt damping.
Two tips T1 (S -> inf) and T2 (S -> -inf) of prescribed or free depth, M = 4 (or free), wedge order K free or fixed.
usage: wedge_fast.py test DIR                         equal tips at the depths computed with ddwedge.py
       wedge_fast.py equal DIR OUT.json phi1 phi2 ... equal tips; indicator R of sym_break.py
       wedge_fast.py unequal DIR OUT.json START.pkl d1 d2 ...   unequal branch: phi(T2)-phi(T1) = d_i, started from an equal-tip state near the branch point plus its odd mode
Stored results: ../data/wedge_unequal (print with wedge_unequal_table.py)."""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, json, glob, pickle, numpy as np, scipy.linalg as sla
_a=sys.argv; sys.argv=['x']
from ddwedge import DD, smapx, xmap
from wedgeM import tipexp
from res3_gen import res3
sys.argv=_a
class Fast:
    def __init__(s,K,t1,t2,M=4.,lev=0,b0=1.1,wd=1.5,apex=None,nc=None,wm=3.):
        s.K,s.M=float(K),float(M); e=tipexp(M); s.spec=dict(K=float(K),t1=float(t1),t2=float(t2),M=float(M),lev=lev,b0=b0,wd=wd,apex=apex,nc=nc,wm=wm); apex=apex or (4+lev,7+lev,1); nc=nc or 8+lev
        def side(t):
            L=max(1.0,e*max(-t,0.)+0.3-b0); n=max(1,int(np.ceil(L/wd))); return [b0+L*(i+1)/n for i in range(n)]
        E1,E2=side(t1),side(t2); P=[('down',-np.inf,-E2[-1],0.5,12+2*lev,nc,False)]; q=[b0]+E2
        P+=[('mid',-q[i+1],-q[i],0.,9+lev,nc,False) for i in range(len(E2)-1,-1,-1)]; s.ic=len(P); P.append(('mid',-b0,b0,0.,16+3*lev,nc+1,True)); q=[b0]+E1; P+=[('mid',q[i],q[i+1],0.,9+lev,nc,False) for i in range(len(E1))]+[('up',E1[-1],np.inf,0.5,12+2*lev,nc,False)]
        d=DD.__new__(DD); d.K=s.K; d.P=P; d.apex=apex; J,N,I=apex; d.am=[(j,n,i) for i in range(I+1) for j in range(J) for n in range(N) if (j+2*i+n)<=max(J,N) and not (i==0 and j==0 and n==0)]
        d.sms=[[(j,n) for j in range(p[5]) for n in range(max(4,int(round(p[4]*(1-0.5*j/p[5])))))] for p in P]; s.d=d; s.P=P; s.nb=[len(a)+(len(d.am) if p[6] else 0) for p,a in zip(P,d.sms)]; d.nbs=s.nb; s.off=np.concatenate([[0],np.cumsum([3*n for n in s.nb])]).astype(int); s.n=int(s.off[-1]); s.wm=wm
        s.pts=[]
        for p in P:
            mx=int(1.4*p[4])+3; mc=int(1.35*p[5])+3; x=np.cos(np.pi*(np.arange(mx)+0.5)/mx)[::-1]; c=(np.arange(mc)+0.5)*np.pi/2/mc; X=np.repeat(x,mc); C=np.tile(c,mx); S=smapx(p[0],p[1],p[2],p[3],X); s1=xmap(p[0],p[1],p[2],p[3],S)[1]; w=np.sqrt(s1*np.sqrt(1-X**2)/(mx*mc))*np.pi/2/np.sqrt(np.pi)
            if p[6]:
                nr,na=14+2*lev,20+2*lev; q=(np.arange(nr)+0.5)/nr; rm=0.8*b0; rho=rm*q**max(1.,s.K); al=(np.arange(na)+0.5)*np.pi/na; R=np.repeat(rho,na); A=np.tile(al,nr); S=np.concatenate([S,R*np.cos(A)]); C=np.concatenate([C,R*np.sin(A)]); w=np.concatenate([w,np.sqrt(R*rm*max(1.,s.K)*np.repeat(q,na)**(max(1.,s.K)-1)/(nr*na))])
            s.pts.append((S,C,w))
        s.MB=[None]*len(P); s.setK(s.K,True)
    def setK(s,K,first=False):
        s.K=float(K); s.d.K=s.K; s.G=[]; s.rw=[]
        for i,(S,C,w) in enumerate(s.pts):
            if first or i==s.ic: s.MB[i]=s.d.pb(i,S,C,s.K)
            G,_=s.d.geom(S,C,s.K); s.G.append(G); s.rw.append(w/np.sqrt(1+G[5]))
        s.mat=[]
        for i in range(len(s.P)-1):
            if not first and i not in (s.ic-1,s.ic): s.mat.append(s.mat0[i]); continue
            S0=s.P[i][2]; m=max(s.P[i][5],s.P[i+1][5])+4; c=(np.arange(m)+0.5)*np.pi/2/m; S=np.full(m,S0); a=s.d.pb(i,S,c,s.K); b=s.d.pb(i+1,S,c,s.K); f=s.wm/np.sqrt(m); A=np.vstack([f*g*a[k] for k,g in ((0,2.),(1,1.),(3,.3))]); B=np.vstack([f*g*b[k] for k,g in ((0,2.),(1,1.),(3,.3))]); s.mat.append((np.kron(np.eye(3),A),-np.kron(np.eye(3),B)))
        s.mat0=s.mat; D=[np.zeros((3*n,3*n)) for n in s.nb]; U=[]
        for i,(a,b) in enumerate(s.mat): D[i]+=a.T@a; D[i+1]+=b.T@b; U.append(a.T@b)
        s.D0,s.U0=D,U
    def loc(s,c,i): return c[s.off[i]:s.off[i+1]].reshape(3,-1)
    def _F(s,c,i,M): q=s.loc(c,i); return res3([s.MB[i][d]@q[f] for f in range(3) for d in range(6)],s.G[i],1.,2.,M)
    def res(s,c):
        o=[]
        for i in range(len(s.P)): F,_=s._F(c,i,s.M); w=s.rw[i]; o.append(np.concatenate([w*np.broadcast_to(f,w.shape) for f in F]))
        for i,(a,b) in enumerate(s.mat): o.append(a@c[s.off[i]:s.off[i+1]]+b@c[s.off[i+1]:s.off[i+2]])
        return o
    def norm(s,c): return float(np.sqrt(sum(r@r for r in s.res(c))))
    def blocks(s,c):
        out=[]
        for i in range(len(s.P)):
            F,J=s._F(c,i,s.M); w=s.rw[i]; n=len(w); nb=s.nb[i]; A=np.zeros((5*n,3*nb)); m=np.zeros(5*n)
            for (e,v),val in J.items():
                val=np.broadcast_to(val,(n,))*w
                if v==20: m[e*n:(e+1)*n]=val
                elif v<18: f,d=divmod(v,6); A[e*n:(e+1)*n,f*nb:(f+1)*nb]+=val[:,None]*s.MB[i][d]
            out.append((np.concatenate([w*np.broadcast_to(f,(n,)) for f in F]),A,m))
        return out
    def fitmat(s): i=s.ic; w=s.pts[i][2]; M=s.MB[i]; return np.vstack([M[d]*(w*f)[:,None] for d,f in ((0,3.),(1,1.),(2,1.),(3,.3),(5,.3))])
    def moveK(s,c,K1,rcond=1e-9):
        """change K with the functions kept fixed: the central patch, whose apex functions depend on K, is fitted again"""
        i=s.ic; q=s.loc(c,i); b=s.fitmat()@q.T; s.setK(K1); A=s.fitmat(); sc=np.sqrt((A**2).sum(0)); sc[sc==0]=1; c=c.copy(); c[s.off[i]:s.off[i+1]]=(np.linalg.lstsq(A/sc,b,rcond=rcond)[0].T/sc).ravel(); return c
    def dKres(s,c,h=1e-4):
        K=s.K; o=[]
        for g in (h,-h): x=s.moveK(c,K+g); o.append(s.res(x)); s.setK(K)
        return [(x-y)/(2*h) for x,y in zip(*o)]
    def tip(s,k):
        v=np.zeros(s.n); i=len(s.P)-1 if k==1 else 0; r=s.d.pb(i,np.array([300. if k==1 else -300.]),np.array([0.]))[0,0]; v[s.off[i]+s.nb[i]:s.off[i]+2*s.nb[i]]=r; return v
    def fac(s,D,mu):
        n=len(D); sc=[1/np.sqrt(np.diag(d)) for d in D]; C=[]; W=[]
        for i in range(n):
            A=D[i]*sc[i][:,None]*sc[i]; A[np.diag_indices_from(A)]+=mu
            if i: A-=W[-1].T@W[-1]
            L=sla.cholesky(A,lower=True,check_finite=False,overwrite_a=True); C.append(L)
            if i<n-1: W.append(sla.solve_triangular(L,s.U0[i]*sc[i][:,None]*sc[i+1],lower=True,check_finite=False))
        return sc,C,W
    def bs(s,f,R):
        sc,C,W=f; n=len(C); y=[]; R=R.reshape(s.n,-1)
        for i in range(n):
            z=R[s.off[i]:s.off[i+1]]*sc[i][:,None]
            if i: z=z-W[i-1].T@y[-1]
            y.append(sla.solve_triangular(C[i],z,lower=True,check_finite=False))
        x=[None]*n
        for i in range(n-1,-1,-1): x[i]=sla.solve_triangular(C[i],y[i]-(W[i]@x[i+1] if i<n-1 else 0),lower=True,trans=1,check_finite=False)
        return np.concatenate([a*b[:,None] for a,b in zip(x,sc)])
    def newton(s,c,cons,free=('K',),maxit=30,mu=1e-6,rc=1e-14,Wt=30.,vmax=0.5,tol=1e-9,verbose=False,stop=0.9):
        """cons: list of (row vector, target); free: subset of ('K','M')"""
        V=np.stack([v for v,_ in cons],1) if cons else np.zeros((s.n,0)); tg=np.array([t for _,t in cons]); full=lambda c:np.sqrt(s.norm(c)**2+Wt**2*np.sum((V.T@c-tg)**2)); nf=full(c); H=[nf]; ok=False
        for it in range(maxit):
            B=s.blocks(c); D=[d.copy() for d in s.D0]; g=np.zeros(s.n); rm=[a@c[s.off[i]:s.off[i+1]]+b@c[s.off[i+1]:s.off[i+2]] for i,(a,b) in enumerate(s.mat)]
            for i,(r,A,m) in enumerate(B): D[i]+=A.T@A; g[s.off[i]:s.off[i+1]]+=A.T@r
            for i,(a,b) in enumerate(s.mat): g[s.off[i]:s.off[i+1]]+=a.T@rm[i]; g[s.off[i+1]:s.off[i+2]]+=b.T@rm[i]
            cols=[]
            for f in free: cols.append(s.dKres(c) if f=='K' else [m for r,A,m in B]+[0*x for x in rm])
            r0=np.concatenate([r for r,A,m in B]+rm); np_=len(cols); Pb=np.zeros((s.n,np_)); PP=np.zeros((np_,np_)); gp=np.zeros(np_)
            for a,co in enumerate(cols):
                for i,(r,A,m) in enumerate(B): Pb[s.off[i]:s.off[i+1],a]+=A.T@co[i]
                for i,(x,y) in enumerate(s.mat): Pb[s.off[i]:s.off[i+1],a]+=x.T@co[len(B)+i]; Pb[s.off[i+1]:s.off[i+2],a]+=y.T@co[len(B)+i]
                gp[a]=np.concatenate(co)@r0
                for b in range(a+1): PP[a,b]=PP[b,a]=np.concatenate(co)@np.concatenate(cols[b])
            e=V.T@c-tg; acc=False
            for tr in range(9):
                try: X=s.bs(s.fac(D,mu*0.1+rc),np.column_stack([-g,V,Pb]))
                except sla.LinAlgError: mu=max(mu*10,1e-12); continue
                k=V.shape[1]; Xg,Xv,Xb=X[:,0],X[:,1:1+k],X[:,1+k:]; T=np.block([[np.eye(k)/Wt**2+V.T@Xv,V.T@Xb],[-Pb.T@Xv,PP*(1+np.eye(np_)*mu*0.1)-Pb.T@Xb]]); y=np.linalg.solve(T,np.concatenate([e+V.T@Xg,-gp-Pb.T@Xg])); dx=Xg-Xv@y[:k]-Xb@y[k:]; dp=y[k:]
                v=max(np.abs(s.MB[i][0]@s.loc(dx,i)[f]).max() for i in range(len(s.P)) for f in (0,1)); t=min([1.,vmax/max(v,1e-300)]+[0.2/max(abs(q),1e-300) for q in dp]); K0,M0=s.K,s.M
                cn=c+t*dx
                for f,q in zip(free,dp):
                    if f=='K': cn=s.moveK(cn,K0+t*q)
                    else: s.M=M0+t*q
                nn=full(cn)
                if np.isfinite(nn) and nn<nf*(1-1e-5*t): acc=True; break
                if s.K!=K0: s.setK(K0)
                s.M=M0
                if t==1. and v<1e-7: break
                mu=max(mu*10,1e-11)
            if verbose: print('   it %d %.3e -> %.3e mu %.0e t %.2f v %.1e K %.6f'%(it,nf,nn,mu,t,v,s.K),flush=True)
            if not acc: ok=v<1e-4 or nf<1e-4; break
            red=nn/nf; c,nf=cn,nn; H.append(nf); mu=mu/10 if t==1. else mu
            if (t==1. and v<tol) or (t==1. and v<1e-4 and red>stop): ok=True; break
        return c,H,ok
    def at(s,c,S,C):
        """(3,6,npt)"""
        S=np.asarray(S,float); C=np.asarray(C,float); o=np.zeros((3,6,len(S))); ed=np.array([p[2] for p in s.P[:-1]]); w=np.searchsorted(ed,S)
        for i in range(len(s.P)):
            q=w==i
            if q.any(): o[:,:,q]=np.einsum('dpb,fb->fdp',s.d.pb(i,S[q],C[q],s.K),s.loc(c,i))
        return o
    def refit(s,ev):
        c=np.zeros(s.n)
        for i,(S,C,w) in enumerate(s.pts):
            o=ev(S,C); M=s.MB[i]; A=np.vstack([M[d]*(w*f)[:,None] for d,f in ((0,3.),(1,1.),(2,1.),(3,.3),(5,.3))]); b=np.vstack([(o[:,d]*w*f).T for d,f in ((0,3.),(1,1.),(2,1.),(3,.3),(5,.3))]); sc=np.sqrt((A**2).sum(0)); sc[sc==0]=1; c[s.off[i]:s.off[i+1]]=(np.linalg.lstsq(A/sc,b,rcond=1e-9)[0].T/sc).ravel()
        return c
    def info(s,c):
        o=s.at(c,np.array([1e-9]),np.array([1e-9])); z=0; k=0
        for i,(S,C,w) in enumerate(s.pts): z=max(z,np.abs(s.G[i][0]**2*(s.MB[i][0]@s.loc(c,i)[2])).max())
        return dict(K=s.K,M=s.M,T1=float(s.tip(1)@c),T2=float(s.tip(2)@c),O=float(o[1,0,0]),Z2E=float(z))
    def indicator(s,c,mu=1e-13):
        """min |J x| over x with x(T1) = 1, x(T2) = -1, K and M fixed (for an S-symmetric state the minimiser is odd)"""
        B=s.blocks(c); D=[d+A.T@A for d,(r,A,m) in zip(s.D0,B)]; V=np.stack([s.tip(1),s.tip(2)],1); X=s.bs(s.fac(D,mu),V); l=np.linalg.solve(V.T@X,np.array([1.,-1.])); x=X@l; q=0.
        for i,(r,A,m) in enumerate(B): q+=np.sum((A@x[s.off[i]:s.off[i+1]])**2)
        for i,(a,b) in enumerate(s.mat): q+=np.sum((a@x[s.off[i]:s.off[i+1]]+b@x[s.off[i+1]:s.off[i+2]])**2)
        return float(np.sqrt(q)),x
def primary(d,p):
    """evaluator of the pulled-back primary state nearest to depth p, and its order"""
    from sym_break import square,mk
    st={}
    for f in glob.glob(d+'/prim_*.pkl'): st[float(os.path.basename(f)[5:-4])]=f
    q=min(st,key=lambda q:abs(q-p)); s=pickle.load(open(st[q],'rb')); D=DD(**s['spec']); return square(mk(D,s['c'])),s['K']/2,q
if __name__=='__main__':
    t0=time.time(); d=sys.argv[2]
    if sys.argv[1]=='test':
        for p,Kr in ((-1.0,0.903590),(-2.0,1.032808),(-2.2,1.027811)):
            ev,K,_=primary(d,p)
            for lev in (0,1): F=Fast(K,p,p,lev=lev); c=F.refit(ev); r0=F.norm(c); c,H,ok=F.newton(c,[(F.tip(1),p),(F.tip(2),p)]); q=F.info(c); R,x=F.indicator(c); print('phi %.2f lev %d n %d: %.1e -> %.1e %s it %d  K %.7f (ddwedge %.6f)  O %.5f Z2E %.2e  R %.3e  %.0fs'%(p,lev,F.n,r0,H[-1],ok,len(H)-1,q['K'],Kr,q['O'],q['Z2E'],R,time.time()-t0),flush=True)
    if sys.argv[1]=='equal':
        out=sys.argv[3]; lev=int(os.environ.get('LEV','1')); R=[]; prev=[]
        for p in map(float,sys.argv[4:]):
            if not prev: ev,K,_=primary(d,p)
            else: F0,c0,p0=prev[-1]; ev=lambda S,C:F0.at(c0,S,C); K=F0.K
            F=Fast(K,p,p,lev=lev); c=F.refit(ev); c,H,ok=F.newton(c,[(F.tip(1),p),(F.tip(2),p)]); q=F.info(c); r,x=F.indicator(c); q.update(phi=p,R=r,res=H[-1],ok=bool(ok),tipmid=float(F.at(x,np.array([0.8]),np.array([1e-3]))[1,0,0])); R.append(q); print('phi %.3f K-1 %+.7f O %.5f Z2E %.2e res %.1e %s it %d | R %.4e  R/exp(1.5 phi) %+.4f  odd mode at S=.8: %+.3f  %.0fs'%(p,q['K']-1,q['O'],q['Z2E'],H[-1],ok,len(H)-1,r,r/np.exp(1.5*p),q['tipmid'],time.time()-t0),flush=True); prev.append((F,c,p)); json.dump(R,open(out,'w'),indent=0); pickle.dump(dict(spec=F.spec,K=F.K,c=c,mode=x,info=q),open(out[:-5]+'_%.3f.pkl'%p,'wb'))
    if sys.argv[1]=='unequal':
        # start state DIR/<file> with its odd mode; then T1 deeper than T2, difference d = phi(T2)-phi(T1) prescribed, later phi(T1)
        out=sys.argv[3]; s=pickle.load(open(sys.argv[4],'rb')); lev=int(os.environ.get('LEV','1')); F0=Fast(**s['spec']); F0.setK(s['K'],True); c0,x=s['c'],s['mode']; x=x/abs(F0.tip(1)@x)*(-1 if F0.tip(1)@x>0 else 1); R=[]; hist=[]
        for a in sys.argv[5:]:
            pre=a[0]=='T'; v=float(a[1:] if pre else a)
            if not hist: ev=lambda S,C:F0.at(c0+0.5*v*x,S,C); t1,t2,K=s['info']['T1']-v/2,s['info']['T2']+v/2,F0.K
            else:
                Fa,ca,qa=hist[-1]; va=qa['T1'] if pre else qa['T2']-qa['T1']
                if len(hist)>1: Fb,cb,qb=hist[-2]; vb=qb['T1'] if pre else qb['T2']-qb['T1']; r=(v-va)/(va-vb); ev=lambda S,C:(1+r)*Fa.at(ca,S,C)-r*Fb.at(cb,S,C); t1,t2,K=[qa[k]+r*(qa[k]-qb[k]) for k in ('T1','T2','K')]
                else: ev=lambda S,C:Fa.at(ca,S,C); t1,t2,K=qa['T1'],qa['T2'],qa['K']
            F=Fast(K,t1,t2,lev=lev); c=F.refit(ev); c,H,ok=F.newton(c,[(F.tip(1),v)] if pre else [(F.tip(2)-F.tip(1),v)]); q=F.info(c); q.update(res=H[-1],ok=bool(ok)); R.append(q); print('%-7s T1 %.4f T2 %.4f K-1 %+.7f O %.5f Z2E %.3e res %.1e %s it %d %.0fs'%(a,q['T1'],q['T2'],q['K']-1,q['O'],q['Z2E'],H[-1],ok,len(H)-1,time.time()-t0),flush=True)
            if ok: hist.append((F,c,q)); json.dump(R,open(out,'w'),indent=0); pickle.dump(dict(spec=F.spec,K=F.K,c=c,info=q),open(out[:-5]+'_%s.pkl'%a,'wb'))
