# Remark 2.3: number of turns that restores f_0 on circles |t+1/2|=r (own continuation, adaptive)
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import cmath, math
setdps(70)
h=q(1,2)
e=acb(arb(10)**(-20))
def Pn(s,t): return NI(s,t)
def derivs(s,t):
    f0=Pn(s,t); fp=Pn(s+e,t); fm_=Pn(s-e,t); gp=Pn(s,t+e); gm=Pn(s,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e)
def corr(s,t,maxit=12):
    for i in range(maxit):
        f,fs,ft,fss=derivs(s,t)
        st=mid(f/fs); s=mid(s-st)
        if abs(complex(st*acb(10)**30))<1: 
            return s
    return None
def follow(s,r,phi0,phi1,eta=0.15,log=False):
    phi=phi0; sg=1 if phi1>phi0 else -1; n=0
    while abs(phi-phi1)>0:
        t=-h+acb(r)*acb(0,phi).exp()
        f,fs,ft,fss=derivs(s,t)
        tp=acb(0,1)*acb(r)*acb(0,phi).exp()
        sp=-ft/fs*tp       # ds/dphi
        rad=abs(complex(fs/fss)) if abs(complex(fss))>0 else 1
        dphi=min(0.02, eta*min(rad,0.3)/max(abs(complex(sp)),1e-30))
        if abs(phi1-phi)<=dphi: dphi=abs(phi1-phi); new=phi1
        else: new=phi+sg*dphi
        s2=corr(mid(s+sp*(new-phi)),-h+acb(r)*acb(0,new).exp())
        if s2 is None: raise RuntimeError('newton')
        s=s2; phi=new; n+=1
        if n>200000: raise RuntimeError('too many steps')
    return s,n
def f0(r):
    # smallest real zero for t=-1/2+r : near -1/2-1/r-..
    t=-h+acb(r)
    a=-h-acb(1)/r-10; b=acb(0)
    g=lambda s:F(s,t).real
    fa=g(a)
    for _ in range(230):
        m=mid((a+b)*h)
        if (g(m)>0)==(fa>0): a=m
        else: b=m
    return mid((a+b)*h)
def turns(r,maxt=3):
    s0=f0(r); s=s0; out=[]
    for j in range(1,maxt+1):
        s,n1=follow(s,r,0.0,math.pi)   # phi = pi: closest double; the real point is approached to 1e-16
        mids=complex(s)
        s,n2=follow(s,r,-math.pi,0.0)
        out.append((mids,complex(s),n1+n2))
        if abs(complex(s-s0))<1e-15: return j,complex(s0),out
    return None,complex(s0),out
if __name__=='__main__':
    rs=[float(x) for x in sys.argv[1:]]
    for r in rs:
        j,s0,out=turns(r)
        print('r=%.10f f0=%.6f turns=%s'%(r,s0.real,j),' a=',['%.6f%+.2ei'%(o[0].real,o[0].imag) for o in out],' e=',['%.6f'%o[1].real for o in out],' steps',[o[2] for o in out],flush=True)
