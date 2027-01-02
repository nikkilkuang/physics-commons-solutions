import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import objective as ob
t=time.time(); d=ob.build(); print('build', time.time()-t, {k:(v.shape if hasattr(v,'shape') else v) for k,v in d.items()}, flush=True)
I=np.eye(5)
r0=ob.objectives(d,'D5s',I,0*I); r1=ob.objectives(d,'D5',I,0*I)
print('D5*: E3 %.15f  W %.15f  E1 %.15f'%(r0['E3'][0], r0['Wilson'][0], r0['E1'][0]))
print('D5 : E3 %.15f  W %.15f  E1 %.15f'%(r1['E3'][0], r1['Wilson'][0], r1['E1'][0]))
print('anchors: E3(D5*)=68.831070126018038 W(D5)=26.231529091807757 E3(D5)=68.862805330900419 W(D5*)=26.238614687428883')
# derivative check by finite difference along the flow at a random point
rng=np.random.default_rng(1); S=rng.normal(size=(5,5)); S=(S+S.T)/2; S-=np.trace(S)/5*I; S*=0.25/np.linalg.norm(S)
w,V=np.linalg.eigh(S); X=V@np.diag(np.exp(w))@V.T
for rev in (0,1):
  for obj in ('E3','Wilson'):
    val,_=ob.at(d,obj,rev,X)
    Xd=ob.flow(X); e=1e-5
    def Xt(t):
        Xh=np.linalg.cholesky(X); Y=np.linalg.solve(Xh, np.linalg.solve(Xh, Xd).T).T
        # exact det-1 curve with tangent Xd: X^{1/2} exp(t X^{-1/2} Xd X^{-1/2}) X^{1/2}
        wx,Vx=np.linalg.eigh(X); R=Vx@np.diag(np.sqrt(wx))@Vx.T; Ri=np.linalg.inv(R)
        K=Ri@Xd@Ri; wk,Vk=np.linalg.eigh((K+K.T)/2); return R@(Vk@np.diag(np.exp(t*wk))@Vk.T)@R
    fp=ob.at(d,obj,rev,Xt(e))[0][0]; fm=ob.at(d,obj,rev,Xt(-e))[0][0]
    print(rev,obj,'F=%.12f dF/dt=%.10f  fd=%.10f'%(val[0],val[1],(fp-fm)/(2*e)))
