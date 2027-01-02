"""Numerical check of the sign in Proposition 2: linking numbers lk(gamma,B) in S^3 (oriented by lambda^dlambda) from the Gauss integral after radial and stereographic projection,
against the winding of W_* along gamma.  Calibration: two orbits of the Reeb flow of the round sphere must give +1.      usage: link_check.py"""
import sys, numpy as np, actionmap as am
from rtbp import params
from rtbp import _A,_B
from scan1 import find_B, v_axis, orbitB_samples
rng=np.random.default_rng(5); rec=[]; orig=am.link
def wrap(s,T,*a): l=orig(s,T,*a); rec.append((np.array(s),T,l[0])); return l
am.link=wrap
def frame(rng):                                    # projection point N and v1,v2,v3 with (-N,v1,v2,v3) positive for dlambda^2, i.e. negative in the order (Z1,Z2,w1,w2)
    Q,_=np.linalg.qr(rng.normal(size=(4,4))); N=Q[:,0]; V=Q[:,1:].copy()
    if np.linalg.det(np.column_stack([-N,V]))>0: V[:,0]*=-1
    return N,V
def proj(p,N,V): p=p/np.linalg.norm(p,axis=1)[:,None]; return p@V/(1-p@N)[:,None]
def gauss(a,b):                                    # closed curves sampled uniformly in time; derivative by FFT, trapezoidal rule
    d=lambda q: np.real(np.fft.ifft(np.fft.fft(q,axis=0)*(2j*np.pi*np.fft.fftfreq(len(q),1/len(q)))[:,None],axis=0))/len(q)
    da,db=d(a),d(b); r=a[:,None,:]-b[None,:,:]; return (r*np.cross(da[:,None,:],db[None,:,:])).sum(2).__truediv__((r**2).sum(2)**1.5).sum()/(4*np.pi)
t=2*np.pi*np.arange(400)/400; hopf=lambda p: np.cos(t)[:,None]*p+np.sin(t)[:,None]*np.array([p[2],p[3],-p[0],-p[1]])
print("calibration with round Reeb orbits (must be +1):",["%.6f"%gauss(proj(hopf(rng.normal(size=4)),N,V),proj(hopf(rng.normal(size=4)),N,V)) for N,V in [frame(rng) for i in range(3)]])
bad=n=0
for mu,fac in [(0.001,1.1),(0.3,1.02),(0.7,1.3),(0.99,1.1)]:
    rec.clear(); am.run(mu,fac,400,150); k=am.run.__globals__['crit'](mu)[2]*fac; c,kap,Gam=params(mu,k); x,T,Ac,e=find_B(mu,k); B=orbitB_samples(x,v_axis(x,-1.0,c,kap,Gam),c,kap,Gam,_A,_B,T,1200,4)[:,:4]
    for s,TT,l in rec:
        if abs(l-round(l))>1e-3 or TT>3.2*T: continue                                      # B itself and its covers have no linking number with B
        m=1600; K=np.zeros((12,5)); tmp=np.zeros(5); g=np.zeros((m,4)); y=s.copy()
        for i in range(m):
            g[i]=y[:4]
            for j in range(3): am.rk8(y,TT/(3*m),c,kap,Gam,_A,_B,K,tmp)
        N,V=frame(rng); L=gauss(proj(g,N,V),proj(B,N,V)); n+=1; ok=abs(L-l)<0.02; bad+=not ok
        print("mu=%-6g k/k_c=%-5g period/T_B=%.4f  winding of W_*: %.4f   Gauss linking number: %.4f  %s"%(mu,fac,TT/T,l,L,'' if ok else '<-- differs'),flush=True)
print("orbits compared: %d, differences: %d"%(n,bad))
