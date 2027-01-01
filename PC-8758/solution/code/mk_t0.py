#!/usr/bin/env python3
"""zero-temperature directed polymer on the hierarchical (Migdal-Kadanoff) lattice: E' = min over K branches of (E1+E2), length doubles per step.
 distribution on a grid, K real. gives theta (sigma ~ 2^(n theta)) and the exponent of the leading correction from the disorder distribution: sigma_{n+1}/sigma_n = 2^theta (1 + c 2^(-n w)).
 translation: theta = alpha/z, z = 2-alpha  ->  alpha = 2 theta/(1+theta); correction exponent in L: omega = z w"""
import numpy as np,sys
from scipy.signal import fftconvolve
from scipy.interpolate import interp1d
def run(K,init,n=60,N=16384,W=12.0):
    x=np.linspace(-W,W,N); dx=x[1]-x[0]; p=init(x); p/=p.sum()*dx; m=(x*p).sum()*dx; s=np.sqrt(((x-m)**2*p).sum()*dx); S=[]; sk=[]
    def std(xx,q): # rescale density q on grid xx to zero mean, unit width on grid x
        d=xx[1]-xx[0]; q=np.maximum(q,0); q/=q.sum()*d; m=(xx*q).sum()*d; s=np.sqrt(((xx-m)**2*q).sum()*d); f=interp1d((xx-m)/s,q*s,kind='cubic',bounds_error=False,fill_value=0.); r=np.maximum(f(x),0); r/=r.sum()*dx; return r,s
    p,_=std(x,p); ls=0.0; out=[]
    for i in range(n):
        q=fftconvolve(p,p)*dx; q=np.maximum(q,0); xx=np.linspace(-2*W,2*W,2*N-1); d=xx[1]-xx[0]; q/=q.sum()*d; F=np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2*d)]); F/=F[-1]; r=K*q*np.exp((K-1)*np.log(np.maximum(1-F,1e-300))); p,s=std(xx,r); ls+=np.log(s); sk=(x**3*p).sum()*dx; ku=(x**4*p).sum()*dx-3; out.append((np.log(s)/np.log(2),sk,ku))
    return np.array(out)
g=lambda x: np.exp(-x*x/2); ex=lambda x: np.where(x>-1,np.exp(-(x+1)),0)*(x<9); exm=lambda x: np.where(x<1,np.exp(x-1),0)*(x>-9); un=lambda x: (np.abs(x)<1.73)*1.0; two=lambda x: np.exp(-(x-1)**2/.02)+np.exp(-(x+1)**2/.02); far=lambda x: np.exp(-(x-3)**2/.02)+.111*np.exp(-(x+.33)**2/.02)*9
if __name__=='__main__':
    for K in [float(v) for v in sys.argv[1].split(',')]:
        ref=run(K,g,n=120)[-1]; th=ref[0]; al=2*th/(1+th); z=2-al; print(f'K={K}: theta={th:.5f} alpha={al:.4f} skew={ref[1]:+.4f} kurt={ref[2]:+.4f}')
        for nm,f in (('gauss',g),('exp+',ex),('exp-',exm),('uniform',un),('two peaks',two)):
            o=run(K,f,n=40); d=np.abs(o-ref); w=[]
            for c in range(3):
                i=np.arange(3,40); ok=d[i,c]>3e-5; j=i[ok][:12]
                if len(j)>=4: w.append(-np.polyfit(j[len(j)//3:],np.log2(d[j[len(j)//3:],c]),1)[0])
                else: w.append(np.nan)
            print(f'   {nm:10s} w from theta_n, skewness, kurtosis: '+' '.join(f'{v:.3f}' for v in w)+'   omega=z w: '+' '.join(f'{z*v:.2f}' for v in w)+f'   |theta_n-theta| at n=2,4,6: '+' '.join(f'{d[k,0]:.4f}' for k in (2,4,6)))
