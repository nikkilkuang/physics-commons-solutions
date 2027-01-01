"""limit strings: direct f against the first law along every new run (own integration), loops between different Omega2, E_in extrapolation with own choices"""
import json,sys,os,re,numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
pi=np.pi; D=sys.argv[1]
L=lambda t:[json.loads(l) for l in open(os.path.join(D,t+'.jsonl'))]
def integ(R):
    k=np.array([r['kap'] for r in R]); o=np.array([r['O2'] for r in R]); S=np.array([r['Se'] for r in R]); J=np.array([r['J2e'] for r in R]); X=np.c_[np.log(k),o]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]
    F=[0.]
    for i in range(len(R)-1): # corrected trapezoid with neighbours: 2-point Gauss on PCHIP of S,J along the run
        a=-(S[i]+S[i+1])/2*(k[i+1]-k[i])/(2*pi)-(J[i]+J[i+1])/2*(o[i+1]-o[i]); F.append(F[-1]+a)
    return np.array(F)
for t in ('LT11','LT115','LT12','LT12b','LT12c','LT117','LT118','QT115','LT125'):
    R=L(t); R=[r for i,r in enumerate(R) if i==0 or abs(r['kap']-R[i-1]['kap'])+abs(r['O2']-R[i-1]['O2'])>1e-7]; F=integ(R); f=np.array([r['f'] for r in R]); d=(f-f[0]-F)/f
    print('%-6s n=%d (%.4f,%.4f)->(%.4f,%.4f) f direct - first law, relative: max %.1e, at the end %.1e; kerr %.1e..%.1e'%(t,len(R),R[0]['kap'],R[0]['O2'],R[-1]['kap'],R[-1]['O2'],np.abs(d).max(),d[-1],min(r['kerr'] for r in R),max(r['kerr'] for r in R)))
# same point in different runs
A=[dict(r,t=t) for t in ('LT11','LT115','LT12','LT12b','LT12c','LT117','LT118','QT115','LT125','Z11','Z12h','Z12i','Z12j','Z10i','Z13') for r in L(t)]
seen=set()
for i,a in enumerate(A):
    for b in A[i+1:]:
        if a['t']!=b['t'] and abs(a['kap']/b['kap']-1)<1e-5 and abs(a['O2']-b['O2'])<1e-6 and (a['t'],b['t'],round(a['kap'],4),round(a['O2'],4)) not in seen:
            seen.add((a['t'],b['t'],round(a['kap'],4),round(a['O2'],4))); print('   common point %s/%s (%.4f,%.3f) n %s/%s dSe %+.1e df %+.1e dJe %+.1e ratio %.4f/%.4f kerr %.1e/%.1e xi2 %.0e/%.0e'%(a['t'],b['t'],a['kap'],a['O2'],a['n'],b['n'],b['Se']/a['Se']-1,b['f']/a['f']-1,b['J2e']/a['J2e']-1 if a['J2e'] else 0,a['ratio'],b['ratio'],a['kerr'],b['kerr'],a['xi2'],b['xi2']))
# E_in^2 extrapolations from limit_inner.txt
rows=[]
for l in open(D+'/limit_inner.txt'):
    m=re.match(r'\| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| .* \| ([\d.]+) \| ([\d.e+-]+) \| lim_(\w+?)(_k[\d.]+_O[\d.]+)? \|',l)
    if m: rows.append((m[6],float(m[1]),float(m[2]),float(m[3]),float(m[4]),float(m[5])))
for o in (0.,1.,1.1,1.15):
    q=sorted({r[2]:r for r in rows if r[1]==o and r[5]<6e-3 and not r[0].startswith(('LIM','QT'))}.values(),key=lambda r:r[2]); k=np.array([r[2] for r in q]); e=np.array([r[3] for r in q]); out=[]
    for n in (3,4,5,7):
        for deg in (1,2):
            if deg==2 and n<5: continue
            c=np.polyfit(k[:n],e[:n]**2,deg); z=[v.real for v in np.roots(c) if abs(v.imag)<1e-9 and v.real<k[0]]; out.append('%d pts deg %d: %.3f'%(n,deg,max(z)) if z else '%d pts deg %d: none'%(n,deg))
    print('E_in^2 -> 0 at Omega2=%.2f: '%o,'; '.join(out))
for kk in (.213,.16):
    q=sorted({r[1]:r for r in rows if abs(r[2]-kk)<4e-4 and r[1]>1.15}.values(),key=lambda r:r[1]); o=np.array([r[1] for r in q]); e=np.array([r[3] for r in q]); print('kappa',kk,'O2',o,'E_in^2',np.round(e**2,4),'zero: 2 pts %.4f, 3 pts %.4f, 5 pts deg2 %s'%(o[0]-e[0]**2*(o[1]-o[0])/(e[1]**2-e[0]**2),-np.polyval(np.polyfit(o[:3],e[:3]**2,1),0)/np.polyfit(o[:3],e[:3]**2,1)[0],np.roots(np.polyfit(o[:5],e[:5]**2,2))))
