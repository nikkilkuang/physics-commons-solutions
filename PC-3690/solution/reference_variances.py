"""Exact second moments of reference shell charges for the rank-five objectives."""
import json
from fractions import Fraction
from functools import reduce
from math import gcd
import numpy as np
from certify import directions,lattices,shells
from flat_support import DATA


def make():
    out={}
    for name,b in lattices().items():
        if name=='Z5':continue
        c=b.T*b;dd=directions(b.rows)
        ds=[b.T*t*b for s in dd for t in (s,s*s)]
        common=reduce(gcd,(abs(int(x)) for m in [c]+ds for x in m))
        c=c/common;ds=[t/common for t in ds]
        scale,ell,v,p=shells(c,ds,26,13)
        sector=[]
        for r,table in enumerate((v,p),1):
            row=[]
            for j in np.flatnonzero(table[:,0]):
                n=int(table[j,0]);assert n%6==0
                coeff=[Fraction(int(table[j,2*k+1]),n*int(j)**2*int((s*s).trace())) for k,s in enumerate(dd)]
                row.append(dict(norm=int(j),count=n//6,second=list(map(str,coeff))))
            sector.append(row)
        out[name]=dict(determinant=int(c.det()),sectors=sector)
        print(name,[len(s) for s in sector],flush=True)
    (DATA/'reference_variances.json').write_text(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':make()
