"""T9 (context for Sec. 4.2/4.3; Sec. 6 itself is not under review): own trapezoid/Simpson-free first-law integration of the author's ring data L*, C* (O2=0):
Phi(kappa,Omega): dPhi=-S dT-J dO, started at the smallest ring from Phi0=(TS+OJ)/2/(1+1.5R^2) (flat Smarr, leading AdS correction).  E=Phi+TS+OJ. Compare at the same (E,J): S/S_leading and S/S*"""
import json,numpy as np
from scipy.optimize import brentq
from mykerr import *
def load(t): return [json.loads(l) for l in open('solution/data/%s.jsonl'%t)]
rows=[]
for tag in ('13','15','17','19','21','23','26','30','36','45'):
    L=[r for r in load('L'+tag) if abs(r['O2'])<1e-12]
    try: L+= [r for r in load('C'+tag) if abs(r['O2'])<1e-12]
    except FileNotFoundError: pass
    P=[]                                            # keep the path order, drop repeated points (keep the last copy)
    for r in L:
        if P and abs(np.log(r['kap']/P[-1]['kap']))+abs(np.log((r['O1']-1)/(P[-1]['O1']-1)))<1e-9: P[-1]=r
        else: P.append(r)
    P=[r for r in P if r['xi2']<1e-2]
    k=np.array([r['kap'] for r in P]); O=np.array([r['O1'] for r in P]); S=np.array([r['S'] for r in P]); J=np.array([r['J1'] for r in P]); T=k/2/pi
    u0=brentq(lambda u:(1+2*u)/(u*(2+3*u))-(O[0]**2-1),1e-8,1e8); R0=np.sqrt(u0); Phi=[(T[0]*S[0]+O[0]*J[0])/2/(1+1.5*R0**2)]
    for i in range(1,len(P)):                       # log-log interpolation of S,J on the segment, 20 sub-steps
        s=np.linspace(0,1,21); lT=np.log(T[i-1])+s*np.log(T[i]/T[i-1]); lo=np.log(O[i-1]-1)+s*np.log((O[i]-1)/(O[i-1]-1)); lS=np.log(S[i-1])+s*np.log(S[i]/S[i-1]); lJ=np.log(J[i-1])+s*np.log(J[i]/J[i-1])
        f=np.exp(lS); g=np.exp(lJ); t=np.exp(lT); o=np.exp(lo); Phi.append(Phi[-1]-np.sum((f[1:]+f[:-1])/2*np.diff(t))-np.sum((g[1:]+g[:-1])/2*np.diff(o)))
    Phi=np.array(Phi); E=Phi+T*S+O*J; d=E-J
    for i in range(len(P)):
        if d[i]<=0: continue
        try: u=brentq(lambda u:np.sqrt(u*(1+3*u)*(2+3*u))/(3*(1+u)**1.5)-J[i]/E[i],1e-9,1e7)
        except ValueError: continue
        R=np.sqrt(u); mu=E[i]/(3*pi*R*(1+u)**1.5); Sl=8*pi**2*mu*mu*R*np.sqrt(2+3*u); st=sstar(d[i],J[i],0.); Jh=(lambda s,a,e:pi*a*a/(4*e*e))(*SS(d[i])); rows.append((2*mu*np.sqrt(1+u)/R,R,k[i],O[i],E[i],J[i],S[i]/Sl,S[i]/st[0],Sl/st[0],J[i]/Jh,P[i]['xi2'],Phi[i]))
rows=np.array(rows); print('points',len(rows),' Phi>0 for all:',(rows[:,-1]>0).all(),' min J/Jhat(delta) = %.3f'%rows[:,9].min())
print('  eps    R     kappa  Omega   E       J       S/S_lead(E,J)  S/S*   S_lead/S*  J/Jhat')
for lo,hi in ((0,.075),(.075,.09),(.09,.1),(.1,.11),(.11,.125),(.125,.15)):
    q=rows[(rows[:,0]>=lo)&(rows[:,0]<hi)]
    if len(q)==0: continue
    for i in sorted({int(np.argmin(q[:,1])),int(np.argmax(q[:,1])),int(np.argmax(q[:,7])),int(np.argmax(q[:,6]))}): print('  %.3f %6.2f %6.2f %6.3f %8.4g %8.4g  %6.3f       %6.3f  %6.3f   %.3g'%tuple(q[i][:10]))
q=rows[rows[:,0]<=.1]; print('eps<=0.1: n=%d, max S/S* = %.3f, max S/S_lead = %.3f, R range %.2f-%.2f ; fit (S/S_lead-1)/eps range %.2f - %.2f'%(len(q),q[:,7].max(),q[:,6].max(),q[:,1].min(),q[:,1].max(),((q[:,6]-1)/q[:,0]).min(),((q[:,6]-1)/q[:,0]).max()))
print('eps<=0.1: min S/S_lead = %.3f at eps=%.3f R=%.2f ; min eps %.3f; largest R among eps<=0.1: %.2f'%(q[:,6].min(),q[np.argmin(q[:,6]),0],q[np.argmin(q[:,6]),1],q[:,0].min(),q[:,1].max())); print('all: max S/S* = %.3f at'%rows[:,7].max(),rows[np.argmax(rows[:,7])][:6].round(3))
