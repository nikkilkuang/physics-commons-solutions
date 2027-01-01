"""(2.13),(E1),(E2) numerically; Step 3 for large k (up to 60); complex branch points nearest to the real axis for Re t>1/2 compared with gamma/64."""
import numpy as np, random, time, cmath, math, scipy.linalg as sl
from mylib import *
t0=time.time(); setprec(160)
NI=NI_lib
def NAl(s,t): s=acb(s);t=acb(t); return Q.hypgeom_2f1(-s,-t,1-s-t,regularized=True)
def NBl(s,t): s=acb(s);t=acb(t); return acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)
half=acb(1)/2
def chi(s,t,K=110):   # own series NA (Arb's 2F1 returns nan for large |t-k|)
    s=acb(s);t=acb(t); out=[];poch=acb(1);p2=half
    for k in range(1,K+1):
        out.append(p2*poch*NA(s,t-k)); poch=poch*(1-t+(k-1)); p2=p2*half
    na=NAl(s,t); return [2*x/na for x in out]
def herm(chi_,s,t):
    v=np.array([complex(x) for x in chi_]); assert np.isfinite(v).all(); k=np.arange(1,len(v)+1)
    J,K=np.meshgrid(k,k,indexing='ij'); C=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float))
    n2=(abs(v)**2).sum(); L=(k*abs(v)**2).sum(); c=(v.conj()@C@v).real
    return n2,L,c
random.seed(3); w1=w2=0; viol=0
for i in range(25):
    s=complex(random.uniform(-6,14),random.uniform(0,3)); t=complex(random.uniform(-0.99,-0.01),random.uniform(0.05,0.5))
    if i%3==0: s=complex(s.real,0)
    ch=chi(s,t); n2,L,c=herm(ch,s,t); G=complex(NBl(s,t)/NAl(s,t))
    rhs=0.75*(L-t.conjugate()*n2-s.conjugate()*c); assert np.isfinite(rhs); w1=max(w1,abs(G-rhs)/abs(G)); 
    if abs(G)>1/t.imag: viol+=1
print("(2.13) first formula: max rel err %.1e ; (E1) |G|<=1/Im t violated %d times of 25"%(w1,viol))
w=[0,0];viol=0
for i in range(20):
    s=-random.uniform(0,30); t=complex(random.uniform(-3,-0.01),random.uniform(-0.6,0.6) if i%2 else 0)
    ch=chi(s,t); n2,L,c=herm(ch,s,t); G=complex(NBl(s,t)/NAl(s,t))
    if G.real<0 or n2>4/3 or abs(G)>3/abs(s): viol+=1
    if i%2==0:
        h=acb(2)**(-50); S=acb(s);T=acb(t)
        gs=complex((NBl(S+h,T)/NAl(S+h,T)-NBl(S-h,T)/NAl(S-h,T))/(2*h)).real; gt=complex((NBl(S,T+h)/NAl(S,T+h)-NBl(S,T-h)/NAl(S,T-h))/(2*h)).real
        w[0]=max(w[0],abs(gs/(0.75*c)-1)); w[1]=max(w[1],abs(gt/(0.75*n2)-1))
print("(E2) violated %d times of 20 ; derivatives (2.13): rel err d_sG %.1e  d_tG %.1e"%(viol,*w))
# large k
def F(s,t): s=acb(s);t=acb(t); return (s+half)*(t+half)+1+NBl(s,t)/NAl(s,t)
def that(k):
    g=lambda x: 1+(k+1.5-x)*x-1/(k+1-x)
    a,b=-2.0/k,0.0
    for _ in range(100):
        m=0.5*(a+b)
        if g(m)<0:a=m
        else:b=m
    return 0.5*(a+b)
setprec(400)
print("k, 4S*F(S-1/4), 4S*F(S+1/4)  (-> +1,-1)")
for k in (16,24,40,60,100,200):
    ta=that(k);S=k+1-ta;t=-0.5+ta
    print("   %3d  %.4f  %.4f"%(k,4*S*complex(F(S-0.25,t)).real,4*S*complex(F(S+0.25,t)).real))
print("time",time.time()-t0,flush=True)
# branch points close to the real axis for Re t>1/2: start from closest pairs of eigenvalues
setprec(160)
def pencil(t,N=110):
    tau=t+0.5; k=np.arange(1,N+1); g=2.0**(1-k); b=np.sqrt(3)/2*tau**(-0.5)
    LL=np.zeros((N+1,N+1)); LL[0,0]=-0.5-1/tau; LL[0,1:]=b*g; LL[1:,0]=b*g; LL[1:,1:]=np.diag(k-t)
    J,K=np.meshgrid(k,k,indexing='ij'); CC=np.zeros((N+1,N+1)); CC[0,0]=1
    CC[1:,1:]=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float)); return LL,CC
def spec(t): return sl.eigh(*pencil(t),eigvals_only=True)[:70]
def mid(z): return acb(z.real.mid(),z.imag.mid())
def jets(s,t):
    h=acb(2)**(-35)
    f=NI(s,t);sp=NI(s+h,t);sm=NI(s-h,t);tp=NI(s,t+h);tm=NI(s,t-h)
    pp=NI(s+h,t+h);pm=NI(s+h,t-h);mp=NI(s-h,t+h);mm=NI(s-h,t-h)
    return f,(sp-sm)/(2*h),(tp-tm)/(2*h),(sp-2*f+sm)/(h*h),(pp-pm-mp+mm)/(4*h*h)
def branch(s,t):
    s=acb(s);t=acb(t)
    for _ in range(60):
        f,fs,ft,fss,fst=jets(s,t); det=fs*fst-ft*fss
        ds=(f*fst-ft*fs)/det; dt=(fs*fs-f*fss)/det; s=mid(s-ds);t=mid(t-dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<1e-15: return complex(s),complex(t)
    return None
print("complex branch points near the real axis, Re t>1/2:  t*, s*, |Im t*|, gamma(Re t*)/64, ratio")
rat=[]
for k in range(1,9):
    xs=np.linspace(k,k+1,201); W=[spec(x) for x in xs]; gg=np.array([np.diff(w).min() for w in W])
    i=int(np.argmin(gg)); w=W[i]; j=int(np.argmin(np.diff(w)))
    r=None
    for fac in (0.5,0.25,1.0,0.35,0.7):
        try: r=branch(complex((w[j]+w[j+1])/2,0),complex(xs[i],fac*gg[i]))
        except Exception: r=None
        if r and abs(r[1].imag)>1e-9 and abs(r[1].real-xs[i])<0.7 and r[1].real>0.5: break
    if r:
        g=np.diff(spec(r[1].real)).min(); rat.append(abs(r[1].imag)/(g/64)); print("   k=%d t*=%.6f%+.6fi s*=%.5f%+.5fi   %.3e  %.3e  %.1f"%(k,r[1].real,r[1].imag,r[0].real,r[0].imag,abs(r[1].imag),g/64,rat[-1]))
print("time",time.time()-t0)
