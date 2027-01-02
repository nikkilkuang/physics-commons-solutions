"""Recover nearby rational multipliers and certify their four scalar half-line signs."""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

from optimize_sections import tail
from spectral_bound import rel
from verify_spectral import Functional


def repair(obj,degree,initial,starts,path):
    n=len(initial)
    x=[np.r_[np.arange(l,78,.045),np.geomspace(78,1600,60)] for l in starts]
    extra=[[] for _ in range(4)]
    modified=None
    for it in range(8):
        if it>0:
            A=[];b=[]
            for s in range(4):
                z=np.unique(np.r_[x[s],extra[s]])
                mat,phys,_=rel((degree,degree),z/(np.pi*(1+int(s>=2))),s,obj)
                mag=np.maximum(1.,np.max(abs(mat),axis=1))
                A.append(mat/mag[:,None]);b.append((phys-.006/(1+z))/mag-1.2e-8)
            T=tail(degree,96);A.append(T);b.append(-6.e-9*np.ones(len(T)))
            M=np.vstack(A);h=np.hstack(b)
            raw=np.r_[np.zeros(n),np.ones(n)]
            I=np.eye(n);V=np.vstack([np.column_stack([M,np.zeros_like(M)]),np.column_stack([I,-I]),np.column_stack([-I,-I])])
            rhs=np.r_[h,initial,-initial]
            result=linprog(raw,A_ub=V,b_ub=rhs,bounds=[(-3000.,3000.)]*n+[(0.,3000.)]*n,
                           method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
            if not result.success:return None
            modified=result.x[:n]
        else:modified=np.array(initial,float)
        row=dict(objective=obj,degree=degree,coefficients=modified.tolist())
        path.write_text(json.dumps(row,separators=(',',':'))+'\n')
        fun=Functional(path)
        try:return fun,fun.verify(starts),float(np.linalg.norm(modified-initial,ord=1))
        except ArithmeticError as exc:
            err=exc.args[0]
            if isinstance(err,tuple):
                s,l,h=err[:3];y=(l+h)/2
                extra[s].extend(np.linspace(max(starts[s],y-.15),y+.15,91))
            else:
                for s in range(4):extra[s].extend(np.arange(62.,132.,.09))
    return None
