from mpmath import mp, mpf, sqrt, log
mp.dps=4000
g=lambda x:2*x*x/(1+sqrt(1-x*x)); r0=mpf(1)/34; eps2=mpf(1)/8
xs=[mpf(2)**(-(k+3)**2) for k in range(1,60)]; ok=True
for k,x in enumerate(xs,1):
    d=g(x); h=d**(mpf(2)/3); ok&= x<=r0/8 and h<=x/4 and g(x-h)>=mpf(2)/3*d and g(x+h)>=mpf(2)/3*d and (k==1 or x<=xs[k-2]/4)
print("x_k=2^(-(k+3)^2) admissible for k=1..59:",ok)
for al in (mpf(1)/6,mpf(1)/10,mpf(1)/20,mpf(1)/100):
    f=lambda k: log(eps2/2,2)-k+al**2*(k+3)**2/5          # log2 of the lower bound (1/2) eps2 2^(-k) x_k^(-al^2/5)
    k=1
    while not f(k)>=0: k+=1
    print(f"alpha={float(al):.3f}: log2(lower bound of b_k Lambda_k) >= 0 from k={k}, increasing afterwards: {f(k+1)>f(k)}")
print("Lambda=10 needs delta<=10^(-10/alpha^2):",[ (f"alpha={a}",f"10^-{10/a**2:.0f}") for a in (1/6,.1,.05)])
