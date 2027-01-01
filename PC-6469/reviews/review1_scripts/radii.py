import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
from scipy.optimize import brentq
base='sources/arXiv_1412.5680/src/'
def load(f):
    p=pymupdf.open(base+f)[0]; C=[]
    for d in p.get_drawings():
        P=np.array([(q.x,q.y) for it in d['items'] for q in it[1:] if hasattr(q,'x')])
        C.append((d,P))
    W=[(w[4],(w[0]+w[2])/2,(w[1]+w[3])/2) for w in p.get_text('words')]
    return C,W
def lead(kap,Om):
    # leading thin ring: Om^2-1=(1+2x)/(x(2+3x)), r0=sqrt((1+x)/(2+3x))/(2 kappa)
    x=brentq(lambda x:(1+2*x)/(x*(2+3*x))-(Om**2-1),1e-6,1e8); r0=np.sqrt((1+x)/(2+3*x))/(2*kap); return x,r0
for f,kap,Om in (('RADII_kappa_2_00000_omega_1_07704.pdf',2,1.07704),('RADII_kappa_1_00000_omega_1_05048.pdf',1,1.05048),('RADII_kappa_0_50000_omega_1_03750.pdf',.5,1.0375),('RADII_kappa_2_00000_omega_4_53557.pdf',2,4.53557)):
    C,W=load(f)
    big=[(i,d,P) for i,(d,P) in enumerate(C) if len(P)>100]
    # x ticks: long ticks at bottom frame: choose ticks y span 4.01
    ticks=sorted(set(round(P[0,0],2) for d,P in C if len(P)==2 and abs(P[0,0]-P[1,0])<1e-6 and 3.9<abs(P[0,1]-P[1,1])<4.2 and P[:,1].max()>600))
    yt=sorted(set(round(P[0,1],2) for d,P in C if len(P)==2 and abs(P[0,1]-P[1,1])<1e-6 and 3.9<abs(P[0,0]-P[1,0])<4.2 and P[:,0].min()<600))
    lab=[w for w in W]
    print('==',f); print(' xticks',ticks,' yticks',yt); print(' labels',[(a,round(b),round(c)) for a,b,c in lab][:22])
    for i,d,P in big: print('  curve',i,len(P),d.get('width'),d.get('dashes'),'x %.2f %.2f y %.2f %.2f'%(P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()))
    x,r0=lead(kap,Om); R=np.sqrt(x); eps=r0*np.sqrt(1+x)/R; Rp=lambda R:R*np.sqrt(2+3*R*R)
    print('  leading order: R=%.4f r0=%.4f eps=%.3f  R_par(center)=%.3f, R_par(R-+r0 sqrt(1+R^2))=%.3f %.3f'%(R,r0,eps,Rp(R),Rp(max(R-r0*np.sqrt(1+x),0)),Rp(R+r0*np.sqrt(1+x))))
