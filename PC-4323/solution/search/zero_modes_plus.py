"""[N] Zero modes of the linearised equations at the members of the family D, for perturbations that are invariant under K = p d/dphi1 + s q d/dphi2 (s = -1: k0 > 0; s = +1: k0 < 0), by shooting.
Method: D(Gp,Gm,1), Gp = rho a^2, Gm = rho/a^2 (rho >= 1; rho = 1 is the electric curve).  Orbit surface in the flat conformal gauge gamma_B = e^{2S}(dZ^2+dth^2), dZ = Gamma V dx/(4xy);
unknown functions (ln Gamma, ln V, alpha, S); equations F1 = F2 = F3 = F4 = 0 of Lemma 10.1, linearised at D by complex step.  Perturbations f(Z) e^{i k th}, k > 0 real, have the charges (|m1|,|m2|) = (k q, k p)
under U(1)^2 (exponents at the axes x = 1 and x = 0).  det(k) = determinant of (solutions regular at x = 0 | solutions regular at x = 1); its zeros are the zero modes.
Coordinate changes (conformal vector fields) give zeros exactly at k = 1/p and k = 1/q; only integers k belong to functions on H if p, q are coprime integers.
Only sign changes of det(k) on the grid of k are seen: two zeros in one interval and zeros of even multiplicity are missed, for example k = 1 for p = q,
and for s = -1 a double zero k < 1 at p Gp = q Gm, rho = 1 (p > q); zero_modes_eig.py has no grid in k.
usage: python3 zero_modes_plus.py            controls, about 30 s; last line ALL OK
       python3 zero_modes_plus.py scan N [s] scan with N processes: 13 ratios p/q = 1..10 (q = 1), 25 values of a^2, 11 values of rho, 3575 members (1.5 minutes with 15 processes)"""
import os,sys,time
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
def member(Gp,Gm,p,q,s,t):
    """ln Gamma, ln V, alpha, S as functions of t = ln(x/y) (Section 4 with E = 1); dZ/dt = Gamma V/4"""
    x=1/(1+np.exp(-t)); y=1/(1+np.exp(t)); G=Gp*x*x+Gm*y*y+(4*Gp*Gm-2)*x*y; d=max(Gp*Gm-1,0.)
    P1=Gp**3*x**3+3*Gp**2*x*x*y+3*Gp*(3*Gp*Gm-2)*x*y*y+y**3; P2=Gm**3*y**3+3*Gm**2*x*y*y+3*Gm*(3*Gp*Gm-2)*x*x*y+x**3
    V2=4/G**2*(y*P1*p*p+x*P2*q*q+6*x*y*d*(Gp*x*x+Gm*y*y-x*y)*p*s*q); al=2*np.sqrt(d)/G*(y*(2*Gp*x-y)*p+x*(2*Gm*y-x)*s*q)
    return np.stack([np.log(G),.5*np.log(V2),al,.5*(np.log(16/(G*V2))-np.log1p(np.exp(-t))-np.log1p(np.exp(t)))])
def rhs(f,g,k0):
    """(d_Z^2 + d_th^2) f for functions of Z, g = d_Z f"""
    ph,v,al,S=f; a,b,c,_=g; G=np.exp(ph); V2=np.exp(2*v); E=np.exp(2*S); XV=(k0-3*al**2)/V2; aV=al**2/V2
    return np.stack([-a*(a+b)-E*(2/G-2/G**2-4*aV/G**2)+c*c/V2, -b*(a+b)-E*(-XV**2/2+.5-2*aV)/G**2-c*c/V2, -(a-b)*c-E*al*(-2*XV+4)/G**2, .5*(.5*a*a+2*a*b-c*c/(2*V2)-E*((1.5*XV**2+2.5+14*aV)/G**2-2/G))])
