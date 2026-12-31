import flint, time
from flint import arb, arb_series, ctx
ctx.prec=220
x0=arb('0.31');y0=arb('-0.42')
def step(x0,y0,order):
    X=arb_series([x0]);Y=arb_series([y0])
    for n in range(1,order+1):
        ctx.cap=n
        XX=X*X; XY=X*Y; YY=Y*Y; 
        P=8*YY-19*XX*Y+9*XX*XX+Y*arb('0.1'); Q=26*XY*Y-30*XX*XY+X*arb('0.01')
        ctx.cap=n+1
        X=P.integral()+x0; Y=Q.integral()+y0
    return X,Y
t=time.time()
for _ in range(50): X,Y=step(x0,y0,40)
print('ms per step order 40:',(time.time()-t)/50*1000)
c=X.coeffs() if hasattr(X,'coeffs') else [X[i] for i in range(41)]
print(len(c),c[40],c[1])
