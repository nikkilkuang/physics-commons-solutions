"""STEP X14, fact F20 (rigorous; every bound is enlarged by more than its rounding error).  Signed enclosures of n=r h_r, Psi, w=2m/r in the exterior region r>=r_b(u) for the rays which
have entered through the label b during the last `ages' half echoes.  Equations and edge data as in exterior.py (section 9.1); there only absolute values are bounded, here the
sign of n and Psi is kept, so the decay of the field along the rays is seen: the tail left behind by the critical solution is very weak (|n|<.004 numerically).
usage: exterior_tail.py startup mA.npz resA.json correction.json fate_past.npz out.json mm ages nproc [phases]     |A|<=A1/lam^2: bounds for the rays of age >= `ages' half echoes.  A ray is influenced
         only by the edge and by younger rays, so one start phase is enough: the rays entering during the first half echo of the run have all phases (default: 8 start phases as a test)
       exterior_tail.py orbit   mA.npz resA.json correction.json fate_past.npz fate_neg.pkl out.json mm ages nproc    orbits up to the cone t=0 (state Y(-A1,S0)), which start `ages'+2 half echoes earlier; bounds for the rays of age >= `ages' half echoes and for all rays of the run at all times, and on the cone t=0 envelopes of |n|,|Psi|,2m/r_b over all S0 as functions of l=ln(r/r_b)"""
import sys,json,time,pickle
import numpy as np; from numba import njit; from multiprocessing import Pool
from exterior import EdgeA,B0,UP,DN,INFL
E1=1+1e-11; TI=1e-15
@njit(cache=True)
def mul(a,b,c,d):
    p,q,r,s=a*c,a*d,b*c,b*d; return min(p,q,r,s)-TI,max(p,q,r,s)+TI
@njit(cache=True)
def upper(n,cl,ch,S,r0,r1):
    """upper bound, for rho in [r0,r1], of solutions of n'<=max(-cl n,-ch n)+S with n(0)=n"""
    def f(r):
        c=cl if n>0 else ch; z=c*r; e=np.exp(-z); v=n*e+S*(r if abs(z)<1e-9 else -np.expm1(-z)/c); v+=1e-11*(abs(n)*e+abs(S)*r)+(1e-9*abs(S)*r if abs(z)<1e-9 else 0.)
        if n>0 and v<0:                                             # S<0.  cl>=0: n'<=S<0 as long as n>0, so n=0 is reached before r_c=n/|S|; afterwards n<=S(1-e^{-ch(r-r_c)})/ch
            x=max(r-n/(-S)*E1,0.)/E1; return S*(x if ch*x<1e-9 else -np.expm1(-ch*x)/ch)/(1+1e-8) if cl>=0 else 0.
        if n<=0 and v>0: return S*(r if cl>=0 else np.expm1(-cl*r)/(-cl))*(1+1e-8)                      # n=0 is reached at some r_c>=0; afterwards n'<=S-cl n
        return v
    return max(f(r0),f(r1))+TI
@njit(cache=True)
def cone(k,j0,gl,gu,xl,xu,pl,pu,wl,wu,Pc,Wc,V,Lp,M):
    """bounds on a cone from the edge outwards; group k is the innermost one.  Pc,Wc: ranges of Psi,w on the groups; V[i]=(upper bound of v at the inner end, lower bound of v at the outer end); Lp: positions of the inner end; M: upper bound of 2m/r_b at the outer end"""
    vu=1.; vl=1.; Ll=0.; Lu=0.; m=wu
    for i in range(k,j0-1,-1):
        a,b=gl[i],gu[i]; ea,eb=np.exp(-a),np.exp(-b); L0,U0=pl*eb+xl[i]*(1-eb),pu*eb+xu[i]*(1-eb); L1,U1=pl*ea+xl[i]*(1-ea),pu*ea+xu[i]*(1-ea); t=1e-14*(abs(pl)+abs(pu)+abs(xl[i])+abs(xu[i]))+TI
        cl,cu=min(pl,L0)-t,max(pu,U0)+t; Pc[i,0],Pc[i,1]=cl,cu; Qu=max(cl*cl,cu*cu)*E1; Ql=0. if cl<=0<=cu else min(cl*cl,cu*cu)/E1
        w1=max(wu*ea+Qu*(1-ea),wu*eb+Qu*(1-eb))*E1; wc=max(wu,w1); w0=min(wl*ea+(1-wc)*Ql*(1-ea),wl*eb+(1-wc)*Ql*(1-eb))/E1; w0=max(w0,0.); Wc[i,0],Wc[i,1]=min(wl,w0),wc
        Lp[i,0],Lp[i,1]=Ll,Lu; V[i,0]=vu; m+=Qu*np.expm1(b)*np.exp(Lu)*(1+1e-9); M[i]=m; Ll+=a; Lu+=b; vu*=np.exp(-a*(1-wc/(1-wc)))*E1; z=Wc[i,0]; vl*=np.exp(-b*(1-z/(1-z)))/E1; V[i,1]=vl
        pl,pu=min(L0,L1)-t,max(U0,U1)+t; wl,wu=w0,w1
