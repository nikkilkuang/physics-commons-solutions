"""Points of the figure micro_M_10.pdf of arXiv:1412.5680; usage: digitize_1412.py FOLDER_WITH_THE_ARXIV_SOURCE ; needs pymupdf; writes digitized_micro_M10.json"""
import sys
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pymupdf, json
from scipy.optimize import brentq
base=sys.argv[1].rstrip('/')+'/'
pi=np.pi
def pts(d):
    P=[]
    for it in d['items']:
        for q in it[1:]:
            if hasattr(q,'x'): P.append((q.x,q.y))
    return np.array(P)
# exact comparison functions (G=1,l=1)
def Sgg1(d):
    k=8*d/pi; a=(-(3+k)+np.sqrt((3+k)**2+4*k))/2
    return pi**2*a**1.5/(2*(1-a)),a
def kerr1(a,r):
    m=(r*r+a*a)*(1+r*r)/2; X=1-a*a
    M=pi*m*(3-a*a)/(4*X*X); J=pi*a*m/(2*X*X); S=pi**2*r*(r*r+a*a)/(2*X)
    return M,J,S,a*(1+r*r)/(r*r+a*a)
# ---- microcanonical figure M=10
p=pymupdf.open(base+'micro_M_10.pdf')[0]; dr=p.get_drawings()
fx=lambda x:5+(x-160.09)/(1965.44-160.09)*5; fy=lambda y:(1312.57-y)/(1312.57-36.0)*40
# calibration: Kerr curve (drawing 2) against the exact M=10 curve
c=pts(dr[2]); J=fx(c[:,0]); A=fy(c[:,1]); sel=(J>5.2)&(A>0.5)&(A<40)
err=[]
for j,s in zip(J[sel],A[sel]):
    # solve kerr M=10,J=j : unknown a, r
    def f(a):
        X=1-a*a; m=10*4*X*X/(pi*(3-a*a)); return pi*a*m/(2*X*X)-j
    a=brentq(f,1e-6,1-1e-9); X=1-a*a; m=10*4*X*X/(pi*(3-a*a))
    x=(-(1+a*a)+np.sqrt((1-a*a)**2+8*m))/2; err.append(4*pi**2*np.sqrt(x)*(x+a*a)/(2*X)-s)
print('calibration on exact spherical curve: n=%d max|dA|=%.3f'%(len(err),np.max(np.abs(err))))
red=pts(dr[4]); blue=pts(dr[5])
print('red  range J %.4f..%.4f A %.3f..%.3f'%(fx(red[:,0]).min(),fx(red[:,0]).max(),fy(red[:,1]).min(),fy(red[:,1]).max()))
marks=[]
for w in p.get_text('words'):
    if w[4]=='●': marks.append(((w[0]+w[2])/2,(w[1]+w[3])/2,'thin' if w[2]-w[0]>32 else 'fat'))
out=[]
for x,y,t in marks:
    P=red if t=='thin' else blue; i=np.argmin((P[:,0]-x)**2+(P[:,1]-y)**2)
    Jd,Ad=fx(P[i,0]),fy(P[i,1]); d=10-Jd; Sg,a=Sgg1(d)
    out.append(dict(branch=t,J=Jd,A=Ad,S=Ad/4,delta=d,S_GG=Sg,ratio=Ad/4/Sg,a_seed=a))
out.sort(key=lambda o:(o['branch'],o['J']))
for o in out: print('%-5s J=%.4f A=%.3f S=%.3f delta=%.4f S_GG=%.3f ratio=%.4f a_seed=%.4f'%(o['branch'],o['J'],o['A'],o['S'],o['delta'],o['S_GG'],o['ratio'],o['a_seed']))
json.dump(out,open('digitized_micro_M10.json','w'),indent=1)
# ---- grand canonical figure kappa=5
p=pymupdf.open(base+'PHI_RINGS_kappa_5_00000.pdf')[0]
print('words',[(w[4],[round(v,1) for v in w[:4]]) for w in p.get_text('words')][:12])
