"""Kernel properties used in Theorem 1, for a list of sizes (default: every L from 6 to 256, then 384, 512; all larger L: kernel_large_L.py).  One line per L:
 (K0) c = 2<alpha>-<|g|^2>-2||Gbar_off|| > 0 (norm on zero-sum fields: max over q != 0);  (K1) min and max of alpha_psi;
 (K2) kappa = min_psi |gamma ^ gamma'| and Gamma = max(|gamma|,|gamma'|,|gamma''|), gamma=(G_m)_{m in B};
 (K3) zeros of 1-alpha_psi: number and smallest |slope| (two simple zeros => E|1-alpha|^{-theta} < infinity for theta<1);
 (K4) number of displacements m whose G_m^psi is constant in psi, and min over m of amplitude*|m|^2.
usage: kernel_all_L.py out.json [L ...]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, kernel
B=[(0,0),(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)]; NP=128
Ls=[int(x) for x in sys.argv[2:]] or list(range(6,257))+[384,512]; out=[]
P=np.linspace(0,np.pi/2,NP+1)[:-1]; n=np.fft.fftfreq(NP,1/NP); keep=np.abs(n)<NP//2-10; fine=(np.arange(1<<13)+.5)*(np.pi/2)/(1<<13); E=np.exp(4j*fine[:,None]*n[None,keep])
for L in Ls:
    g=np.zeros((NP,len(B))); mean=0; hi=np.full((L,L),-np.inf); lo=-hi; g2=0; rs=0
    for i,p in enumerate(P):
        k=kernel.ob_kernel(L,p); g[i]=[k[m[0]%L,m[1]%L] for m in B]; mean=mean+k/NP; hi=np.maximum(hi,k); lo=np.minimum(lo,k); g2+=(k**2).sum()/NP; rs=max(rs,abs(k.sum()))
    f=np.fft.fft(g,axis=0)/NP; tail=np.abs(f[~keep]).max(); D=[(E@((4j*n[keep,None])**d*f[keep])).real for d in (0,1,2)]; al=-D[0][:,0]; dal=-D[1][:,0]
    kap=np.sqrt(np.maximum((D[0]**2).sum(1)*(D[1]**2).sum(1)-(D[0]*D[1]).sum(1)**2,0)).min(); Gam=max(np.linalg.norm(d,axis=1).max() for d in D); z=np.where((1-al)*(1-np.roll(al,-1))<=0)[0]
    s=np.fft.fft2(mean).real+al.mean(); s[0,0]=0; c=2*al.mean()-g2-2*np.abs(s).max(); x=np.minimum(np.arange(L),L-np.arange(L)); r2=x[:,None]**2+x[None,:]**2; r2[0,0]=1; amp=hi-lo
    r=dict(L=L,c=float(c),g2=float(g2),amin=float(al.min()),amax=float(al.max()),kappa=float(kap),Gamma=float(Gam),zeros=len(z),slope=float(np.abs(dal[z]).min()),const=int((amp<1e-9).sum()),amp=float((amp*r2).min()),rowsum=float(rs),tail=float(tail)); out.append(r); json.dump(out,open(sys.argv[1],'w'))
    print('L=%3d c=%.4f <|g|^2>=%.4f alpha=[%.4f,%.4f] kappa=%.4f Gamma=%.3f zeros=%d slope=%.3f constant m: %d min amp*|m|^2=%.4f (row sum %.0e, Fourier tail %.0e)'%(L,c,g2,al.min(),al.max(),kap,Gam,len(z),r['slope'],r['const'],r['amp'],rs,tail),flush=True)
print('%d sizes: min c=%.4f max <|g|^2>=%.4f min alpha=%.4f max alpha=%.4f min kappa=%.4f max Gamma=%.3f zeros in %s min slope=%.3f max constant m=%d min amp=%.4f'%(len(out),min(r['c'] for r in out),max(r['g2'] for r in out),min(r['amin'] for r in out),max(r['amax'] for r in out),min(r['kappa'] for r in out),max(r['Gamma'] for r in out),sorted({r['zeros'] for r in out}),min(r['slope'] for r in out),max(r['const'] for r in out),min(r['amp'] for r in out)))