class Member:
    def __init__(s,a2,rho,p,q,sg,T=30.,n=750):
        s.h=T/n; s.n=n; t=np.linspace(-T,T,4*n+1); k0=-4*p*q*sg; F=lambda u:member(rho*a2,rho/a2,p,q,sg,t+u); f=F(0.); w=np.exp(f[0]+f[1])/4; s.w=w; u=3e-3
        g=(8*(F(u)-F(-u))-(F(2*u)-F(-2*u)))/(12*u)/w; i=np.arange(8,len(t)-8); H=t[1]-t[0]; s.res=np.abs((8*(g[:,i+1]-g[:,i-1])-(g[:,i+2]-g[:,i-2]))/(12*H)/w[i]-rhs(f,g,k0)[:,i]).max()     # background equations
        s.M0=np.zeros((len(t),4,4)); s.M1=np.zeros((len(t),4,4)); e=1e-30; f=f.astype(complex); g=g.astype(complex)
        for j in range(4):
            u=f.copy(); u[j]+=1j*e; s.M0[:,:,j]=(rhs(u,g,k0).imag/e).T; u=g.copy(); u[j]+=1j*e; s.M1[:,:,j]=(rhs(f,u,k0).imag/e).T
    def det(s,ks):
        """Runge-Kutta from both ends to x = y, with orthonormalisation (R with positive diagonal, so det is a continuous function of k and of the member)"""
        ks=np.asarray(ks,float); nb=len(ks); h=s.h; I=np.eye(4); out=[]
        def A(j,d):
            Z=np.zeros((nb,8,8)); Z[:,:4,4:]=I; Z[:,4:,:4]=s.M0[j]+(ks**2)[:,None,None]*I; Z[:,4:,4:]=s.M1[j]; return d*s.w[j]*Z
        for d in (1,-1):
            Y=np.zeros((nb,8,4)); Y[:,:4]=I; Y[:,4:]=d*ks[:,None,None]*I; j=0 if d==1 else 4*s.n; A0=A(j,d)
            for m in range(s.n):
                Am=A(j+d,d); A1=A(j+2*d,d); k1=A0@Y; k2=Am@(Y+h/2*k1); k3=Am@(Y+h/2*k2); k4=A1@(Y+h*k3); Y=Y+h/6*(k1+2*k2+2*k3+k4); A0=A1; j+=2*d
                if m%10==9 or m==s.n-1: Q,R=np.linalg.qr(Y); Y=Q*np.sign(np.einsum('bii->bi',R))[:,None,:]
            out.append(Y)
        return np.linalg.det(np.concatenate(out,2))
def zeros(m,ks,it=9):
    d=m.det(ks); z=[]
    for i in range(len(ks)-1):
        if d[i]*d[i+1]<0:
            lo,hi,dl=ks[i],ks[i+1],d[i]
            for _ in range(it):
                g=np.linspace(lo,hi,8); v=np.r_[dl,m.det(g[1:-1]),-dl]; j=int(np.nonzero(v[:-1]*v[1:]<=0)[0][0]); lo,hi=g[j],g[j+1]; dl=v[j] if v[j] else dl
            z.append((lo+hi)/2)
    return z
TT=(1.,1.1,1.25,1.5,1.75,2.,2.5,3.,4.,5.,6.,8.,10.); UU=np.linspace(-3,3,25); LR=(0.,.05,.1,.2,.35,.5,.75,1.,1.5,2.,3.)
KS=np.r_[np.linspace(.2071,.9871,40),np.array([.9937,1.003,1.0101]),np.linspace(1.0303,2.0303,26),np.linspace(2.1303,4.1303,21)]
def work(a):
    m=Member(a[1],a[2],a[0],1.,a[3]); d=m.det(KS); return a,m.res,[(KS[i],KS[i+1],KS[i]-d[i]*(KS[i+1]-KS[i])/(d[i+1]-d[i])) for i in range(len(KS)-1) if d[i]*d[i+1]<0]
