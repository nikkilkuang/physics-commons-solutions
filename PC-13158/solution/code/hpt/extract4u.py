"""regular coefficients F_j (g^3), H_j (g^4) in the scheme with exact T Tbar dressing (theory.py), du/dL=-2u-(9/2)g^2+r4 g^4.
 The model with F=H=0 is expanded in the bare coupling G (y=y0+G^2/(16w)+x4 G^4, g=G+a3 G^3, u=ca G^2+cb G^4) by a discrete Fourier transform on a circle and compared with the tables VV,VVV,VVVV.
 r4 (theory.R4) is fixed by the absence of a pole at w=1/2 (precise value: r4fit.py); the double and simple poles at w=1 have to cancel by themselves (check)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..'); from atdata import DATA; P=os.path.join(DATA,'hpt/kjs/v4.json')
if os.path.exists(P): os.remove(P)
import theory as th,numpy as np,json
from scipy.interpolate import CubicSpline
T=sorted((json.loads(l) for l in open(os.path.join(DATA,'hpt/kjs/VVVV.jsonl'))),key=lambda r:r['w']); W=np.array([r['w'] for r in T]); Y=(2+W)/16; kap,c2=-1.5,.125; R2=2**.5
def series(j,w,r4,K=16,rho=.04):
    """coefficients G^0..G^4 of e_j in the model without F,H"""
    y0=(2+w)/16; a3=(1/w-kap)/(2*w); x4=(a3/4-c2)/(4*w); ca=2.25/(w-1); cb=(-9*a3+r4)/(2-4*w); Gs=rho*np.exp(2j*np.pi*np.arange(K)/K); v=[]
    D=lambda nm,w_:complex(CS[nm](w_))/(w_-2)
    X=(lambda y:0) if j=='0' else th._X['e'][j][0]
    def E(y,g,gam=0):
        w_=16*y-2; e=-1/12+Dc('0',w_)*g*g
        return e if j=='0' else e+X(y)+(g/R2 if j=='t' else 0)+Dc(j,w_)*g*g
    for G in Gs: v.append(th.ttbar(E,ca*G**2+cb*G**4,'e',y0+G**2/(16*w)+x4*G**4,G+a3*G**3,0.,60))
    v=np.array(v); return [np.mean(v*np.exp(-2j*np.pi*np.arange(K)*n/K)).real/rho**n for n in range(5)]
def Dc(nm,w):       # regular part of the g^2 coefficient, continued to complex w (quadratic Taylor expansion of the spline)
    s=th._D[nm]; w0=float(np.real(w)); d=w-w0; return (s(w0)+d*s.cs(w0,1)+d*d/2*s.cs(w0,2)+d**3/6*s.cs(w0,3))/(w-2)
out={'w':W.tolist(),'H':{}}
def tab(j,o,r): return r[j].get(o,0.)
r4=th.R4; res={j:np.array([series(j,w,r4) for w in W]) for j in ('0','p','t','pl','h')}
print('check order g^2 (max deviation):',{j:'%.1e'%max(abs(res[j][i][2]-tab(j,'VV',r)) for i,r in enumerate(T)) for j in res})
F=np.array([r['t']['VVV'] for r in T])-res['t'][:,3]+0; a3=(1/W-kap)/(2*W); print('F_t:',' '.join('%.4f'%v for v in F)); out['F']=F.tolist()
for j in res:
    H=np.array([tab(j,'VVVV',r) for r in T])-res[j][:,4]; out['H'][j]=H.tolist(); s=CubicSpline(W,H*(W-.5)); y=2.5/16; hh=1/576 if j=='0' else th._hh(th._HW[j](y)); print('%2s'%j,'residual pole at w=1/2 -> r4=%.4f'%(r4-4*float(s(.5))/hh),' H:',' '.join('%.3f'%v for v in H))
for j in ('p','t','pl','h'): out['H'][j]=(np.array(out['H'][j])-np.array(out['H']['0'])).tolist()
print('w:',' '.join('%.2f'%w for w in W)); json.dump(out,open(P,'w'),indent=0)
