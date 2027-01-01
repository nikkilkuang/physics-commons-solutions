"""Coldest rings of every line of constant (Omega1,Omega2) against the Kerr-AdS5 holes with the same (Omega1,Omega2): the hole with the nearest (S,J1,J2), and for one spin also the hole with the same kappa.  (Sec. 6.4, cold ends)
usage: cold_ring_holes.py"""
import sys,warnings; warnings.filterwarnings('ignore'); import numpy as np; from gg_entropy import sstar_d; from tables6 import ring_rows
pi=np.pi
def hole(r,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    return dict(r=r,a=a,E=E,J1=J1,J2=J2,S=S,k=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))-1/r)
ratio=lambda h:h['S']/float(sstar_d(np.array([h['E']-h['J1']-h['J2']]),np.array([h['J1']]),np.array([h['J2']]))[0])
def holes(O1,O2):
    """holes with these angular velocities and kappa>0: r on a grid, all roots a, b of a(1+r^2)=O(r^2+a^2)"""
    o=[]; root=lambda O,r:[0.] if O==0 else [x.real for x in np.roots([O,-(1+r*r),O*r*r]) if abs(x.imag)<1e-12 and 0<x.real<1]
    for r in np.linspace(.02,.98,2000): o+=[h for a in root(O1,r) for b in root(O2,r) for h in [hole(r,a,b)] if h['k']>0]
    return o
def samekappa(O1,k):
    """hole with Omega2=0, this Omega1 and this kappa: the one on the branch r -> 1/2 kappa (b=0, a from Omega1)"""
    H=[h for h in holes(O1,0.)]; x=np.array([h['r'] for h in H]); out=[]
    from scipy.optimize import brentq
    def f(r,s):
        d=(1+r*r)**2-4*O1*O1*r*r
        return hole(r,2*O1*r*r/((1+r*r)+s*np.sqrt(d)),0.) if d>=0 else None
    for s in (1,-1):
        g=np.linspace(1e-3,.999,4000); v=[f(r,s) for r in g]; v=[(h['k']-k if h and h['a']<1 else np.nan) for h in v]
        for i in range(len(g)-1):
            if np.isfinite(v[i]) and np.isfinite(v[i+1]) and v[i]*v[i+1]<0: out.append(f(brentq(lambda r:f(r,s)['k']-k,g[i],g[i+1],xtol=1e-14),s))
    return out
if __name__=='__main__':
    R,_=ring_rows(); G={}
    for t in R:
        for r in R[t]: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    print('| Ω₁ | Ω₂ | coldest ring: κ | S | J₁ | J₂ | S/S* | largest S/S* on the line | nearest hole: r | κ | S | J₁ | J₂ | S/S* |')
    for key in sorted(G,key=lambda k:(k[1],k[0])):
        L=G[key]; k=[r['kap'] for r in L]
        if len(set(np.round(k,3)))<4 or max(k)/min(k)<1.25: continue
        r=min(L,key=lambda r:r['kap']); H=holes(*key)
        if not H: continue
        h=min(H,key=lambda h:sum(abs(np.log(h[q]/r[q])) for q in ('S','J1','J2')[:3 if key[1] else 2])); print('| %.3g | %.3g | %.4f | %.4g | %.4g | %.4g | %.4f | %.4f | %.3f | %.4f | %.4g | %.4g | %.4g | %.4f |'%(*key,r['kap'],r['S'],r['J1'],r['J2'],r['ratio'],max(z['ratio'] for z in L),h['r'],h['k'],h['S'],h['J1'],h['J2'],ratio(h)))

    print('\nOne spin, hole with the same (kappa,Omega1):\n| Ω₁ | κ of the coldest ring | S_ring/S_hole−1 | J₁ ring/hole−1 | exponent p of (1−S_ring/S_hole) ~ κ^p at the cold end |')
    for key in sorted(G):
        L=sorted(G[key],key=lambda r:r['kap']); k=np.array([r['kap'] for r in L])
        if key[1] or len(set(np.round(k,3)))<4 or k[-1]/k[0]<1.25 or k[0]/key[0]>.75: continue
        q=[]
        for r in L:
            if r['kap']>1.35*k[0]: break
            H=samekappa(r['O1'],r['kap'])
            if H: h=min(H,key=lambda h:abs(np.log(h['J1']/r['J1']))); q.append((r['kap'],r['S']/h['S']-1,r['J1']/h['J1']-1))
        q=np.array(q); p=np.polyfit(np.log(q[:,0]),np.log(-q[:,1]),1)[0] if len(q)>2 and (q[:,1]<0).all() else np.nan; print('| %.3g | %.4f | %+.1f %% | %+.2f %% | %.2f |'%(key[0],q[0,0],100*q[0,1],100*q[0,2],p))
