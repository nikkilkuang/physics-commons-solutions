"""Rings held by a strut (solution.md, 6.6, last paragraph): summary of the runs of ringstrut.py (data/STR*.jsonl).   usage: python3 strut_table.py
L = ln(B/P2) on the inner axis disk: proper period 2 pi exp(-L/2) of phi, L<0 = angle excess = outward push.   Lambda = (kappa+rho)/2 (exp(-L/2)-1), rho = sqrt(kappa^2+Omega2^2).
Thin rings (4.1a): Lambda = (1/2R) d/dR[R sqrt(1+R^2)|K|], |K|^2 = 1+(1-Omega1^2)R^2."""
import json,glob,os,re,numpy as np; from scipy.optimize import minimize_scalar,brentq
data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
def lam_thin(R,O): K2=1+(1-O*O)*R*R; K=np.sqrt(K2); q=np.sqrt(1+R*R); return ((1+2*R*R)/q*K+R*q*(1-O*O)*R/K)/(2*R)
def lam_min(O): return 1.0 if O>=1 else minimize_scalar(lambda x:lam_thin(np.exp(x),O),bounds=(-4,6),method='bounded').fun          # Omega1=1: infimum for R -> infinity
def thin(k,O,O2,lam):
    """leading thin-ring values (R,S,J1) for given Lambda, outer branch in R"""
    f=lambda x:lam_thin(np.exp(x),O)-lam; x0=minimize_scalar(lambda x:lam_thin(np.exp(x),O),bounds=(-4,6),method='bounded').x if O<1 else 12.; R=np.exp(brentq(f,-6,x0)); K=np.sqrt(1+(1-O*O)*R*R); q=np.sqrt(1+R*R); rho=np.hypot(k,O2)
    return R,np.pi**2*R*q*K/(rho*(k+rho)),np.pi*R**3*q*O/(2*K*(k+rho))
rows=[]
for f in sorted(glob.glob(os.path.join(data,'STR*.jsonl'))):
    for l in open(f): r=json.loads(l); r['tag']=os.path.basename(f)[:-6]; r['lam']=.5*(r['kap']+np.hypot(r['kap'],r['O2']))*(np.exp(-r['L']/2)-1); rows.append(r)
ok=[r for r in rows if r['kerr']<1e-3 and r['xi2']*min(1,r['S']**(2/3))<.1]; print('%d solutions, %d of them with kappa error < 1e-3 and z < 0.1'%(len(rows),len(ok)))
A=[r for r in ok if r['O1']<=1+1e-9]; print('\nrings with Omega1 <= 1, all with an excess angle on the inner disk\n|  κ  |  Ω₁  |  Ω₂  |  L  | excess angle/2π | Λ | thin-ring minimum of Λ | S | J₁ | J₂ | κ error | ξ² |')
for r in sorted(A,key=lambda r:(-r['kap'],-r['O1'],r['J1'])): print('| %.3f | %.4f | %.2f | %.4f | %.3f | %.3f | %.3f | %.4f | %.4f | %.4f | %.0e | %.0e |'%(r['kap'],r['O1'],r['O2'],r['L'],np.exp(-r['L']/2)-1,r['lam'],lam_min(r['O1']),r['S'],r['J1'],abs(r['J2']),r['kerr'],r['xi2']))
if A: print('smallest Lambda %.3f, smallest excess/2pi %.3f; kappa %.2f..%.2f, Omega1 %.3f..%.3f, J1 %.3g..%.3g'%(min(r['lam'] for r in A),min(np.exp(-r['L']/2)-1 for r in A),min(r['kap'] for r in A),max(r['kap'] for r in A),min(r['O1'] for r in A),max(r['O1'] for r in A),min(r['J1'] for r in A),max(r['J1'] for r in A)))
print('\nhot rings against the leading thin-ring formulas at equal (kappa,Omega1,Omega2,L)\n|  κ  |  Ω₁  |  L  | Λ | R thin | S/S_thin | J₁/J₁_thin |')
for r in A:
    if r['kap']>=4.9 and r['lam']>lam_min(r['O1'])+1e-3: R,S,J=thin(r['kap'],r['O1'],r['O2'],r['lam']); print('| %.3f | %.4f | %.4f | %.4f | %.3f | %.4f | %.4f |'%(r['kap'],r['O1'],r['L'],r['lam'],R,r['S']/S,r['J1']/J))
print('\nruns with kappa < 2 (L and Omega1 change together): solution with the smallest Omega1 inside the cut; f_K: value of (Omega1-1)^2 J1 for the Kerr membrane with Omega2=0 and the same kappa (for Omega2=1 membranes have kappa<1)')
for t in sorted({r['tag'] for r in ok if r['kap']<2}):
    L=[r for r in ok if r['tag']==t]; r=min(L,key=lambda r:r['O1']); a=max(L,key=lambda r:r['O1']); print('   %s: kappa=%.4f Omega2=%.2f: from Omega1=%.5f L=%.3f Lambda=%.2f e^2 J1=%.5f to Omega1=%.5f L=%.3f Lambda=%.2f e^2 J1=%.5f%s'%(t,r['kap'],r['O2'],a['O1'],a['L'],a['lam'],(a['O1']-1)**2*a['J1'],r['O1'],r['L'],r['lam'],(r['O1']-1)**2*r['J1'],'  f_K=%.5f'%(np.pi*(1-r['kap']**2/4)**2/16) if r['O2']==0 else ''))
q=[((r['O1']-1)**2*r['J1']/(np.pi*(1-r['kap']**2/4)**2/16),r) for r in ok if r['kap']<2 and r['O2']==0]; m=min(q,key=lambda v:v[0]); print('Omega2=0, kappa<2: smallest (Omega1-1)^2 J1 / f_K = %.3f at Omega1=%.5f, L=%.3f; L down to %.3f'%(m[0],m[1]['O1'],m[1]['L'],min(v[1]['L'] for v in q)))
h=[r for r in rows if r['kap']>2.65]; print('hot strut rings (kappa %.1f..%.1f): %d solutions, %d of them inside the cut'%(min(r['kap'] for r in h),max(r['kap'] for r in h),len(h),sum(r in ok for r in h))) if h else None
