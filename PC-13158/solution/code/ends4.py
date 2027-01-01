"""Close-packed (KT) end: T_c(xi->0) and x_p(xi->0) from the reference fits.  Critical line near the KT point: 1/x_p-2 = w_inf ~ sqrt(xi)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np
from table4 import load,budget
from atdata import DATA
X=np.array([.02,.05,.1,.15,.2,.3,.4,.6]); B=[budget(load(x))[0] for x in X]; T,E=np.array([b['Tc'][0] for b in B]),np.array([b['Tc'][4] for b in B]); P,EP=np.array([b['xp'][0] for b in B]),np.array([b['xp'][4] for b in B]); O={'Tc0':{},'w2':{}}
def fit(y,e,pw): A=np.array([[x**p for p in pw] for x in X])/e[:,None]; c,*_=np.linalg.lstsq(A,y/e,rcond=None); C=np.linalg.pinv(A.T@A); r=A@c-y/e; return c,np.sqrt(np.diag(C)),float(r@r)
for n,pw in (('1,x,x^2,x^3',(0,1,2,3)),('1,x,x^2,x^3,x^4',(0,1,2,3,4)),('1,x,x^1.5,x^2,x^3',(0,1,1.5,2,3))): c,e,chi=fit(T,E,pw); O['Tc0'][n]=(float(c[0]),float(e[0]),chi); print(f'T_c(0) [{n}] = {c[0]:.5f}({e[0]*1e5:.0f})  chi2 {chi:.1f} for {len(X)-len(pw)} degrees of freedom')
W=1/P-2; I=W*W; EI=2*W*EP/P**2
for n,pw in (('x,x^1.5,x^2,x^2.5',(1,1.5,2,2.5)),('1,x,x^1.5,x^2,x^2.5',(0,1,1.5,2,2.5))): c,e,chi=fit(I,EI,pw); O['w2'][n]=([float(a) for a in c],[float(a) for a in e],chi); print(f'(1/x_p-2)^2 [{n}] : coefficients',np.round(c,3),'errors',np.round(e,3),f'chi2 {chi:.1f} for {len(X)-len(pw)} degrees of freedom')
print('(1/x_p-2)^2/xi :',' '.join(f'{x}:{a:.3f}({b*1e3:.0f})' for x,a,b in zip(X,I/X,EI/X))); json.dump(O,open(os.path.join(DATA,'record4/ends.json'),'w'))
