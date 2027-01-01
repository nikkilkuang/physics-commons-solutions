"""5.1 local maxima: folds of the thin-ring family at fixed hole, neutral thickness r0* of the exchange ring<->hole (dS/de=(M_r-Oc J_r)/T_c-2S_r), adversarially minimised over holes with |Omega_c|<=1.
Own formulas from r3_06 (per unit r0: M1,J1; per r0^2: S1). Also: fold where |Omega_c|>1, and the size of the neglected O(r0^2) terms (d(M_r,J_r)/d(hole) x d(hole)) relative to 2S_r."""
import numpy as np, sys, time
np.seterr(all='ignore'); pi=np.pi
def fam(r,a,b,ea,x,ea2=None):
    """arrays over x for both roots: Omega, M1,J1,S1,T1 (per r0), at fixed hole; ea=1-|a|"""
    y0=r*r; Xa=ea*(2-ea); m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); A0=(x+a*a)/Xa; C=2*m/(Xa**2*(x+b*b)); B0=b*b*(y0+a*a)*(1+y0)/y0; q=x+1+a*a+y0-B0/(x+b*b); qx=1+B0/(x+b*b)**2; dy=x-y0; P=dy*q/Xa**2; ell=1/dy+qx/q; k=1/(x+b*b)
    c2=-ell*A0-1/Xa-(ell-k)*C*a*a; c1=2*a*C*(ell-k); c0=ell*(1+A0-C)+1/Xa+C*k; D=c1*c1-4*c2*c0; sq=np.sqrt(np.maximum(D,0)); out=[]
    for O in ((-c1+sq)/(2*c2),(-c1-sq)/(2*c2)):
        N=1+(1-O*O)*A0-C*(1-a*O)**2; Kp=O*A0-a*C*(1-a*O); s=np.sqrt(P); ok=(D>0)&(q>0)&(N>0); F1=pi*s/2; J1=F1*Kp/N; M1=2*F1+O*J1; S1=2*pi**2*s/np.sqrt(N); T1=np.sqrt(N)/(4*pi); R=np.sqrt(A0+a*a*C)
        lim=np.minimum(np.minimum(R/np.sqrt(1+R*R),1),dy/(np.sqrt(x)+r)/np.sqrt(1+x)); out.append([np.where(ok,v,np.nan) for v in (O,M1,J1,S1,T1,lim)])
    return out
def folds(r,a,b,ea,n=6001):
    x=r*r*(1+np.logspace(-3,9,n)); res=[]
    y0=r*r; Tc=(r*(1+y0)*(1/(y0+a*a)+1/(y0+b*b))-1/r)/(2*pi); Oc=a*(1+y0)/(y0+a*a); O2=b*(1+y0)/(y0+b*b)
    for O,M1,J1,S1,T1,lim in fam(r,a,b,ea,x):
        f=M1/abs(J1); d=np.diff(f); i=np.where(d[1:]*d[:-1]<0)[0]+1
        for j in i:
            if abs(d[j])<1e-12*abs(f[j]) : continue
            res.append((x[j]/y0,O[j],(M1[j]-Oc*J1[j])/(2*S1[j]*Tc)/lim[j],Tc,Oc,O2,T1[j]/lim[j]/Tc))
    return res
if __name__=="__main__":
    print('r+=0.1,a=b=0:',[tuple(round(float(z),4) for z in f[:4]) for f in folds(.1,0.,0.,1.)])
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); t0=time.time(); best=9e9; cnt=0; nf=0; big=[]
    while time.time()-t0<70:
        r=10**rng.uniform(-3,2.5); cap=min(r*r,1); ea=1-cap*(1-10**rng.uniform(-6,0)) if rng.uniform()<.7 else 1-cap*rng.uniform(); ea=max(ea,1e-9); a=(1-ea)*rng.choice([-1,1]); b=cap*(1-10**rng.uniform(-6,0))*rng.choice([0,1]); b=min(b,1-1e-9)
        cnt+=1
        for f in folds(r,a,b,ea,3001):
            nf+=1
            if f[3]>0 and abs(f[4])<=1+1e-9 and f[2]<best: best=f[2]; print('eps*=%.4f  r+=%.4g a=%.6f b=%.6f x/r+^2=%.4g Omega_r=%.4f Omega_c1=%.4f T_r(eps=1)/T_c=%.3g'%(f[2],r,a,b,f[0],f[1],f[4],f[6]),flush=True)
    print('holes %d folds %d smallest eps* %.4f'%(cnt,nf,best))
