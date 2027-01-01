import json,numpy as np
from gg_entropy import sstar
from scipy.interpolate import CubicSpline,PchipInterpolator
R=[json.loads(l) for l in open('scratch/review9d/solution/data/K103b.jsonl')]
d={}
for r in R: d[round(r['kap'],5)]=r
q=sorted(d.values(),key=lambda r:r['kap']); k=np.array([r['kap'] for r in q]); S=np.array([r['S'] for r in q]); 
i0=np.argmin(abs(k-.698751)); Phi0=None
# table: Phi=4.6583 E=? columns
E0=None
L=[l for l in open('scratch/review9d/solution/data/tables6.txt') if l.startswith('| 0.699 | 1.0300 | 0.70')]
print(L)
c=[float(x) for x in L[0].split('|')[1:-1] if x.strip().replace('.','').replace('-','').isdigit()]
print(c)
for name,I in (('cubic',CubicSpline(k,S)),('pchip',PchipInterpolator(k,S)),('lin',None)):
    for j in range(len(k)):
        if k[j]>.79: continue
        if I is not None: dP=-I.integrate(k[i0],k[j])/(2*np.pi)
        else:
            a,b=min(i0,j),max(i0,j); t=np.trapezoid(S[a:b+1],k[a:b+1]); dP=(t if j<i0 else -t)/(2*np.pi)
        for Pn,P0 in (('Phi',c[6]),):
            P=P0+dP; r=q[j]; E=P+r['kap']*r['S']/(2*np.pi)+r['O1']*r['J1']+r['O2']*r['J2']
            st=float(np.ravel(sstar(np.array([E]),np.array([r['J1']]),np.array([r['J2']])))[0])
            print(name,'kap %.4f Phi %.4f E %.3f S* %.4f ratio %.4f  xi2 %.4f kerr %.4f z %.4f'%(r['kap'],P,E,st,r['S']/st,r['xi2'],r['kerr'],r['xi2']*min(1,r['S']**(2/3))+r['kerr']))
