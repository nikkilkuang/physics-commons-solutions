"""Dense continuum diagnostics and finite single-lattice checks for two-column proposals."""
import argparse
import json
from pathlib import Path
import numpy as np
from binary_poisson import Program


def diagnostic(z,grid=9):
    P=Program(z['objective'],z['degree'],z['genus_degree'],z['shapes'],z['qs'],squares=z['squares'])
    mesh=P.meshes(grid,.12)
    ans=[]
    for s,(x,a,u) in enumerate(mesh):
        best=1.e200;point=[]
        for k in range(0,len(x),4000):
            sl=slice(k,k+4000)
            M,f=P.columns(s,x[sl],a[sl] if a is not None else None,u[sl] if u is not None else None)
            gap=f-M@z['coeff']
            j=gap.argmin()
            if gap[j]<best:
                best=gap[j];point=[x[k+j]]+([a[k+j],u[k+j]] if a is not None else [])
        ans.append((best,point))
    return ans


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--grid',type=int,default=9)
    a=p.parse_args();print(diagnostic(json.loads(a.file.read_text()),a.grid),flush=True)
