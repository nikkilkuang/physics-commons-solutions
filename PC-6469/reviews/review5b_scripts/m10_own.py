import json,numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
D='scratch/review5/solution/data/'; z=json.load(open(D+'rows_rings.json'))['rows']; G={}
for t in z:
    for r in z[t]:
        if r['O2']==0: G.setdefault(round(r['O1'],3),{})[round(r['kap'],5)]=r
print('own rings at E=10 on the lines Omega1=const (cubic in log kappa)')
for o in (1.07,1.1,1.15):
    k=np.array(sorted(G[o])); E=np.array([G[o][x]['delta']+G[o][x]['J1'] for x in k]); S=np.array([G[o][x]['S'] for x in k]); J=np.array([G[o][x]['J1'] for x in k]); f=CubicSpline(np.log(k),np.log(E)); g=np.linspace(np.log(k[0]),np.log(k[-1]),4000); v=f(g)-np.log(10); i=np.where(v[:-1]*v[1:]<0)[0]
    print(' Omega1',o,'kappa range',k[0],k[-1],'E at the ends',E[0],E[-1],[('kappa %.4f J %.4f A_H %.3f'%(np.exp(x),np.exp(CubicSpline(np.log(k),np.log(J))(x)),4*np.exp(CubicSpline(np.log(k),np.log(S))(x)))) for x in g[i]])
def at(k0,use=(1.05,1.07,1.1,1.15,1.2)):
    """E=10 at given kappa: interpolation in log(Omega1-1) between the lines"""
    X=[]
    for o in use:
        if o not in G: continue
        k=np.array(sorted(G[o]))
        if k[0]<=k0*1.0001 and k[-1]>=k0: q=lambda f:float(np.exp(CubicSpline(np.log(k),np.log([f(G[o][x]) for x in k]))(np.log(k0)))); X.append((np.log(o-1),q(lambda r:r['delta']+r['J1']),q(lambda r:r['S']),q(lambda r:r['J1'])))
    X=np.array(X); n=min(3,len(X)-1); e=np.polyfit(X[:,0],np.log(X[:,1]),n); z=np.linspace(X[0,0],X[-1,0],4001); v=np.polyval(e,z)-np.log(10); j=int(np.argmin(np.abs(v))); p=lambda c:float(np.exp(np.polyval(np.polyfit(X[:,0],np.log(X[:,c]),n),z[j]))); return 1+np.exp(z[j]),p(3),4*p(2),len(X)
print('own rings at E=10 for given kappa: Omega1, J, A_H (number of lines)')
for k in (.535,.55,.6,.65,.7,.8,1.,1.5,2.): print('   kappa %.3f: %.4f  %.4f  %.3f  (%d)'%((k,)+at(k)))
d=json.load(open('scratch/review5/solution/code/digitized_micro_M10.json')); print('published points (digitised by the authors): J, A'); [print('   %-5s %.4f %.3f'%(p['branch'],p['J'],p['A'])) for p in sorted(d,key=lambda p:p['A'])]
