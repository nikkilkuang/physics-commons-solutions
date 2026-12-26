"""STEP D (rigorous).  Spectrum of the half-echo map S_B on X_D from the finite rank operator S_a of evolve.py, |(S_B-S_a)f|<=eps|f|.
S_a=iota S pi, pi f=(f_0..f_{Nc-1}) (f=sum f_n e_n), iota v=sum v_k e_k:  |iota v|<=|v|_1, |pi f|_2<=sqrt2 |f|, S_c=first Nc rows of S,
   (z-S_a)^{-1}=1/z+(1/z) iota S (z-S_c)^{-1} pi,   |iota M pi| <= sqrt2 sum_i |row_i(M)|_2 =: N(M).
(1) sup of the resolvent norm on |z|=r (adaptive cover by discs around nodes z_j, float64 inverses verified a posteriori); eps*sup<1 ==> S_B and S_a have the
    same number of eigenvalues (with multiplicity) in |z|>r;  (2) this number for S_c from a complex Schur form S_c Q=Q T+E and the same homotopy;
(3) the same on small circles around the four outer eigenvalues;  (4) bound of the inverse of the bordered operator
    (E,d) -> ((1+S_B)E-d Z, l.pi E),  Z=H_s|_x(S=0), needed for the existence proof.
usage: spectrum.py evolve.npz out.json r [bgqH.txt background_cert.json]"""
import os,sys,json,time
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,scipy.linalg as sla
U=2.0**-53; gam=lambda n:2*(n+4)*U/(1-2*(n+4)*U); INF=1+1e-9; fro=lambda A:float(np.sqrt((abs(A)**2).sum()))*INF
def norm2(X):
    """upper bound of the spectral norm: |X|_2^4=|(X*X)^2|_2<=|(X*X)^2|_1 ; relative rounding <=4 n^2 gamma_n<1e-7"""
    G=X.conj().T@X; return float(abs(G@G).sum(0).max())**.25*(1+1e-7)
def verified_inverse(A):
    """X, |A^{-1}|_2 bound and the factor q=1/(1-|I-AX|_2): A^{-1}=X(I-(I-AX))^{-1}"""
    n=len(A); X=np.linalg.inv(A); E=fro(np.eye(n)-A@X)+gam(n+2)*(fro(A)*fro(X)+np.sqrt(n)); assert E<.5,E; q=1/(1-E)*INF; return X,norm2(X)*q,q
def rowbound(S,X,q): M=S@X; return np.sqrt(2)*float((np.sqrt((abs(M)**2).sum(1))+gam(S.shape[1])*np.sqrt((abs(S)**2).sum(1))*fro(X)).sum())*q*INF
class Spec:
    def __init__(s,f): d=np.load(f); s.S=d['Sa']; s.eps=float(d['eps']); s.rho=float(d['rho']); s.Nc=s.S.shape[1]; s.Sc=s.S[:s.Nc]; s.nodes=0
    def at(s,z):
        s.nodes+=1
        try: X,n,q=verified_inverse(z*np.eye(s.Nc)-s.Sc)
        except (AssertionError,np.linalg.LinAlgError): return np.inf,np.inf
        return n,rowbound(s.S,X,q)
    def circle(s,c,r,upper=True):
        """sup over |z-c|=r of |(z-S_a)^{-1}| ; c real => only the upper half circle is needed (S real)"""
        assert np.isreal(c); t=0.; best=0.; end=np.pi; cb=0.
        # march along the circle: node at angle t+step; covers an arc of half-length dl with dl*n<=1/3
        step=1e-3
        while t<end:
            while True:
                n,R=s.at(c+r*np.exp(1j*(t+step))); dl=1/(3*n)
                if not n<1e14 or step<1e-7: return np.inf,np.inf
                if r*step*(1+1e-9)<=dl: break
                step=.9*dl/r
            m=min(abs(c+r),abs(c-r)) if abs(c)>r else r; best=max(best,(1+1.5*R)/m*INF if m>0 else np.inf); cb=max(cb,1.5*n); t=t+step+dl/r*(1-1e-9); step=.9*dl/r
        return best,cb
