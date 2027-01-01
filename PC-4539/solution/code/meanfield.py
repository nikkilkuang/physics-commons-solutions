"""Mean-field version of the biased scalar model (solution.md, Section 5.8): the Eshelby kernel is replaced by uncorrelated random kicks.
 Event at j: sigma_j -> sigma_j - d, d=(z+|sigma_j|-1)sgn sigma_j (complete local drop); every other site i receives d*xi_i/sqrt(N), xi_i ~ N(0,J2), J2 = Sum_{m!=0}<(G_m)^2> of the lattice kernel.
 N -> infinity: every site is an independent diffusion with D = (J2/2) * (rate of Sum d^2 per site).  Saddle point (stationary):
   e(rho) = T(psi/r0+1) = max_{D>0} min_{lam>=0} [ top eigenvalue of A + 2 lam D/J2 ],  A = D d^2/ds^2 - w(sigma) + rho^{-1} R(sigma) P_lam,
   R = r/r0, w = T(R-1), s = ln T + ln rho, (P_lam f)(sigma) = Int_{y<1} dy e^{-(1-y)} e^{-lam(sigma-y)^2} f(y) for sigma>0 (f even).   T=inf: w=1-(1-|sigma|)_+^{3/2}, R=1.
 Transition: e=0.  Localised limit D -> 0: sigma=eps*y, D=1.5 eps^3: [d^2/dy^2-|y|+b Int dy' e^{-kap(y-y')^2} f(y')], b=(2/3)e^{-1}/rho; critical when min_kap[E(kap,b)+2 kap/J2]=0.
 Spectral elements (Gauss-Lobatto), dense eigenproblem.   usage: meanfield.py nproc T [T ...]  (inf allowed) -> data/meanfield.json;  meanfield.py print -> table of the stored rows;  meanfield.py profile -> data/meanfield_profile.json (e_D at the transition, for figure 5);  without arguments only the localised limit"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.linalg import eig
from numpy.polynomial import legendre as Le
P=14
def gll(n):
    c=np.zeros(n+1); c[n]=1; x=np.concatenate([[-1],np.sort(Le.legroots(Le.legder(c)).real),[1]]); w=2/(n*(n+1)*Le.legval(x,c)**2)
    B=np.array([[Le.legval(x[i],np.eye(n+1)[k]) for k in range(n+1)] for i in range(n+1)]); dB=np.array([[Le.legval(x[i],Le.legder(np.eye(n+1)[k])) for k in range(n+1)] for i in range(n+1)]); return x,w,dB@np.linalg.inv(B)
XG,WG,DG=gll(P)
def mesh(edges):
    """nodes, weights, stiffness; wl = weights counting only elements left of sigma=1 (for the factor 1{y<1})"""
    n=P*(len(edges)-1)+1; x=np.zeros(n); w=np.zeros(n); wl=np.zeros(n); A=np.zeros((n,n))
    for e in range(len(edges)-1):
        a,b=edges[e],edges[e+1]; h=(b-a)/2; I=np.arange(e*P,e*P+P+1); x[I]=a+h*(XG+1); w[I]+=h*WG; A[np.ix_(I,I)]+=DG.T@(WG[:,None]*DG)/h
        if b<=1+1e-12: wl[I]+=h*WG
    return x,w,wl,A
def edges(D,S=None):
    eps=(D/1.5)**(1/3); g=[0.]; q=eps
    while q<.35: g.append(q); q*=2
    g+= [.35,.7,1.] if eps<.35 else [.5,1.]; S=1+max(3.,14*np.sqrt(D)) if S is None else S
    q=.5*max(.3,min(1.,np.sqrt(D))); y=1.
    while y<S: y+=q; g.append(y); q*=1.6
    return np.array(g)
class Op:
    def __init__(s,D,T,S=None):
        s.D=D; s.T=T; s.x,s.w,s.wl,A=mesh(edges(D,S)); v=1-np.clip(1-s.x,0,None)**1.5
        s.pot=v if T is None else T*np.expm1(v/T); s.R=np.ones_like(v) if T is None else np.exp(v/T); s.S=-D*A/s.w[:,None]-np.diag(s.pot)
    def gain(s,lam):
        x=s.x[:,None]; u=s.x[None]; return s.R[:,None]*(np.exp(-np.clip(1-u,0,None)-lam*(x-u)**2)*s.wl+np.exp(-(1+u)-lam*(x+u)**2)*s.w)
    def top(s,rho,lam,vec=False):
        M=s.S+s.gain(lam)/rho; d,l,r=eig(M,left=True) if vec else (np.linalg.eigvals(M),None,None); i=np.argmax(d.real)
        if not vec: return d[i].real
        l=l[:,i].real; r=r[:,i].real; n=l@r; g=s.gain(lam)/rho; k=l@g@r/n; x=s.x[:,None]; u=s.x[None]
        g2=s.R[:,None]*(np.exp(-np.clip(1-u,0,None)-lam*(x-u)**2)*(x-u)**2*s.wl+np.exp(-(1+u)-lam*(x+u)**2)*(x+u)**2*s.w)/rho; d2=l@g2@r/n; P0=l*r/n; return d[i].real,k,d2,P0      # eigenvalue, T k/r0, rate of Sum d^2, tilted density (nodes)
def phi(rho,D,T,J2):
    """min over lam>=0 of top eigenvalue + 2 lam D/J2"""
    o=Op(D,T); f=lambda q: o.top(rho,np.exp(q))+2*np.exp(q)*D/J2; f0=o.top(rho,0.0); d=o.top(rho,0.0,True)
    if 2*D/J2-d[2]>=0: return f0,0.0,o                                    # more noise than the events produce at lam=0: supplied at no cost by rare large z
    m=minimize_scalar(f,bounds=(np.log(1e-4),np.log(50/min(1,D**(2/3)))),method='bounded',options=dict(xatol=1e-5)); return (m.fun,np.exp(m.x),o) if m.fun<f0 else (f0,0.0,o)
def emax(rho,T,J2,lo=1e-4,hi=None):
    hi=hi or (3. if T is None or T>.6 else 3*T*np.expm1(min(1/T,30))); L=np.linspace(np.log(lo),np.log(hi),25); v=[phi(rho,np.exp(l),T,J2)[0] for l in L]; i=int(np.argmax(v)); a,b=L[max(0,i-1)],L[min(len(L)-1,i+1)]
    m=minimize_scalar(lambda l:-phi(rho,np.exp(l),T,J2)[0],bounds=(a,b),method='bounded',options=dict(xatol=1e-4)); return -m.fun,np.exp(m.x),list(zip(np.exp(L),v))
def rhostar(T,J2,a,b):
    f=lambda q: emax(np.exp(q),T,J2)[0]; return np.exp(brentq(f,a,b,xtol=1e-6))
LOCED=np.array([0,1,2,3,4,5,6,8,10,13,17,22,30,40.])                       # the localised eigenfunction decays like exp(-kappa y^2)/y only, so the range must be long
def loc(J2):
    """localised limit: rho_loc = (2/3)e^{-1}/b_loc"""
    x,w,wl,A=mesh(LOCED); S=-A/w[:,None]-np.diag(x); X=x[:,None]; U=x[None]
    def E(kap,b): return np.linalg.eigvals(S+b*(np.exp(-kap*(X-U)**2)+np.exp(-kap*(X+U)**2))*w).real.max()
    def F(b): m=minimize_scalar(lambda k:E(k,b)+2*k/J2,bounds=(0,60),method='bounded',options=dict(xatol=1e-7)); return m.fun,m.x
    b=brentq(lambda b:F(b)[0],.02,5,xtol=1e-10); return (2/3)*np.exp(-1)/b,b,F(b)[1]
def loc_slope(J2):
    """small-D expansion at rho=rho_loc: e_D/(1.5 eps) = 0 + eps (S0+S1/T), eps=(D/1.5)^{1/3}  (first-order perturbation theory; kappa and D are stationary)
    w=1.5x+(9/(8T)-3/8)x^2, R=1+1.5x/T, e^{-z}=e^{-1}(1+y) with y=post-event stress*sgn(pre-event stress)"""
    r,b,kap=loc(J2); x,w,wl,A=mesh(LOCED); X=x[:,None]; U=x[None]; Gp=np.exp(-kap*(X-U)**2)*w; Gm=np.exp(-kap*(X+U)**2)*w
    M=-A/w[:,None]-np.diag(x)+b*(Gp+Gm); d,l,rv=eig(M,left=True); i=np.argmax(d.real); l=l[:,i].real; rv=rv[:,i].real; n=l@rv; av=lambda O:l@O@rv/n
    x2=av(np.diag(x**2)); y1=b*av((Gp-Gm)*x); xe=b*av((Gp+Gm)*X); ev=b*av(Gp+Gm); return dict(S0=.25*x2+y1,S1=-.75*x2+1.5*xe,x=av(np.diag(x)),x2=x2,events=ev,eig=d[i].real)
def psi_low(s,T,J2,D):
    """min over lam of psi_D(s) in units of 1/tau0 (for low T and any sign of s); returns psi, lam, k, o"""
    o=Op(D,None); v=1-np.clip(1-o.x,0,None)**1.5; r=np.exp((v-1)/T); A=o.S+np.diag(o.pot); x=o.x[:,None]; u=o.x[None]
    def top(lam,vec=False):
        g=np.exp(-s)*r[:,None]*(np.exp(-np.clip(1-u,0,None)-lam*(x-u)**2)*o.wl+np.exp(-(1+u)-lam*(x+u)**2)*o.w); M=A-np.diag(r)+g
        if not vec: return np.linalg.eigvals(M).real.max()
        d,l,q=eig(M,left=True); i=np.argmax(d.real); l=l[:,i].real; q=q[:,i].real; n=l@q
        g2=np.exp(-s)*r[:,None]*(np.exp(-np.clip(1-u,0,None)-lam*(x-u)**2)*(x-u)**2*o.wl+np.exp(-(1+u)-lam*(x+u)**2)*(x+u)**2*o.w); return d[i].real,l@g@q/n,l@g2@q/n,l*q/n
    e0,k0,q0,P0=top(0.,True)
    if 2*D/J2>=q0: return e0,0.,k0,q0,P0,o
    m=minimize_scalar(lambda q:top(np.exp(q))+2*np.exp(q)*D/J2,bounds=(np.log(1e-9),np.log(50.)),method='bounded',options=dict(xatol=1e-6)); lam=np.exp(m.x); e,k,q,P1=top(lam,True); return e+2*lam*D/J2,lam,k,q,P1,o
def k0(T,J2):
    """unbiased steady state (s=0, lam=0): root of 2D/J2 = rate of Sum d^2; returns D, k(0)/r0.  Range |sigma| <= 14, because the release law has the tail e^{-|y|} (a range of 4 gives k(0) too small by 10 % at T = 0.05)"""
    def f(l,full=False):
        D=np.exp(l); o=Op(D,None,14.); v=1-np.clip(1-o.x,0,None)**1.5; r=np.exp((v-1)/T); x=o.x[:,None]; u=o.x[None]; M=o.S+np.diag(o.pot)-np.diag(r)+r[:,None]*(np.exp(-np.clip(1-u,0,None))*o.wl+np.exp(-(1+u))*o.w)
        d,l_,_=eig(M,left=True); q=l_[:,np.argmax(d.real)].real; q=q/q.sum(); return (D,(q*r).sum()*np.exp(1/T)) if full else np.log((q*r*(1+o.x**2)).sum()*J2/2/D)
    L=np.linspace(np.log(1e-6),np.log(.6),30); v=[f(l) for l in L]; j=[a for a in range(29) if v[a]>0>=v[a+1]][-1]; return f(brentq(f,L[j],L[j+1],xtol=1e-9),True)
def row(a):
    """transition at temperature T: ln rho*, s*, D*, lam*, k(s*-), k(0), depth of the barrier between D=0 and D*"""
    T,J2=a; rl=np.log(loc(J2)[0]); lo=rl+1e-3 if T is None else max(rl+1e-3,-np.log(-T*np.expm1(-1/T))+1e-6); q=np.log(rhostar(T,J2,lo,lo+.5)); em,D,tab=emax(np.exp(q),T,J2); f,lam,o=phi(np.exp(q),D,T,J2); ev,k,d2,P0=o.top(np.exp(q),lam,True)
    return dict(T=T,lnrho=q,s=q+(0 if T is None else np.log(T)),D=D,lam=lam,kT=k,u=float((P0*o.pot).sum()),ms=float((P0*o.x).sum()),k0=None if T is None else k0(T,J2)[1],barrier=min(v for d,v in tab if d<D))
if __name__=='__main__':
    import kernel,json; from multiprocessing import Pool
    psi=(np.arange(64)+.5)*(np.pi/2)/64; J2=float(np.mean([(g**2).sum()-g[0,0]**2 for g in [kernel.ob_kernel(64,p) for p in psi]])); print('J2=%.5f (J2/2=%.5f)'%(J2,J2/2))
    r,b,k=loc(J2); sl=loc_slope(J2); print('localised: rho_loc=%.6f ln=%.6f b=%.6f kappa=%.5f'%(r,np.log(r),b,k)); print('slope at the localised point:',{k:round(float(v),5) for k,v in sl.items()})
    if sys.argv[1:]==['print']:                                            # print the rows stored in data/meanfield.json
        for q in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/meanfield.json')))['rows']: print('T=%s ln rho*=%.5f s*=%.6g D*=%.4g lam*=%.4g T k/r0=%.4f k(s*-)/k(0)=%s barrier %.4f'%(q['T'],q['lnrho'],q['s'],q['D'],q['lam'],q['kT'],None if q['T'] is None else round(q['kT']/q['T']/q['k0'],3),q['barrier']))
        sys.exit()
    if sys.argv[1:]==['profile']:
        F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/'); Q=json.load(open(F+'meanfield.json')); out=[]
        for T in (None,1.0,0.3):
            q=[r for r in Q['rows'] if r['T']==T][0]; hi={None:.25,1.0:.6,.3:20.}[T]; Ds=np.geomspace(1e-6,hi,45); out.append(dict(T=T,D=Ds.tolist(),e=[float(phi(np.exp(q['lnrho']),d,T,J2)[0]) for d in Ds]))
        json.dump(out,open(F+'meanfield_profile.json','w')); sys.exit()
    Ts=[None if a=='inf' else float(a) for a in sys.argv[2:]]
    if Ts:
        with Pool(int(sys.argv[1])) as p: R=p.map(row,[(T,J2) for T in Ts],chunksize=1)
        json.dump(dict(J2=J2,rho_loc=r,b=b,kappa=k,slope={k:float(v) for k,v in sl.items()},rows=R),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/meanfield.json'),'w'),indent=1)
        for q in R: print('T=%s ln rho*=%.5f s*=%.6g D*=%.4g lam*=%.4g T k/r0=%.4f k(s*-)/k(0)=%s barrier %.4f'%(q['T'],q['lnrho'],q['s'],q['D'],q['lam'],q['kT'],None if q['T'] is None else round(q['kT']/q['T']/q['k0'],3),q['barrier']))
