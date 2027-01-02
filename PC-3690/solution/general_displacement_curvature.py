"""Two directed bounds for curvature on a segment starting at a minimizing lattice."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

from flint import arb, arb_poly, ctx

from ambient import bounds
from audit_hessian_displacement import assemble, sg, verify_tensors
from check_hessian_displacement import adverse_tail
from hessian_displacement import data
from verify_spectral import A


def count(h, slot, second=False):
    r=arb(h)/((1+int(slot>=2))*arb.pi())
    if slot<2:
        if second:
            return ((2*r.sqrt()).upper().floor()+1)**5
        return (1+2*r.sqrt())**5
    if second:
        return (1+2*(4*r/3).sqrt())**5*(1+2*(r*r+r/3).sqrt())**5
    return (1+4*r.sqrt())**5*(1+2*r+2*r.sqrt())**5


def cover(lo,hi,slot,enclose,second):
    stack=[(lo,hi)];loss=arb(0);n=adverse=0
    while stack:
        a,b=stack.pop()
        v=enclose(a,b)
        if v>0:
            n+=1;continue
        mass=(-arb(a)).exp()*count(b,slot,second)*max(arb(0),-v.lower())
        if mass<arb(b-a)/65536 or b-a<1/512:
            n+=1;adverse+=1;loss+=mass.upper();continue
        m=(a+b)/2;stack.extend(((a,m),(m,b)))
    return dict(cells=n,adverse=adverse,loss=bounds(loss)[1])


def first(record):
    right,labels,positive,rows=data(record['objective'],record['degree'],record['derivative'],Fraction(record['ref']),True)
    coeff=[Fraction(str(v)) for v in record['coeff']]
    assert len(labels)==len(coeff) and all(coeff[i]>=0 for i in positive)
    cap=-sum(A(c)*b for c,b in zip(coeff,right));stats=[]
    for s,kind,target,kernels in rows:
        residual=target
        for c,k in zip(coeff,kernels):
            if c:residual=residual.plus(k.scale(-A(c)))
        q=Fraction(record['q'] if s<2 else record['area']);assert q>=1
        lo=bounds(A(q)*(1+s//2)*arb.pi())[0]
        for T in range(36,101,8):
            tail=arb(0) if residual.above(T) else adverse_tail(residual,s,T)
            if tail<arb(1)/65536:break
        z=cover(lo,T,s,residual.range,False);cap+=arb(z['loss'])+tail
        stats.append(dict(slot=s,kind=kind,tail_from=T,tail_loss=bounds(tail)[1],**z))
    return dict(upper=bounds(cap)[1],stats=stats)


def second(record):
    cap,rows=assemble(record);stats=[]
    for s,kind,p,gs in rows:
        def value(t):return p(t)+sum(c*sg(k,t) for k,c in gs.items())
        dx=p.derivative().derivative()
        def chord(a,b):
            m=(a+b)/2;r=arb(b-a)/2;shift=dx(arb_poly([m,1]))
            sup=sum(abs(v)*r**i for i,v in enumerate(shift))
            sup+=sum(abs(c)*(sg(k+2,a)-2*sg(k+1,a)+sg(k,a)) for k,c in gs.items())
            return min(value(a).lower(),value(b).lower())-r*r*sup/2
        def tailbin(t):
            h=arb(t+1)
            mass=sum(abs(v)*h**i for i,v in enumerate(p))+sum(abs(c)*sg(k,t) for k,c in gs.items())
            # Smooth packing count for the tail growth ratio.
            size=count(h,s,True) if s>=2 else (1+2*(h/arb.pi()).sqrt())**5
            return (-arb(t)).exp()*size*mass
        q=Fraction(record['q'] if s<2 else record['area']);assert q>=1
        x=A(q)*arb.pi()*(1+s//2);lo=int((x*2**19).lower().floor().unique_fmpz())/2**19
        for T in range(39,104,8):
            shifted=p(arb_poly([T,1]))
            if shifted[0]+sum(min(arb(0),c.lower())*sg(k,T) for k,c in gs.items())>0 and all(c>=0 for c in list(shifted)[1:]):
                tail=arb(0);break
            ratio=(-arb(1)).exp()*(1+1/arb(T+9))**(8+max(0,len(p)-1))
            if ratio>=1:continue
            tail=sum(tailbin(T+j) for j in range(8))+tailbin(T+8)/(1-ratio)
            if tail<arb(1)/131072:break
        z=cover(lo,T,s,chord,True);cap+=arb(z['loss'])+tail
        stats.append(dict(slot=s,kind=kind,tail_from=T,tail_loss=bounds(tail)[1],**z))
    return dict(upper=bounds(cap)[1],stats=stats,tensor_tests=sum(verify_tensors(p)[1] for p in (1,2)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);a=p.parse_args()
    ctx.prec=180;r=json.loads(a.file.read_text());assert r['regular'] and 'coeff' in r
    out=dict(first=first(r),second=second(r))
    a.file.with_name(a.file.stem+'_paired.json').write_text(json.dumps(out,indent=2)+'\n')
    print(r['objective'],out['first']['upper'],out['second']['upper'],flush=True)
