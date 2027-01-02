"""Separate numerical reconstruction of the conditional inequalities at test points."""
import json
from fractions import Fraction as F
import numpy as np

from spectral_bound import DATA,rel


def run():
    saved=json.loads((DATA/'stable_sublevels.json').read_text())
    rng=np.random.default_rng(513)
    result={}
    for obj,cert in saved.items():
        s=cert['new_vector_slot']
        fp=json.loads((DATA/'stable_functionals'/f'{obj}.json').read_text())
        coeff=np.array([float(F(t)) for t in fp['coefficients']])
        n=fp['degree']
        B=float(cert['vector']['base'].split()[0].strip('['))
        vmin=1e30
        for l,r,bound in cert['vector']['cells']:
            for t in np.linspace(l,r,15):
                q=t*np.arange(1,4)**2
                a,f,_=rel((n,n),q,s,obj)
                value=B+np.exp(-np.pi*q)@(f-a@coeff)
                assert value>bound-5e-11
                vmin=min(vmin,value)
        path=DATA/('lower_Wilson_19.json' if obj=='Wilson' else 'lower_E3_compact_19.json')
        raw=json.loads(path.read_text())
        n=raw['degree'];c=np.array([float(F(t)) for t in raw['coefficients']])
        base=float(raw['lower'].split()[0].strip('['));heights=[]
        for d in cert['binary']:
            s=d['rank_two_in'];box=(1.,d['amax'],0.,.5)
            count=0;minimal=1e30
            for code,low in d['leaves']:
                a,b,t,u=box
                for j,flag in enumerate(code):
                    if j%2==0:
                        mid=(a+b)/2
                        if flag=='0':b=mid
                        else:a=mid
                    else:
                        mid=(t+u)/2
                        if flag=='0':u=mid
                        else:t=mid
                for h,w in zip(rng.uniform(a,b,20),rng.uniform(t,u,20)):
                    A=513/512
                    v=A*A/h+h*w*w
                    if v<h:continue
                    assert low!='order'
                    lens=np.array([h,v,h+v-2*h*w])
                    ac,fc,_=rel((n,n),lens,s,obj)
                    dual=np.array([A**(2/3)*4/3])
                    bc,gc,_=rel((n,n),dual,1-s,obj)
                    z=base+np.exp(-np.pi*lens)@(fc-ac@c)+np.exp(-np.pi*dual)@(gc-bc@c)
                    assert z>low-5e-11
                    count+=1;minimal=min(minimal,z)
            heights.append([count,minimal])
        result[obj]=dict(vector_sample_min=vmin,binary=heights)
    return result


if __name__=='__main__':
    x=run();print(x)
    (DATA/'stability_crosscheck.json').write_text(json.dumps(x,indent=2)+'\n')
