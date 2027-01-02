"""Inclusion test of the interval programs.  Values of F_W, G_W, F_g, G_g and Re(Xu/(ku)) are computed directly from the Hamiltonian Khat/4 in the variables (Z,w)
(30 digits, numerical differentiation, no formula of sections 5-6) and compared with what the box functions of outer.cpp and inner.cpp (called by ./probe) return
for boxes that contain the point: once for a tiny box (width 2e-9), once for a wide box with random side lengths, the point being inside, on a face or in a corner, and once
for a mixed box, in which every side is tiny or wide at random.  The tide enclosures (a, b, e, Q2 of section 5) are tested in the same way.  A return value "no point of the region in this box" is a violation too.          usage: inclusion.py [n] [seed]"""
import os,sys,subprocess,numpy as np
from mpmath import mp,mpf,mpc,findroot
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'num'))
from rtbp import crit
from scan1 import find_B, uB_fourier
mp.dps=30; n=int(sys.argv[1]) if len(sys.argv)>1 else 400; rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 11)
def par(D):
    D=mpf(D); N=1-2*D+D**2+2*D**3-D**4; RL=(N/(1+D+D*D))**(mpf(1)/3); kap=(1-D)/RL; return 1-kap**3,kap,RL
def tide(x,y,kap): return (1/mp.sqrt((1+kap*x)**2+(kap*y)**2)-1+kap*x)/kap**2 if kap>0 else (2*x*x-y*y)/2
def Khat4(Z,w,c,kap,Gam): R=abs(Z)**2; q=Z*Z; return (abs(w)**2/2+2*Gam*R-4-2*R*(mp.conj(Z)*w).imag-4*c*R*tide(q.real,q.imag,kap))/4
def field(Z,w,c,kap,Gam):          # X Z=d/dw, X w=-d/dZ of Khat/4, central differences in 30 digits
    h=mpf(10)**-10; g=lambda f:(f(h)-f(-h))/(2*h)
    return mpc(g(lambda e:Khat4(Z,w+e,c,kap,Gam)),g(lambda e:Khat4(Z,w+1j*e,c,kap,Gam))),-mpc(g(lambda e:Khat4(Z+e,w,c,kap,Gam)),g(lambda e:Khat4(Z+1j*e,w,c,kap,Gam)))
def vals(Z,w,k,c,kap,ub=None,dub=None):    # F,G of section 2 with arg(Zu) or, if ub(theta) is given, with arg(Z(u-ub))
    Gam=k*k/4-4/k; Zp,wp=field(Z,w,c,kap,Gam); dot=lambda a,b:(mp.conj(a)*b).real; Lam=(dot(w,Zp)-dot(Z,wp))/2; XS=dot(Zp,w)+dot(Z,wp)
    W=w+1j*k*Z; Wp=wp+1j*k*Zp
    if ub is not None: thp=(Zp/Z).imag; W-=ub*Z; Wp-=ub*Zp-dub*thp*Z      # d/dt ub(s), s=-theta
    XA=(Wp/W).imag; be=2/k**2; om=k/4*(1-24/k**6); return om*Lam-XA+be*XS,XA-be*XS,(w/Z+1j*k)
def side(v,w,lo,hi):                       # interval of length <=w in [lo,hi] containing v; v is an end point in two of three cases
    m=rng.integers(3); f=(0,1,rng.random())[m]; a=v if m==0 else v-f*w; b=v if m==1 else v+(1-f)*w; return max(lo,a),min(hi,b)
def boxes(key,v,full,lo,hi,par=None):      # request lines for the tiny and for the wide box; par = fixed intervals of the first two variables of the wide box
    t=[(max(l,x-1e-9),min(h,x+1e-9)) for x,l,h in zip(v,lo,hi)]; q=[side(x,f*2.0**-rng.integers(0,11),l,h) for x,f,l,h in zip(v,full,lo,hi)]
    if par is not None: q[:2]=par
    m=[a if rng.random()<.5 else b for a,b in zip(t,q)]
    if par is not None: m[:2]=par
    return [t,q,m]
