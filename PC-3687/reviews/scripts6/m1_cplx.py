"""row segments.py, last part: displacement of the zeros 2<=s<25 of M_I for t=x+r e^{i phi}, r=1/(4C^2), from their positions at x (own evaluation of N_I through 2F1)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from m1_rows import *
import cmath
C=1.001845; r=1/(4*C*C); mx=0; cnt=0
for i in (1,2,4,8):
    for x in (0.0,0.3,0.6,1.0):
        t=i+x
        zs=[]
        for j in range(2,26):
            if x in (0.0,1.0): z=newton(arb(j)-arb(2)**-30,arb(t)); 
            else:
                m=12; v=[fl(G(arb(j-1)+arb(k)/m,arb(t))) for k in range(m+1)]; k=[k for k in range(m) if v[k]*v[k+1]<0][0]
                z=newton(arb(root(lambda s:fl(G(arb(s),arb(t))),j-1+k/m,j-1+(k+1)/m,30)),arb(t))
            if 2-1e-9<=fl(z)<25: zs.append(z)
        for phi in (0.0,0.7,1.5707963,2.4,3.1415926):
            w=[z for z in zs]
            for m in (1,2,3,4):
                tt=acb(t+r*m/4*cmath.exp(1j*phi)); w=[newton(u,tt) for u in w]
            d=[abs(complex(a)-complex(b)) for a,b in zip(w,zs)]; mx=max(mx,max(d)); cnt+=1
print("%d points t, displacement max %.5f (authors: 0.2499; half of the smallest gap 0.4997)"%(cnt,mx))
