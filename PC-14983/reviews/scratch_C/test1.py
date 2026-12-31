import numpy as np
from skel import *
S=Skel([-1,0,1],[2,1,2.2],0.15,0.15)
print({n:S.v0[n].round(4) for n in NAMES}); print(S.secx,S.secy,S.win)
par=S.full(np.zeros(15)); V=S.vertices(par)
# raw gaps of the unperturbed Darboux field must vanish
out=np.zeros((50,4));fin=np.zeros(4)
for k,(u,w) in enumerate(ARROWS):
    pt=np.array([S.secx[k],S.secy[k]])
    zu,mu=S.manifold(V[u],par,'u',pt); zs,ms=S.manifold(V[w],par,'s',pt)
    n=flow_events(zu[0],zu[1],par,1.0,S.secx[k:k+1],S.secy[k:k+1]-S.win[k],S.secy[k:k+1]+S.win[k],1,4000,5.0,out,fin); yu=out[0,1] if n else np.nan
    n=flow_events(zs[0],zs[1],par,-1.0,S.secx[k:k+1],S.secy[k:k+1]-S.win[k],S.secy[k:k+1]+S.win[k],1,4000,5.0,out,fin); ys=out[0,1] if n else np.nan
    print(u,'->',w,'line',LINE[(u,w)]+1,'mu',round(mu,5),round(ms,5),'yu-y0',yu-S.secy[k],'ys-y0',ys-S.secy[k])
