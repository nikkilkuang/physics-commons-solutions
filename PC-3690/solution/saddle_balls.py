"""Negative Hessian certificates in balls around the two A-extension lattices.

The Hessian is tested along a transported negative direction using a bidisk
Cauchy estimate in the unrestricted rank-five space.
"""
import json
from functools import lru_cache
import numpy as np
from flint import arb
from ambient import bounds
from certify import lattices,shells,PI,X4,X5
from d_balls import kernels
from flat_support import DATA


def count():
    path=DATA/'a_extension_mass.json'
    if path.exists():return json.loads(path.read_text())
    out={}
    for name in ('A5plus2','A5plus3'):
        base=lattices()[name];g=base.T*base
        sc,ell,v,p=shells(g,[],30,14)
        data=[]
        for u in (v,p):
            assert np.all(u[:,0]%6==0)
            data.append([[int(i),int(u[i,0]//6)] for i in np.flatnonzero(u[:,0])])
        out[name]=dict(det=int(g.det()),table=data)
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    return out


@lru_cache(None)
def sector(p,rz,rw):
    b=(arb(p*(5-p))/5).sqrt()
    smallest=arb(1)
    # Each scalar parameter is on its disk. For given direction in its
    # quadrant, both adverse component magnitudes increase towards the boundary.
    ct=[]
    for j in range(48):
        a=PI*arb(j).union(arb(j+1))/96
        ct.append((a.cos().upper(),a.sin().upper()))
    for x,y in ct:
        x,y=rz*x*b,rz*y*b
        for u,v in ct:
            u,v=rw*u*b,rw*v*b
            ratio=u.exp()*(y/2).tan()
            c=(v.cos()-ratio**2-2*v.sin()*ratio)*(-x-u).exp()*(y/2).cos()**2
            smallest=min(smallest,c.lower())
    return smallest


def slot_mass(c,rank,tab,sc,ell,kind):
    p=rank;k=arb(30 if p==1 else 14)
    if p==1:
        z=PI*c;N=(1+2*(k+1).sqrt()/ell)**5
        growth=((k+2)/(k+1))**arb('2.5');assert z*k-3>1
    else:
        z=2*PI*c.sqrt()
        N=(1+4*(k+1).sqrt()/ell)**5*(1+2*(k+1)/ell**2+2*(k+1).sqrt()/ell)**5
        growth=((k+2)/(k+1))**arb('7.5');assert (z*k-3)*c.sqrt()*k>2
    assert growth*(-z).exp()<1
    tail=N*(-k*z).exp()/(1-growth*(-z).exp())
    return tail+sum(w*kernels(arb(i)*sc**p*c,kind,p,0)[0] for i,w in tab)


def run():
    shell=count();actual=json.loads((DATA/'certificates.json').read_text())['forms']
    best={}
    for rz,rw in [(a,b) for a in (.25,.3125,.375,.4375,.5) for b in (.375,.4375,.5,.5625,.625,.6875)]:
        c=[sector(p,rz,rw) for p in (1,2)]
        if min(c)<arb('.22'):continue
        for center,name in enumerate(('A5plus2','A5plus3')):
            mass=[arb(0),arb(0)]
            for du,key in enumerate((name,('A5plus3','A5plus2')[center])):
                rec=shell[key];sc=1/arb(rec['det']).root(5);ell=(sc*rec['table'][0][0][0]).sqrt()
                for k,tab in enumerate(rec['table']):
                    kinds=[(4 if du else -1,0,1)] if k else [
                        (0 if du else 2.5,1,0),(1,0,-.25 if du else 1),(1.5,0,1 if du else -.25)]
                    for t,w1,w3 in kinds:
                        m=slot_mass(c[k],k+1,tab,sc,ell,t)
                        w=arb(w3)/(X4*X5)
                        mass[0]+=abs(w)*m;mass[1]+=abs(arb(5).zeta()*(arb(w1)/X5+PI*w/15))*m
            for ob,fn in enumerate(('E3','Wilson')):
                neg=-arb(actual[name][fn][1])
                assert neg>0
                # 2M/rw^2 * r/(rz-r) < neg.
                rad=bounds(neg*rz/(neg+2*mass[ob]/rw**2))[0]
                k=name+'_'+fn
                if k not in best or rad>best[k]['radius']:
                    best[k]=dict(radius=rad,rz=rz,rw=rw,mass=bounds(mass[ob])[1],negative_hessian=bounds(neg)[0],
                                 lower_real=[bounds(v)[0] for v in c])
    path=DATA/'saddle_balls.json';path.write_text(json.dumps(best,indent=2)+'\n');print(best,flush=True)


if __name__=='__main__':run()
