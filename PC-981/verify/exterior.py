"""STEP X6 (rigorous; every bound is enlarged by more than its rounding error).  Majorants in the exterior region r>=r_b(u) (outside label b) along orbits of the
unstable manifold, from the edge data recorded by fate.py (enclosures valid on time cells).  On a cone, l=ln(r/r_b):  Psi'=n-Psi, w'=-w+(1-w)Psi^2 (w=2m/r, n=r h_r),
along ingoing rays  dn/drho=-(1-2w/y)n+(Psi/y)(Psi^2-3w), y=1-w, rho=-ln r;  drho/ds=beta v, dl/ds=chi+beta(1-v), v=(gbar/gbar_b)(r_b/r)=exp(-int_0^l(1-w/y)dl'),
beta=B gbar_b/(2x_b), chi=(b-1)q_b/x_b (Lemma 8.x of solution.md).  Rays are grouped by the time cell in which they enter through the edge; the bounds of a group depend
only on the edge data after its entrance ("younger rays").  Older rays: if n<=nu, |Psi|<=nu, w<=nu^2 on a ray and n<=nu beyond it, nu^2<=1/6, this persists.
usage: exterior.py startup mA.npz resA.json correction.json fate_past.npz out.json nu0 nu ages nproc      edge data with |A|<=A1/lam, all start phases, initial exterior data r|h_r|<=nu0
       exterior.py orbit   mA.npz resA.json correction.json fate_past.npz mN.npz resN.json fate.pkl out.json nu ages nproc     orbits of fate.py up to their final times"""
import sys,json,time,pickle,os
import numpy as np; from numba import njit; from multiprocessing import Pool
B0=1.05; UP=1+1e-11; DN=1-1e-11; INFL=1+1e-6                     # INFL: relative enlargement of all edge data (openness of the result; it also exceeds by far the jumps <1e-9 between the polynomials of neighbouring panels and boxes)
@njit(cache=True)
def ends(p,x,a,b):
    """max over d in [a,b] of p e^-d+x(1-e^-d)"""
    ea,eb=np.exp(-a),np.exp(-b); return max(p*ea+x*(1-ea),p*eb+x*(1-eb))*(1+1e-11)
@njit(cache=True)
def grow(n,a,S,r0,r1):
    """max over rho in [r0,r1] of the solution of n'=-a n+S"""
    def f(r): z=a*r; return n*np.exp(-z)+S*(r if abs(z)<1e-9 else -np.expm1(-z)/a)*(1+1e-8)
    return max(f(r0),f(r1))*(1+1e-11)
