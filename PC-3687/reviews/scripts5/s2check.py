from mi_thm3b import *
import math
rows=[]
for i in (1,2,3,5):
    for j in (2,3,5,8,13,19):
        v=complex(deriv(acb(j),acb(i))); s2=-ev(R[j],i)/ev(R[i],j)
        # independent: derivative of N itself (not normalised)
        h=acb(2)**-40; s=acb(j); t=acb(i)
        fs=(NI(s+h,t)-NI(s-h,t))/(2*h); ft=(NI(s,t+h)-NI(s,t-h))/(2*h); v2=complex(-(ft/fs))
        rows.append((i,j,v,v2,s2)); assert not any(math.isnan(abs(z)) for z in (v,v2))
print("max |dev| normalised:",max(abs(r[2]-r[4])/abs(r[4]) for r in rows)," raw N_I:",max(abs(r[3]-r[4])/abs(r[4]) for r in rows))
for r in rows[:6]: print(r)
print("R_1 coefficients (should be 3/16*(6t^2+7t-4)):",R[1]); print("R_2 (3/64*(30t^3+77t^2+33t-4)):",R[2])
