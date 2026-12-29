# size of f and of df in the three lists of kind f: what does "amplitude of f <= ..." in README mean?
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys; sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np, check_random_surfaces as C
x0,L=np.log(C.r0),np.log(C.R)-np.log(C.r0); xh=np.linspace(0,1,321)[:,None]; t=np.linspace(0,np.pi,385)[None]
for name,AMP,seeds in (('small',0.,range(0,140,2)),('medium',.5,range(0,140,2)),('large',1.5,range(0,420,2))):
    sup=[];rat=[];fR=[];amps=[];lam=[]
    for s in seeds:
        (Nx,Nt,holes,handles),A,kind,amp=C.setup(s,AMP); modes=[c.cell_contents for c in A.__closure__ if isinstance(c.cell_contents,list)][0]
        f=sum(c*np.cos(m*np.pi*xh+ph)*np.cos(k*t) for c,k,m,ph in modes)
        X=x0+L*xh+0*t; a11,a22,a12=A(X,0*xh+t); tr=(a11+a22)/2; lam.append((tr+np.sqrt(np.maximum(tr**2-1,0))).max())
        amps.append(amp); rat.append(abs(f).max()); sup.append(amp*abs(f).max()); fR.append(amp*abs(f[-1]).max())
    print(f"{name}: factor amp in [{min(amps):.3f}, {max(amps):.3f}];  max|f|/amp in [{min(rat):.2f}, {max(rat):.2f}] (median {np.median(rat):.2f});  max|f| up to {max(sup):.2f};  cases with max|f| > 10^AMP: {sum(s>10**AMP for s in sup)} of {len(sup)};  max|f| on r=R up to {max(fR):.2f} (min {min(fR):.3f});  largest eigenvalue of A up to {max(lam):.1f}")
