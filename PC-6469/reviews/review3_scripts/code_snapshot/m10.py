"""Comparison with the published microcanonical data at M=10 (arXiv:1412.5680; digitised in data/digitized_micro_M10.json or the table of solution.md 1.5):
own rings at M=10 from the net of cold lines (Omega1=1.3,1.2,1.15,1.1 and the kappa=1.3, 1.5 lines), interpolated in (log kappa, log(Omega1-1))."""
import sys; from phi_net import *
from scipy.interpolate import RectBivariateSpline, CubicSpline
from scipy.optimize import brentq
pub=dict(thin=[(7.4181,17.247),(7.4984,15.227),(7.6116,12.801),(7.7541,10.247),(7.9054,8.167)],fat=[(7.4119,17.412),(7.4324,16.713),(7.4472,16.240),(7.4673,15.338),(7.5424,11.692)])
base=['L15','C15','M15','L13','L11','C13','K10','K15','K20','N20','N15','N10','N30']; Q=paths(base,kmax=3e-3,xmax=2.); D,_=net(Q,'L15',seed(Q['L15']))
O=[1.1,1.15,1.2]; F={}
for o,cold,warm in ((1.1,'N10','K10'),(1.15,'N15','K15'),(1.2,'N20','K20')):
    r=[(np.log(z['kap']),np.log(z['S']),np.log(z['J1']),np.log(f)) for t in (warm,cold) for z,f in zip(Q[t],D[t]) if abs(z['O1']-o)<1e-6 and (t==cold and z['kap']<1.301 or t==warm and z['kap']>1.301)]; r=np.array(sorted(r)); F[o]=CubicSpline(r[:,0],r[:,1:]),r[0,0],r[-1,0]
def at(k,o):
    """S,J,Phi at (kappa,Omega1) by quadratic interpolation of S(O-1),J(O-1)^2,Phi(O-1) in O-1"""
    lk=np.log(k); y=[]; 
    for q in O:
        f,a,b=F[q]; assert a-1e-9<=lk<=b+1e-9; v=f(lk); y.append([v[0]+np.log(q-1),v[1]+2*np.log(q-1),v[2]+np.log(q-1)])
    y=np.array(y); x=np.array(O)-1; e=o-1; c=np.array([np.prod([(e-x[j])/(x[i]-x[j]) for j in range(3) if j!=i]) for i in range(3)]); v=c@y; return np.exp(v[0])/e,np.exp(v[1])/e**2,np.exp(v[2])/e
def M(k,o): S,J,f=at(k,o); return f+k*S/(2*pi)+o*J
if __name__=='__main__':
    out=[]
    for k in np.r_[np.linspace(.86,1.5,17)]:
        o=brentq(lambda o:M(k,o)-10,1.1,1.2); S,J,f=at(k,o); out.append((k,o,J,4*S))
    out=np.array(out); print(' kappa   Omega1     J      A_H'); print(np.round(out,4)); i=out[:,2].argmin(); print('cusp near kappa=%.3f J=%.4f A_H=%.3f   (published: kappa about 0.93, J=7.41, A_H=17.4)'%tuple(out[i][[0,2,3]]))
    th=out[i:]; fa=out[:i+1][::-1]
    for nm,br in (('thin',th),('fat',fa)):
        for J,A in pub[nm]:
            if br[:,2].min()<=J<=br[:,2].max(): j=np.argsort(br[:,2]); print('%-4s J=%.4f  published A_H %.3f  own %.3f  ratio %.4f'%(nm,J,A,np.interp(J,br[j,2],br[j,3]),np.interp(J,br[j,2],br[j,3])/A))