@njit(cache=True)
def run(de,bl,bh,cl,ch,Pb,nb,wb,wl,l0,n0,age):
    """time cells j with lengths de (in s); bl..ch: bounds of beta,chi; Pb,nb,wb: |Psi|,n,w at the edge, wl: lower bound of w (then w>=wl e^-l on the cone); l0: initial gaps (outermost first), n0: initial n on them, the last
    entry of n0 is the bound beyond all of them.  age: returned suprema over rays older than `age' cells separately.  out[j]=(sup n, sup|Psi|, sup w; old: n,Psi,w)"""
    J=len(de); M=len(l0); gL=np.zeros(M+J+1); gU=np.zeros(M+J+1); n=np.zeros(M+J+1); gL[:M]=l0*(1-1e-12); gU[:M]=l0*(1+1e-12); n[:M]=n0[1:] if M else 0*l0; no=n0[0]; out=np.zeros((J,6)); X=np.zeros(M+J+1); nn=np.zeros(M+J+1); wc=np.zeros(M+J+1); gn=np.zeros(M+J+1); vm=np.zeros(M+J+1); lu=np.zeros(M+J+1)
    for j in range(J):
        k=M+j; n[k]=nb[j]                                           # group k enters during this cell; groups are ordered: 0 outermost ... k innermost
        for i in range(k+1): X[i]=n[i]*(1+1e-3)+1e-6
        Xo=no*(1+1e-6)+1e-9; d=de[j]; U0=ch[j]*d*np.exp(bh[j]*d)*(1+1e-11); ok=False
        for it in range(60):
            P=Pb[j]; W=wb[j]; v=1.; L=0.; Iw=0.; ok=True; s1=s2=s3=o1=o2=o3=0.
            for i in range(k,-1,-1):
                a_,b_=(0.,U0) if i==k else (gL[i],gU[i]*np.exp(bh[j]*v*d)*(1+1e-11)); L+=b_; wm=wl[j]*np.exp(-L); wm=wm/(1-wm)*(1-1e-11)
                if i<k: b_=gU[i]*np.exp(bh[j]*v*d*(1-wm))*(1+1e-11)
                gn[i]=b_
                P1=ends(P,X[i],a_,b_); Pc=max(P,P1); W1=ends(W,Pc*Pc,a_,b_); Wc=max(W,W1)
                if Wc>.45: return out,j,X,gL
                c=1-Wc/(1-Wc); a=1-2*Wc/(1-Wc); S=Pc/(1-Wc)*max(Pc*Pc,3*Wc)*(1+1e-11); Iw+=a_*wm; rh=bh[j]*d*v*(1+1e-11); rl=0. if i==k else bl[j]*d*np.exp(Iw-L)*(1-1e-11)
                z=grow(n[i],a,S,rl,rh); nn[i]=z; wc[i]=Wc; lu[i]=L-Iw
                if max(z,n[i])>X[i]: ok=False; X[i]=max(z,n[i])*(1+1e-6)
                if j-(i-M)>=age or i<M: o1=max(o1,X[i]); o2=max(o2,Pc); o3=max(o3,Wc)
                s1=max(s1,X[i]); s2=max(s2,Pc); s3=max(s3,Wc); v*=np.exp(-a_*c)*(1+1e-11); P,W=P1,W1
            if no>=0:
                Po=max(P,Xo); Wo=max(W,Po*Po); a=1-2*Wo/(1-Wo); z=grow(no,a,Po/(1-Wo)*max(Po*Po,3*Wo)*(1+1e-11),0.,bh[j]*d*v*(1+1e-11))
                if max(z,no)>Xo: ok=False; Xo=max(z,no)*(1+1e-6)
            if ok: break
        if not ok: return out,j,X,gL
        for i in range(k): c=1-wc[i]/(1-wc[i]); gL[i]*=np.exp(bl[j]*d*np.exp(-lu[i])*c)*(1-1e-11); gU[i]=gn[i]
        gL[k]=cl[j]*d*(1-1e-11); gU[k]=U0
        for i in range(k+1): n[i]=nn[i]
        if no>=0: no=max(z,0.); s1=max(s1,Xo); o1=max(o1,Xo); s2=max(s2,Po); s3=max(s3,Wo); o2=max(o2,Po); o3=max(o3,Wo)
        out[j,0],out[j,1],out[j,2],out[j,3],out[j,4],out[j,5]=s1,s2,s3,o1,o2,o3
    return out,J,n,gL
FN=('q','x','g','k','p','z','q0'); SGN=np.array([1,1,1,1,-1,-1,1])
def b_values(c,z):
    """linear functionals of the Chebyshev coefficients in eta (last axis): value at b, integral over [0,b], derivative at b, value at 0"""
    n=np.arange(c['q'].shape[-1]); I=np.where(n%2==0,2./(1-n*n+(n==1)),0.)*B0/2; nz=np.arange(c['H'].shape[-1]); return dict(q=c['q'].sum(-1),x=c['q']@I,g=c['g'].sum(-1),k=c['k'].sum(-1),p=c['p'].sum(-1),z=c['H']@(nz*nz*2/B0),q0=c['q']@((-1.)**n))
