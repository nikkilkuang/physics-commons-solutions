"""Count longer reference shells by Gauss basis pairs for the complex radius bounds."""
import json
import numpy as np
from certify import lattices,shells
from flat_support import DATA


def make():
    out={}
    for name in ('D5','D5dual'):
        b=lattices()[name];g=b.T*b
        sc,ell,v,p=shells(g,[],30,14)
        tab=[]
        for a in (v,p):
            assert np.all(a[:,0]%6==0)
            tab.append([[int(i),int(a[i,0]//6)] for i in np.flatnonzero(a[:,0])])
        out[name]=dict(det=int(g.det()),table=tab)
    (DATA/'radial_mass.json').write_text(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':make()
