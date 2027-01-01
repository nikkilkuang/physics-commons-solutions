"""Computes the data file ubar.json (nothing here is rigorous; the output is only DATA for the ball-arithmetic programs).  usage: python3 make_ubar.py 18 9 ubar_new.json
Exact a0, delta and the coefficients c0, c1 of the approximate solution, c(a)=c0+((a-a0)/delta) c1, as integers /2^80."""
from hp import *
import json
def main(m,mq,a0s='1.0400254877',ds='3e-8',out='ubar_new.json',rc=1e-13):
    a0=LD(a0s); t0=time.time(); zl,nf,J,s,h=refine(a0,m,mq); print('m',m,'|G|',nf,'J',J,'maxcoef',float(abs(zl).max()),'%.0fs'%(time.time()-t0))
    n1,n2=3*m+12,2*m+14; hh=LD('1e-5'); Fd=[]
    def F_at(a,z):
        x,Y,w=nodes_ld(a,n1,n2); s_=AnsLD(a,m,mq,x,Y); z=s_.fix(z); return np.concatenate([np.sqrt(w/a)*v for v in resid(s_,z)]),s_,z,w
    Fp,Fm=F_at(a0+hh,zl)[0],F_at(a0-hh,zl)[0]; Fa=(Fp-Fm)/(2*hh)
    x,Y,w=nodes(float(a0),n1,n2); sd=Ans(float(a0),m,mq,x,Y); W=np.sqrt(w/float(a0)); f_,Jc=resid(sd,sd.fix(zl.astype(float)),True,W); Jr,keep=Jac_reduce(sd,sd.fix(zl.astype(float)),Jc); cs=1/np.linalg.norm(Jr,axis=0); U,sv,Vt=sl.svd(Jr*cs,full_matrices=False); r=(sv>rc*sv[0]).sum()
    pin=lambda f:cs*(Vt[:r].T@((U[:,:r].T@f)/sv[:r])); c1=np.zeros(len(zl),dtype=LD); 
    R=-Fa
    for it in range(1): c1[keep]+=pin(R.astype(float))
    lin=np.linalg.norm((Jr@c1[keep].astype(float)+Fa.astype(float))); print('linear problem: |F_a|',float(np.linalg.norm(Fa.astype(float))),'residual',lin,'max c1',float(abs(c1).max()))
    d=LD(ds); res={}
    for sg in (-1,1):
        F,s_,z,w=F_at(a0+sg*d,zl+sg*d*c1); print('a0%+d*delta: |G|=%.3e J=%.6e'%(sg,float(np.sqrt((F*F).sum())*np.sqrt(a0)),float(Jval(s_,z,w))))
    for big in (LD('1e-3'),LD('1e-4')):
        F,s_,z,w=F_at(a0+big,zl+big*c1); print('a0+%.0e: |G|=%.3e J=%.6e  J/da=%.6f'%(float(big),float(np.sqrt((F*F).sum())*np.sqrt(a0)),float(Jval(s_,z,w)),float(Jval(s_,z,w)/big)))
    def toint(v):      # long double -> integer/2^80 exactly rounded
        from fractions import Fraction
        o=[]
        for t in v:
            mnt,e=np.frexp(t); k=int(np.rint(np.ldexp(mnt,64))); fr=Fraction(k)*Fraction(2)**(int(e)-64)*2**80; o.append(str(round(fr)))
        return o
    n=s.nn; F_=__import__('fractions').Fraction; dic=dict(m=m,mq=mq,a0=a0s,delta=ds,a0_frac=[F_(a0s).numerator,F_(a0s).denominator],delta_frac=[F_(ds).numerator,F_(ds).denominator],A=toint(zl[:n]),B=toint(zl[n:2*n]),C=toint(zl[2*n:])); c1d=c1*d; dic.update(A1=toint(c1d[:n]),B1=toint(c1d[n:2*n]),C1=toint(c1d[2*n:])); json.dump(dic,open(out,'w')); np.savez(out.replace('.json','.npz'),z=zl.astype(float),a=float(a0),m=m,mq=mq); print('written',out,'%.0fs'%(time.time()-t0))
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]),out=sys.argv[3])      # used: 18 9
