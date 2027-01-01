import numpy as np, mpmath as mp
exec(open('example_ergo.py').read().split('for rp in(')[0])
P=np.pi; rng=np.random.default_rng(5150); n=400000
rp=10**rng.uniform(-2.5,1.5,n); A=rng.choice([-1,1],n)*(1-10**rng.uniform(-4,0,n)); B=(1-10**rng.uniform(-4,0,n))*rng.choice([0,1],n); X0=rp**2; T=(rp*(1+X0)*(1/(X0+A*A)+1/(X0+B*B))-1/rp)/(2*P); X=X0*(1+10**rng.uniform(-2,6,n)); M2=(X0+A*A)*(X0+B*B)*(1+X0)/X0; XA=1-A*A
Q=X+1+A*A+X0-B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)); Qp=1+B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)**2); dl=1/(X-X0)+Qp/Q
al=1+(X+A*A)/XA-M2/(XA**2*(X+B*B)); be=(X+A*A)/XA+M2*A*A/(XA**2*(X+B*B)); ga=M2*A/(XA**2*(X+B*B)); dal=1/XA+M2/(XA**2*(X+B*B)**2); dbe=1/XA-M2*A*A/(XA**2*(X+B*B)**2); dga=-M2*A/(XA**2*(X+B*B)**2)
a2=-(dl*be+dbe); a1=2*(dl*ga+dga); a0=dl*al+dal; disc=a1*a1-4*a2*a0; Oc=np.abs(A)*(1+X0)/(X0+A*A); ok=(T>0)&(disc>=0)&(Oc>1); c=0
for s in(1,-1):
    Om=(-a1+s*np.sqrt(np.maximum(disc,0)))/(2*a2); k2=al-be*Om**2+2*ga*Om; g=ok&(k2>1e-4*np.maximum(al,1)); y=np.where(g,2+(Om*(be*Om-ga)-np.abs(be*Om-ga))/k2,9); i=np.where(y<0)[0]; print('s',s,'cases',len(i),'of',g.sum())
    for j in i[:3]: print('double: y=%.4g Om=%.5f'%(y[j],Om[j])); run(mp.mpf(float(rp[j])),mp.mpf(float(A[j])),mp.mpf(float(B[j])),mp.mpf(float(X[j])))
