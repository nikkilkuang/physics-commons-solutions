"""independent first-law test of the new lines without closed loops: at fixed (kappa,Omega1) the difference of Phi between lines of different Omega2 must be -int J2 dOmega2; J2 interpolated in Omega2 through all available lines"""
import json,numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
Q=json.load(open('scratch/r6b/rings_own.json')); A=[dict(r,t=t) for t in Q for r in Q[t] if r['z']<.01]
def line(o1,o2):
    L=sorted({round(r['kap'],4):r for r in A if abs(r['O1']-o1)<3e-5 and abs(r['O2']-o2)<2e-4}.values(),key=lambda r:r['kap']); k=np.log([r['kap'] for r in L]); return (np.exp(k[0]),np.exp(k[-1]),{n:CubicSpline(k,np.log([r[n] for r in L])) for n in ('Phi','J1','J2','S')}) if len(L)>3 else None
for o1,O2s,ks in ((1.03,(.7,1.,1.1,1.2),(.45,.47)),(1.03,(1.,1.1,1.2),(.45,.46,.47)),(1.05,(.7,1.,1.1,1.2,1.25),(.34,)),(1.05,(1.,1.1,1.2,1.25,1.3),(.33,)),(1.05,(1.,1.1,1.2),(.37,.40,.45)),(1.05,(1.1,1.2,1.25,1.3),(.32,.335)),(1.05,(1.2,1.25,1.3,1.5),(.26,.30,.33)),(1.03,(1.1,1.15,1.2,1.25),(.3,))):
    for k in ks:
        c=[(o,line(o1,o)) for o in O2s]; c=[(o,l) for o,l in c if l and l[0]*.999<k<l[1]*1.001]
        if len(c)<3: continue
        o=np.array([q[0] for q in c]); f=np.array([float(np.exp(q[1][2]['Phi'](np.log(k)))) for q in c]); J=np.array([float(np.exp(q[1][2]['J2'](np.log(k)))) for q in c]); g=np.polynomial.polynomial.Polynomial.fit(o,np.log(J/o),len(o)-1); q,w=np.polynomial.legendre.leggauss(12); out=[]
        for a,b,fa,fb in zip(o[:-1],o[1:],f[:-1],f[1:]): x=a+(b-a)*(q+1)/2; I=-(b-a)/2*np.sum(w*np.exp(g(x))*x); out.append('%.2f-%.2f: %+.1e (J2 term %.1e)'%(a,b,(fb-fa-I)/fa,abs(I)/fa))
        print('Omega1=%.2f kappa=%.3f: relative defect of Phi '%(o1,k),'; '.join(out))
# between Omega1=1.03 and 1.05,1.07,1.1 at fixed (kappa,Omega2): e^2 J1 is smooth in e
for o2,ks in ((1.,(.5,)),(1.1,(.36,.40,.45)),(1.2,(.25,.30,.40)),(1.25,(.21,.25,.30))):
    for k in ks:
        L=[(o1,line(o1,o2)) for o1 in (1.03,1.05,1.07,1.1)]; L=[(o,l) for o,l in L if l and l[0]*.999<k<l[1]*1.001]
        if len(L)<2: continue
        e=np.array([o-1 for o,_ in L]); J=np.array([float(np.exp(l[2]['J1'](np.log(k)))) for _,l in L]); f=np.array([float(np.exp(l[2]['Phi'](np.log(k)))) for _,l in L]); out=[]
        # include the limit e->0 value if available is not used; polynomial of degree n-1 in e for e^2 J1
        g=np.polynomial.polynomial.Polynomial.fit(e,e*e*J,len(e)-1); q,w=np.polynomial.legendre.leggauss(16); a,b=e[1],e[0]; x=a+(b-a)*(q+1)/2; I=-(b-a)/2*np.sum(w*g(x)/x**2); print('Omega2=%.2f kappa=%.3f: Phi(1.03)-Phi(1.05) against -int J1 dOmega1 (%d lines): relative defect %+.1e'%(o2,k,len(L),(f[0]-f[1]-I)/f[0]))
