import time
from ddtay import *
# test 1: linear saddle x'=x, y'=-y/2 , 2: base field energy (first integral)
p={(1,0):mpf(1)};q={(0,1):mpf(-1)/2}
out=np.zeros((50,5)); xs=np.array([1.0]); box=np.array([-3.,3.,-3.,3.])
x0=todd(mpf(10)**(-20));y0=todd(1)
t=time.time(); nc=run(x0,y0,toarr(p),toarr(q),1.0,xs,1,box,10000,out,40); print(nc,out[0],'exact 1e-10, rel err',float(abs(frdd(out[0,1],out[0,2])/mpf(10)**(-10)-1)),time.time()-t)
t=time.time(); nc=run(x0,y0,toarr(p),toarr(q),1.0,xs,1,box,10000,out,40); print(time.time()-t)
