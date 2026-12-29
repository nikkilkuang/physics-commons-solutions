# Independent checks of the constants that enter [A 6, 11] (no proof depends on it)
import numpy as np, itertools, math
S=np.concatenate([np.linspace(0,3,3001),np.logspace(np.log10(3),6,3000)])
bad=0; tight={}
def rec(k,l,r):
    global bad
    with np.errstate(all='ignore'):
        q=np.where(r>0,l/np.where(r>0,r,1),0)
    m=np.nanmax(q); tight[k]=max(tight.get(k,0),m)
    if np.any(l>r*(1+1e-12)+1e-15): bad+=1; print("FAIL",k,m)
for c in np.linspace(1,1.1,21):
    W=np.sqrt(1+S**2/c); CS=np.sqrt(1+S**2); k=c/(c+S**2)
    rec("CS<=sqrt(c)W",CS,np.sqrt(c)*W); rec("W<=CS",W,CS)
    rec("min(1,S2)CS<=2S2/W",np.minimum(1,S**2)*CS,2*S**2/W)
    rec("CS<=2+2S2/W",CS,2+2*S**2/W)
    rec("(1-k)CS/W<=S2/W",(1-k)*CS/W,S**2/W)
    rec("(1-k)CS/W<=1.1min(1,S2)",(1-k)*CS/W,1.1*np.minimum(1,S**2))
    rec("S/W<=1.1min(1,S)",S/W,1.1*np.minimum(1,S))
    rec("S/W<=sqrt c",S/W,np.sqrt(c)*np.ones_like(S))
    rec("k<=c/CS",k,c/CS)
    rec("(1-k)S<=S2",(1-k)*S,S**2)
    rec("min(1/S,S)<=sqrt2 S/W",np.minimum(1/np.maximum(S,1e-300),S),np.sqrt(2)*S/W)
    rec("S2CS/W2<=sqrt c S2/W",S**2*CS/W**2,np.sqrt(c)*S**2/W)
    ell=np.maximum(3*c*S**2/(4*(2*c+3*S**2)),S**2/(4*(1+S**2)))
    rec("ell<=c/4",ell,c/4*np.ones_like(S)); rec("ell<=3/8 min(1,S2)",ell,3/8*np.minimum(1,S**2))
    # (11.6): 2 ell |grad Xi|^2, |grad Xi|^2<=3/2|grad U|^2+6 w^2(..)
    rec("2ell*3/2<=1",3*ell,np.ones_like(S)); rec("12 ell<=5",12*ell,5*np.ones_like(S)); rec("12ell<=5min(1,S2)",12*ell,5*np.minimum(1,S**2))
print("violations:",bad)
for a,b in tight.items(): print("  %-28s max ratio %.4f"%(a,b))
# iteration (11.9)
s1=sum(8.0**-j for j in range(200)); s2=sum(8.0**-j*2*4.0**j for j in range(200))
print("iteration sums",s1,"<=2,",s2,"<=4")
