"""Comparison with the ten published microcanonical points at M=10 (arXiv:1412.5680, micro_M_10.pdf; digitised by digitize_1412.py, table of solution.md 1.5):
own rings at M=10 from the lines of constant Omega1 (cubic splines in log kappa), interpolated in log(Omega1-1) by a polynomial through the four nearest lines that reach this kappa.
Second column of differences: J at the published area, because at fixed M the area falls steeply with J on the thin branch.   usage: m10.py [smallest kappa]"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; from scipy.optimize import brentq
pub=dict(thin=[(7.4181,17.247),(7.4984,15.227),(7.6116,12.801),(7.7541,10.247),(7.9054,8.167)],fat=[(7.4119,17.412),(7.4324,16.713),(7.4472,16.240),(7.4673,15.338),(7.5424,11.692)])
LINES=(1.03,1.05,1.07,1.10,1.15,1.20,1.30,1.40)
def lines():
    """for every Omega1 in LINES a cubic spline in log kappa through all own solutions on this line (of solutions closer than 1 % in kappa only the one with the smaller kappa error)"""
    R,_=ring_rows(); F={}
    for o in LINES:
        L=sorted([r for t in R if t not in DS for r in R[t] if abs(r['O1']-o)<1e-6 and r['O2']==0],key=lambda r:r['kap']); q=[]
        for r in L:
            if q and r['kap']/q[-1]['kap']<1.01: q[-1]=min(q[-1],r,key=lambda z:z['kerr'])
            else: q.append(r)
        if len(q)>3: q=np.log([[r[k] for k in ('kap','S','J1','Phi')] for r in q]); F[o]=CubicSpline(q[:,0],q[:,1:]),q[0,0],q[-1,0]
    return F
def at(F,k,o,m=4):
    """S,J,Phi at (kappa,Omega1)"""
    lk=np.log(k); x=np.log(o-1); Q=sorted([(abs(np.log(q-1)-x),q) for q,(f,a,b) in F.items() if a-1e-9<=lk<=b+1e-9])[:m]; q=np.array([p[1] for p in Q]); X=np.log(q-1); y=np.array([F[p][0](lk) for p in q]); c=np.array([np.prod([(x-X[j])/(X[i]-X[j]) for j in range(len(q)) if j!=i]) for i in range(len(q))]); return np.exp(c@y)
def M(F,k,o,m=4): S,J,f=at(F,k,o,m); return f+k*S/(2*pi)+o*J
def curve(F,ks,m=4):
    out=[]
    for k in ks: o=brentq(lambda o:M(F,k,o,m)-10,1.06,1.28); S,J,f=at(F,k,o,m); out.append((k,o,J,4*S))
    return np.array(out)
if __name__=='__main__':
    F=lines(); ks=np.exp(np.linspace(np.log(float(sys.argv[1]) if len(sys.argv)>1 else .605),np.log(2.45),140)); C=curve(F,ks); C3=curve(F,ks,3); print('own rings at M=10: kappa %.3f..%.3f, Omega1 %.4f..%.4f; change when three instead of four lines are used: J %.0e, A %.0e (relative)'%(ks[0],ks[-1],C[:,1].min(),C[:,1].max(),np.abs(C3[:,2]/C[:,2]-1).max(),np.abs(C3[:,3]/C[:,3]-1).max()))
    f=CubicSpline(np.log(ks),C[:,1:]); g=np.exp(np.linspace(np.log(.8),np.log(1.2),4001)); i=f(np.log(g))[:,1].argmin(); print('cusp: kappa=%.3f Omega1=%.4f J=%.4f A_H=%.3f   (published plot: kappa about 0.93, J=7.41, A_H=17.4)'%(g[i],*f(np.log(g[i])))); kc=g[i]
    for k0 in (.6,2.):
        try: q=curve(F,[k0])[0]; print('kappa=%.1f: Omega1=%.4f J=%.4f A_H=%.3f   (arXiv:1412.5680 gives 0.6<=kappa<=2.0 for its ten solutions)'%tuple(q))
        except Exception as e: print('kappa=%.1f: not reached'%k0)
    print('| branch | J | published A_H | own A_H at this J | difference | own J at the published A_H | difference |')
    for nm,(a,b) in (('thin',(kc,ks[-1])),('fat',(ks[0],kc))):
        for J,A in pub[nm]:
            h=lambda j,v:(lambda q:brentq(q,np.log(a),np.log(b)) if q(np.log(a))*q(np.log(b))<0 else None)(lambda l:float(f(l)[j])-v); l=h(1,J); m=h(2,A); print('| %s | %.4f | %.3f | %s | %s |'%(nm,J,A,'%.3f | %+.2f %%'%(f(l)[2],100*(f(l)[2]/A-1)) if l is not None else 'not reached | –','%.4f | %+.3f %%'%(f(m)[1],100*(f(m)[1]/J-1)) if m is not None else 'not reached | –'))
