"""The fold (smallest J1 at fixed energy) of the singly spinning rings, from a fit of the stored solutions in the neighbourhood of the fold.
   Phi (Omega1^2-1) = p(l,v), l=log(kappa/Omega1), v=1/Omega1^2 in [0,1], p polynomial;  S=-2 pi dPhi/dkappa and J1=-dPhi/dOmega1 follow from the same coefficients (first law).
   v=0: exact Emparan-Reall ring (Phi=(TS+Omega J)/2);  v=1: 2 f(kappa) and 2 S(Omega1-1) of the direct limit solutions.
   A fold is marked if solutions do not surround it: the nearest lines of constant Omega1 on both sides must contain solutions with smaller and with larger kappa/Omega1 (function inside).
   All numbers are computed for several polynomial degrees; the table gives the median and the half spread.  Second test: every line of constant Omega1 is left out once and predicted.
usage: foldline.py"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; from phi_net import flat_ring; from gg_entropy import sstar_d
from scipy.optimize import brentq,minimize_scalar
C=np.polynomial.chebyshev
def setrange(w0,w1):
    global W0,W1,l0,l1,DX; W0,W1=w0,w1; l0,l1=np.log(w0),np.log(w1); DX=2/(l1-l0)
setrange(.66,2.); X=lambda l:(2*l-l0-l1)/(l1-l0); DEG=((8,5),(8,6),(9,5),(9,6),(10,6),(7,6)); DV=.8
GRID={}; LIMTAGS=('LB','Y4','Y1','Y6')
def basis(l,v,nl,nv):
    l=np.atleast_1d(l); v=np.atleast_1d(v); T=C.chebvander(X(l),nl); dT=np.stack([C.chebval(X(l),C.chebder(np.eye(nl+1)[i])) if i else 0*l for i in range(nl+1)],-1)*DX; U=C.chebvander(2*v-1,nv); dU=np.stack([C.chebval(2*v-1,C.chebder(np.eye(nv+1)[i])) if i else 0*v for i in range(nv+1)],-1)*2
    m=lambda A,B:np.einsum('ni,nj->nij',A,B).reshape(len(A),-1); return m(T,U),m(dT,U),m(T,dU)
def rows3(k,O,n):
    """design rows for Phi, S, J1"""
    k,O=np.atleast_1d(k),np.atleast_1d(O); p,pl,pv=basis(np.log(k/O),1/O**2,*n); D=(O*O-1)[:,None]; k,O=k[:,None],O[:,None]; return p/D,-2*pi*pl/(k*D),(pl/O+2*pv/O**3)/D+2*O*p/D**2
def limit_data():
    out=[]
    for t in have(LIMTAGS):
        for r in [json.loads(q) for q in open(os.path.join(data,t+'.jsonl'))]:
            if r['O2']==0 and r['kerr']<8e-4 and (t=='LB' or r['kap']<1.19) and W0<r['kap']<W1: out.append((r['kap'],r['f'],r['Se']))
    out=sorted(out); return np.array([o for i,o in enumerate(out) if i==0 or o[0]-out[i-1][0]>1e-3])
def alldata():
    R,l=ring_rows(); D=np.array([(r['kap'],r['O1'],r['Phi'],r['S'],r['J1']) for t in R for r in R[t] if r['O2']==0 and t not in DS and r['kerr']<7e-4 and W0<r['kap']/r['O1']<W1]); return np.unique(D.round(10),axis=0)
def fit(D,L,n,flat=flat_ring):
    """least-squares coefficients; flat(w): exact flat solution (S,J1) with Omega1=1; L: limit solutions (may be empty)"""
    A,b=[],[]
    for a,d in zip(rows3(D[:,0],D[:,1],n),D[:,2:].T): A.append(a/d[:,None]); b.append(np.ones(len(d)))
    w=np.exp(l0+(l1-l0)*(1-np.cos(np.linspace(0,pi,30)))/2); sj=np.array([flat(x) for x in w]); p,pl,pv=basis(np.log(w),0*w,*n); ph=(w*sj[:,0]/(2*pi)+sj[:,1])/2; A+=[p/ph[:,None],-2*pi*pl/(w*sj[:,0])[:,None]]; b+=[np.ones(30)]*2
    if len(L): p,pl,pv=basis(np.log(L[:,0]),1+0*L[:,0],*n); A+=[p/(2*L[:,1])[:,None],-pi*pl/(L[:,0]*L[:,2])[:,None]]; b+=[np.ones(len(L))]*2
    A,b=np.concatenate(A),np.concatenate(b); c=np.linalg.lstsq(A,b,rcond=1e-12)[0]; return c,A@c-b
def state(c,n,k,O):
    P,S,J=[float(a[0]@c) for a in rows3(k,O,n)]; return P,S,J,P+k*S/(2*pi)+O*J
def Sst(E,J): return float(sstar_d(np.array([E-J]),np.array([J]),np.array([0.]))[0])
def at(c,n,E,w):
    """ring with energy E and kappa/Omega1=w: (kappa,Omega1,Phi,S,J1,E)"""
    key=(id(c),w)
    if key not in GRID: g=np.linspace(np.log(.02),np.log(30.),60); O=1+np.exp(g); P,S,J=[a@c for a in rows3(w*O,O,n)]; GRID[key]=g,P+w*O*S/(2*pi)+O*J
    g,e=GRID[key]; v=np.log(np.maximum(e,1e-99)/E); i=np.where(v[:-1]*v[1:]<0)[0]
    if len(i)==0: return None
    f=lambda le:np.log(max(state(c,n,w*(1+np.exp(le)),1+np.exp(le))[3],1e-99)/E); x=brentq(f,g[i[0]],g[i[0]+1],xtol=1e-11); O=1+np.exp(x); return (w*O,O)+state(c,n,w*O,O)
def fold(c,n,E):
    """smallest J1 at fixed E (first minimum met when the ring is cooled from the thin branch); None if there is none inside the range of kappa/Omega1"""
    W=np.exp(np.linspace(np.log(W0*1.03),np.log(W1*.8),40)); z=[at(c,n,E,w) for w in W]; ok=[i for i,a in enumerate(z) if a]
    if len(ok)<5: return None
    J=np.array([z[i][4] for i in ok]); m=[i for i in range(1,len(ok)-1) if J[i]<=J[i-1] and J[i]<J[i+1]]
    if not m: return None
    i=m[-1]                                                                              # the first minimum met from the hot (thin) side
    r=minimize_scalar(lambda lw:at(c,n,E,np.exp(lw))[4],bounds=(np.log(W[ok[i-1]]),np.log(W[ok[i+1]])),method='bounded',options=dict(xatol=1e-7)); return at(c,n,E,np.exp(r.x))
def inside(D,w,v):
    """is the point surrounded by solutions: on the nearest line of constant Omega1 on each side (|d log(Omega1-1)|<DV) there are solutions with smaller and with larger kappa/Omega1"""
    x=np.log(v**-.5-1); y=np.log(D[:,1]-1)-x; q=D[:,0]/D[:,1]; ok=[]
    for sg in (1,-1):
        o=[u for u in np.unique(y.round(5)) if -1e-9<=sg*u<DV and ((np.abs(y-u)<2e-5).sum()>3)]; m=np.abs(y-min(o,key=abs))<2e-5 if o else np.zeros(len(D),bool); ok.append(m.any() and (q[m]<w).any() and (q[m]>w).any())
    return all(ok)
if __name__=='__main__':
    D,L=alldata(),limit_data(); print('%d ring solutions with %.2f<kappa/Omega1<%.1f, %d limit solutions (kappa>=%.3f), 30 exact flat rings'%(len(D),W0,W1,len(L),L[:,0].min())); F={}
    for n in DEG:
        c,res=fit(D,L,n); F[n]=c; q=np.abs(res); N=len(D); a=q[:3*N].reshape(3,N); print('degrees %-8s %3d coefficients; relative residual: median %.1e, 95%% %.1e, max: Phi %.1e, S %.1e, J1 %.1e'%(n,len(c),np.median(q),np.quantile(q,.95),*a.max(1)))
    n=DEG[0]; G=[]                                                                     # leave one line of constant Omega1 out
    for o in np.unique(D[:,1].round(6)):
        m=np.abs(D[:,1]-o)<2e-6
        if m.sum()<4: continue
        c,_=fit(D[~m],L,n); p=np.array([state(c,n,*z[:2])[:3] for z in D[m]]); G.append((o,m.sum(),*np.abs(p/D[m,2:]-1).max(0)))
    print('leave-one-line-out: Omega1 (number of solutions): largest relative error of the prediction of Phi, S, J1'); [print('   %.4f (%d): %.1e %.1e %.1e'%g) for g in G]
    ES=(.01,.02,.05,.1,.2,.5,1.,2.,5.,10.,20.,50.,100.,150.,200.,300.); ok=[]                      # single minimum of J1 and of its position between the ends of the fitted range?
    for n in DEG:
        for E in ES:
            ws=np.exp(np.linspace(np.log(W0*1.03),np.log(W1*.97),45)); z=[(w,at(F[n],n,E,w)) for w in ws]; w=np.array([a[0] for a in z if a[1]]); J=np.array([a[1][4] for a in z if a[1]])
            ext=[j for j in range(1,len(J)-1) if (J[j]-J[j-1])*(J[j+1]-J[j])<0]; i=min([j for j in ext if J[j]<J[j-1]],key=lambda j:J[j],default=0)            # turning points of J1; i: the lowest interior minimum
            d=max([0.]+[float((np.maximum.accumulate(q)/q-1).max()) for q in (J[i:],J[i::-1]) if len(q)>1]); q=np.array([a[1][3]/Sst(E,a[1][4]) for a in z if a[1]]); ok.append((len(ext),n,E,d,max([w[j] for j in ext if j!=i],default=0.),i>0,q.max()/q[i]-1,w[q.argmax()]/w[i]))
    bad=[o for o in ok if o[0]!=1]
    print('J1 along 0.68<kappa/Omega1<1.94 at fixed E: exactly one minimum in %d of %d cases (degrees x energies), at least one in all: %s; in the others J1 turns down again at kappa/Omega1<=%.2f, by at most %.1e of its value; others by E (of %d fits each): %s   (check_monotone.py: plain interpolation between the lines)'%(sum(o[0]==1 for o in ok),len(ok),all(o[5] for o in ok),max([o[4] for o in bad],default=0),max([o[3] for o in bad],default=0),len(DEG),', '.join('%g: %d'%(E,sum(o[2]==E for o in bad)) for E in ES if any(o[2]==E for o in bad))))
    u=max(ok,key=lambda o:o[6]); print('largest S/S* in the same range at fixed E, compared with the fold: larger by at most %.1e (degrees %s, E=%s, at %.2f times the kappa/Omega1 of the fold)'%(u[6],u[1],u[2],u[7]))
    print('|   E   | κ | Ω₁ | J₁ | S | S/S* at the fold | half spread of S/S* |')
    for E in ES:
        z=[fold(F[n],n,E) for n in DEG]
        if any(a is None for a in z): print('| %.4g | not bracketed by the fitted range for %d of %d fits |'%(E,sum(a is None for a in z),len(DEG))); continue
        z=np.array([a+(a[3]/Sst(E,a[4]),) for a in z]); m=np.median(z,0); s=(z.max(0)-z.min(0))/2; print('| %.4g | %.3f ± %.3f | %.4f | %.5g | %.5g | %.4f | %.4f |%s'%(E,m[0],s[0],m[1],m[4],m[3],m[6],s[6],'' if inside(D,m[0]/m[1],1/m[1]**2) else '  <- NOT surrounded by solutions'))
