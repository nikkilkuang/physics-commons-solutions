import numpy as np
rat=lambda r:2*r/(1+r*r)
def branch(W,k):
    out=[]
    rs=np.linspace(1e-3,0.99999,2000001)
    for s in (-1,1):
        disc=(1+rs**2)**2-4*W*W*rs**2; ok=disc>=0
        b=np.where(ok,((1+rs**2)+s*np.sqrt(np.where(ok,disc,0)))/(2*W),np.nan); ok&=(b<1)
        kk=rs+rs*(1+rs**2)/(rs**2+b**2)-1/rs-k
        kk=np.where(ok,kk,np.nan)
        i=np.where(kk[:-1]*kk[1:]<0)[0]
        for j in i: out.append((round(rs[j],4),round(b[j],4),round(rat(rs[j]),4)))
    return out
for W,k in [(1.15,0.23),(1.15,0.212),(1.15,0.244),(1.155,0.213),(1.165,0.16),(1.17,0.10),(1.17,0.0005),(1.1,0.329),(1.1,0.346),(1.1,0.32),(1.13,0.28),(1.12,0.30)]:
    print(W,k,branch(W,k))
# is membrane J1 above threshold for kappa>=0 ?
best=9
for r in np.linspace(0.001,0.9999,4000):
    bm=min(1,np.sqrt(2*r**4/(1-r*r)))
    for b in np.linspace(0,bm*0.999999,200):
        best=min(best,4*r*r*(1+b*b)/((b*b+r*r)*(1+r*r)**2))
print('min J1/threshold over membranes with kappa>=0:',best)
# example violating it with kappa<0
r,b=.2,.5; print('r=.2,b=.5: factor',4*r*r*(1+b*b)/((b*b+r*r)*(1+r*r)**2),'kappa',r+r*(1+r*r)/(r*r+b*b)-1/r)