class EdgeA:
    """edge functions of stage A on the phase grid of spacing he=2pi/(P mm); values for every power of A"""
    def __init__(s,f,res,cor,mm):
        d=np.load(f); R=json.load(open(res)); s.mu,s.nu,s.P,s.A1=float(d['mu']),float(d['nu']),int(d['P']),float(d['A1']); s.mm=mm; s.g=s.P*mm; s.he=2*np.pi/s.g; LS=2*np.pi/s.P; T=np.polynomial.chebyshev.chebvander(2*np.arange(mm)/mm-1,40); s.tab={}; s.rem={}; F=[b_values({k:d[k+str(i)] for k in 'qHpgk'},0) for i in range(s.P)]; D=np.polynomial.chebyshev.chebder
        for k in FN:
            s.tab[k]=np.concatenate([F[i][k]@T[:,:F[i][k].shape[1]].T for i in range(s.P)],1); r=[]                                # (m, phase)
            for i in range(s.P):
                c=F[i][k]; m=np.arange(len(c))[:,None]*s.nu; d1=lambda a:np.concatenate([D(a,axis=1)*2/LS,0*a[:,:1]],1); L=lambda a:m*a+d1(a); ab=lambda a:abs(a).sum(1); r.append(ab(L(L(c)))+ab(d1(d1(c)))+2*ab(L(d1(c))))
            s.rem[k]=np.array(r).T*s.he**2/8*(1+1e-9); s.rem[k]=s.rem[k][:,np.arange(s.g)//mm]                                    # (m, phase cell)
        s.err=np.array([[R[str(i)][k] for k in ('e_p','e_g','e_k')] for i in range(s.P)]).max(0); J=json.load(open(cor))['delta']; s.del_=[J[k] for k in('q','p','Z','lng','k')]
    def cells(s,j0,A):
        """S0 in [j0,j0+1]he, time nodes i he (i=0..N) with amplitudes A[i]; hull over every cell [S0]x[t_i,t_i+1]"""
        N=len(A)-1; ig=j0+np.arange(N+2); sg=(-1.)**(ig//s.g); out={}
        for k in FN:
            t=s.tab[k][:,ig%s.g]*(sg if k in 'pz' else 1.); pw=(np.asarray(A)[None,:]/s.A1)**np.arange(len(t))[:,None]; a=(pw*t[:,:N+1]).sum(0); b=(pw*t[:,1:]).sum(0); V=np.array([a[:-1],a[1:],b[:-1],b[1:]]); pm=np.maximum(abs(pw[:,:-1]),abs(pw[:,1:])); r=(pm*np.maximum(s.rem[k][:,ig[:N]%s.g],s.rem[k][:,ig[1:N+1]%s.g])).sum(0)+1e-13+1e-12*abs(V).max(0); out[k]=(V.min(0)-r,V.max(0)+r)
        return out
    def cells0(s,j0,N,rad):
        """as cells, but the hull over all amplitudes |A|<=rad at every time"""
        ig=j0+np.arange(N+2); sg=(-1.)**(ig//s.g); out={}
        for k in FN:
            t=s.tab[k][:,ig%s.g]*(sg if k in 'pz' else 1.); a=t[0]; pw=(rad/s.A1)**np.arange(len(t))[:,None]; b=(pw[1:]*abs(t[1:])).sum(0); r=np.maximum(b[:N],np.maximum(b[1:N+1],b[2:N+2]))+(pw*np.maximum(s.rem[k][:,ig[:N]%s.g],s.rem[k][:,ig[1:N+1]%s.g])).sum(0)+1e-13+1e-12*abs(a).max(); V=np.array([a[:N],a[1:N+1],a[2:N+2]]); out[k]=(V.min(0)-r,V.max(0)+r)
        return out
class EdgeN:
    def __init__(s,f,res): s.f=f; s.pid=None; s.box=np.load(f)['box']; s.R=json.load(open(res)); s.c={}
    def cells(s,ib,lo,hi,tn):
        """S0 in 2pi[lo,hi], time nodes tn inside box ib"""
        if s.pid!=os.getpid(): s.pid=os.getpid(); s.z=np.load(s.f); s.c={}                                                   # every process needs its own file handle
        if ib not in s.c: s.c={ib:b_values({k:s.z['%s_%d'%(k,ib)] for k in 'qHpgk'},0)}
        a,b,t0,t1=s.box[ib][:4]; assert a-1e-12<=lo<hi<=b+1e-12 and tn[0]>=t0-1e-9 and tn[-1]<=t1+1e-9; C=np.polynomial.chebyshev; ws=2*(np.array([lo,hi])-a)/(b-a)-1; wt=np.clip(2*(np.asarray(tn)-t0)/(t1-t0)-1,-1,1); LS=2*np.pi*(b-a); ds=2*np.pi*(hi-lo); dt=np.diff(tn).max(); out={}
        for k in FN: c=s.c[ib][k]; V=C.chebvander(wt,c.shape[0]-1)@c @ C.chebvander(ws,c.shape[1]-1).T; r=dt**2/8*abs(C.chebder(c,2,axis=0)).sum()*(2/(t1-t0))**2+ds**2/8*abs(C.chebder(c,2,axis=1)).sum()*(2/LS)**2+1e-13+1e-12*abs(c).sum(); out[k]=(np.minimum(V[:-1],V[1:]).min(1)-r,np.maximum(V[:-1],V[1:]).max(1)+r)
        return out,[s.R[str(ib)][k] for k in('e_p','e_g','e_k')]
def edges(f,tb,err,dl,ds):
    """bounds of beta,chi,|Psi|,n,w of the exact solution at the edge; tb: radii (x,p,ln g,k,q,z,q0) per cell; err: e_p,e_g(relative),e_k; dl: q,p,z,ln g,k"""
    Dx,Dp,Dl,Dk,Wq,Wz,W0=np.asarray(tb).T; w=lambda k,r:(f[k][0]-r,f[k][1]+r); pos=lambda v:(np.maximum(v[0],1e-300),v[1]); x=pos(w('x',Dx+B0*dl[0])); q=pos(w('q',Wq+dl[0])); B=pos(w('q0',W0+dl[0])); k=pos(w('k',Dk+err[2]+dl[4])); lg=Dl+dl[3]+1.0001*err[1]; g=(f['g'][0]*np.exp(-lg),f['g'][1]*np.exp(lg)); p=w('p',Dp+err[0]+dl[1]); z=w('z',Wz+dl[2]); ab=lambda v:np.maximum(abs(v[0]),abs(v[1])); assert (x[0]>.05).all() and (q[0]>.05).all() and (g[0]>.9).all()
    wh=2*x[1]*k[1]/g[0]; wl=2*x[0]*k[0]/g[1]; gb=(g[0]*(1-wh),g[1]*(1-wl)); u,l=INFL*UP,DN/INFL; return ds*UP,B[0]*gb[0]/x[1]*l,B[1]*gb[1]/x[0]*u,(B0-1)*q[0]/x[1]*l,(B0-1)*q[1]/x[0]*u,x[1]*ab(p)*u+1e-6,x[1]*ab(z)/q[0]*u+1e-6,wh*u+1e-6,np.maximum(wl*l-1e-6,0)
G={}; GAPS=[1.]*3+[.25]*4+[.05]*60+[.02]*80+[.01]*80+[.005]*60
def startup(k):
    """start at phase cell k, na+1 half echoes, edge data of the unstable manifold with arbitrary amplitudes |A|<=A1/lam, exterior data n<=nu0 on l>=0"""
    E,na=G['A'],G['na']; N=(na+1)*E.g; tb=np.repeat(G['tb'],E.mm//G['m'],0)[(k+np.arange(N))%E.g]; gaps=np.array(GAPS); o,j,n,gL=run(*edges(E.cells0(k,N,E.A1*np.exp(-2*np.pi*E.nu)*(1+1e-9)),tb,E.err,E.del_,np.full(N,E.he*E.mu)),gaps,np.full(len(gaps)+1,G['nu0']),na*E.g); return k,j==N,o[:,:3].max(0),o[na*E.g:,3:].max(0)
def orbit(a):
    v,i=a; E,na=G['A'],G['na']; r=E.mm//G['m']; j0=v['k']*r+i; N=(na+1)*E.g; sg=v['sg']; A=sg*E.A1*np.exp(E.nu*E.he*(np.arange(N+1)-N)); ed=v['ed']; nA=G['m']*E.P; tp=np.repeat(np.concatenate([G['tb'][(v['k']+np.arange(na*nA))%nA],ed[:nA,3:]]),r,0); assert (ed[:nA,2]==-1).all() and (ed[nA:,2]>=0).all()
    c=[edges(E.cells(j0,A),tp,E.err,E.del_,np.full(N,E.he*E.mu))]; e2=ed[nA:]; lo,hi=v['lo']+(v['hi']-v['lo'])*np.array([i,i+1])/r; R=G['N']
    for ib in v['boxes']:
        q=e2[e2[:,2]==ib]; rt=max(1,int(np.ceil((q[0,1]-q[0,0])/E.he-1e-6))); tn=np.concatenate([[q[0,0]]]+[a_+(b_-a_)*np.arange(1,rt+1)/rt for a_,b_ in q[:,:2]]); f,er=R.cells(int(ib),lo,hi,tn); c.append(edges(f,np.repeat(q[:,3:],rt,0),er,E.del_,np.diff(tn)*E.mu))
    c=[np.concatenate(z) for z in zip(*c)]; o,j,n,gL=run(*c,np.zeros(0),np.array([-1.]),na*E.g); return v['k'],v['i'],i,j==len(c[0]),o[:,:3].max(0),o[na*E.g:,3:].max(0),float(max(n[:j].max(),G['nu'])),float(gL[:j].sum())
if __name__=='__main__':
    a=sys.argv; t0=time.time(); d=np.load(a[5]); mm=64; m=len(d['tb'])//16; G.update(A=EdgeA(a[2],a[3],a[4],mm),tb=d['tb'],m=m); assert mm%m==0
    if a[1]=='startup':
        nu0,nu,na,npr=float(a[7]),float(a[8]),int(a[9]),int(a[10]); G.update(nu0=nu0,na=na); assert nu*nu<=1/6
        with Pool(npr) as p: R=p.map(startup,range(16*mm),chunksize=8)
        assert all(r[1] for r in R),[r[0] for r in R if not r[1]][:9]; mx=np.max([r[2] for r in R],0); o=np.max([r[3] for r in R],0); ok=bool(o[0]<=nu and o[1]<=nu and o[2]<=nu*nu)
        print('edge data with |A|<=A1/lam, all %d start phases, exterior data r|h_r|<=%.3f: at all times r|h_r|<=%.4f, |Psi|<=%.4f, 2m/r<=%.4f; rays older than %d half echoes: %.4f, %.4f, %.4f  (nu=%.3f, nu^2=%.4f) %s  %.0fs'%(16*mm,nu0,*np.maximum(mx,[nu,nu,nu*nu]),na,*o,nu,nu*nu,'OK' if ok else 'FAILS',time.time()-t0)); json.dump(dict(ok=ok,nu0=nu0,nu=nu,ages=na,sup=mx.tolist(),old=o.tolist()),open(a[6],'w'))
    else:
        nu,na,npr=float(a[10]),int(a[11]),int(a[12]); res=pickle.load(open(a[8],'rb'))['res']; assert nu*nu<=1/6 and all(v['ok'] for v in res) and len(res)==16*m and all(abs(v['lo']-v['k']/(16*m))+abs(v['hi']-(v['k']+1)/(16*m))<1e-12 for v in res); G.update(nu=nu,na=na,N=EdgeN(a[6],a[7]))
        with Pool(npr) as p: R=p.map(orbit,[(v,i) for v in res for i in range(mm//m)],chunksize=2)
        assert all(r[3] for r in R),[r[:3] for r in R if not r[3]][:9]; mx=np.max([r[4] for r in R],0); o=np.max([r[5] for r in R],0); ok=bool(o[0]<=nu and o[1]<=nu and o[2]<=nu*nu); en={}
        for r in R: en['%d,%d'%r[:2]]=max(en.get('%d,%d'%r[:2],0),r[6])
        print('%d orbit cells: r|h_r|<=%.4f, |Psi|<=%.4f, 2m/r<=%.4f outside label b at all times; rays older than %d half echoes: %.4f, %.4f, %.4f (nu=%.3f) %s; at the end r|h_r|<=%.4f   %.0fs'%(len(R),*np.maximum(mx,[nu,nu,nu*nu]),na,*o,nu,'OK' if ok else 'FAILS',max(en.values()),time.time()-t0)); json.dump(dict(ok=ok,nu=nu,ages=na,sup=mx.tolist(),old=o.tolist(),end=en),open(a[9],'w'))