line=lambda key,b: key+" "+" ".join("%.17g %.17g"%z for z in b)
TOP=6.2831853071795872; req=[];tru=[]
while len(req)<2*n:                                                        # outer points: n at random, n near L1 (energy near critical, phi near pi, R near R_L)
    D=rng.random(); p=rng.random()*0.25; x=4*rng.random(); ph=np.pi*rng.random(); ps=2*np.pi*rng.random(); c,kap,RL=par(D)
    if len(req)>=n:
        mu=float(1-c); kc=crit(mu)[2] if mu>1e-9 else crit(0)[2]; p=1/(kc*(1+10**(-1-5*rng.random()))); ph=np.pi*(1-0.5*rng.random()**2); x=float(mp.sqrt(RL*(1-0.4*rng.random()**2))/p)
    R=(mpf(x)*mpf(p))**2
    if R>=RL or p<0.01: continue
    k=1/mpf(p); Gam=k*k/4-4/k; r=kap*R
    if Gam<=2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL)): continue
    y2=8*(1/R+R*R/2+c*tide(R*mp.cos(ph),R*mp.sin(ph),kap)-Gam/2)
    if y2<0: continue
    Z=mp.sqrt(R)*mp.expj(mpf(ph)/2); u=1j*(k+2*R)+mp.sqrt(y2)*mp.expj(mpf(ps))
    if abs(u)<0.3*k: continue
    w=Z*(u-1j*k); F,G,_=vals(Z,w,k,c,kap); y=mp.sqrt(y2); req.append([line("O",q) for q in boxes("O",(D,p,x,ph,ps),(1/160,1/64,1,3.2,6.3),(0,0,0,0,0),(1,.25,4,3.1415926535897936,TOP))]); tru.append([F/(8*mpf(p)**2),F*abs(u)**2/y,4*mpf(p)*G,G*abs(u)**2/y])
