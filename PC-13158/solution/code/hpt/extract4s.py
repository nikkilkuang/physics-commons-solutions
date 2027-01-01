"""regular coefficients F (g^3), H (g^4) of the twist-field level sigma, as extract4u.py for the other levels: the model with F=H=0 (flow equations, exact T Tbar dressing, first-order term C(w) g, C=sqrt2 4^-(2+w)) is expanded in the bare coupling and subtracted from the tables of v4s.py.
 Nothing is adjusted: the poles at w=0 (double and simple), 1/2 and 1 must disappear.   -> data/hpt/kjs/v4s.json (H relative to the ground state)"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..'); from atdata import DATA
import theory as th,numpy as np,json
from scipy.interpolate import CubicSpline
T=sorted((json.loads(l) for l in open(os.path.join(DATA,'hpt/kjs/VVVV_s.jsonl'))),key=lambda r:r['w']); W=np.array([r['w'] for r in T]); kap,c2,r4=-1.5,.125,th.R4; R2=2**.5; C=lambda w:R2*4**(-(2+w))
def Dc(nm,w): s=th._D[nm]; w0=float(np.real(w)); d=w-w0; return (s(w0)+d*s.cs(w0,1)+d*d/2*s.cs(w0,2)+d**3/6*s.cs(w0,3))/(w-2)
def series(w,K=16):
    rho=min(.04,.15*abs(w))
    y0=(2+w)/16; a3=(1/w-kap)/(2*w); x4=(a3/4-c2)/(4*w); ca=2.25/(w-1); cb=(-9*a3+r4)/(2-4*w); Gs=rho*np.exp(2j*np.pi*np.arange(K)/K); v=[]
    def E(y,g,gam=0): w_=16*y-2; return -1/12+.125+C(w_)*g+(Dc('0',w_)+Dc('s',w_))*g*g
    for G in Gs: v.append(th.ttbar(E,ca*G**2+cb*G**4,'e',y0+G**2/(16*w)+x4*G**4,G+a3*G**3,0.,60))
    v=np.array(v); return [np.mean(v*np.exp(-2j*np.pi*np.arange(K)*n/K)).real/rho**n for n in range(5)]
S=np.array([series(w) for w in W]); F=np.array([r['VVV'] for r in T])-S[:,3]; H=np.array([r['VVVV'] for r in T])-S[:,4]; v=json.load(open(os.path.join(DATA,'hpt/kjs/v4.json'))); H0=CubicSpline(v['w'],v['H']['0'])
print('order g^2, largest deviation %.1e'%max(abs(S[i,2]-r['VV']) for i,r in enumerate(T))); print('   w    V^3 raw     F        V^4 raw      H (absolute)   H relative to the ground state')
for i,w in enumerate(W): print(f"{w:5.2f} {T[i]['VVV']:+.6f} {F[i]:+.6f}  {T[i]['VVVV']:+.6f}  {H[i]:+.6f}  {H[i]-float(H0(min(w,1.3))):+.6f}")
json.dump(dict(w=W.tolist(),F=F.tolist(),H=(H-np.array([float(H0(min(w,1.3))) for w in W])).tolist(),Habs=H.tolist()),open(os.path.join(DATA,'hpt/kjs/v4s.json'),'w'))
