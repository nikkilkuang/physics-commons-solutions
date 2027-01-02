"""Independent finer collocation diagnostics for the marked-axis proposals."""
import json
from pathlib import Path
import argparse
import numpy as np
from paired_axes import Axes
from paired_fibres import Fibres


def residual(rec,fibre,step,ng):
    obj=rec['obj'];q=rec['qs'];dot=rec['dot']
    typ=Fibres if fibre else Axes
    m=typ(obj,q,dot,rec['heat'],rec['derivative'],rec['angular'],rec['projection'],ng)
    c=np.asarray(rec['coeff'])
    out=[]
    def worst(Z,pos):
        v=Z[:,-1]-Z[:,:-1]@c;i=int(v.argmin())
        return [float(v[i]),np.array(pos[i]).tolist()] if pos is not None else [float(v[i])]
    if fibre:
        for s in (0,1):
            pt=m.fibre_mesh(s,step,ng)
            cuts=[worst(m.fibre_kernel(s,*z),z.T) for z in np.array_split(pt,max(1,pt.shape[1]//1000),axis=1)]
            out.append(min(cuts))
        for s in (0,1):
            out.append(worst(m.other_planes(s,step*2,ng),None))
        for s in range(4):out.append(worst(m.large(s),None))
    else:
        for s in range(4):
            lo=np.pi*(q[s] if s<2 else 2*m.areas[s%2])
            xs=np.arange(lo,6*m.n+40,step)
            arr=[]
            for sub in np.array_split(xs,96):
                (v,f),x=m.atoms(s,sub)
                arr.append(worst(np.column_stack([v,f]),x))
            out.append(min(arr))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--fiber',action='store_true');p.add_argument('--step',type=float,default=.04);p.add_argument('--grid',type=int,default=13)
    a=p.parse_args();r=json.loads(a.file.read_text());print(r['proposal'],residual(r,a.fiber,a.step,a.grid))
