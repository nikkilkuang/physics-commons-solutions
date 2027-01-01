"""The fold surface (smallest J1 at fixed energy and J2) of the doubly spinning rings, from one fit of all stored rings near the fold, singly and doubly spinning.
   Phi (Omega1^2-1) = p(l,s,v),  l=log(rho/Omega1), rho=sqrt(kappa^2+Omega2^2), s=kappa/rho, v=1/Omega1^2, p polynomial;  S=-2 pi dPhi/dkappa, J1=-dPhi/dOmega1, J2=-dPhi/dOmega2 follow from the same coefficients.
   v=0: exact Pomeransky-Sen'kov rings;  v=1: limit solutions of limit_table.py (2f, 2Se, 2Je).  Range: W0<rho/Omega1<W1 and kappa/Omega1>KM.  The last condition keeps away from the corner kappa -> 0,
   Omega2/Omega1 -> 1, where already the flat family is not smooth (regular extremal rings, Omega2 >= Omega1, meet singular ones, Omega2 <= Omega1), so that no polynomial can represent it.
   Every solution is weighted with its expected error (resolution.py).  The fold is the zero of d(E,J1,J2)/d(rho,theta,v), s=cos(theta), that is met first when a ring is cooled at fixed (theta,v).
   Tests: several polynomial degrees (the table gives median and half spread), and every line of constant (Omega1,Omega2) left out once and predicted.
   Marks in the table: '*' the fold is not surrounded by stored solutions with this Omega1 (triangulation in (log kappa,Omega2)), '^' no stored solutions with this Omega1 (interpolation between the exact flat rings and Omega1<=3.5).
usage: folddbl.py"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; import ps_flat as ps, limit_table as lt; from phi_net import flat_ring; from gg_entropy import sstar_d; from scipy.optimize import brentq
C=np.polynomial.chebyshev; W0,W1,KM=.66,2.2,.3; l0,l1=np.log(W0),np.log(W1); DEG=((8,5,5,2.),(8,5,5,3.),(8,6,6,2.),(9,5,6,2.),(7,5,5,3.),(7,4,5,3.))
def cheb(x,a,b,n):
    X=(2*x-a-b)/(b-a); return C.chebvander(X,n),np.stack([C.chebval(X,C.chebder(np.eye(n+1)[i])) if i else 0*X for i in range(n+1)],-1)*2/(b-a)
def index(n): return np.array([(a,b,c) for a in range(n[0]+1) for b in range(n[1]+1) for c in range(n[2]+1) if a/n[0]+b/n[1]+c/n[2]<=n[3]+1e-9]).T
def design(k,O1,O2,n,kind=''):
    """rows for Phi, S, J1, J2;  kind='flat': Omega1=1 and v=0 (scaled flat rings);  kind='lim': f, Se, None, Je at v=1"""
    k,O1,O2=[np.atleast_1d(np.asarray(x,float)) for x in (k,O1,O2)]; rho=np.hypot(k,O2); s=k/rho; v=0*k if kind=='flat' else 1+0*k if kind=='lim' else 1/O1**2; (A,dA),(B,dB),(V,dV)=cheb(np.log(rho/O1),l0,l1,n[0]),cheb(s,0,1,n[1]),cheb(v,0,1,n[2])
    a,b,c=index(n); p,pl,pt,pv=A[:,a]*B[:,b]*V[:,c],dA[:,a]*B[:,b]*V[:,c],A[:,a]*dB[:,b]*V[:,c],A[:,a]*B[:,b]*dV[:,c]
    K,R,o,O=k[:,None],rho[:,None],O2[:,None],O1[:,None]; dk=pl*K/R**2+pt*o*o/R**3; do=pl*o/R**2-pt*K*o/R**3
    if kind=='flat': return p,-2*pi*dk,None,-do
    if kind=='lim': return p/2,-pi*dk,None,-do/2
    D=O*O-1; return p/D,-2*pi*dk/D,(pl/O+2*pv/O**3)/D+2*O*p/D**2,-do/D
def flatdata(N=30,M=20):
    """exact flat rings scaled to Omega1=1: kappa, Omega2, Phi, S, J1, J2"""
    X=[]
    for n in np.linspace(.01,.97,N)**2:
        for u in np.concatenate([[1e-6,1e-5,1e-4,8e-4],np.linspace(.004,.999,M)]):
            r=ps.ring(1.,2*np.sqrt(n)+(1+n-2*np.sqrt(n))*u,n); O=r[5]; k,o=r[4]/O,r[6]/O
            if W0<np.hypot(k,o)<W1 and k>KM and abs(1.5*(r[4]*r[1]/(2*pi)+r[5]*r[2]+r[6]*r[3])/r[0]-1)<1e-7: S,J1,J2=r[1]*O**3,r[2]*O**3,r[3]*O**3; X.append((k,o,(k*S/(2*pi)+J1+o*J2)/2,S,J1,J2))
    for w in np.exp(np.linspace(l0,l1,24)): S,J=flat_ring(w); X.append((w,0.,(w*S/(2*pi)+J)/2,S,J,0.))
    return np.array(X)
def limdata():
    return np.array([(r['kap'],O2,r['fI'],r['Se'],r['J2e']) for O2 in lt.LINES for r in lt.line(O2) if r['kerr']<2e-3 and W0<np.hypot(r['kap'],O2)<W1 and r['kap']>KM])
def data3():
    R,_=ring_rows(); D=np.array([(r['kap'],r['O1'],r['O2'],r['Phi'],r['S'],r['J1'],r['J2'],r['xi2']*min(1,r['S']**(2/3)),r['ratio']) for t in R for r in R[t] if W0<np.hypot(r['kap'],r['O2'])/r['O1']<W1 and r['kap']/r['O1']>KM]); return np.unique(D.round(10),axis=0)
def fit(D,F,L,n):
    A,b,tag=[],[],[]
    def add(M,y,err,t): A.append(M/err[:,None]); b.append(y/err); tag.append(np.full(len(y),t))
    e=3e-4+.1*D[:,7]**.75; j2=np.where(D[:,2]>0,D[:,6]*2,1.)
    for i,(M,sc) in enumerate(zip(design(D[:,0],D[:,1],D[:,2],n),(D[:,3]*np.hypot(1/3,5e-4/e),D[:,4],D[:,5],j2))): add(M,D[:,3+i],sc*e,i)
    q=design(F[:,0],1+0*F[:,0],F[:,1],n,'flat'); add(q[0],F[:,2],3e-4*F[:,2],10); add(q[1],F[:,3],3e-4*F[:,3],11); add(q[3],F[:,5],np.where(F[:,1]>0,6e-4*F[:,5],1.),13)
    q=design(L[:,0],1+0*L[:,0],L[:,1],n,'lim'); add(q[0],L[:,2],2e-3*L[:,2],20); add(q[1],L[:,3],4e-3*L[:,3],21); add(q[3],L[:,4],np.where(L[:,1]>0,1e-2*L[:,4],1.),23)
    A,b,tag=map(np.concatenate,(A,b,tag)); g=index(n).sum(0); c=np.linalg.lstsq(np.r_[A,np.diag(2.**g/.5)],np.r_[b,0*g],rcond=1e-13)[0]; return c,A@c-b,tag       # weak prior |c_abc| < 0.5/2^(a+b+c) against wiggles where there are no data
def state(c,n,k,O1,O2):
    """Phi,S,J1,J2,E of the fit"""
    P,S,J1,J2=[a@c for a in design(k,O1,O2,n)]; return np.array([P,S,J1,J2,P+np.asarray(k)*S/(2*pi)+O1*J1+O2*J2])
def par(w,th,v): O=v**-.5; return w*O*np.cos(th),O,w*O*np.sin(th)
def det(c,n,w,th,v,h=2e-4):
    """d(E,J1,J2)/d(log w,theta,v) at an array w (theta=0: d(E,J1)/d(log w,v) dJ2/dtheta)"""
    w=np.atleast_1d(w); f=lambda w,th,v:(lambda q:np.array([q[4],q[2],q[3]*np.sign(th)]))(state(c,n,*[x*np.ones(len(w)) for x in par(w,abs(th),v)])).T
    a,b=(f(w*(1+h),th,v)-f(w*(1-h),th,v))/h,(f(w,th,v+h/3)-f(w,th,v-h/3))/h
    if th==0: return (a[:,0]*b[:,1]-a[:,1]*b[:,0])*f(w,h,v)[:,2]/h
    return np.linalg.det(np.stack([a,(f(w,th+h,v)-f(w,th-h,v))/(2*h),b],1))
def fold(c,n,th,v,wmax=1.5):
    g=np.exp(np.linspace(np.log(wmax),np.log(max(W0*1.02,KM*1.02/np.cos(th))),40)); d=det(c,n,g,th,v); i=np.where(d[1:]*d[:-1]<0)[0]
    return brentq(lambda w:det(c,n,w,th,v)[0],g[i[0]+1],g[i[0]],xtol=1e-9) if len(i) else None
def inside(D,k,O1,O2):
    """'' if (kappa,Omega2) lies in the triangulated region of the stored solutions with this Omega1, '*' if outside, '^' if there are no such solutions"""
    from scipy.spatial import Delaunay
    m=np.abs(np.log((D[:,1]-1)/(O1-1)))<.02; q=np.c_[np.log(D[m,0]),D[m,2]]
    if m.sum()<6 or np.ptp(q[:,1])<.1: return '^'
    return '' if Delaunay(q).find_simplex(np.array([[np.log(k),O2]]))[0]>=0 else '*'
def ratio(z): return float(z[1])/float(sstar_d(np.array([z[4]-z[2]-z[3]]),np.array([z[2]]),np.array([z[3]]))[0])
def trace(c,n,w0,th0,v0,f=1.04):
    """kappa/Omega1, J1 and S/S* along the family with fixed (E,J2) through the fold (w0,th0,v0), parametrised by kappa/Omega1 (which falls monotonically from thin to fat rings), as long as it stays in the fitted range"""
    st=lambda k,x:state(c,n,k*x[1]**-.5,x[1]**-.5,x[0]*x[1]**-.5)[:,0]; k0,x0=w0*np.cos(th0),np.array([w0*np.sin(th0),v0]); q0=st(k0,x0); out=[(k0,q0[2],ratio(q0),*x0)]
    for g in (f,1/f):
        k,x,L=k0,x0.copy(),[]
        for _ in range(45):
            k*=g; ok=False
            for _ in range(15):                                                         # Newton for (Omega2/Omega1,v)
                F=lambda x:(lambda q:np.array([q[4]/q0[4]-1,q[3]/q0[3]-1]))(st(k,x)); y=F(x); h=1e-5; M=np.stack([(F(x+h*e)-F(x-h*e))/(2*h) for e in np.eye(2)],1); d=np.linalg.solve(M,-y); x=x+np.clip(d,-.1,.1)
                if not(1e-3<x[0]<3 and 1e-3<x[1]<.999): break
                if np.abs(d).max()<1e-9: ok=True; break
            if not ok or k<1.1*KM or not 1.1*W0<np.hypot(k,x[0])<W1/1.1: break                    # not up to the edge of the fitted range
            q=st(k,x); L.append((k,q[2],ratio(q),*x))
        out=(L[::-1]+out) if g<1 else out+L
    return np.array(out)
if __name__=='__main__':
    D,F,L=data3(),flatdata(),limdata(); print('%d rings (%d with Omega2>0), %d exact flat rings, %d limit solutions; %.2f<rho/Omega1<%.1f, kappa/Omega1>%.2f'%(len(D),(D[:,2]>0).sum(),len(F),len(L),W0,W1,KM)); FF={}
    for n in DEG:
        c,r,tag=fit(D,F,L,n); FF[n]=c; p=np.array([state(c,n,*z[:3])[:4,0] for z in D]); g=D[:,7]<1e-3; q=np.abs(p[:,:3]/D[:,3:6]-1); j=np.where(D[:,2]>0,np.abs(p[:,3]/np.where(D[:,2]>0,D[:,6],1)-1),0.); print('degrees %-14s %d coefficients; relative residuals (median, max) for the %d solutions with z<1e-3: Phi %.0e, %.0e; S %.0e, %.0e; J1 %.0e, %.0e; J2 %.0e, %.0e;  all: S %.0e, %.0e'%(n,len(c),g.sum(),*sum([(np.median(x[g]),x[g].max()) for x in (*q.T,j)],()),np.median(q[:,1]),q[:,1].max()))
    n=DEG[0]; print('leave-one-line-out: (Omega1,Omega2) (solutions): largest relative error of the prediction of Phi, S, J1, S/S*'); key=np.round(D[:,1:3],4)
    for o in np.unique(key,axis=0):
        m=(np.abs(key-o)<1e-9).all(1)
        if m.sum()<5 or o[1]==0: continue
        c,_,_=fit(D[~m],F,L,n); p=np.array([state(c,n,*z[:3])[:,0] for z in D[m]]); print('   (%.3f,%.2f) (%d): %.0e %.0e %.0e %.0e'%(*o,m.sum(),*np.abs(p[:,:3]/D[m,3:6]-1).max(0),max(abs(ratio(z)/r-1) for z,r in zip(p,D[m,8]))))
    SS=(1.,.95,.9,.8,.7,.6,.5,.4); print('S/S* at the fold; rows Omega1, columns s=kappa/sqrt(kappa^2+Omega2^2); in brackets E and Omega2; ~ : spread of the fits > 0.01 or not all fits have a fold'); print('| Ω₁ | '+' | '.join('%.2f'%s for s in SS)+' |')
    for O1 in (10.,4.,2.8,2.,1.7,1.4,1.2,1.1,1.07,1.05,1.03):
        o=[]
        for s in SS:
            z=[]
            for n,c in FF.items():
                w=fold(c,n,np.arccos(s),1/O1**2)
                if w: k,O,o2=par(w,np.arccos(s),1/O1**2); q=state(c,n,k,O,o2)[:,0]; z.append((ratio(q),q[4],o2,q[3]/q[2],k))
            if not z: o.append('–'); continue
            z=np.array(z); m=np.median(z,0); o.append('%s%.3f±%.3f%s [%.3g, %.2f]'%('' if len(z)==len(FF) and np.ptp(z[:,0])<.02 else '~',m[0],np.ptp(z[:,0])/2,inside(D,m[4],O1,m[2]),m[1],m[2]))
        print('| %.2f | '%O1+' | '.join(o)+' |',flush=True)
    # single minimum of J1 at fixed (E,J2)?  Only the part of each family next to the fold that is supported by solutions: every point needs a stored solution (or an exact flat ring, v=0, or a limit string, v=1) nearby
    sc=np.array([.2,.1,.2]); pts=np.concatenate([np.c_[np.log(D[:,0]/D[:,1]),1/D[:,1]**2,D[:,2]/D[:,1]],np.c_[np.log(F[:,0]),0*F[:,0],F[:,1]],np.c_[np.log(L[:,0]),1+0*L[:,0],L[:,1]]])/sc; from scipy.spatial import cKDTree; tree=cKDTree(pts)
    near=lambda z:tree.query(np.c_[np.log(z[:,0]),z[:,4],z[:,3]]/sc)[0]<1.2
    k=[0,0]; bad=[]; up=[]; c,n=FF[DEG[0]],DEG[0]; rg=[]; ext=[]
    for O1 in (10.,4.,2.8,2.,1.7,1.4,1.2,1.1,1.07,1.05,1.03):
        for s in SS[1:]:
            w=fold(c,n,np.arccos(s),1/O1**2)
            if not w: continue
            z=trace(c,n,w,np.arccos(s),1/O1**2); k0=w*s; i0=int(np.abs(z[:,0]-k0).argmin()); ok=near(z); a=i0
            while a>0 and ok[a-1]: a-=1
            b=i0
            while b<len(z)-1 and ok[b+1]: b+=1
            if not ok[i0]: continue
            z=z[a:b+1]; i=z[:,2].argmax(); up.append((z[i,2]/z[i0-a,2]-1,O1,s,z[i,0]/k0)); l=z[:i0-a+1]; h=z[i0-a:]; J=h[0,1]; mono=(np.diff(l[:,1])<2e-4*J).all() and (np.diff(h[:,1])>-2e-4*J).all(); k[0]+=mono; k[1]+=1; rg.append((len(l)-1,len(h)-1)); ext.append((z[0,0]/k0,z[-1,0]/k0))
            drop=max((np.maximum.accumulate(y)-y).max() for y in (l[::-1,1],h[:,1]))/J; bad+=[] if mono else [(O1,s,'%.2f-%.2f-%.2f'%(z[0,0],k0,z[-1,0]),'%.1e'%drop,'%.1e'%(z[:,1].min()/J-1))]
    rg,ext=np.array(rg),np.array(ext); print('J1 along the family at fixed (E,J2), from the fold to hotter and to colder rings within the supported range, increases monotonically (steps down < 2e-4) in %d of %d cases (steps of 4%% in kappa/Omega1: %d in total on the cold side, %d on the hot side; the range reaches from %.2f (median; %.2f..%.2f) to %.2f (median) times the value at the fold); others (Omega1, s, coldest - fold - hottest kappa/Omega1, largest relative drop of J1, smallest J1/J1(fold)-1): %s'%(*k,*rg.sum(0),np.median(ext[:,0]),ext[:,0].min(),ext[:,0].max(),np.median(ext[:,1]),bad))
    u=max(up); print('largest S/S* on these families, compared with the fold: larger by at most %.1e (Omega1=%s, s=%s, at %.2f times the kappa/Omega1 of the fold)'%u)
