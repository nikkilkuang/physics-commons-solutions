import time
from j_ode import *
setprec(260)
# test 1: series against x'=y, y'=-x+x^3 (check by residual), 2: harmonic oscillator closed form
F=Field({(0,1):1},{(1,0):-1}); X,Y=series(F,arb(1),arb(0),40); t=arb('0.3'); print('cos',horner(X,t)-t.cos(),' -sin',horner(Y,t)+t.sin())
F=Field({(4,0):9,(2,1):-19,(0,2):8,(0,0):fmpq(-1,3)},{(3,1):-30,(1,2):26,(1,0):2,(0,3):fmpq(1,7)})
t0=time.time(); n=234
for i in range(5): X,Y=series(F,arb('0.37'),arb('-0.21'),n)
print('time per series of length',n,(time.time()-t0)/5)
ctx.cap=n-1; a,b=F.F(arb_series(X,n-1),arb_series(Y,n-1)); dx=max(float(abs(((k+1)*X[k+1]-a[k])/X[k+1]).mid()) for k in range(n-2)); dy=max(float(abs(((k+1)*Y[k+1]-b[k])/Y[k+1]).mid()) for k in range(n-2)); print('relative residual of the ODE coefficients',dx,dy)
