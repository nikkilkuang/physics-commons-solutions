"""contact term of the spin-4 currents with an operator of first order: energy shift +(1/2) g b (R+Rbar), R = coefficient of the double pole of B(w) at the operator (rotation-invariant regularisation).
 vertex operator of chiral charge a between |p=a/2> and |-a/2>:  R=c4 a^4/3+c2 a^2/6+c1 a^2;  in the twisted sector R=c4(-a^4/6+3a^2/4)-c2 a^2/12+c1 a^2 (relative to the one-point function);
 descendant chi of the polarization in the twisted sector: numerically here -> data/hpt/firstb.json"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from crossb import *
def single(x,B):
    """twisted sector, one operator chi (charge q) at y=1: returns <chi>, R[chi] (chiral half, relative to the factor 2^{-q^2})"""
    q=x**.5; c4,c2,c1,c0=B; n=128; dz=.3*np.exp(2j*np.pi*np.arange(n)/n); W=np.exp(dz); rt=np.exp(dz/2); f=1/(W-1); k0=rt*f; k1=rt*(.5*f+f*f); k2=rt*(-.25*f+f*f+2*f**3); wd=lambda m:rt*(.5*f**m-m*W*f**(m+1)); e0=wd(1); e1=.5*wd(1)+wd(2); e2=-.25*wd(1)+wd(2)+2*wd(3)
    o=np.zeros(1); X=lin(o,-q/2+o,3*q/8+o,0,0); X[...,2,0,0,0]=1/16; F=pexp(X); j=lin(q*k0,k1,k2,0,0); jd=lin(q*e0,e1,e2,0,0); j2=pm(j,j); G=c2*(-pm(jd,jd))+c1*j2+c4*(pm(j2,j2)+6/8*j2); R=pm(F,(G*(dz*dz)[:,None,None,None,None]).mean(axis=0,keepdims=True)); a1,cc2,bb=opcoef(x)
    ex=lambda T:float((q*a1*T[0,0,1,0,0]+cc2*2*T[0,2,0,0,0]-bb/12*T[0,0,0,0,0]).real); v=lambda T:float(T[0,0,0,0,0].real); return ex(F),ex(R),v(R)
if __name__=='__main__':
    import json
    T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../../data/cpt_table.json')); out=[]
    for r in T:
        x=r['x']; d=dict(x=x); 
        for nm,B in (('T',TT),('W',W4)): u0,Rc,Rv=single(x,B); d[nm]=2**.5*4**(-x)*(Rc+u0*Rv)/2      # (1/2)(R+Rbar) times the one-point normalisation
        d['u']=2**.5*4**(-x)*u0; a2=x; d['chk']=Rv-(-a2*a2/6+11*a2/24); assert abs(d['u']-r['u'])<1e-10 and abs(d['chk'])<1e-10,(d,r['u']); out.append(d)
    json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/firstb.json','w'),indent=0); print(out[0],out[len(out)//2],out[-1])