@njit(cache=True)
def run(de,bl,bh,cl,ch,Pl,Pu,nl,nu,wb,wl,age):
    """time cells j (length de in s); signed edge data Psi in [Pl,Pu], n in [nl,nu], w in [wl,wb].  Returns (number of completed cells, suprema of |n|,|Psi|,w over the rays older than `age' cells and over all rays of the run, final arrays)"""
    J=len(de); gL=np.zeros(J+1); gU=np.zeros(J+1); g0=np.zeros(J+1); g1=np.zeros(J+1); nn=np.zeros((J+1,2)); nw=np.zeros((J+1,2)); xl=np.zeros(J+1); xu=np.zeros(J+1); Pc=np.zeros((J+1,2)); Wc=np.zeros((J+1,2)); V=np.zeros((J+1,2)); Lp=np.zeros((J+1,2)); M=np.zeros(J+1); o=np.zeros(6); ch_=np.zeros((J+1,3))
    for j in range(J):
        k=j; nn[k,0],nn[k,1]=nl[j],nu[j]; d=de[j]
        for i in range(k+1):                                        # a priori ranges during this cell: extrapolation of the last change (verified below)
            e0,e1=ch_[i,0],ch_[i,1]; xl[i]=nn[i,0]+min(e0,0.)*1.1-1e-8-.02*abs(e0); xu[i]=nn[i,1]+max(e1,0.)*1.1+1e-8+.02*abs(e1); g0[i]=gL[i]; g1[i]=gU[i]*(1+1.03*ch_[i,2]+1e-9)
        g0[k]=0.; g1[k]=ch[j]*d*np.exp(bh[j]*d)*E1; ok=False
        for it in range(40):
            cone(k,0,g0,g1,xl,xu,Pl[j],Pu[j],wl[j],wb[j],Pc,Wc,V,Lp,M); ok=True
            for i in range(k,-1,-1):
                w0,w1=Wc[i,0],Wc[i,1]
                if w1>.45: return j,o,gL,gU,nn,Pc,Wc,Lp,M
                y0,y1=1-w1,1-w0; c0,c1=(1-2*w1/y0)-1e-12,(1-2*w0/y1)+1e-12; p0,p1=Pc[i,0],Pc[i,1]; Qu=max(p0*p0,p1*p1); Ql=0. if p0<=0<=p1 else min(p0*p0,p1*p1); s0,s1=mul(p0,p1,(Ql-3*w1)-1e-14,(Qu-3*w0)+1e-14); s0,s1=mul(s0,s1,1/y1/E1,1/y0*E1); s0-=1e-13*abs(s0); s1+=1e-13*abs(s1)
                rh=bh[j]*d*V[i,0]*E1; rl=0. if i==k else bl[j]*d*V[i,1]/E1; a_,b_=nn[i,0],nn[i,1]
                hu=max(b_,upper(b_,c0,c1,s1,0.,rh)); hl=min(a_,-upper(-a_,c0,c1,-s0,0.,rh)); nw[i,1]=upper(b_,c0,c1,s1,rl,rh); nw[i,0]=-upper(-a_,c0,c1,-s0,rl,rh)
                if hu>xu[i]: ok=False; xu[i]=hu+.05*(hu-b_)+1e-9
                if hl<xl[i]: ok=False; xl[i]=hl-.05*(a_-hl)-1e-9
                if i<k:
                    q=gU[i]*np.exp(bh[j]*d*V[i,0]*(1-w0/y1))*(1+2e-11)
                    if q>g1[i]: ok=False; g1[i]=q*(1+1e-6)
            if ok: break
        if not ok: return j,o,gL,gU,nn,Pc,Wc,Lp,M
        for i in range(k+1):
            o[3]=max(o[3],-xl[i],xu[i]); o[4]=max(o[4],-Pc[i,0],Pc[i,1]); o[5]=max(o[5],Wc[i,1])
            if j-i>=age: o[0]=max(o[0],-xl[i],xu[i]); o[1]=max(o[1],-Pc[i,0],Pc[i,1]); o[2]=max(o[2],Wc[i,1])
            if i<k: w1=Wc[i,1]; w0=Wc[i,0]; gL[i]*=np.exp(bl[j]*d*V[i,1]*(1-w1/(1-w1)))/(1+2e-11); q=np.exp(bh[j]*d*V[i,0]*(1-w0/(1-w0)))*(1+2e-11); gU[i]*=q; ch_[i,2]=q-1
            if i<k: ch_[i,0]=nw[i,0]-nn[i,0]; ch_[i,1]=nw[i,1]-nn[i,1]
            else: ch_[i,0]=-abs(nw[i,0]-nn[i,0]); ch_[i,1]=abs(nw[i,1]-nn[i,1]); ch_[i,2]=bh[j]*d
            nn[i,0],nn[i,1]=nw[i,0],nw[i,1]
        gL[k]=cl[j]*d/E1; gU[k]=g1[k]
    # the cone at the end of the last cell
    for i in range(J): xl[i],xu[i]=nn[i,0],nn[i,1]
    cone(J-1,0,gL,gU,xl,xu,Pl[J-1],Pu[J-1],wl[J-1],wb[J-1],Pc,Wc,V,Lp,M); return J,o,gL,gU,nn,Pc,Wc,Lp,M
