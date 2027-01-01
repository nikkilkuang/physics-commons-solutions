#!/usr/bin/env python3
"""Numerical illustration of Lemmas E2, E3 (type I horizon BTZxS2, SO(3)xU(1) symmetry, any Chern-Simons coupling): solutions with a_z = r^n(1+...), B0=1, w1=-sqrt(H), y=2 mu B0/w1.
y<0: n=-1-y (case beta); y>0: n=y (case alpha).  Series at r=0 in t=r^{2n} from (a)-(i) (tilt B'(0)=0), then the full second-order system for (G_AB, D, A_A) in proper distance s; the first integrals are not used in the integration but monitored.
Printed for y<0: where D-ln a reaches -2.5, whether g(xi,xi)<0, q<0, a_v a_v'>0, D'<0 hold on the whole way, relative errors of (E9), (E13).
Usage: thmE_monotone.py [H y]   (default: eight horizons with |lambda| from 1.02 to 4.11, and three with y>0)"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ.setdefault(k,'1')
import sys,numpy as np
from scipy.integrate import solve_ivp
def series(H,y,K=24):
    w1=-np.sqrt(H); mu=y*w1/2; n=-1-y if y<0 else y; l=(H-4/3)/2; a2=1/(4/3-l); h0=H; J=a2*w1; kap=mu*a2; p=a2
    k_=np.arange(K+1); th=2*n*k_; mul=lambda a,b: np.convolve(a,b)[:K+1]; one=np.eye(1,K+1)[0]; sh=lambda a: np.r_[0,a[:-1]]          # th = r d/dr on t^k ; sh = multiplication by t
    def ex(s):
        o=np.zeros(K+1); o[0]=np.exp(s[0])
        for m in range(1,K+1): o[m]=sum(j*s[j]*o[m-j] for j in range(1,m+1))/m
        return o
    def res(B,d,A,F):                                    # a_z=r^n A, f=h0 r^2 F, D=ln a+d
        U=a2*ex(B+2*d); Ui=ex(-B-2*d)/a2; e2=ex(-2*B); t2=sh(mul(A,A)); wp=mul(mul(e2,Ui),J*one+4*kap*t2); E2=4*kap**2*mul(mul(Ui,Ui),t2); W2=mul(ex(2*B),mul(wp,wp))
        dA=(n+th)*A; P2=h0*sh(mul(mul(F,e2),mul(dA,dA))); b2=ex(-4*d)
        al=l*one+2/3*b2+4/3*E2+W2/2+2/3*P2; be=l*one+2/3*b2-2/3*E2-W2/2-4/3*P2; ga=l*one+ex(-2*d)/a2-4/3*b2-2/3*E2+2/3*P2
        return np.array([h0*(1+th)*mul(U,mul(F,th*B))-mul(U,be), h0*(1+th)*mul(U,mul(F,th*d))-mul(U,ga), h0*(n+1+th)*mul(mul(U,F),mul(e2,dA))-2*kap*mul(A,wp+2*kap*Ui), h0*(1+th)*mul(U,(2+th)*F)-2*mul(U,al)])
    B=np.zeros(K+1); d=np.zeros(K+1); A=one.copy(); F=one.copy(); S=[B,d,A,F]
    assert np.abs(res(*S)[:,0]).max()<1e-12
    for m in range(1,K+1):                               # the coefficients of order m enter linearly
        r0=res(*S)[:,m]; M=np.empty((4,4))
        for i in range(4): S[i][m]=1; M[:,i]=res(*S)[:,m]-r0; S[i][m]=0
        c=np.linalg.solve(M,-r0)
        for i in range(4): S[i][m]=c[i]
    wp=mul(mul(ex(-2*B),ex(-B-2*d)/a2),J*one+4*kap*sh(mul(A,A)))
    return dict(n=n,mu=mu,l=l,a2=a2,h0=h0,J=J,kap=kap,p=p,B=B,d=d,A=A,F=F,wp=wp,ex=ex,mul=mul)
def rhs(s,Y,l,p,kap):
    G=np.array([[Y[0],Y[1]],[Y[1],Y[2]]]); K=np.array([[Y[3],Y[4]],[Y[5],Y[6]]]); D,D1=Y[7],Y[8]; a1=Y[9:11]
    det=G[0,0]*G[1,1]-G[0,1]**2; up=np.array([G[1,1]*a1[0]-G[0,1]*a1[1],-G[0,1]*a1[0]+G[0,0]*a1[1]])/det; q=up@a1; B2=p*p*np.exp(-4*D); t=K[0,0]+K[1,1]+2*D1; c=l+2/3*(q+B2); V=np.sqrt(-det)*np.exp(2*D)
    dK=-t*K+c*np.eye(2)-2*np.outer(up,a1); dD1=-t*D1+np.exp(-2*D)+c-2*B2; dup=np.array([2*kap*a1[1],-2*kap*a1[0]])/V-t*up; dG=2*G@K
    return np.r_[dG[0,0],dG[0,1],dG[1,1],dK.ravel(),D1,dD1,dG@up+G@dup,a1]
def run(H,y,stop=2.5,tt=0.02):
    c=series(H,y); n=c['n']; lam=abs(c['mu'])*np.sqrt(3)/2; lna=0.5*np.log(c['a2'])
    if y>0:                                              # case alpha: D=ln a and g_vv=0 as series
        ww=c['wp']/(1+2*n*np.arange(len(c['wp']))); X=-c['h0']*c['F']+c['mul'](c['mul'](ww,ww),c['ex'](2*c['B']))
        print('H=%.4f y=%+.2f |lambda|=%.4f: a_z=r^%.4g+..., largest coefficient of D-ln a: %.0e, of g(xi,xi)/r^2: %.0e, of a_z: %.2f'%(H,y,lam,n,np.abs(c['d']).max(),np.abs(X).max(),np.abs(c['A'][1:]).max())); return
    r=tt**(1/(2*n)); k=np.arange(len(c['B'])); tk=tt**k; ev=lambda q: q@tk; dv=lambda q: (2*n*k*q)@tk/r; kap,J,l,p=c['kap'],c['J'],c['l'],c['p']
    B,D=ev(c['B']),lna+ev(c['d']); f=c['h0']*r*r*ev(c['F']); fr=c['h0']*(2*r*ev(c['F'])+r*r*dv(c['F'])); Br,Dr=dv(c['B']),dv(c['d']); az=r**n*ev(c['A']); P=r**(n-1)*(((n+2*n*k)*c['A'])@tk)
    w=r*((c['wp']/(1+2*n*k))@tk); wr=ev(c['wp']); U=np.exp(B+2*D); E=-2*kap*az/U; e2=np.exp(2*B); av=-U*(w*E+f*P/e2)/(2*kap); sf=np.sqrt(f)
    G=np.array([[-f+w*w*e2,w*e2],[w*e2,e2]]); Gr=np.array([[-fr+2*w*wr*e2+2*Br*w*w*e2,wr*e2+2*Br*w*e2],[wr*e2+2*Br*w*e2,2*Br*e2]]); K=0.5*np.linalg.inv(G)@Gr*sf
    Y0=np.r_[G[0,0],G[0,1],G[1,1],K.ravel(),D,Dr*sf,(E+w*P)*sf,P*sf,av,az]
    ends=[lambda s,Y: Y[7]-lna+stop, lambda s,Y: Y[7]-lna-stop]
    for e in ends: e.terminal=True
    sol=solve_ivp(lambda s,Y: rhs(s,Y,l,p,kap),(0,30),Y0,method='DOP853',rtol=1e-11,atol=1e-13,events=ends); Y=sol.y
    det=Y[0]*Y[2]-Y[1]**2; V2=-det*np.exp(4*Y[7]); V=np.sqrt(V2); q=(Y[2]*Y[9]**2-2*Y[1]*Y[9]*Y[10]+Y[0]*Y[10]**2)/det
    e13=np.abs(V2*q+kap*J*Y[0]).max()/np.abs(kap*J*Y[0]).max(); e9=max(np.abs(V*(Y[2]*Y[9]-Y[1]*Y[10])/det-2*kap*Y[12]).max(),np.abs(V*(-Y[1]*Y[9]+Y[0]*Y[10])/det+2*kap*Y[11]).max())/np.abs(2*kap*Y[11:13]).max()
    print("H=%.4f y=%.2f |lambda|=%.4f: D-ln a=%+.6f r^%.4g+...; %s, D-ln a=%.2f at distance %.4f from r=%.3f; on the way g(xi,xi)<0:%s q<0:%s a_v a_v'>0:%s D'<0:%s; rel. errors (E9) %.0e, (E13) %.0e"%(H,y,lam,c['d'][1],2*n,
        'S2 shrinks' if len(sol.t_events[0]) else 'S2 GROWS' if len(sol.t_events[1]) else 'no end reached',Y[7,-1]-lna,sol.t[-1],r,(Y[0]<0).all(),(q<0).all(),(Y[9]*Y[11]>0).all(),(Y[8]<0).all(),e9,e13),flush=True)
if __name__=='__main__':
    if len(sys.argv)>2: run(float(sys.argv[1]),float(sys.argv[2]))
    else:
        for H,y in [(1.4,-2),(9/4,-2),(3.9,-2),(16/9,-3),(3.5,-3),(1.5,-4),(2.5,-6),(2,-3.5),(9/4,1),(3,2),(2,2.5)]: run(H,y)
