# Remark 2.2: the two examples of [GJ, Sec.7]; own formulas & continuation.
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import math, cmath
setdps(50)
h=q(1,2)
pi=acb.pi()
# 7.2 : nontrivial factor of the numerator
def H2(s,t): return (-s).rgamma()*(-t).rgamma()-(s+t)*(h-s).rgamma()*(h-t).rgamma()
# 7.1 : sum 1/(s-i^2) = (pi sqrt(s) cot(pi sqrt s) -1)/(2s);  numerator: S(s)+S(t) times sin(pi sqrt s)/(pi sqrt s) (entire)
def sc(s): r=s.sqrt(); return (pi*r).sin()/(pi*r)
def cs(s): r=s.sqrt(); return (pi*r).cos()
def H1(s,t): 
    # [ (cos - sinc)/(2s) ] * 1 + S(t)*sinc(s)
    St=(cs(t)/sc(t)-1)/(2*t)
    return (cs(s)-sc(s))/(2*s)+St*sc(s)
e=acb(arb(10)**(-14))
def der(H,s,t):
    f0=H(s,t); fp=H(s+e,t); fm_=H(s-e,t); gp=H(s,t+e); gm=H(s,t-e)
    fpp=H(s+e,t+e); fpm=H(s+e,t-e); fmp=H(s-e,t+e); fmm=H(s-e,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e),(fpp-fpm-fmp+fmm)/(4*e*e)
def corr(H,s,t):
    for i in range(12):
        f,fs,ft,fss,fst=der(H,s,t); st=mid(f/fs); s=mid(s-st)
        if abs(complex(st*acb(10)**22))<max(1,abs(complex(s))): return s
    return None
def follow(H,s,path,dpath,u0=0.0,u1=1.0,eta=0.12,rec=None):
    u=u0;n=0
    while u<u1:
        t=path(u); f,fs,ft,fss,fst=der(H,s,t)
        sp=-ft/fs*dpath(u)
        rad=abs(complex(fs/fss)); du=min(0.01,eta*rad/max(abs(complex(sp)),1e-30))
        un=min(u1,u+du)
        s2=corr(H,mid(s+sp*(un-u)),path(un))
        if s2 is None: raise RuntimeError
        s=s2;u=un;n+=1
        if rec is not None: rec.append((complex(path(u)),complex(s)))
        if n>60000: raise RuntimeError('steps')
    return s
def newton2(H,s,t):
    for i in range(60):
        f,fs,ft,fss,fst=der(H,s,t); det=fs*fst-ft*fss
        a=(f*fst-ft*fs)/det; b=(fs*fs-f*fss)/det
        s=mid(s-a); t=mid(t-b)
        if abs(complex(a*acb(10)**20))<max(1,abs(complex(s))) and abs(complex(b*acb(10)**20))<1: return s,t
    return None
def bisr(g,a,b):
    fa=g(a)
    for _ in range(160):
        m=(a+b)*h; m=mid(m)
        if (g(m)>0)==(fa>0): a=m
        else: b=m
    return mid((a+b)*h)
if __name__=='__main__':
    # c for 7.1
    c1=bisr(lambda t:((cs(t)/sc(t)-1)/(2*t)).real,acb(2),acb('2.1')); print('c(7.1)=',complex(c1).real)
    Sp=complex(ds(lambda t,_: (cs(t)/sc(t)-1)/(2*t),c1,acb(0))).real
    print('predicted |t-c| |s|^(1/2) ->',math.pi/(2*abs(Sp)),' and 1/(2 sqrt pi)=',1/(2*math.sqrt(math.pi)))
    for name,H,c,brk in (('7.2',H2,h,(acb(-500000),acb(0))),('7.1',H1,c1,(acb(-500000),acb(0)))):
        for r in (0.1,0.03):
            t0=c-acb(r)
            # real zero at t0
            K=1/(4*math.pi*r*r) if name=='7.2' else (math.pi/(2*abs(Sp)*r))**2
            g=lambda s:H(s,t0).real
            a=acb(-3*K-5); b=acb(-0.2*K)
            s0=bisr(g,a,b); s0=corr(H,s0,t0)
            pth=lambda u: c+acb(r)*(acb(0,1)*pi*(1-u)).exp()
            dp=lambda u: -acb(0,1)*pi*acb(r)*(acb(0,1)*pi*(1-u)).exp()
            rec=[]
            s1=follow(H,s0,pth,dp,rec=rec)
            mx=max(abs(z[1]) for z in rec)
            print(name,'r=',r,'f1(c-r)=%.4f'%complex(s0).real,'(leading %.4f)'%(-K),' -> f1(c+r)=',complex(s1),' max|f1| on half circle %.2f'%mx)
            # now move along the real axis behind c
            end=(0.97 if name=='7.2' else 3.9)
            c0=complex(c).real
            p2=lambda u: c+acb(r)+(acb(end)-c-acb(r))*u; d2=lambda u:(acb(end)-c-acb(r))
            rec=[]; s2=follow(H,s1,p2,d2,rec=rec)
            print('    along the real axis to',end,': f1=',complex(s2),' max|Im|',max(abs(z[1].imag) for z in rec),' range Re',min(z[1].real for z in rec),max(z[1].real for z in rec))
            p3=lambda u: c+acb(r)*(1-u)+acb(r/50)*u; d3=lambda u:-acb(r)+acb(r/50)
            rec=[]; s3=follow(H,s1,p3,d3,rec=rec)
            print('    along the real axis to c+r/50: f1=',complex(s3),' max|Im|',max(abs(z[1].imag) for z in rec),' max|f1|',max(abs(z[1]) for z in rec))