def main(a):
    t0=time.time(); s=Spec(a[1]); r=float(a[3]); out=dict(eps=s.eps,Nc=s.Nc,N1=len(s.S),r=r); T,Q=sla.schur(s.Sc,output='complex'); I=np.eye(s.Nc); E=fro(s.Sc@Q-Q@T)+gam(s.Nc)*2*fro(s.Sc)*fro(Q); dq=fro(Q.conj().T@Q-I)+gam(s.Nc)*fro(Q)**2; assert dq<1e-9; eS=E*(1+1e-8); ev=np.diag(T); o=np.argsort(-abs(ev)); ev=ev[o]
    print('eigenvalues of S_c:',np.round(ev[:9],6),' eps=%.3e  Schur defect %.1e'%(s.eps,eS)); R,c2=s.circle(0.,r); cnt=int((abs(ev)>r).sum()); ok=(s.eps*R<1) and (eS*c2<1) and not ((abs(abs(ev)-r)<1e-9).any()); print('|z|=%.3f: sup|(z-S_a)^-1| <= %.4g (|(z-S_c)^-1|_2 <= %.4g), eps*sup = %.2e; %d nodes; eigenvalues outside: %d; count certified for S_B: %s   %.0fs'%(r,R,c2,s.eps*R,s.nodes,cnt,ok,time.time()-t0),flush=True); out.update(sup_resolvent=R,count=cnt,certified=bool(ok)); out['enclosures']=[]; out['circle_resolvent']=[]
    for e in ev[:cnt]:
        assert abs(e.imag)<1e-9*abs(e); c=float(e.real); rad=None; d=1e-7*abs(c)
        while d<.3*min(1.,abs(c)):
            R,c2=s.circle(c,d)
            if s.eps*R<1 and eS*c2<1 and int((abs(ev-c)<d).sum())==1: rad=d; break
            f=1.2*max(s.eps*R,eS*c2); d*=max(1.5,min(30.,f)) if np.isfinite(f) else 10.
        print('eigenvalue %.10f: exactly one eigenvalue of S_B within %s (resolvent bound %.3g)   %.0fs'%(c,'%.2e'%rad if rad else None,R,time.time()-t0),flush=True); out['enclosures'].append((c,rad)); out['circle_resolvent'].append((c,R))
    if len(a)>5:
        import slices as sl,fc; J=json.load(open(a[5])); d=np.load(a[1]); semi=tuple(int(v) for v in d['semi']); sl.init(a[4],tuple(J['semi']),320,170); f=sl.functions(sl.arb(0)); G=sl.G; HS=sl.slice_(G['HS'],sl.arb(0)); qS=sl.slice_(G['qS'],sl.arb(0)); iq=sl.inv(f['q']); xS=sl.eta_(sl.avg_(qS)); Z=(HS-xS*iq*sl.der(f['H'])).sc(1/G['mu']); ch=sl.coshn(len(Z.c)+1,fc.rho_of(fc.X.bb,semi)); zc=[v*h for v,h in zip(Z.c,ch)]; Nc=s.Nc; zf=np.array([float(v.mid()) for v in zc[:Nc]]+[0.]*max(0,Nc-len(zc))); dz=float((sum((abs(v-sl.arb(x)) for v,x in zip(zc[:Nc],zf)),sl.arb(0))+sum((abs(v) for v in zc[Nc:]),sl.arb(0))+Z.e).upper())*INF; zs=float(Z.norm().upper())*INF
        w,vl=sla.eig(s.Sc.T); k=np.argmin(abs(w+1)); l=vl[:,k].real; l/=np.linalg.norm(l)*(1+1e-12); M=np.block([[np.eye(Nc)+s.Sc,-zf[:,None]],[l[None,:],np.zeros((1,1))]]); X,n,q=verified_inverse(M); P,dd=X[:Nc],X[Nc:]
        # (p,d)=M^{-1}(pi g1,g2);  E=g1-iota S p+d iota z ;  bounds for |g1|<=1,g2=0 and for g1=0,|g2|<=1
        rb=lambda X2:np.sqrt(2)*float((np.sqrt((abs(X2)**2).sum(1))+gam(Nc)*fro(X)*(1+np.sqrt((s.S**2).sum(1)) if X2.shape[0]==len(s.S) else 1.)).sum())*INF; ex=(n*(1-1/q))*INF
        bE1=(1+rb(s.S@P[:,:Nc])+rb(dd[:,:Nc])*abs(zf).sum()+np.sqrt(2)*ex*(np.sqrt(len(s.S))*fro(s.S)+abs(zf).sum()))*INF; bd1=(rb(dd[:,:Nc])+2*ex)*INF; bE2=(float(np.abs(s.S@P[:,Nc]).sum())+abs(dd[0,Nc])*abs(zf).sum()+(gam(Nc)*fro(s.S)*fro(X)+ex*fro(s.S))*np.sqrt(len(s.S))+ex*abs(zf).sum())*INF; bd2=(abs(dd[0,Nc])+2*ex)*INF
        pert=s.eps*max(bE1,bE2)+dz*max(bd1,bd2); fac=1/(1-pert) if pert<.5 else np.inf; print('bordered operator: approximate inverse bounds |E|<=%.4g|g1|+%.4g|g2|, |d|<=%.4g|g1|+%.4g|g2|;  |Z|<=%.3g, |Z-iota z|<=%.1e; perturbation %.2e'%(bE1,bE2,bd1,bd2,zs,dz,pert)); out.update(bordered=dict(E1=bE1*fac,E2=bE2+bE1*pert*fac,d1=bd1*fac,d2=bd2+bd1*pert*fac,Z=zs,perturbation=pert))      # g1'=g1-Delta(E,d), |g1'|+|g2|<=(|g1|+|g2|)/(1-pert)
    json.dump(out,open(a[2],'w'),indent=1); print('done %.0fs'%(time.time()-t0))
if __name__=='__main__': main(sys.argv)
