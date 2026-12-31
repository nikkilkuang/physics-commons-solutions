from hp import *
l=[mpfr(3),mpfr(1),mpfr(4)]; al=[mpfr(0)]*15
t=time.time(); p,q=field(l,al); z=saddles(p,q)
for k,v in z.items():
    a,b,_=eig(p,q,v); print(k,float(v[0]),float(v[1]),'exponent',float(-b/a))
with Pool(4) as pool:
    r=pool.map(job,[(l,al,k,a) for a in order for k in ('out','in')])
for i,a in enumerate(order): print(a,float(r[2*i]),float(r[2*i]-r[2*i+1]))
print('time',time.time()-t)
