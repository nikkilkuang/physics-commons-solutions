# (4.1),(4.2),(4.3): sup of |r0|, |(s+1/2)p|, |r| ; (4.6),(4.7) ; relation 1/16<=|G|<=7/16 at zeros
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
import t6_bp_core as c
from t4_scan import TD,newton
rng=np.random.default_rng(4)
for T0 in (100,1000,10**4,10**6,10**8):
    m0=mp_=mr=0
    for _ in range(60):
        tp=complex(rng.uniform(-1,1),rng.choice([-1,1])*0.375)
        td=Tdata(T0,tp)
        S=np.concatenate((0.25-rng.uniform(0,1,60)**4*20+1j*rng.uniform(-1,1,60)**3*20, 0.25+1j*np.linspace(-1,1,21), -0.5+0.375*np.exp(1j*np.linspace(0,2*np.pi,33)) ))
        r0=td.sn/np.pi*(beta_np(S)-td.b1mt); p=(td.sn*(fs(S)-FMH)+td.sf)/(25*np.pi*(S+0.5)*(td.t+0.5))
        ok=(S.real<=0.25+1e-12)
        out=ok&(np.abs(S+0.5)>=0.375-1e-9)
        m0=max(m0,np.abs(r0[out]).max()); mp_=max(mp_,np.abs((S+0.5)*p)[ok].max()); mr=max(mr,np.abs(r0+p)[out].max())
    print("T0=%.0e: sup|r0|=%.4f (claimed <=%.4f+o(1)), sup|(s+1/2)p|=%.4f (claimed 0.0662+o(1)), sup|r| on 3b region=%.4f (<0.75)"%(T0,m0,1.77803/np.pi*0.975,mp_,mr))
print("(4.7): sup |-4G/E + omega e^{1+omega-theta}| on |omega+1|<=1/2,|theta|<=1 around actual branch points")
for T0 in (2000,2*10**6,2*10**8,2*10**10):
    L0=np.log(T0); r=c.bp(np.log(L0/4)/L0,T0,-1/L0-np.log(L0/4)/L0)
    s,tp=r[0],r[1]; k=round((s+tp).real); Lam=np.log(T0+tp)
    # zeros with omega_j->-1: take t_j=t*, s_j=s*
    om0=Lam*(s+tp-k); mx=0
    for th in np.concatenate(([0],np.exp(1j*np.linspace(0,2*np.pi,13)))):
        td=Tdata(T0,tp+th/Lam); om=-1+0.5*np.exp(1j*np.linspace(0,2*np.pi,25))
        ss=k-tp+(om-th)/Lam; val=-4*td.G(ss)/td.E(ss)
        mx=max(mx,np.abs(val+om*np.exp(1+om-th)).max())
    print("   T0=%.0e Lambda=%.1f omega_j=%s sup dev=%.3f"%(T0,abs(Lam),np.round(om0,3),mx))
