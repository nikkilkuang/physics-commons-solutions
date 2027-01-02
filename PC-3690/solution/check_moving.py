"""Independent floating comparison of three splitting parameters at the generic form."""
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy import special
from ewald import charges,compound,generic,pi,xi,XI_FP,X2,X4,X5

def check():
    h=generic();vv=[];pp=[]
    for m in (h,np.linalg.inv(h)):
        v,p,w=charges(m,9.,16)
        x=pi*((v@m)*v).sum(axis=1)
        j1=np.exp(-x)/x;j15=(np.exp(-x)+.5*(pi/x)**.5*special.erfc(np.sqrt(x)))/x
        vv.append((sum(j1),sum(j15)))
        pp.append((np.sqrt(((p@compound(m))*p).sum(axis=1)),w))
    out=[]
    for t in [.8,1,1.2]:
        val=-5/6*(t-t**4/4)+X2*(np.log(t)-t**5/5-XI_FP)-float(mp.diff(xi,2))
        val+=t*(vv[0][0]+vv[1][1])-t**4/4*(vv[0][1]+vv[1][0])
        for du,(a,w) in enumerate(pp):
            y=2*pi*a*(t if du else 1/t)
            jj=np.exp(-y)/y*(1+3/y+6/y**2+6/y**3) if du else special.expn(2,y)
            val+=sum(2*(t**4 if du else t)*w/a*jj)
        out.append([t,val/(X4*X5)])
    assert max(z[1] for z in out)-min(z[1] for z in out)<5e-10
    return out
if __name__=='__main__':
    out=check()
    (Path(__file__).parent/'data/moving_split.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
