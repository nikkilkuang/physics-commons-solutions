"""Saturns: no stored loop reaches the cold part.  Own test: at fixed kappa the difference of Phi between lines of different Omega1 (Omega2=0), and of different Omega2 (Omega1=1.12, 1.2), against the first law"""
import json,numpy as np
from scipy.interpolate import CubicSpline
Q=json.load(open('scratch/r6b/sats_own.json')); A=[dict(r,t=t) for t in Q for r in Q[t] if r['z']<.02]
def line(o1,o2):
    L=sorted({round(r['kap'],4):r for r in A if abs(r['O1']-o1)<3e-5 and abs(r['O2']-o2)<2e-4}.values(),key=lambda r:r['kap']); k=np.log([r['kap'] for r in L]); return (np.exp(k[0]),np.exp(k[-1]),{n:CubicSpline(k,np.log([max(r[n],1e-300) for r in L])) for n in ('Phi','J1','J2','S')}) if len(L)>3 else None
P=np.polynomial.polynomial.Polynomial; q,w=np.polynomial.legendre.leggauss(16)
for k in (1.36,1.45,1.6,2.0):
    L=[(o,line(o,0.)) for o in (1.055,1.075,1.12,1.2,1.4)]; L=[(o,l) for o,l in L if l and l[0]*.9995<k<l[1]]
    e=np.array([o-1 for o,_ in L]); J=np.array([float(np.exp(l[2]['J1'](np.log(k)))) for _,l in L]); f=np.array([float(np.exp(l[2]['Phi'](np.log(k)))) for _,l in L]); g=P.fit(e,e*e*J,len(e)-1); out=[]
    for i in range(len(e)-1): a,b=e[i+1],e[i]; x=a+(b-a)*(q+1)/2; I=-(b-a)/2*np.sum(w*g(x)/x**2); out.append('%.3f-%.3f %+.1e'%(1+b,1+a,(f[i]-f[i+1]-I)/f[i]))
    print('Omega2=0 kappa=%.2f:'%k,'; '.join(out))
for o1,k in ((1.12,1.34),(1.12,1.15),(1.2,1.3)):
    L=[(o,line(o1,o)) for o in (0.,.5,1.,1.25)]; L=[(o,l) for o,l in L if l and l[0]*.9995<k<l[1]]; o=np.array([z[0] for z in L]); f=np.array([float(np.exp(l[2]['Phi'](np.log(k)))) for _,l in L]); J=[float(np.exp(l[2]['J2'](np.log(k))))/o_ for o_,l in L if o_>0]; g=P.fit(o[o>0]**2,J,len(J)-1); out=[]
    for i in range(len(o)-1): a,b=o[i],o[i+1]; x=a+(b-a)*(q+1)/2; I=-(b-a)/2*np.sum(w*g(x**2)*x); out.append('%.2f-%.2f %+.1e (J2 term %.0e)'%(a,b,(f[i+1]-f[i]-I)/f[i],abs(I)/f[i]))
    print('Omega1=%.2f kappa=%.2f:'%(o1,k),'; '.join(out))
