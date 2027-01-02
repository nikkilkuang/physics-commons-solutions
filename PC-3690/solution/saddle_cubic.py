"""The axial cubic in the five-dimensional negative Hessian representation at the A extensions."""
import json
from itertools import combinations
import numpy as np
from flint import arb
from ambient import am,bounds
from box_charges import enumerate_box
from certify import ceil_upper,lattices,PI,X4,X5
from d_balls import kernels
from flat_support import DATA
from saddle_balls import count,slot_mass


def physical(p,b):
    if p==1:return b
    a=np.array(list(combinations(range(6),2)));c=np.array(list(combinations(range(5),2)))
    i,j=a.T;k,l=c.T
    return b[np.ix_(i,k)]*b[np.ix_(j,l)]-b[np.ix_(i,l)]*b[np.ix_(j,k)]


def run():
    pk=[]
    mass=count();vc=15;rc=7
    for name in ('A5plus2','A5plus3'):
        b=lattices()[name];g=b.T*b;sc=1/arb(int(g.det())).root(5)
        u,rows=enumerate_box(am(g)*sc,vc+1,rc+1)
        b=np.array(b,np.int64)
        assert 5*int(abs(b).max())*int(abs(u).max())<2**26
        b=b@u
        for p,(v,w) in enumerate(rows,1):
            transform=physical(p,b)
            assert transform.shape[1]*int(abs(v).max())*int(abs(transform).max())<2**19
            phys=v@transform.T
            axes=np.array([5,-1,-1,-1,-1,-1],np.int64)
            if p==1:cn=(phys@axes)**2
            else:
                C=np.zeros((len(phys),6),np.int64)
                for j,(s,t) in enumerate(combinations(range(6),2)):
                    C[:,s]-=axes[t]*phys[:,j];C[:,t]+=axes[s]*phys[:,j]
                cn=(C*C).sum(axis=1)
            q=(phys*phys).sum(axis=1)
            cut=ceil_upper((arb(vc) if p==1 else arb(rc)**2)/sc**p)
            assert cut*sc**p<(arb(vc+1) if p==1 else arb(rc+1)**2)
            take=q<=cut
            q=q[take];cn=cn[take];ww=w[take].astype(object)
            assert np.min(cn)>=0 and np.max(cn-30*q)<=0
            assert 30*int(q.max())*2*5**3<2**62
            js=[(30*q*(-p)**k+cn*((5-p)**k-(-p)**k)).astype(object) for k in (1,2,3)]
            keys,idx=np.unique(q,return_inverse=True);mom=[]
            for vals in [js[0]**3,js[0]*js[1],js[2]]:
                arr=np.zeros(len(keys),dtype=object);np.add.at(arr,idx,ww*vals);mom.append(arr)
            pk.append((name,p,keys,sc**p,mom,cut))
    result={}
    for name in ('A5plus2','A5plus3'):
        val=[arb(0),arb(0)]
        for source,p,keys,sc,mom,cut in pk:
            du=name!=source
            kinds=[(4 if du else -1,0,1)] if p==2 else [
                (0 if du else 2.5,1,0),(1,0,-.25 if du else 1),(1.5,0,1 if du else -.25)]
            ell=(mass[source]['table'][0][0][0]/arb(mass[source]['det']).root(5)).sqrt()
            tab=[v for v in mass[source]['table'][p-1] if v[0]>cut]
            delta=arb('.375');c=(-delta*(arb(p*(5-p))/5).sqrt()).exp()
            for kind,w1,w3 in kinds:
                z=arb(0)
                for j,key in enumerate(keys):
                    jet=kernels(int(key)*sc,kind,p,3)
                    a,b,d=[int(t[j]) for t in mom]
                    z+=-jet[3]*a*(sc/30)**3+3*jet[2]*b*(sc/30)**2-jet[1]*d*sc/30
                z/=arb(20).sqrt()**3
                tail=6*slot_mass(c,p,tab,1/arb(mass[source]['det']).root(5),ell,kind)/delta**3
                z+=arb(0,tail)
                cf=arb(w3)/(X4*X5)
                for j,weight in enumerate((cf,arb(5).zeta()*(arb(w1)/X5+PI*cf/15))):
                    val[j]+=(-1 if du else 1)*weight*z
        result[name]=list(map(str,val))
    records=json.loads((DATA/'saddle_balls.json').read_text());centers=json.loads((DATA/'certificates.json').read_text())['forms']
    for name in result:
        for ob,fn in enumerate(('E3','Wilson')):
            k=name+'_'+fn;r=records[k];M=arb(r['mass']);R=arb(r['rz']);W=arb(r['rw'])
            C=abs(arb(result[name][ob]));h=arb(r['negative_hessian'])
            for j in range(1,2000):
                rad=arb(j)/65536
                loss=C*rad+2*M/W**2*(rad/R)**2/(1-rad/R)
                value=arb(centers[name][fn][0])-M*(rad/R)**2/(1-rad/R)
                if not loss<h or not value>arb('68.831070127' if fn=='E3' else '26.231529092'):break
                r.update(certified_radius=j/65536,negative_margin=bounds(h-loss)[0],value_lower=bounds(value)[0])
            assert r['certified_radius']>r['radius']
    out=dict(cubics=result,balls=records,cutoffs=[vc,rc])
    (DATA/'saddle_cubic.json').write_text(json.dumps(out,indent=2)+'\n')
    print(result,[(k,r['certified_radius']) for k,r in records.items()],flush=True)


if __name__=='__main__':run()
