"""T3: thin rings. (a) charges by numerical differentiation of F=2pi D |K| g(T,O2) with the exact Kerr-string potential; (b) table of Prop.4 with my own S*; (c) bound (4.2)
(d) which corrections are needed; (e) M=10 comparison; (f) flat ring; (g) J1>=Jhat for long rings"""
import numpy as np, mpmath as mp
from scipy.optimize import brentq
from mykerr import *
mp.mp.dps=30; P=mp.pi
# 4D Kerr string per unit rest length: E=mu, j=mu^2 chi, s=2 pi mu^2 (1+q), T=q/(4 pi mu(1+q)), w=chi/(2 mu(1+q)), q=sqrt(1-chi^2).  potential g=E-Ts-wj
def g_of(T,w):                      # invert (T,w)->(mu,chi):  w/T = 2 pi chi/q
    c=w/T/(2*P); q=1/mp.sqrt(1+c*c); chi=c*q; mu=q/(4*P*T*(1+q)); return mu-T*2*P*mu**2*(1+q)-w*mu**2*chi
def F(R,T,O1,O2):                   # grand potential = - int sqrt(-h) p ;  = 2 pi D * g(T/|K|,O2/|K|)
    D=R*mp.sqrt(1+R*R); K=mp.sqrt(1+R*R-O1**2*R*R); return 2*P*D*g_of(T/K,O2/K)
rng=np.random.default_rng(3); w=0
for _ in range(25):
    R=mp.mpf(float(10**rng.uniform(-2,2))); mu=mp.mpf(float(10**rng.uniform(-3,-1)))*R/mp.sqrt(1+R*R); chi=mp.mpf(float(rng.uniform(0.01,.99))); q=mp.sqrt(1-chi**2)
    K=mp.sqrt((1+R*R)/(2+3*R*R)); O1=mp.sqrt((1+R*R)*(1+3*R*R)/(R*R*(2+3*R*R))); T=K*q/(4*P*mu*(1+q)); O2=K*chi/(2*mu*(1+q))
    dR=mp.diff(lambda x:F(x,T,O1,O2),R)*R/F(R,T,O1,O2); S=-mp.diff(lambda x:F(R,x,O1,O2),T); J1=-mp.diff(lambda x:F(R,T,x,O2),O1); J2=-mp.diff(lambda x:F(R,T,O1,x),O2); M=F(R,T,O1,O2)+T*S+O1*J1+O2*J2
    ex=(3*P*mu*R*(1+R*R)**1.5,P*mu*R*R*mp.sqrt((1+3*R*R)*(2+3*R*R)),2*P*R*mu**2*chi*mp.sqrt(2+3*R*R),4*P**2*mu**2*R*mp.sqrt(2+3*R*R)*(1+q))
    w=max(w,abs(dR),*[abs(u/v-1) for u,v in zip((M,J1,J2,S),ex)])
print('(a) F-derived equilibrium and charges vs text: max rel dev %.1e'%w)
def ring(R,eps,chi):
    u=R*R; mu=eps*R/np.sqrt(1+u)/2; M=3*pi*mu*R*(1+u)**1.5; J1=pi*mu*u*np.sqrt((1+3*u)*(2+3*u)); d0=float(3*mp.pi*mp.mpf(mu)*R*(1+mp.mpf(R)**2)**mp.mpf(1.5)-mp.pi*mp.mpf(mu)*mp.mpf(R)**2*mp.sqrt((1+3*mp.mpf(R)**2)*(2+3*mp.mpf(R)**2)))
    J2=2*pi*R*mu*mu*chi*np.sqrt(2+3*u); S=4*pi**2*mu*mu*R*np.sqrt(2+3*u)*(1+np.sqrt(1-chi*chi)); return mu,M,J1,J2,d0-J2,S
print('(b) eps, max S_ring/S* (R,chi), [text], max of bound(4.2)^(1/2) at chi=0 and check ratio<=bound')
for eps,txt in ((.001,.025),(.01,.078),(.03,.135),(.1,.257),(.2,.462),(1/3,.770)):
    b=(0,);viol=0; ph={}
    for R in np.logspace(-3,3,61):
        for chi in (0,.2,.4,.6,.8,.95,1.):
            mu,M,J1,J2,d,S=ring(R,eps,chi); s,p=sstar(d,J1,J2); x=S/s; ph[p]=ph.get(p,0)+1
            if x>b[0]: b=(x,R,chi)
            if chi==0: viol+=x*x>(2.29*eps+6.31*eps*eps*R*R)/(1+R*R)*(1+1e-12)
    print('   %.4f  %.4f at R=%.3g chi=%.2f  [%.3f]  bound viol %d  phases %s'%(eps,b[0],b[1],b[2],txt,viol,ph))
print('(g) max r0 for J1>=Jhat(delta) at chi=0:'); 
for R in (.01,.3,1,3,10,100,1000):
    def h(L): mu,M,J1,J2,d,S=ring(R,np.exp(L),0.); s,a,e=SS(d); return np.log(J1)-np.log(pi*a*a/(4*e*e))
    e0=np.exp(brentq(h,-12,6)); mu,M,J1,J2,d,S=ring(R,e0,0.); print('   R=%g: eps_max=%.4f r0=%.4f  S_ring/S* there %.3f'%(R,e0,2*mu,S/sstar(d,J1,J2)[0]))
print('(e) M=10 published rings: J, S/S_GG, leading-order (R,eps), S/S_lead')
for J,A in ((7.4119,17.412),(7.4324,16.713),(7.4472,16.240),(7.4673,15.338),(7.5424,11.692),(7.4181,17.247),(7.4984,15.227),(7.6116,12.801),(7.7541,10.247),(7.9054,8.167)):
    u=brentq(lambda u:np.sqrt(u*(1+3*u)*(2+3*u))/(3*(1+u)**1.5)-J/10,1e-6,1e4); R=np.sqrt(u); mu=10/(3*pi*R*(1+u)**1.5); Sl=8*pi**2*mu*mu*R*np.sqrt(2+3*u); print('   J=%.4f S/S_GG=%.3f R=%.3f eps=%.3f S/S_lead=%.3f   S_lead/S_GG=%.3f'%(J,A/4/sstar(10-J,J,0)[0],R,2*mu*np.sqrt(1+u)/R,A/4/Sl,Sl/sstar(10-J,J,0)[0]))
print('(f) flat ring: eps -> area ratio exact/leading thin branch, fat branch')
for eps in (.03,.1,.12,4/27-1e-9):
    out=[]
    for lo,hi in ((1e-9,.5),(.5,.999999)):
        try: n=brentq(lambda n:n/(1+n)**3-eps,lo,hi); out.append('nu=%.3f %.3f'%(n,(1+n)*np.sqrt(1-n*n)))
        except ValueError: out.append('none')
    print('   eps=%.4f'%eps,out)
