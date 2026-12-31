# explicit constant in front of theta in the error term E of Prop. 5 (3), separated from the O(1) terms (set to 0 here):
# sup over |theta_v|<=T, u=eta_a-eta>=0 of |eta_g-eta_a-main| / (T (eta+u)) ;   bound proposed: C1(l)=10(1+r)^2, r=max l_i/l_j
import numpy as np, itertools
def etag(l,th,eta,ea,kap):
    l1,l2,l3=l; tJ,tI,tS1,tM,tS2=th
    eb=(l2/l1)*(ea-eta)+(1+tJ)*eta
    ec=(l3/l2)*(eb-eta)+(1+tI)*eta
    ed=(1+tS1)*(1+tM)*ec
    ee=(l3/l2)*(ed-kap*eta)+(1+tI)*kap*eta
    return (1+tS2)*ee, ed
def C1num(l,T,kap=0.5):
    m=0
    for sg in itertools.product((-1,1),repeat=5):
        th=[T*s for s in sg]
        for u in (0,0.3,1,3,10,1e3):
            g,_=etag(l,th,1.0,1.0+u,kap); main=(1-kap)*(l[2]/l[1]-1)+(l[2]**2/(l[0]*l[1])-1)*u
            m=max(m,abs(g-(1+u)-main)/(T*(1+u)))
    return m
rng=np.random.default_rng(0); worst=0
for _ in range(3000):
    a,b=10**rng.uniform(-3,0.4,2); l=(np.exp((a+2*b)/3),1.0,np.exp((2*a+b)/3)); r=max(x/y for x in l for y in l)
    for L in (l,l[::-1]): worst=max(worst,C1num(L,0.1)/(10*(1+r)**2))
print('max over 3000 random l in Lambda (both time directions) of C1num/(10(1+r)^2):',round(worst,3))
for l in [(3,1,4),(2,1,2.2),(1.5,1,1.7)]:
    out=[]
    for L in (l,l[::-1]):
        C=C1num(L,0.05); mar=min(0.5*(L[2]/L[1]-1),L[2]**2/(L[0]*L[1])-1); out.append((round(C,2),round(mar,3),round(mar/(2*C),4)))
    print('l',l,'(C1, margin, admissible theta=margin/(2C1)) forward, reversed:',out)
