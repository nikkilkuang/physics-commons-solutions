"""The fold (smallest J1 at fixed energy) of the equilibrium black Saturns with Omega2=0: the same fit as in foldline.py for the rings, with the exact flat equilibrium Saturn (hep-th/0701035) at v=1/Omega1^2=0
and no information at v=1.  Values are given only where stored Saturns surround the fold.   usage: foldsat.py"""
import sys,warnings; warnings.filterwarnings('ignore'); import foldline as fl; from foldline import *; from saturn_flat import flat as flat_all; from scipy.interpolate import CubicSpline
fl.setrange(.75,2.5); DEG=((5,3),(5,4),(6,3),(6,4),(4,3),(7,3))
def flat_sat():
    fn=os.path.join(data,'flat_saturn.json')
    if os.path.exists(fn): q=np.array(json.load(open(fn)))
    else: q=np.array([(w,z['S'],z['J']) for w in np.exp(np.linspace(np.log(.7),np.log(2.7),28)) for z in flat_all(w,12)[:1]]); json.dump(q.tolist(),open(fn,'w'))
    c=CubicSpline(np.log(q[:,0]),np.log(q[:,1:])); return lambda w:np.exp(c(np.log(w)))
def satdata():
    T,_=sat_rows(); D=np.array([(r['kap'],r['O1'],r['Phi'],r['S'],r['J1']) for t in T for r in T[t] if r['O2']==0 and fl.W0<r['kap']/r['O1']<fl.W1]); return np.unique(D.round(10),axis=0)
if __name__=='__main__':
    D=satdata(); f=flat_sat(); F={}; print('%d Saturns with %.2f<kappa/Omega1<%.1f'%(len(D),fl.W0,fl.W1))
    for n in DEG:
        c,res=fit(D,[],n,f); F[n]=c; q=np.abs(res)[:3*len(D)].reshape(3,-1); print('degrees %-7s %d coefficients; largest relative residual: Phi %.1e, S %.1e, J1 %.1e'%(n,len(c),*q.max(1)))
    n=DEG[1]
    print('leave-one-line-out: Omega1 (number of solutions): largest relative error of the prediction of Phi, S, J1')
    for o in np.unique(D[:,1].round(6)):
        m=np.abs(D[:,1]-o)<2e-6
        if m.sum()>=4: c,_=fit(D[~m],[],n,f); p=np.array([state(c,n,*z[:2])[:3] for z in D[m]]); print('   %.4f (%d): %.1e %.1e %.1e'%(o,m.sum(),*np.abs(p/D[m,2:]-1).max(0)))
    print('|   E   | κ | Ω₁ | J₁ | S | S/S* at the fold | half spread of S/S* |')
    for E in (.02,.05,.1,.2,.5,1.,2.,5.,10.):
        z=[fold(F[n],n,E) for n in DEG]
        if sum(a is None for a in z)>1: print('| %.4g | not bracketed for %d of %d fits |'%(E,sum(a is None for a in z),len(DEG))); continue
        z=np.array([a+(a[3]/Sst(E,a[4]),) for a in z if a is not None]); m=np.median(z,0); s=(z.max(0)-z.min(0))/2; print('| %.4g | %.3f ± %.3f | %.4f | %.5g | %.5g | %.4f | %.4f |%s'%(E,m[0],s[0],m[1],m[4],m[3],m[6],s[6],'' if inside(D,m[0]/m[1],1/m[1]**2) else '  <- NOT surrounded by solutions'))
