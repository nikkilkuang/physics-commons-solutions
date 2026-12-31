# as delta0.py, but with the references themselves at levels (1+t)eta, (1+t)eta, (1+t)kappa*eta  (situation of Prop. 5 (4), reversed time)
import numpy as np, itertools
def etag(l,t,eta,u,kap):
    l1,l2,l3=l; tJ,tI,tS1,tM,tS2,ta,tb,tc=t
    e1=(1+ta)*eta;e2=(1+tb)*eta;e3=(1+tc)*kap*eta; ea=eta+u
    eb=(l2/l1)*(ea-e1)+(1+tJ)*e1
    ec=(l3/l2)*(eb-e2)+(1+tI)*e2
    ed=(1+tS1)*(1+tM)*ec
    ee=(l3/l2)*(ed-e3)+(1+tI)*e3
    return (1+tS2)*ee
S=np.array(list(itertools.product((-1,1),repeat=8)))
def C1(l,T,kap):
    m=0
    for u in (0,0.3,1,3,10,1e3):
        main=(1-kap)*(l[2]/l[1]-1)+(l[2]**2/(l[0]*l[1])-1)*u
        g=etag(l,(T*S).T,1.0,u,kap); m=max(m,np.abs(g-(1+u)-main).max()/(T*(1+u)))
    return m
rng=np.random.default_rng(0);w=0;w0=0
for _ in range(3000):
    a,b=10**rng.uniform(-3,0.5,2);l=(np.exp((a+2*b)/3),1.0,np.exp((2*a+b)/3));r=max(x/y for x in l for y in l)
    for L in (l,l[::-1]):
        for k in (0.1,0.5,0.9): w=max(w,C1(L,0.112,k)/(10*(1+r)**2))
print('max C1/(10(1+r)^2) with errors in the reference levels:',round(w,3),' (largest r used %.1f)'%np.exp(2*10**0.5/3+10**0.5/3))
for l in [(3,1,4)]:
    print('l',l,'C1 with reference errors, forward l and reversed l:',round(C1(l,0.02,0.5),1),round(C1(l[::-1],0.02,0.5),1),' margins',0.5*(l[2]/l[1]-1),0.5*(l[0]/l[1]-1),l[2]**2/(l[0]*l[1])-1,l[0]**2/(l[1]*l[2])-1)
