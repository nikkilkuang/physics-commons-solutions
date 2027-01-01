"""High-precision checks of the formulas used in the proofs (mpmath). Every line: name, points, largest (normalised) error."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, random
from multiprocessing import Pool
mp.mp.dps=40; q=mp.mpf(1)/4; h=mp.mpf(1)/2; pi=mp.pi
F=mp.hyp2f1; rg=mp.rgamma; G_=mp.gamma
def NA(s,t): return F(-s,-t,1-s-t,q)*rg(1-s-t)
def NB(s,t): return 3*q*F(1-s,1-t,2-s-t,q)*rg(2-s-t)
def NI(s,t): return ((s+h)*(t+h)+1)*NA(s,t)+NB(s,t)
def A(s,t): return G_(1-s)*G_(1-t)*NA(s,t)
def B(s,t): return G_(1-s)*G_(1-t)*NB(s,t)
def rnd(rs,n,re,im):
    r=random.Random(rs); return [(mp.mpc(r.uniform(*re),r.uniform(*im)),mp.mpc(r.uniform(*re),r.uniform(*im))) for _ in range(n)]
def c21():
    e=0
    for s,t in [(mp.mpf('-0.7'),mp.mpf('0.3')),(mp.mpc(-1.3,0.8),mp.mpc(-0.4,-0.6)),(mp.mpf('-2.5'),mp.mpf('-3.2'))]:
        u=lambda v:(1-v)/(1-v/4)
        I=-s*mp.quad(lambda v:u(v)**(-t)*v**(-s-1),[0,0.01,0.1,0.5,0.9,0.99,1]); J=3*q*mp.quad(lambda v:u(v)**(-t)*v**(-s)/(1-v/4),[0,0.01,0.1,0.5,0.9,0.99,1])
        e=max(e,abs(I/A(s,t)-1),abs(J/B(s,t)-1))
    return "(2.1),(2.2) Euler integrals for A, B",3,e
def cR():
    e=0
    for s,t in rnd(1,40,(-5,6),(-2,2)):
        e=max(e,abs((A(s,t-1)-A(s,t))/(s*B(s,t))-1),abs(-(4*t/3)*(B(s,t+1)-q*B(s,t))/A(s,t)-1),abs((A(s,t+1)+q*A(s,t-1))/((5*q+3*s/(4*t))*A(s,t))-1),abs(A(s,t)/A(t,s)-1),abs(B(s,t)/B(t,s)-1))
    return "(R1)-(R3), symmetry",40,e
def c23():
    o=[]
    for T in (30,300,3000):
        e=0
        for s in (mp.mpf('-1.3'),mp.mpc(0.7,0.4),mp.mpf(2),mp.mpf('3.5'),mp.mpc(-0.2,1.5)):
            t=mp.mpc(-T,0.3); e=max(e,abs(t)*abs(NA(s,t)*G_(1-t)/(-3*q*t)**s-1))
        o.append(mp.nstr(e,4))
    return "(2.3) |t|*relative error at |t|=30,300,3000",5,o
def c24():
    o=[]
    for S in (20,80,320,1280):
        e=e2=e3=0
        with mp.workdps(30):
            for t in (mp.mpf(-1),mp.mpf('-0.53'),mp.mpf('0.7'),mp.mpf(3),mp.mpc(2.2,0.5)):
                for ds in (0,mp.mpf('0.21'),mp.mpf('0.5'),mp.mpc(0.77,1.3)):
                    s=S+ds; w=s+t; a=pi*NA(s,t)*rg(w); e=max(e,abs(s)*abs(a-(3*q)**t*mp.sinpi(w)))
                    e2=max(e2,abs(s)*abs(pi*NI(s,t)*rg(w)/((s+h)*(t+h))-(3*q)**t*mp.sinpi(w))*(abs(t+h)>=h))
                    if abs(w-mp.nint(w.real))>=0.125: e3=max(e3,abs(s)**2*abs(NB(s,t)/NA(s,t)+1/s))
        o.append("/".join(mp.nstr(x,3) for x in (e,e2,e3)))
    return "(2.4),(2.10),(2.5): |s|*error, |s|*error, |s|^2*error at Re s=20,80,320,1280",20,o
def c26():
    e=0
    for s,t in rnd(2,12,(-4,6),(-1.5,1.5))+[(mp.mpf(3),mp.mpf(2)),(mp.mpf('1.4'),mp.mpf(3)),(mp.mpf(2),mp.mpf('0.6'))]:
        n=130; psi=[None]+[mp.mpf(2)**(-k)*mp.rf(1-t,k-1)*NA(s,t-k) for k in range(1,n+1)]; na=NA(s,t); sc=max(abs(x) for x in psi[1:])+abs(na)+mp.mpf(10)**(-30)
        for k in range(1,n):
            al=lambda j:(j-t)*psi[j] if j>=1 else 0
            e=max(e,abs(5*q*al(k)-(al(k-1)+al(k+1))/2-3*q*s*psi[k]-(na/2 if k==1 else 0))/sc)
        e=max(e,abs(mp.fsum(mp.mpf(2)**(1-k)*psi[k] for k in range(1,n+1))-2*NB(s,t)/3)/sc)
    return "(2.6) L(Lambda-t)psi-(3/4)s psi=(1/2)N_A e_1 and <g,psi>=(2/3)N_B (also at integer s,t)",15,e
def cresI():
    e=0
    for n in (1,2,3,5):
        for t in (mp.mpf('0.6'),mp.mpf('2.3')):
            hc=mp.taylor(lambda v:((1-v/4)/(1-v))**t,0,n); a=hc[n]; b=3*q*mp.taylor(lambda v:((1-v/4)/(1-v))**t/(1-v/4),0,n)[n-1]
            R=((n+h)*(t+h)+1)*n*a-b; M=lambda s:((s+h)*(t+h)+1)*A(s,t)+B(s,t); d=mp.mpf(10)**(-12); e=max(e,abs((d*M(n+d)-d*M(n-d))/2/R-1))
    return "residues R_n^I, n=1,2,3,5 (difference quotient, step 1e-12)",8,e
# ---- M_II
def beta(s): return (mp.digamma(1-s/2)-mp.digamma(h-s/2))/2
def f(s): return G_(1-s)*mp.hyperu(1-s,mp.mpf(7)/2,1)
def Vn(s,t): return rg(1-s-t)
fh=f(-h)
def NII(s,t): return (s+h)*(t+h)*(rg(1-s-t)+rg(1-s)*rg(1-t)*(beta(s)+beta(t))/4)+rg(1-s)*rg(1-t)*(f(s)+f(t)-fh)/100
def cbeta():
    e=0
    for s,t in rnd(3,20,(-4,5),(-2,2)): e=max(e,abs((beta(s)+beta(1-s))*mp.sinpi(s)/pi-1))
    e=max(e,abs(mp.quad(lambda z:z**mp.mpf('0.7')/(1+z),[0,0.1,1])-beta(mp.mpf('-0.7'))),abs(beta(h)-pi/2),abs(beta(-h)-(2-pi/2)))
    m=max(abs(beta(s))*abs(1-s) for s,_ in rnd(4,300,(-6,1),(-5,5)))
    return "(3.1) reflection of beta; beta(1/2)=pi/2, beta(-1/2)=2-pi/2; sup|beta||1-s| on Re s<=1 (<=1): "+mp.nstr(m,6)+"; beta(1/4),beta(-1/8)="+mp.nstr(beta(q),7)+","+mp.nstr(beta(-mp.mpf(1)/8),7),322,e
def cf():
    e=0
    for s in (mp.mpf('-0.5'),mp.mpc(0.3,1),mp.mpc(-2,3)): e=max(e,abs(mp.quad(lambda z:z**(-s)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)),[0,0.01,0.2,0.5,0.8,0.9,0.95,0.98,1])/f(s)-1))
    o=[]
    for Z in (5,20,80,320):
        m=0
        for a in (0,0.4,0.9,1.2,1.4,1.5):
            z=Z*mp.expj(a); z=z if z.real>=1 else mp.mpc(1,mp.sqrt(Z*Z-1)); m=max(m,mp.sqrt(Z)*abs(f(-z*z)/(mp.sqrt(pi*mp.e)*z*z*mp.exp(-2*z))-1))
        o.append(mp.nstr(m,4))
    p=[]
    for T in (20,200,2000):
        m=0
        for y in (-0.375,0,0.375):
            for d in (0.1,0.37,0.66,0.9):
                t=mp.mpc(T+d,y); m=max(m,abs(mp.sinpi(t)*f(t)+mp.sqrt(pi*mp.e)*t*mp.sin(pi*t-2*mp.sqrt(t)))/mp.sqrt(abs(t)))
        p.append(mp.nstr(m,4))
    return "f=Gamma(1-s)U(1-s,7/2,1); Lemma 3(ii) |zeta|^(1/2)*rel.err at 5,20,80,320: "+",".join(o)+"; (iii) |t|^(-1/2)*err at 20,200,2000: "+",".join(p),3,e
def cexact():
    e=0
    for s,t in rnd(5,30,(-6,4),(-2,2)):
        t=mp.mpc(abs(t.real)+0.3,t.imag); w=s+t; G=G_(1-s)*rg(t)*rg(1-w); st=mp.sinpi(t); r0=st/pi*(beta(s)-beta(1-t)); p=st*(f(s)+f(t)-fh)/(25*pi*(s+h)*(t+h))
        e=max(e,abs((s+h)*(t+h)*G_(t)*rg(1-s)/4*(4*G+1+r0+p)/NII(s,t)-1))
        Bf=G_(s)*G_(t)*rg(w); e=max(e,abs((mp.sinpi(w)+Bf/pi*mp.sinpi(s)*st*((beta(s)+beta(t))/4+(f(s)+f(t)-fh)/(100*(s+h)*(t+h))))*(s+h)*(t+h)*G_(w)/pi/NII(s,t)-1))
    return "(3.4),(3.5) exact formulas for N_II",30,e
def cp():
    o=[]
    for T in (20,200,2000,20000):
        m=0
        for y in (0,0.25,0.375):
            for j in range(24):
                t=mp.mpc(T+(j+0.5)/12.,y)
                for s in (mp.mpf('-0.875'),mp.mpc(-0.5,0.375),mp.mpf(q),mp.mpc(0,3),mp.mpf(-9)):
                    m=max(m,abs(mp.sinpi(t)*(f(s)+f(t)-fh)/(25*pi*(t+h)))/mp.cosh(pi*y))
        o.append(mp.nstr(m,5))
    return "(4.1) sup |p||s+1/2|/cosh(pi Im t), Re t~20,200,2000,20000; limit "+mp.nstr(mp.sqrt(pi*mp.e)/(25*pi),5),360,o
def cG():
    o=[]
    for T in (10,100,1000):
        m=0
        for y in (-0.3,0,0.3):
            for s in (mp.mpf(q),mp.mpc(0,2),mp.mpc(-0.4,-1)):
                t=mp.mpc(T+0.37,y); w=s+t; m=max(m,T*abs(G_(1-s)*rg(t)*rg(1-w)/(G_(1-s)*mp.exp(s*mp.log(t))*mp.sinpi(w)/pi)-1))
        o.append(mp.nstr(m,4))
    return "(4.6) Re t*rel.err of G ~ Gamma(1-s)t^s sin(pi w)/pi, Re t=10,100,1000",9,o
def clog():
    o=[];o2=[]
    for Z in (5,10,20,40,80):
        m=m2=0
        for a in (0,0.5,1,1.3,1.5):
            z=Z*mp.expj(a); z=z if z.real>=1 else mp.mpc(1,mp.sqrt(Z*Z-1)); s=-z*z
            for tau in (mp.mpf('0.125'),mp.mpf('-0.125'),mp.mpc(0,0.125),mp.mpf('1e-6')):
                t=tau-h; V=G_(1-t)*mp.exp(mp.loggamma(1-s)-mp.loggamma(1-s-t)) if s.real<=1 else G_(1-t)*mp.exp(mp.loggamma(s+t)-mp.loggamma(s))*mp.sinpi(s+t)/mp.sinpi(s)
                K0=(s+h)*(V+(beta(s)+beta(t))/4)+(f(t)-fh)/(100*tau); m=max(m,Z**0.75*abs(K0/(-z*z*beta(t)/4)-1))
                fs=f(s); om=-fs/(100*K0)/(mp.sqrt(pi*mp.e)/(25*beta(t))*mp.exp(-2*z))-1; m2=max(m2,mp.sqrt(Z)*abs(om))
        o.append(mp.nstr(m,4)); o2.append(mp.nstr(m2,4))
    return "(5.2) |zeta|^(3/4)*rel.err of K_0 at |zeta|=5,10,20,40,80; (5.3) |zeta|^(1/2)|omega|: "+",".join(o2),20,o
JOBS=[c21,cR,c23,c24,c26,cresI,cbeta,cf,cexact,cp,cG,clog]
def run(i): 
    n,k,e=JOBS[i](); return "%-60s points %4d   max error %s"%(n,k,e if isinstance(e,list) else mp.nstr(e,3))
if __name__=="__main__":
    with Pool(12) as p:
        for l in p.imap(run,range(len(JOBS))): print(l,flush=True)
