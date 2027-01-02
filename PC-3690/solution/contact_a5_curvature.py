"""Bound a transported negative third-weight Hessian direction near A5 and its dual."""
from argparse import ArgumentParser
from functools import reduce
from math import gcd
import json

from flint import arb, ctx
import numpy as np

from ambient import am, bounds
from box_charges import enumerate_box
from certify import directions, J, lattices, PI, shells, tails, X4, X5
from contact_local_domain import OUT
from ewald import compound
from tail_bounds import split_upper


def grams():
    S = directions(6)[1]
    assert S**3 == 4*S and (S*S).trace()==8
    out = []
    for tag in ('A5','A5dual'):
        b = lattices()[tag]
        raw = [b.T*m*b for m in (S,S*S)]
        c = b.T*b
        common = reduce(gcd,(abs(int(x)) for z in [c,*raw] for x in z))
        out.append((c/common,[q/common for q in raw]))
    return out


def radial(rank, kind, q, direct=False):
    x = PI*q if rank==1 else 2*PI*q.sqrt()
    if direct:
        v = [x.gamma_upper(arb(kind)+j)/x**(arb(kind)+j) for j in range(4)]
    else:
        v = J(kind,x)
    if rank==1:
        return [PI**j*v[j] for j in range(1,len(v))]
    b = v[0]+x*v[1]
    values = [b/q**arb('1.5'),(3*b+x*x*v[2])/(2*q**arb('2.5'))]
    if direct:
        values.append((15*b+6*x*x*v[2]+x**3*v[3])/(4*q**arb('3.5')))
    return values


def terms(rank,dual):
    if rank==2:
        return [(4 if dual else -1,1)]
    return [(1,-.25 if dual else 1),(1.5,1 if dual else -.25)]


def primary(den,bank):
    rho=1+arb(1)/den
    total=[arb(0),arb(0)]
    sizes=[]
    for side,(scale,ell,vec,planes) in enumerate(bank):
        sizes.append([])
        for rank,arr in enumerate((vec,planes),1):
            sizes[-1].append(int(arr[:,0].sum())//6)
            delta=rho**rank-1
            for norm in np.flatnonzero(arr[:,0]):
                count,first,second=map(int,arr[norm]);w=arb(count)/6
                c=scale**rank;q=c*int(norm)
                # The original integral generator is twice the transported one.
                b=arb(first)*c*c/24;d=arb(second)*c/24
                e=delta*q
                first_error=2*e*(w*b).sqrt()+w*e*e
                bracket1=arb(0).union(b+first_error).intersection(b+arb(0,first_error.upper()))
                bracket2=arb(0).union(d+w*e).intersection(d+arb(0,(w*e).upper()))
                for orient in (0,1):
                    for k,s in terms(rank,side^orient):
                        low=radial(rank,k,q*rho**rank);high=radial(rank,k,q/rho**rank)
                        total[orient]+=s*(low[1].union(high[1])*bracket1-low[0].union(high[0])*bracket2)
        # Center cutoffs 19 and 9 ensure these two physical cutoffs throughout the neighborhood.
        assert rho*18<19 and rho*arb('8.5')<9
        v,p=tails(ell/rho.sqrt(),18,8.5)
        for o in (0,1):total[o]+=arb(0,(2*(5*v[1]/4+p[1])).upper())
    return dict(rho=f'{den+1}/{den}',curvature=[bounds(t/(X4*X5)) for t in total],counts=sizes)


def counts(c):
    scale=1/arb(int(c.det())).root(5)
    u,parts=enumerate_box(am(c)*scale,16,7.75)
    g=np.array(u.T*c*u,np.int64)
    out=[]
    for r,(z,w) in enumerate(parts,1):
        m=g if r==1 else compound(g)
        assert z.shape[1]**2*int(abs(z).max())**2*int(abs(m).max())<2**61
        n=np.sum((z@m)*z,axis=1)
        assert int(w.max())*len(w)<2**50 and int(n.min())>0
        shell=np.bincount(n,weights=w).astype(np.int64)
        assert int(shell.sum())==int(w.sum())
        out.append([(int(i),int(shell[i])) for i in np.flatnonzero(shell)])
    return scale,out


def secondary(den,bank):
    rho=1+arb(1)/den
    changes=[arb(0),arb(0)];power=[arb(0),arb(0)]
    for side,(scale,slots) in enumerate(bank):
        for rank,tab in enumerate(slots,1):
            b=rank*rho.log()
            for n,count in tab:
                q=int(n)*scale**rank
                bottom=q/rho**rank;top=q*rho**rank
                power[rank-1]+=count/bottom**3
                for orient in (0,1):
                    for k,s in terms(rank,side^orient):
                        f1,f2,f3=radial(rank,k,bottom,True)
                        changes[orient]+=count*abs(s)*b*top*(f1+3*top*f2+top**2*f3)
    assert 15*rho<16 and arb('7.5')*rho<arb('7.75')
    v,p=split_upper(*power,15,7.5)
    # Two tails, each for a direction of squared Frobenius norm 2.
    err=4*(5*(PI*16+1)*v/2+50*p)
    cert=json.loads((OUT.parents[1]/'certificates.json').read_text())['forms']
    upper=[bounds(2*arb(cert[tag]['E3'][2])+(ch+err)/(X4*X5))[1]
           for tag,ch in zip(('A5','A5dual'),changes,strict=True)]
    return dict(rho=f'{den+1}/{den}',upper=upper,loss=[bounds(x/(X4*X5))[1] for x in changes],
                tails=bounds(err/(X4*X5))[1],counts=[[sum(w for _,w in t) for t in slots] for _,slots in bank])


def main(method):
    ctx.prec=160
    if method=='gauss':
        bank=[shells(c,ds,19,9) for c,ds in grams()]
        fn=primary
    else:
        bank=[counts(c) for c,ds in grams()];fn=secondary
    rows=[]
    for den in (256,512,1024,2048,4096):
        r=fn(den,bank);rows.append(r);print(method,den,r,flush=True)
        upper = r['upper'] if method=='plucker' else [v[1] for v in r['curvature']]
        if max(upper)<0:break
    (OUT/f'a5_negative_{method}.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('method',choices=('gauss','plucker'));main(p.parse_args().method)
