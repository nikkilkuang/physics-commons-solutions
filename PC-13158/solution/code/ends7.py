"""Close-packed (KT) end: T_c(xi->0) and x_p(xi->0) from the reference fits.  Critical line near the KT point: 1/x_p-2 = w_inf ~ sqrt(xi)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np
from table7 import load,budget
from atdata import DATA,XIALL
X=np.array([x for x in XIALL if x<.7]); B=[budget(load(x))[0] for x in X]; T,E=np.array([b['Tc'][0] for b in B]),np.array([b['Tc'][4] for b in B]); P,EP=np.array([b['xp'][0] for b in B]),np.array([b['xp'][4] for b in B]); O={'Tc0':{},'w2':{}}
def fit(y,e,pw): A=np.array([[x**p for p in pw] for x in X])/e[:,None]; c,*_=np.linalg.lstsq(A,y/e,rcond=None); C=np.linalg.pinv(A.T@A); r=A@c-y/e; return c,np.sqrt(np.diag(C)),float(r@r)
for n,pw in (('1,x,x^2,x^3',(0,1,2,3)),('1,x,x^2,x^3,x^4',(0,1,2,3,4)),('1,x,x^1.5,x^2,x^3',(0,1,1.5,2,3))): c,e,chi=fit(T,E,pw); O['Tc0'][n]=(float(c[0]),float(e[0]),chi); print(f'T_c(0) [{n}] = {c[0]:.5f}({e[0]*1e5:.0f})  chi2 {chi:.1f} for {len(X)-len(pw)} degrees of freedom')
# 1/x_p-2 = w_inf ~ sqrt(xi) near the KT point.  The errors of x_p (1e-5) are far below the accuracy of a truncated series in sqrt(xi), so equal relative weights are used and residuals are quoted instead of chi2
W=1/P-2; I=W*W; EI=2*W*EP/P**2; O['w2']=[]
for n,pw in (('x,x^1.5,x^2,x^2.5',(1,1.5,2,2.5)),('x,x^1.5,x^2,x^2.5,x^3',(1,1.5,2,2.5,3)),('1,x,x^1.5,x^2',(0,1,1.5,2)),('1,x,x^1.5,x^2,x^2.5',(0,1,1.5,2,2.5))):
    for hi in (.3,.6):
        m=X<hi+1e-9; A=np.array([[x**p for p in pw] for x in X[m]])/I[m][:,None]; c,*_=np.linalg.lstsq(A,np.ones(m.sum()),rcond=None); r=float(np.abs(A@c-1).max()); x0=1/(2+np.sqrt(max(c[0],0.))) if pw[0]==0 else .5; O['w2'].append((n,hi,[float(a) for a in c],r,float(x0)))
        print(f'(1/x_p-2)^2 [{n}], xi<={hi}: coefficients',np.round(c,4),f'largest residual {100*r:.3f} %'+(f'   x_p(0)={x0:.4f}' if pw[0]==0 else ''))
print('(1/x_p-2)^2/xi :',' '.join(f'{x}:{a:.3f}({b*1e3:.0f})' for x,a,b in zip(X,I/X,EI/X))); O['ratio']=[float(a) for a in I/X]; json.dump(O,open(os.path.join(DATA,'record7/ends.json'),'w'))
