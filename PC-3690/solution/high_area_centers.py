"""Exact flagged D and A-extension witnesses for the additional-minimizer distance tests."""
import json
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp
from flint import fmpz_mat
from certify import lattices
from ewald import lattice_vectors
from flat_support import DATA
from rank23_survey import kz_basis


def bases(raw,limit):
    m=np.asarray(raw,float);n=len(m)
    v=np.asarray(lattice_vectors(np.linalg.cholesky(m).T,np.sqrt(limit)*1.000001),int)
    v=np.unique(np.vstack([v,-v]),axis=0)
    for cols in product(range(len(v)),repeat=n):
        t=v[list(cols)].T
        if abs(round(np.linalg.det(t)))!=1:continue
        H=t.T@m@t
        if n==2 and (H[0,1]<-.22 or H[0,1]>.65*H[0,0]):continue
        if n==3:
            x=H[0,1]/H[0,0];y=H[0,2]/H[0,0];b=H[1,1]-x*x*H[0,0];z=(H[1,2]-x*y*H[0,0])/b
            if x<-.16 or x>.67 or abs(y)>.67 or z<-.16 or z>.67:continue
            if H[0,0]>.001+H.diagonal().min()*1.25:continue
        g=sp.Matrix(t)
        assert abs(g.det())==1
        yield g


def flags(raw):
    unit=float(raw.det())**-.2
    G=np.asarray(raw,float)*unit
    v=np.asarray(lattice_vectors(np.linalg.cholesky(G).T,np.sqrt(2.2)),int)
    norms=((v@G)*v).sum(axis=1);v=v[np.argsort(norms)]
    seen=set()
    for z,u in enumerate(v):
        for w in v[z+1:]:
            b=np.column_stack([u,w]);m=b.T@G@b;delta=np.linalg.det(m)
            if delta<1.e-6 or delta>1.46**2 or abs(m[0,1])>m[0,0]/2+1.e-8:continue
            code=tuple(round(x,7) for x in (m[0,0],m[1,1],abs(m[0,1])))
            if code in seen:continue
            h,op=fmpz_mat(b.tolist()).hnf(transform=True)
            if abs(h[0,0]*h[1,1]-h[0,1]*h[1,0])!=1:continue
            t=np.array(op.inv().tolist(),int);t[:,:2]=b
            t=sp.Matrix(t);assert abs(t.det())==1
            H=t.T*raw*t;B=H[:2,:2];X=B.inv()*H[:2,2:];M=H[2:,2:]-X.T*B*X
            V=sp.Matrix(kz_basis(np.array(M,float)));U=sp.Matrix(kz_basis(np.array(B,float)))
            seen.add(code);yield t*sp.diag(U,V)


def strings(m):return [[str(v) for v in row] for row in m.tolist()]


def catalogue():
    records=[]
    for name in ('D5','D5dual','A5plus2','A5plus3'):
        root=lattices()[name];raw=root.T*root;unit=float(raw.det())**-.2
        groups={}
        for t in flags(raw):
            m=t.T*raw*t;B=m[:2,:2];X=B.inv()*m[:2,2:];M=m[2:,2:]-X.T*B*X
            uu=list(bases(np.asarray(B,float)*unit,2.))
            vv=list(bases(np.asarray(M,float)*unit,1.64))
            ub=[(u,u.T*B*u,u.inv()*X) for u in uu];vm=[(v,v.T*M*v) for v in vv]
            for u,K,Y in ub:
                for v,C in vm:
                    T=Y*v;shift=-T.applyfunc(lambda z:sp.floor(z+sp.Rational(1,2)));Z=T+shift
                    key=tuple(K)+tuple(C);k=tuple(Z)
                    if key not in groups:groups[key]=(K,C,{})
                    marks=groups[key][2]
                    if k in marks:continue
                    g=sp.eye(5);g[:2,2:]=shift;V=t*sp.diag(u,v)*g
                    assert abs(V.det())==1
                    P=V.T*raw*V
                    assert P[:2,:2]==K and P[:2,2:]==K*Z and P[2:,2:]==C+Z.T*K*Z
                    marks[k]=dict(X=strings(Z),basis=np.array(V,int).tolist())
        print(name,len(groups),sum(len(w) for b,c,w in groups.values()),flush=True)
        records.extend(dict(name=name,B=strings(B),M=strings(M),marks=list(zz.values()))
                       for B,M,zz in groups.values())
    (DATA/'high_area_centers.json').write_text(json.dumps(records,separators=(',',':'))+'\n')


if __name__=='__main__':catalogue()
