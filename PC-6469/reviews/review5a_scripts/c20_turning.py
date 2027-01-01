"""If the ring side of the merger at Omega2=1.2 is r<r* (text of 6.6, [A]), does kappa fall or rise along it?  kappa_K(r) for membranes at Omega2=1.1 and 1.2."""
import numpy as np
def kK(r,O):
    d=(1+r*r)**2-4*O*O*r*r
    if d<0: return np.nan
    b=2*O*r*r/((1+r*r)+np.sqrt(d)); return r+r*(1+r*r)/(r*r+b*b)-1/r
for O,rs in ((1.1,(.463,.508)),(1.2,(.480,.501))):
    g=np.linspace(.05,.64,6000); k=np.array([kK(r,O) for r in g]); i=np.nanargmax(k)
    print('Omega2=%.1f: kappa_K largest %.4f at r=%.3f; r* in %s -> kappa* %.3f..%.3f'%(O,k[i],g[i],rs,kK(rs[1],O),kK(rs[0],O)))
    for r in (.30,.35,.39,.42,.45,.48,.50,.52): print('   r=%.2f kappa=%.4f ratio=%.3f'%(r,kK(r,O),2*r/(1+r*r)))