def edges(f,tb,err,dl,ds):
    """as exterior.edges, but signed bounds of Psi=x phi_x and n=x H_eta/q at the edge"""
    Dx,Dp,Dl,Dk,Wq,Wz,W0=np.asarray(tb).T; w=lambda k,r:(f[k][0]-r,f[k][1]+r); x=w('x',Dx+B0*dl[0]); q=w('q',Wq+dl[0]); B=w('q0',W0+dl[0]); k=w('k',Dk+err[2]+dl[4]); lg=Dl+dl[3]+1.0001*err[1]; g=(f['g'][0]*np.exp(-lg),f['g'][1]*np.exp(lg)); p=w('p',Dp+err[0]+dl[1]); z=w('z',Wz+dl[2]); assert (x[0]>.05).all() and (q[0]>.05).all() and (g[0]>.9).all() and (k[0]>0).all()
    wh=2*x[1]*k[1]/g[0]; wl=2*x[0]*k[0]/g[1]; gb=(g[0]*(1-wh),g[1]*(1-wl)); u,l=INFL*UP,DN/INFL
    def prod(a,b): c=np.array([a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]); s=abs(c).max(0)*(u-1)+1e-6; return c.min(0)-s,c.max(0)+s
    P=prod(x,p); N=prod((x[0]/q[1],x[1]/q[0]),z); return ds*UP,B[0]*gb[0]/x[1]*l,B[1]*gb[1]/x[0]*u,(B0-1)*q[0]/x[1]*l,(B0-1)*q[1]/x[0]*u,P[0],P[1],N[0],N[1],wh*u+1e-6,np.maximum(wl*l-1e-6,0)
