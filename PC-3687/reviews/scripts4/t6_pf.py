# 6.3(v): continuation of f_k along arcs from the real axis; same k in f_k = k-t+O(1/k); product formula (PF)
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import cmath, math
setdps(50)
h=q(1,2)
e=acb(arb(10)**(-15))
def der(s,t):
    f0=NI(s,t); fp=NI(s+e,t); fm_=NI(s-e,t); gp=NI(s,t+e); gm=NI(s,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e)
def corr(s,t,it=14,lim=None):
    for i in range(it):
        f,fs,ft,fss=der(s,t); st=mid(f/fs)
        if lim is not None and abs(complex(st))>lim: return None
        s=mid(s-st)
        if abs(complex(st*acb(10)**24))<1: return s
    return None
def realzeros(x,K):
    # zeros f_0<...<f_K for real x>-1/2 by sign scan
    t=acb(x); out=[]
    xs=[]
    lo=-1/(x+.5)-3-1.5*max(x,0)
    n=int((K+3-lo)/0.02)
    def g(s): 
        v=NI(acb(s),t).real; return 1 if v>0 else -1
    s=lo; f=g(s+1e-7)
    while len(out)<=K and s<K+6:
        s2=s+0.01; f2=g(s2+1e-7)
        if f2!=f:
            a=acb(s+1e-7);b=acb(s2+1e-7);fa=f
            for _ in range(60):
                m=mid((a+b)*h)
                if (1 if NI(m,t).real>0 else -1)==fa: a=m
                else: b=m
            out.append(corr(mid((a+b)*h),t))
        s=s2; f=f2
    return out[:K+1]
def follow_arc(s,r,phi1,eta=0.15):
    phi=0.0; sg=1 if phi1>0 else -1;n=0
    while phi!=phi1:
        rot=acb(r)*acb(0,phi).exp(); t=-h+rot
        f,fs,ft,fss=der(s,t); sp=-ft/fs*acb(0,1)*rot
        rad=abs(complex(fs/fss)); d=min(0.05,eta*min(rad,0.4)/max(abs(complex(sp)),1e-12))
        new=phi+sg*d
        if (new-phi1)*sg>=0: new=phi1
        s2=corr(mid(s+sp*(new-phi)),-h+acb(r)*acb(0,new).exp())
        if s2 is None: raise RuntimeError('newton')
        s=s2;phi=new;n+=1
        if n>20000: raise RuntimeError('steps')
    return s
def main(r,phis,K=22,L=260):
    z0=realzeros(-0.5+r,K)
    assert len(z0)==K+1 and None not in z0,(len(z0))
    print('r=%.4f'%r,'real zeros at t=-1/2+r:',['%.3f'%complex(z).real for z in z0[:6]],'... f_K+t-K=%.4f'%(complex(z0[K]).real-0.5+r-K))
    for phi in phis:
        t=-h+acb(r)*acb(0,phi).exp(); tc=complex(t)
        fz=[follow_arc(z,r,phi) for z in z0]
        dev=[complex(fz[k]+t-k) for k in range(K+1)]
        mind=min(abs(complex(fz[i]-fz[j])) for i in range(K+1) for j in range(i))
        # further zeros k>K directly
        more=[]
        for k in range(K+1,L+1):
            s=corr(acb(k)-t,t); 
            assert s is not None and abs(complex(s+t-k))<.2
            more.append(s)
        worst=0
        for s in (acb('0.3','0.4'),acb('-3.2','1'),acb('5.45','-0.8')):
            w=s+t
            pref=q(3,4)**t if False else (q(3,4).log()*t).exp()
            P=pref*(t+h)*(s-fz[0])*(1-w).rgamma()
            allz=fz[1:]+more
            Ps=[]
            for i,z in enumerate(allz):
                k=i+1; P=P*(z-s)/(k-w)
                if k in (L//2,L): Ps.append(P)
            N=NI(s,t)
            r1=complex(Ps[0]/N); r2=complex(Ps[1]/N)
            ext=2*r2-r1     # Richardson, error O(1/L^2)
            worst=max(worst,abs(ext-1))
        print('  phi=%+.4f t=%.4f%+.4fi: max_k<=5|f_k+t-k|=%.3f, |f_K+t-K|=%.4f (K*dev=%.3f), min dist of zeros %.3f, (PF) rel.dev.(Richardson, 260 factors) %.1e'%(phi,tc.real,tc.imag,max(abs(x) for x in dev[:6]),abs(dev[K]),K*abs(dev[K]),mind,worst),flush=True)
if __name__=='__main__':
    r=float(sys.argv[1]); main(r,[float(x) for x in sys.argv[2:]])
