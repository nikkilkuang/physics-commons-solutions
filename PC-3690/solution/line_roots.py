"""Refine each isolated one-dimensional root by interval Newton with Arb kernels."""
from concurrent.futures import ProcessPoolExecutor
import json, math
from pathlib import Path

import numpy as np
from flint import arb
from certify import PI,X4,X5
from ewald import normalize
from line_sums import components,bound_sums
from lines import DATA,line
from isolate_lines import pair


def direct(comp,error,x,objective):
    v1,v2=arb(0),arb(0)
    for co,wt,scale,es,dual,p in comp:
        e=[arb(z.numerator)/z.denominator for z in es]
        fs=[scale*(arb(x)*a).exp() for a in e]
        ds=[f*a for f,a in zip(fs,e)]
        for c,w in zip(co,wt):
            q=sum(int(k)*f for k,f in zip(c,fs))
            dq=sum(int(k)*d for k,d in zip(c,ds))*int(w)
            if p==2:
                y=2*PI*q.sqrt()
                ex=(-y).exp()
                b=ex
                if dual:b+=5*ex/y*(1+3/y+6/y**2+6/y**3)
                v2-=b*dq/q**arb('1.5')
            else:
                y=PI*q;ex=(-y).exp();j1=ex/y
                j15=(ex+(PI/y).sqrt()*y.sqrt().erfc()/2)/y
                j2=(ex+j1)/y;j25=(ex+arb('1.5')*j15)/y
                v1-=PI*dq*(j1 if dual else (ex+arb('2.5')*j25)/y)
                v2-=PI*dq*((j25-j2/4) if dual else (j2-j25/4))
    e3=v2/(X4*X5)
    val=e3 if objective==0 else arb(5).zeta()*(v1/X5+PI*e3/15)
    return val+arb(0,float(error[objective,0]))


def run(index):
    row=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==1][index]
    roots=json.loads((DATA/'lines'/f'line_{index:02d}.json').read_text())
    data=line(row);info=bound_sums(data)
    out=[]
    for o,n in enumerate(['E3','Wilson']):
        for idx,rt in enumerate(roots['objectives'][n]['roots']):
            low,high=rt['interval']
            comp,err=components(data,info,low,high,18,8)
            hes=arb(rt['second'][0]).union(arb(rt['second'][1]))
            for _ in range(4):
                mid=(low+high)/2
                val=direct(comp,err,mid,o)
                l,r=pair(arb(mid)-val/hes)
                low,high=max(low,l),min(high,r)
                assert low<=high
                if high-low<2e-11:break
            k,a,b,_,_=data
            x=(low+high)/2
            h=normalize(np.array(a,float)*math.exp(-2*(5-k)*x/5)+np.array(b,float)*math.exp(2*k*x/5))
            out.append(dict(id=row['id'],index=idx,objective=n,interval=[low,high],H=h.tolist(),line_hessian=rt['second']))
    path=DATA/'lines'/f'roots_{index:02d}.json'
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    return index,max(r['interval'][1]-r['interval'][0] for r in out)


if __name__=='__main__':
    with ProcessPoolExecutor(7) as pool:
        for z in pool.map(run,range(22)):
            print(z,flush=True)