npar=12; inner=[]
for i in range(npar):                                                      # inner points: B from the independent integrator
    mu=[1e-4,.01,.1,.3,.5,.7,.9,.99,.999,.2,.05,.6][i]; RL,Gc,kc=crit(mu); fac=[1.0003,1.02,1.1,1.4,2,1.0003,1.05,1.0003,1.2,1.0003,1.6,1.3][i]; k=kc*fac; x0,TX,Ac,err=find_B(mu,k); a,ug,um=uB_fourier(mu,k,x0,TX)
    wide=[side(1-RL*mu**(1/3),0.005*2.0**-rng.integers(0,6),0,1),side(1/k,0.0025*2.0**-rng.integers(0,6),0,.25)]; fr=np.fft.fftfreq(len(a),1/len(a)); keep=np.abs(a)>1e-14*k; D=1-RL*mu**(1/3); c=1-mpf(mu); kap=mpf(mu)**(mpf(1)/3)
    for j in range(n//npar):
        s=np.pi/2*rng.random(); t=0.65*rng.random()**2+1e-3; ch=2*np.pi*rng.random(); ub=(a[keep]*np.exp(1j*fr[keep]*s)).sum(); dub=(1j*fr[keep]*a[keep]*np.exp(1j*fr[keep]*s)).sum()
        u=mpc(ub)+mpf(k)*t*mp.expj(mpf(ch)); K=mpf(k); Gam=K*K/4-4/K
        if abs(u)>0.6*K: continue
        g=lambda R:R*(K-u.imag+abs(u)**2/(2*(K+2*R))-4*c*tide(R*mp.cos(2*s),-R*mp.sin(2*s),kap)/(K+2*R))-4/K
        R=findroot(g,4/K**2); Z=mp.sqrt(R)*mp.expj(-mpf(s)); w=Z*(u-1j*K); F1,G1,_=vals(Z,w,K,c,kap,mpc(ub),mpc(dub)); F2,G2,_=vals(Z,w,K,c,kap); Zp,wp=field(Z,w,c,kap,Gam); up=(wp*Z-w*Zp)/Z**2
        cell=int(s/(np.pi/2)*64); t2,w2,m2=boxes("I",(D,1/k,0,t,ch),(1,1,1,.7,6.3),(0,0,0,0,0),(1,.25,64,.7000001,TOP),wide); m=2**rng.integers(0,4); t2[2]=(cell,cell+1); w2[2]=m2[2]=(cell//m*m,cell//m*m+m)
        inner.append(([line("I",t2),line("I",w2),line("I",m2)],[F1*K**2/8,4*G1/K,F2*K**2/8,4*G2/K,(up/u).real/K],abs(u)/K))
mp.dps=80; tid=[]                           # tide: R up to R_L, half of the points close to L1; 80 digits, because second differences lose about half of them
for i in range(2*n):
    D=rng.random()**(1+i%3); z=1-(10**(-5*rng.random()) if i%2 else rng.random()); ph=np.pi*(1-(10**(-4*rng.random()) if i%4>1 else rng.random())); c,kap,RL=par(D); R=mpf(z)*RL
    f=lambda R,ph: -tide(R*mp.cos(ph),R*mp.sin(ph),kap); e=mpf(10)**-16; F=[f(R*mp.exp(j*e),mpf(ph)) for j in (-1,0,1)]
    tid.append(([line("T",q+[(0,0),(0,0)]) for q in boxes("T",(D,z,ph),(1/160,.05,.4),(0,0,0),(1,1,3.1415926535897936))],[c*F[1]/R**2,c*(F[2]-F[0])/(2*e)/R**2,c*(f(R,ph+e)-f(R,ph-e))/(2*e)/R**2,-c*(F[2]-2*F[1]+F[0])/e**2/R**2]))
mp.dps=30; bad=0
for w,name in enumerate(("tiny","wide","mixed")):
    L=[q[w] for q in req]+[q[0][w] for q in tid]+sorted([q[0][w] for q in inner],key=lambda l:l.split()[1:5]); pos={l:i for i,l in enumerate(L)}
    out=subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)),'probe')],input="\n".join(L)+"\n",capture_output=True,text=True).stdout.splitlines(); assert len(out)==len(L)
    cnt=[0]*4; pr=0; gap=[[] for i in range(4)]; b0=bad
    for q,t in zip(req,tru):
        f=out[pos[q[w]]].split(); bad+=f[1]=='2'; pr+=f[1] in '13'
        for i in range(4):
            v=float(f[2+i])
            if v>-1e8: cnt[i]+=1; bad+=not(v<=t[i]); gap[i].append(float(t[i]-v))
    print("%s outer boxes: %d; proved %d; lower bounds compared (F direct, F neck, G direct, G neck) %s; violations %d; median gap of the direct bounds %.1e, %.1e; smallest gap of all bounds %.1e"%(name,len(req),pr,cnt,bad-b0,np.median(gap[0]),np.median(gap[2]),min(min(g or [9]) for g in gap)))
    wid=[[] for i in range(5)]; m=0; b0=bad; noorb=0
    for q in inner:
        f=out[pos[q[0][w]]].split(); bad+=f[1]=='2'; noorb+=f[1]=='-1'
        for i in range(5):
            lo,hi=float(f[2+2*i]),float(f[3+2*i])
            if i>1 and q[2]<0.3: continue                                   # the outer form is used, and enclosed, only for |u|>=0.3k
            if np.isfinite(lo) and np.isfinite(hi): m+=1; bad+=not(lo<=q[1][i]<=hi); wid[i].append(hi-lo)
    print("%s inner boxes: %d (no enclosure of B: %d); enclosures of (F_g/8p^2, 4G_g/k, F_W/8p^2, 4G_W/k, Re Xu/(ku)) compared %d; violations %d; median widths %s"%(name,len(inner),noorb,m,bad-b0,["%.1e"%np.median(q) if q else '-' for q in wid]))
    b0=bad; wid=[[] for i in range(4)]
    for q in tid:
        f=[float(v) for v in out[pos[q[0][w]]].split()[2:]]
        for i in range(4): bad+=not(f[2*i]<=q[1][i]<=f[2*i+1]); wid[i].append(f[2*i+1]-f[2*i])
    print("%s tide boxes: %d; enclosures of (a, b, e, Q2) compared %d; violations %d; median widths %s"%(name,len(tid),4*len(tid),bad-b0,["%.1e"%np.median(q) for q in wid]))
print("total violations:",bad); sys.exit(bad>0)
