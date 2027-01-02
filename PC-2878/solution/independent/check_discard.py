# parameter boxes discarded by inner.cpp (no admissible parameter): test with the raw critical value
import sys,random
from raw import *
from check_outer import L1par
def bis(c):
    a,b=mpf('1e-9'),1-mpf('1e-9')
    for _ in range(90):
        m=(a+b)/2
        if L1par(m)[0]<c: a=m
        else: b=m
    return (a+b)/2
random.seed(1); n=0;bad=0;m=mpf(100)
for l in open(sys.argv[1]):
    if l[0]!='X': continue
    k0,k1,p0,p1=[float(t) for t in l.split()[1:5]]; n+=1
    for kap in (k0,k1,random.uniform(k0,k1)):
        kap=min(max(kap,1e-3),1-1e-9); c=1-mpf(kap)**3; D=bis(c); GL=L1par(D)[2]; g=GL-(1/(4*mpf(p0)**2)-4*mpf(p0)); m=min(m,g)
        if g<0: bad+=1; print('BAD',l)
print('discarded boxes',n,'bad',bad,'smallest Gamma_L-Gamma(p0)',mp.nstr(m,3))
