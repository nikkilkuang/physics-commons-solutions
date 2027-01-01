import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
from scipy.optimize import brentq
pi=np.pi; kap=5.
p=pymupdf.open('sources/arXiv_1412.5680/src/PHI_RINGS_kappa_5_00000.pdf')[0]; dr=p.get_drawings()
def pts(i): return np.array([(q.x,q.y) for it in dr[i]['items'] for q in it[1:] if hasattr(q,'x')])
fx=lambda x:(x-64.0)/24.5465
g=pts(0); O=fx(g[:,0]); Y=409.08-g[:,1]
def kerr_phi(Om):
    # small hole at kappa=5, angular velocity Om: r in (0,r_-)
    a2=lambda r: r*(1-kap*r+2*r*r)/(kap-r)
    f=lambda r: np.sqrt((kap-r)*(1-kap*r+2*r*r)/r)-Om
    rm=(kap-np.sqrt(kap**2-8))/4; r=brentq(f,1e-9,rm*(1-1e-12)); a=np.sqrt(a2(r)); m=(r*r+a*a)*(1+r*r)/2; X=1-a*a
    M=pi*m*(3-a*a)/(4*X*X); J=pi*a*m/(2*X*X); S=pi**2*r*(r*r+a*a)/(2*X); return M-kap*S/(2*pi)-Om*J
k=(O>0.3)&(O<20); sc=np.array([Y[i]/kerr_phi(O[i]) for i in np.where(k)[0]]); print('y-scale from the exact Kerr curve: %.3f +- %.3f units per Phi (spread %.1e)'%(np.median(sc),sc.std(),sc.std()/np.median(sc)))
scale=np.median(sc)
C=pts(1); Oc=fx(C[:,0]); Pc=(409.08-C[:,1])/scale
dots=[]
for d in dr:
    if d['type']=='f' and d.get('fill')==(0.0,0.0,0.0):
        P=np.array([(q.x,q.y) for it in d['items'] for q in it[1:] if hasattr(q,'x')])
        if abs(np.ptp(P[:,0])-4.5)<.2: dots.append(((P[:,0].min()+P[:,0].max())/2,(P[:,1].min()+P[:,1].max())/2))
dots=np.array(dots); print('dots',len(dots),'curve range Omega %.3f..%.3f'%(Oc.min(),Oc.max()))
print('  Omega   Phi_num   | leading order: R   r0    eps   Phi_lead   Phi_num/Phi_lead   (ratio-1)/eps')
o=np.argsort(Oc); last=0
for om,ph in zip(Oc[o],Pc[o]):
    if om<1.001 or abs(om-last)<0.04*(om-0.98) : continue
    last=om; x=brentq(lambda x:(1+2*x)/(x*(2+3*x))-(om*om-1),1e-7,1e8); r0=np.sqrt((1+x)/(2+3*x))/(2*kap); mu=r0/2; F=pi*mu*np.sqrt(x*(1+x)); eps=r0*np.sqrt(1+x)/np.sqrt(x)
    if om<8: print('%8.4f %9.5f | %.4f %.4f %.4f %9.5f  %.4f  %.3f'%(om,ph,np.sqrt(x),r0,eps,F,ph/F,(ph/F-1)/eps))
