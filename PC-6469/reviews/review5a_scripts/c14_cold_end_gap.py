"""Distance of one-spin rings (b=0) at fixed Omega1 from the Kerr-AdS5 hole with the same (kappa,Omega1) and with the same (J1,Omega1): does the gap close at a finite kappa?"""
import json,numpy as np,collections
from scipy.optimize import brentq
pi=np.pi; D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; G=collections.defaultdict(list)
for t in R:
    for r in R[t]:
        if r['O2']<1e-9: G[round(r['O1'],4)].append(r)
def hole(r,O):      # b=0, a from Omega1=a(1+r^2)/(r^2+a^2), branch a>r^2
    d=(1+r*r)**2-4*O*O*r*r
    if d<0: return None
    o=[]
    for s in (1,-1):
        a=((1+r*r)+s*np.sqrt(d))/(2*O)
        if 0<a<1: X=1-a*a; m=(r*r+a*a)*(1+r*r)/2; E=pi*m*(2*X+2-X)/(4*X*X); J=pi*a*m/(2*X*X); S=pi**2*(r*r+a*a)*r/(2*X); k=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r))-1/r; o.append((r,a,k,E,J,S))
    return o
for O in (1.03,1.05,1.07,1.1,1.15,1.2,1.3):
    H=[h for r in np.linspace(.002,.99,40000) for h in (hole(r,O) or [])]; H=np.array(H); H=H[np.argsort(H[:,2])]
    L=sorted(G[O],key=lambda r:r['kap']); out=[]; last=0
    for r in L:
        if r['kap']<last*1.03: continue
        last=r['kap']
        if r['kap']>0.95: break
        k=r['kap']; i=np.argmin(abs(H[:,2]-k)); j=np.argmin(abs(np.log(H[:,4]/r['J1']))); out.append('k=%.3f: J/J_h(k)-1=%+.3f S/S_h(k)-1=%+.3f | same J1: k_h/k-1=%+.3f, S/S_h-1=%+.3f'%(k,r['J1']/H[i,4]-1,r['S']/H[i,5]-1,H[j,2]/k-1,r['S']/H[j,5]-1))
    print('Omega1=%.2f  (hole with kappa->0: J1=%.3g)'%(O,H[0,4])); [print('    '+q) for q in out[:7]]
print('published ring kappa=0.5, Omega1=1.0375 (arXiv:1412.5680 Figs. 4b, 6d): coldest own rings at Omega1=1.03: %.3f, at 1.05: %.3f'%(min(r['kap'] for r in G[1.03]),min(r['kap'] for r in G[1.05])))
print('\nlocal exponent p of the entropy gap 1-S/S_h ~ kappa^p at equal (kappa,Omega1), between the coldest ring and the first one at least 10 % hotter:')
for O in (1.03,1.05,1.07,1.1,1.15,1.2,1.3):
    H=np.array([h for r in np.linspace(.002,.99,40000) for h in (hole(r,O) or [])]); H=H[np.argsort(H[:,2])]; L=sorted(G[O],key=lambda r:r['kap']); g=lambda r:1-r['S']/np.interp(r['kap'],H[:,2],H[:,5])
    # interpolation of S_h(kappa) is single valued only for b=0, small r branch
    a=L[0]; b=next(r for r in L if r['kap']>1.1*a['kap']); print('   Omega1=%.2f: kappa %.3f -> %.3f, gap %.4f -> %.4f, p=%.2f'%(O,b['kap'],a['kap'],g(b),g(a),np.log(g(b)/g(a))/np.log(b['kap']/a['kap'])))
