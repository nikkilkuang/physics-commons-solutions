"""Referee check of (3.13a-c): convergence as delta->0 for rough (barely H^2) data.
f1 = A1 |x|^(beta) osc, f2 = f1 + G(x), gap G(x) = |x|^1.55 type; centre c = x_j with gap(c) = delta, so relative slope at c ~ delta^(0.355);
in addition a barely-H^2 singularity |x-c|^1.51 AT the centre in both graphs (so F_i'(X)-F_i'(0) ~ delta^(.51)), and slopes O(1/4) at |X'| ~ 1/delta."""
import numpy as np
gl,gw=np.polynomial.legendre.leggauss(12)
def panels(edges):
    a=edges[:-1,None];b=edges[1:,None]
    return ((a+b)/2+(b-a)/2*gl[None,:]).ravel(),((b-a)/2*gw[None,:]).ravel()
r=0.5
class Data:
    def __init__(s,al,th,c,b=1.0):
        s.al,s.th,s.c=al,th,c
        s.d=0.3*c**1.55                                    # gap at c
    # derivatives in physical variables as function of displacement s=x-c  (values relative to f_1(c))
    def sing(s,u,A): return A*np.abs(u)**1.51, A*1.51*np.sign(u)*np.abs(u)**0.51
    def base(s,x): return 0.1*np.abs(x)**1.53*np.sign(x),0.1*1.53*np.abs(x)**0.53
    def gap(s,x): return 0.3*np.abs(x)**1.55, 0.3*1.55*np.sign(x)*np.abs(x)**0.55
    def f(s,i,u):          # returns f_i(c+u)-f_1(c), f_i'(c+u)
        x=s.c+u; b,bp=s.base(x); b0,_=s.base(np.array(s.c)); q,qp=s.sing(u,0.05); v=b-b0+q; vp=bp+qp
        if i==1:
            g,gp=s.gap(x); q2,q2p=s.sing(u,0.03); v=v+g+q2; vp=vp+gp+q2p
        return v,vp
def K(X,Y,al): return (X*X+Y*Y)**(-al)
def KY(X,Y,al): return -2*al*Y*(X*X+Y*Y)**(-al-1)
sg=(-1,1)
psi=(np.polynomial.Polynomial([1,0,-1])**6)*np.polynomial.Polynomial([1,0.5]); p1=psi.deriv(1)
Xn,Xw=np.polynomial.legendre.leggauss(40)
def xnodes(X,D):
    # graded nodes in X' around X over J=(-(r+c)/delta,(r-c)/delta)
    LR=(r-D.c)/D.d-X; LL=(r+D.c)/D.d+X; q=0.45
    def gr(L):
        n=int(np.ceil(np.log(1e-14/L)/np.log(q))); return np.concatenate(([0.0],L*q**np.arange(n,-1,-1)))
    s1,w1=panels(gr(LR)); s2,w2=panels(gr(LL)); return np.concatenate((s1,-s2)),np.concatenate((w1,w2))  # X'-X, w
from scipy.special import gamma
def a_const(al): return -np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
def run(al,th,c):
    D=Data(al,th,c); d=D.d; a=a_const(al); lam=(0.0,(th[0]+th[1])*a)
    # Lambda
    sup=[0,0]; Q=np.zeros((2,2)); Qabs=0
    s0,w0=xnodes(0.0,D); ref=0
    f0=[D.f(k,d*s0) for k in (0,1)]
    refk=[sg[k]*th[k]*np.sum(w0*K(s0,(0-f0[k][0])/d,al)) for k in (0,1)]
    for X,w in zip(Xn,Xw):
        s,ww=xnodes(X,D); Xp=X+s; fk=[D.f(k,d*Xp) for k in (0,1)]
        for i in (0,1):
            fi,fip=D.f(i,np.array(d*X)); L=0
            for k in (0,1):
                Dik=(fi-fk[k][0])/d
                if i==k:
                    sm=np.abs(s)<1e-6*np.maximum(1,abs(X)); Dik=np.where(sm,-fip*s,Dik)
                L+=sg[k]*th[k]*np.sum(ww*K(s,Dik,al))-refk[k]
                q=d**-.5*np.sum(ww*KY(s,Dik,al)*(fk[k][1]-fip)**2); Q[i,k]+=w*p1(X)*q; Qabs=max(Qabs,abs(q))
            sup[i]=max(sup[i],abs(L-lam[i]))
    # relative slope at c
    sl=D.f(1,np.array(0.0))[1]-D.f(0,np.array(0.0))[1]
    return d,sup,Q,Qabs,sl/d**(1/3)
for al in (0.02,0.1,1/6):
    print(f"alpha={al:.4f}, theta=(1.3,0.6)   columns: delta, sup|Lam_1-0|, sup|Lam_2-lam2|, max|int psi' Q_ik|, sup|Q| (no cancellation), slope/delta^(1/3)")
    for c in (1e-2,1e-4,1e-6,1e-8,1e-10,1e-12):
        d,sup,Q,Qabs,sl=run(al,(1.3,0.6),c); print(f"   {d:.2e}  {sup[0]:.3e}  {sup[1]:.3e}  {abs(Q).max():.3e}  {Qabs:.3e}  {sl:.3f}   fit: delta^(2al)={d**(2*al):.2e} delta^(1/6)={d**(1/6):.2e}")
