"""Convex minorants on the norm shells of the three perfect-domain representatives."""
import argparse
import json
from functools import lru_cache
from fractions import Fraction
import numpy as np
from numba import njit
from flat_support import DATA
from successive_bound import RD,END
from verify_spectral import Functional
from ambient import bounds
from flint import arb

@njit(cache=True)
def hull_value(values,floor,ceiling,mean,degree,res):
    d=len(values)-1
    # Every finite grid sample denotes an entire physical interval.
    begin=max(0,min(d,int(np.floor((floor-1)*res))))
    end=max(0,min(d,int(np.floor((ceiling-1)*res))))
    if begin>end:return 0.
    xv=np.empty(end-begin+2)
    yv=np.empty(len(xv))
    count=0
    for i in range(begin,end+1):
        x=(1+i/res)**degree
        y=values[i]
        while count>=2:
            if (y-yv[count-1])*(xv[count-1]-xv[count-2])>(yv[count-1]-yv[count-2])*(x-xv[count-1]):break
            count-=1
        xv[count]=x;yv[count]=y;count+=1
    # Pick any nonpositive slope suggested by the lower hull. Its intercept
    # will also be verified directly against all cells in the physical range.
    m=min(mean,np.nextafter(ceiling**degree,np.inf))
    if count==1 or m>=xv[count-1]:sl=0.
    else:
        k=0
        while k<count-2 and m>xv[k+1]:k+=1
        sl=min(0.,(yv[k+1]-yv[k])/(xv[k+1]-xv[k]))
    shift=1.e50
    for i in range(begin,end+1):
        x=(1+i/res)**degree
        shift=min(shift,np.nextafter(values[i]-np.nextafter(sl*x,np.inf),-np.inf))
    return max(0.,np.nextafter(shift+np.nextafter(sl*m,-np.inf),-np.inf))


def representative_data():
    return json.loads((DATA/'perfect_shells.json').read_text())


@lru_cache(None)
def eigen_range(det, qstar, rank):
    d=Fraction(det)
    d=arb(d.numerator)/d.denominator
    m=rank
    x=d**(arb(m)/5)
    H=5/arb(qstar)
    def tr(t):
        return m*t.root(m)+(5-m)*(d/t).root(5-m)
    if tr(x)>H:return None
    lo=arb(2)**-16;hi=arb(2)**16
    assert tr(lo)>H and tr(hi)>H
    def root(a,b):
        for _ in range(52):
            y=(a+b)/2
            if tr(y)>H:a=y
            else:b=y
        return a
    a=root(lo,x);b=root(hi,x)
    return bounds(a)[0],bounds(b)[1]


def shell_min(row,table,slot,floor,qstar,which='inverse_shells',den=RD):
    r=1+int(slot>=2)
    det=Fraction(row['det'])
    mirrored=which=='perfect_shells'
    rank=5-r if mirrored else r
    radii=eigen_range(row['det'],qstar,rank)
    if radii is None:return 1.e50
    lower,upper=radii
    det=arb(det.numerator)/det.denominator
    c=1/det if mirrored else arb(1)
    mu=c/arb(qstar)**rank
    lower=bounds(arb(lower)*c)[0];upper=bounds(arb(upper)*c)[1]
    z=0.
    for i,j,count in row[which][r-1]:
        b=arb(i)/j
        l=bounds((b*lower).root(r))[0];h=bounds((b*upper).root(r))[1]
        mean=bounds(mu*b)[1]
        if h<floor or arb(mean)<arb(floor)**r:return 1.e50
        t=hull_value(table,max(l,floor),h,mean,r,den)
        z=np.nextafter(z+np.nextafter(t*count,-np.inf),-np.inf)
    return z


def run(obj,D=64,step=2):
    rows=representative_data()
    src=DATA/('lower_E3_compact_19.json' if obj=='E3' else 'lower_Wilson_19.json')
    base=bounds(Functional(src).lower)[0]
    tables=[np.load(DATA/'successive'/f'ranges_{obj}_base_{s}.npy')[0] for s in range(4)]
    prev=[np.load(DATA/'successive'/f'pairs_{obj}_base_{s}_64_128.npz')['conditional'] for s in range(2)]
    cache={}
    def side(s,P,lower,opp,reflect):
        key=(s,P,lower,opp,reflect)
        if key not in cache:
            a=1+(s>=2)
            floor=max(513/512,bounds(arb(3).sqrt()*arb(lower)/2)[0]) if a==2 else lower
            cache[key]=shell_min(rows[P],tables[s],s,floor,opp,'perfect_shells' if reflect else 'inverse_shells')
        return cache[key]
    # Use both perfect-domain covers; each single representative yields
    # constraints for the lattice in its cone and for the opposite lattice.
    names=list(rows)
    results=[]
    lowidx=69-64 if obj=='E3' else 71-64
    for i in range(lowidx//step*step,34,step):
        for j in range(lowidx//step*step,34,step):
            p=1+i/D;v=1+j/D
            if p*v>2:continue
            pre=[min(w[z:z+step]) for w,z in zip(prev,(i,j))]
            vals={}
            for a in names:
                for b in names:
                    zz=[0.,0.]
                    for s in range(4):
                        by=s%2;ll,rr=(p,v) if by==0 else (v,p)
                        c0=side(s,(a,b)[by],ll,rr,False)
                        c1=side(s,(b,a)[by],ll,ll,True)
                        zz[by]=np.nextafter(zz[by]+max(c0,c1),-np.inf)
                    vals[(a,b)]=np.nextafter(np.nextafter(base+max(zz[0],pre[0]),-np.inf)+max(zz[1],pre[1]),-np.inf)
            results.append([i,j,dict(('/'.join(k),v) for k,v in vals.items())])
    out=dict(obj=obj,step=step,results=results)
    (DATA/f'perfect_bounds_{obj}_{step}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    for p in names:
        print(obj,p,[(r,min(row[2][p+'/'+r] for row in results)) for r in names],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=['E3','Wilson']);p.add_argument('--step',type=int,default=2)
    a=p.parse_args();run(a.obj,step=a.step)
