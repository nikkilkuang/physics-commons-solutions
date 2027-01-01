"""s=0 validation of the tensorial model: tau_alpha from <pi(t)>=1/2 (mean persistence over time origins, as in the paper) against Fig. 2(b) of arXiv:2305.00219 (digitised).
Runs start from zero stress (incompatible stress components are conserved by the dynamics, so they must not be put in by hand).
usage: validate_tensor.py L form norm nproc nchain norigin out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
from multiprocessing import Pool
REF={0.05:7.4e3,0.04:6.95e4,0.03:2.67e6,0.025:4.7e7,0.02:3.46e9,0.018:3.67e10,0.015:4.14e12}
L=int(sys.argv[1]); ker=(sys.argv[2],sys.argv[3]); npr,nch,nor=map(int,sys.argv[4:7])
def job(a):
    T,c=a; rng=np.random.default_rng([int(1e4*T),c]); w=tens.init(L,rng,0.0); sd=lambda:int(rng.integers(1<<62)); N=L*L
    for x in (0.1,0.06): tens.ev(L,max(T,x),w,sd(),10*N,ker)
    t0=np.abs(tens.tau(L,T,w,sd(),5,300*N,ker))[2:].mean(); tg=REF[T]*np.geomspace(0.05,4,90); P=[]
    for o in range(nor): P.append(tens.pers(L,T,w,sd(),tg,ker)[1])
    return T,np.mean(P,0),tg
if __name__=='__main__':
    tens.table(L,*ker); t0=time.time(); R={}
    with Pool(npr) as p:
        for T,P,tg in p.imap_unordered(job,[(T,c) for T in REF for c in range(nch)]): R.setdefault(T,[]).append((P,tg))
    cr=lambda P,tg:float(np.exp(np.interp(-0.5,-P,np.log(tg)))); out=[]
    for T in REF:
        A=np.array([x[0] for x in R[T]]); tg=R[T][0][1]; t=cr(A.mean(0),tg); jk=[cr(np.delete(A,i,0).mean(0),tg) for i in range(len(A))]; e=np.sqrt((len(A)-1)*np.var(jk)); out.append(dict(L=L,T=T,tau=t,err=float(e),ref=REF[T],kernel=ker)); print('T=%.3f tau=%.4g(%.1g) ref=%.4g ratio=%.3f(%.3f)'%(T,t,e,REF[T],t/REF[T],e/REF[T]),flush=True)
    json.dump(out,open(sys.argv[7],'w')); print('L=%d %s %.0fs'%(L,ker,time.time()-t0))
