"""Do the finite-Omega1 rings approach the limit strings?  e=Omega1-1; e S, e^2 J1, e J2 and S/S* on the lines of constant Omega1 at the same (kappa,Omega2), polynomial extrapolation to e=0 against the limit solutions; condition on J1 of (6.3)."""
import json,numpy as np
from scipy.interpolate import CubicSpline
D='scratch/review5/solution/data/'; z=json.load(open(D+'rows_rings.json'))['rows']; A=[dict(r,tag=t) for t in z for r in z[t]]; pi=np.pi
LIM={0.:('LB','M3','Y1','Y6','LT4'),.5:('Z05',),1.:('Z10h','Z10i'),1.1:('Z11','LT11'),1.2:('Z12h','Z12i','Z12j','LT12','LT12b'),1.25:('LT125',),1.3:('Z13',),1.5:('Z15j',)}
def lim(o2,kc=4e-3):
    L=[]
    for t in LIM[o2]: L+=[json.loads(l) for l in open(D+t+'.jsonl')]
    L=[r for r in L if abs(r['O2']-o2)<1e-9 and r['kerr']<kc]; return sorted(L,key=lambda r:r['kap'])
def line(o1,o2):
    L=sorted({round(r['kap'],3):r for r in sorted([r for r in A if abs(r['O1']-o1)<2e-4 and abs(r['O2']-o2)<1e-3],key=lambda r:-r['kerr'])}.values(),key=lambda r:r['kap']); return L
mf=1e9
for o2 in LIM:
    for r in lim(o2): DD=2*r['f']+r['kap']*r['Se']/(2*pi)+o2*r['J2e']; b=r['J2e']/DD; mf=min(mf,r['f']/((1-b*b)**3*DD**2/(pi*(1+b*b))))
print('smallest f/(J1 needed for (6.3)) over all limit strings with kerr<4e-3: %.3f'%mf)
for o2,ks in ((0.,(1.0,1.2,1.5,2.0)),(1.,(.55,.6,.7,.9)),(1.2,(.23,.25,.3,.4,.6))):
    G=lim(o2); k=np.array([r['kap'] for r in G]); u=np.r_[True,np.diff(k)>3e-3*k[1:]]; G=[g for g,t in zip(G,u) if t]; k=np.array([r['kap'] for r in G]); F={n:CubicSpline(np.log(k),[r[n] for r in G]) for n in ('Se','f','J2e','ratio')}
    print('\nOmega2=%.1f'%o2)
    for kq in ks:
        P=[]
        for o1 in (1.02,1.03,1.05,1.07,1.1,1.15):
            L=line(o1,o2); q=np.array([r['kap'] for r in L])
            if len(q)>5 and q[0]<=kq<=q[-1]: e=o1-1; c=lambda n:float(CubicSpline(np.log(q),np.log([abs(r[n])+1e-300 for r in L]))(np.log(kq))); P.append((e,e*np.exp(c('S')),e*e*np.exp(c('J1')),e*np.exp(c('J2')) if o2 else 0,np.exp(c('ratio'))))
        P=np.array(P); l=[float(F[n](np.log(kq))) for n in ('Se','f','J2e','ratio')]; m=min(len(P),4); ex=[np.polyfit(P[:m,0],P[:m,j],m-1)[-1] if m>2 else np.nan for j in (1,2,3,4)]
        print('  kappa %.2f: smallest e %.3f there eS %.4f e2J1 %.5f eJ2 %.4f ratio %.4f | extrapolated (%d lines) %.4f %.5f %.4f %.4f | limit string %.4f %.5f %.4f %.4f | rel. diff %s'%(kq,*P[0],m,*ex,*l,' '.join('%+.1e'%(a/b-1) for a,b in zip(ex,l) if abs(b)>1e-9)))
