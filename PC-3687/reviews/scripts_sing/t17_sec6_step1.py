"""Section 6 Step 1: Y strictly decreasing, 0<P<=4/3, M_II(.,t) increasing on (-inf,-1/2), exactly one zero there; M_III has none for t<=-1/2"""
from core import *
import math
ctx.prec=300
HP=[-0.5-0.02*1.18**k for k in range(48)]
bad=0; n1=0; n3=0; Pmax=0
for t in [-0.499,-0.45,-0.3,-0.1,0.0,0.2,0.5,0.8,0.97]:
    T=acb(t); prev=None; sg=0; pm=None
    for s in HP:
        S=acb(s); V=(1-S).gamma()*(1-T).gamma()*(1-S-T).rgamma(); VJ=N1(S,T)*(1-S).gamma()*(1-T).gamma()
        P=float(((1-VJ/V)/EPS).real.mid()); Pmax=max(Pmax,P); assert P>0
        Y=float(((-S-HALF)*VJ).real.mid()); m=float(M2(S,T).real.mid())
        if prev is not None:
            if not(Y>prev[0] and m<prev[1]): bad+=1
            if (m<0)!=(prev[1]<0): sg+=1
        prev=(Y,m)
    n1+= (sg==1)
for t in [-0.5001,-0.6,-1.3,-3.7]:
    n3+= all(float(((acb(s)+HALF)*(acb(t)+HALF)*M1(acb(s),acb(t))+DEL).real.mid())>0 for s in HP)
print("monotonicity violations:",bad,"; t-values with exactly one sign change:",n1,"of 9; max P=",round(Pmax,4),"<=4/3 ; M_III>0 on s<-1/2 for t<-1/2:",n3,"of 4")
L=1.340/(0.25/12); print("proof's n_0 for t*=0, r=1/4: need log n >=",round(L,1)," i.e. n_0 ~ %.0e"%math.exp(L))