G={}; DL=.05; NB=240                                             # bins of l for the envelopes
def startup(k):
    E,na=G['A'],G['na']; N=(na+1)*E.g; tb=np.repeat(G['tb'],E.mm//G['m'],0)[(k+np.arange(N))%E.g]; r=run(*edges(E.cells0(k,N,E.A1*np.exp(-2*np.pi*E.nu*G['dn'])*(1+1e-9)),tb,E.err,E.del_,np.full(N,E.he*E.mu)),na*E.g); return k,r[0]==N,r[1]
def orbit(a):
    v,i=a; E,na=G['A'],G['na']; r=E.mm//G['m']; j0=v['k']*r+i; N=(na+2)*E.g; A=-E.A1*np.exp(E.nu*E.he*(np.arange(N+1)-N)); ed=v['ed']; nA=G['m']*E.P; assert (ed[:nA,2]==-1).all() and v['sg']==-1
    tp=np.repeat(np.concatenate([G['tb'][(v['k']+np.arange((na+1)*nA))%nA],ed[:nA,3:]]),r,0); c=edges(E.cells(j0,A),tp,E.err,E.del_,np.full(N,E.he*E.mu)); J,o,gL,gU,nn,Pc,Wc,Lp,M=run(*c,na*E.g); env=np.zeros((3,NB)); 
    if J==N:
        n_=np.maximum(-nn[:N,0],nn[:N,1]); P_=np.maximum(-Pc[:N,0],Pc[:N,1]); lo=np.maximum(np.floor((Lp[:N,0]-1e-9)/DL),0).astype(int); hi=np.minimum(np.floor((Lp[:N,1]+gU[:N]+1e-9)/DL).astype(int),NB-1)
        for q in range(N):
            if lo[q]<NB: s=slice(lo[q],hi[q]+1); env[0,s]=np.maximum(env[0,s],n_[q]); env[1,s]=np.maximum(env[1,s],P_[q]); env[2,s]=np.maximum(env[2,s],M[q])
    # smallest position reached by the oldest recorded ray; bounds of the edge values at the end
    return v['k'],v['i'],i,J==N,o,env,float(Lp[0,0]+gL[0]) if J==N else 0.,(float(max(-c[5][-1],c[6][-1])),float(c[9][-1]))
if __name__=='__main__':
    a=sys.argv; t0=time.time(); d=np.load(a[5]); m=len(d['tb'])//16
    if a[1]=='startup':
        mm,na,npr=int(a[7]),int(a[8]),int(a[9]); sel=eval(a[10]) if len(a)>10 else range(0,16*mm,2*mm); assert mm%m==0; G.update(dn=2,A=EdgeA(a[2],a[3],a[4],mm),tb=d['tb'],m=m,na=na)
        with Pool(npr) as p: R=p.map(startup,sel,chunksize=4)
        assert all(r[1] for r in R),[r[0] for r in R if not r[1]][:9]; o=np.max([r[2] for r in R],0); print('all |A|<=A1/lam^2, %d start phases: rays of age >= %d half echoes: |n|<=%.5f, |Psi|<=%.5f, 2m/r<=%.5f   (all rays: %.4f, %.4f, %.4f)   %.0fs'%(len(R),na,*o,time.time()-t0)); json.dump(dict(ages=na,mm=mm,old=o[:3].tolist(),sup=o[3:].tolist(),phases=len(R)),open(a[6],'w'))
    else:
        mm,na,npr=int(a[8]),int(a[9]),int(a[10]); res=pickle.load(open(a[6],'rb'))['res']; seen=set(); L=[]
        for v in res:                                              # several S0-cells of fate.py may share the same phase cell k; the stage A data depend on k only
            if v['k'] not in seen: seen.add(v['k']); L.append(v)
        assert len(seen)==16*m; sel=eval(a[11]) if len(a)>11 else [(v,i) for v in L for i in range(mm//m)]; sel=[(L[s],0) for s in sel] if isinstance(sel[0],int) else sel; G.update(A=EdgeA(a[2],a[3],a[4],mm),tb=d['tb'],m=m,na=na)
        with Pool(npr) as p: R=p.map(orbit,sel,chunksize=2)
        assert all(r[3] for r in R),[r[:3] for r in R if not r[3]][:9]; o=np.max([r[4] for r in R],0); env=np.max([r[5] for r in R],0); lm=min(r[6] for r in R); e=np.max([r[7] for r in R],0)
        print('%d orbit cells (A<0, t<=0): rays older than %d half echoes: |n|<=%.5f, |Psi|<=%.5f, 2m/r<=%.5f; all rays of age <= %d half echoes, all t<=0: %.4f, %.4f, %.4f; they reach at least l=%.3f; at the edge at t=0 |Psi|<=%.4f, 2m/r<=%.4f   %.0fs'%(len(R),na,*o[:3],na+2,*o[3:],lm,*e,time.time()-t0))
        for l in (0.,.5,1.,1.5,2.,3.,4.,5.,6.,7.,8.): i=int(round(l/DL)); print('  l=%.2f: |n|<=%.5f |Psi|<=%.5f 2m/r_b<=%.5f'%(l,*env[:,i]))
        json.dump(dict(ages=na,mm=mm,old=o[:3].tolist(),sup=o[3:].tolist(),env=env.tolist(),dl=DL,lmin=lm,edge=e.tolist(),cells=len(R)),open(a[7],'w'))