def scan(n,sg):
    from multiprocessing import get_context
    J=[(t,float(np.exp(u-.5*np.log(t))),float(np.exp(l)),sg) for t in TT for u in UU for l in LR]; t0=time.time()
    with get_context('spawn').Pool(n) as P: R=P.map(work,J,chunksize=8)
    print('k0 %s 0: members %d, residual of the background equations at most %.0e'%('>' if sg<0 else '<',len(R),max(r[1] for r in R))); tot=0
    for t in TT:
        S=[r for r in R if r[0][0]==t]; big=[max([k for lo,hi,k in z if not (lo<1<hi) and not (lo<1/t<hi)]+[0.]) for a,r,z in S]; c=sum(any(lo>1 for lo,hi,k in z) for a,r,z in S); tot+=c; i=int(np.argmax(big)); a=S[i][0]
        print('p/q = %5.2f: %d members, %d of them with a zero mode at 1 < k < 4.13; largest zero (without k = 1/p, 1/q): k = %.4f at a^2 = %.3f, rho = %.3f'%(t,len(S),c,big[i],a[1],a[2]),flush=True)
    print('members with a zero mode at 1 < k < 4.13: %d'%tot,' [%.0f s]'%(time.time()-t0))
def controls():
    ok=True; ks=np.linspace(.0513,3.3,131)
    def out(txt,c):
        nonlocal ok; ok&=bool(c); print(txt,'ok' if c else 'WRONG',flush=True)
    for a2,rho,p,q,sg in ((1.2,1.,2.,1.,1),(1.3,1.2,2.,1.,-1),(.7,1.5,3.,2.,-1)):
        m=Member(a2,rho,p,q,sg); z=zeros(m,ks); g=[min(abs(x-1/p) for x in z),min(abs(x-1/q) for x in z)]; out('K = %g d1 %+g d2, a^2 = %.2f, rho = %.2f: background equations %.0e; zeros k = %s; coordinate zero modes 1/p, 1/q found with the error %.0e, %.0e:'%(p,sg*q,a2,rho,m.res,' '.join('%.5f'%x for x in z),*g),m.res<1e-7 and max(g)<1e-7)
    # k0 < 0: the zero mode of charges (1,-2) at e^|eps| = 1.1711 (beltrami_electric.py), a^2 = e^(2 eps): det/(k-1) changes its sign at k = 1 there
    F=lambda a2:(lambda d:(d[1]/1e-3-d[0]/1e-3)/2)(Member(a2,1.,2.,1.,1).det([.999,1.001])); lo,hi=1.35,1.39; fl=F(lo)
    out('K = 2 d1 + d2, electric: the sign of d det/dk at k = 1 changes between a^2 = 1.35 and 1.39:',fl*F(hi)<0)
    for _ in range(12):
        mi=(lo+hi)/2; fm=F(mi)
        if fm*fl>0: lo=mi
        else: hi=mi
    out('   at a = %.4f; zero_mode of charges (1,-2) according to beltrami_electric.py: 1.1711:'%np.sqrt(lo),abs(np.sqrt(lo)-1.1711)<2e-4)
    for a2,rho,p,q in ((.779,1.,1.,1.),(1.,1.05,1.,1.),(1.5,2.,1.,1.),(.908,1.105,2.,1.),(.5,3.,3.,2.)):
        m=Member(a2,rho,p,q,-1); z=zeros(m,ks); r=[x for x in z if min(abs(x-1/p),abs(x-1/q))>1e-6]; out('K = %g d1 - %g d2, a^2 = %.3f, rho = %.3f: zeros without 1/p, 1/q: %s; all with min(kp,kq) < 1:'%(p,q,a2,rho,' '.join('%.5f'%x for x in r)),max(r+[0.])*min(p,q)<1)
    print('ALL OK' if ok else 'NOT ALL OK'); return ok
if __name__=='__main__':
    if len(sys.argv)>2 and sys.argv[1]=='scan': scan(int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else -1)
    else: sys.exit(0 if controls() else 1)
