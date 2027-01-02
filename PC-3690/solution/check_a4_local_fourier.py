"""Check A4 frequency masses by two successive one-coordinate Poisson summations."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations,product
from math import gcd
import json

from flint import arb,ctx
import numpy as np
import sympy as sp
from scipy.special import gamma,kv,zeta

from a4_local_fourier import OUT
from ambient import bounds
from lines import ball,lll
from optimize import value_grad


def ceil(v):return int(v.upper().ceil().unique_fmpz())


def section(v):
    P=sp.eye(5)[:,:4]-sp.eye(5)[:,1:];c=list(map(int,sp.Matrix(v).T*P));U=sp.eye(4)
    if all(n==0 for n in c):raise ValueError('constant frequency')
    for j in range(1,4):
        if not c[j]:continue
        d=gcd(c[0],c[j]);a,b,_=sp.gcdex(c[0],c[j]);x=U[:,0];y=U[:,j]
        U[:,0]=a*x+b*y;U[:,j]=-c[j]//d*x+c[0]//d*y;c[0]=d;c[j]=0
    assert abs(U.det())==1 and all(x.is_Integer for x in U)
    T=P*U[:,1:];assert sp.Matrix(v).T*T==sp.zeros(1,3)
    G=T.T*T;norm=5*sum(k*k for k in v)-sum(v)**2
    assert G.det()*c[0]**2==norm
    return G,abs(c[0])


def poisson(g):
    g=lll(g);a=ball(g[0,0]);bvec=g[0,1:]/g[0,0]
    D=g[1:,1:]-g[1:,[0]]*bvec;b=ball(D[0,0]);u=ball(D[0,1]/D[0,0]);cc=ball(D.det()/D[0,0]);pi=arb.pi()
    beta=2*pi*(cc/b).sqrt();J=max(8,ceil(36/beta));pair=arb(0)
    for j in range(1,J+1):
        y=beta*j;dv=sum((arb(1)/n**2 for n in range(1,j+1) if j%n==0),arb(0))
        pair+=dv*y*y.bessel_k(1)*(2*pi*j*u).cos()
    yy=beta*(J+1);ratio=(-beta).exp()*(1+arb(1)/(J+1))
    assert yy>1 and ratio<1
    pair+=arb(0,(6*(1+yy)*(-yy).exp()/(1-ratio)).upper())
    binary=2*arb(3).zeta()/b**(arb(3)/2)+4*(arb(2).zeta()+2*pair)/(b.sqrt()*cc)
    lam=ball(D.det()/D.trace());beta=2*pi*(lam/a).sqrt();J=max(8,ceil(36/beta));corr=arb(0)
    for v1 in range(J+1):
        for v2 in range(1 if v1==0 else -J,J+1):
            t=max(v1,abs(v2));m=sp.Matrix([v1,v2]);Dq=ball((m.T*D*m)[0]);phase=2*pi*ball((bvec*m)[0]);y0=2*pi*(Dq/a).sqrt()
            for k in range(1,J//t+1):
                y=y0*k;corr+=2*(1+y)*(-y).exp()*(k*phase).cos()/Dq**(arb(3)/2)
    j=J+1;ratio=((arb(j+1)/j)**3)*(-beta).exp();assert ratio<1
    e=8/lam**(arb(3)/2)*j*j*(1+beta*j)*(-beta*j).exp()/(1-ratio)
    corr+=arb(0,e.upper());sym=2*arb(4).zeta()/a**2+pi*(binary+2*corr)/(2*a.sqrt())
    return sym/(2*arb(4).zeta())


def masses():
    primary=json.loads((OUT/'shells_5.json').read_text());old={tuple(r['u']):r for r in primary['rows']}
    freq={}
    # Last coordinate zero is a unique Z^4 presentation of each dual vector.
    for a in product(range(-7,8),repeat=4):
        z=(*a,0);n=5*sum(v*v for v in z)-sum(z)**2
        if 0<n<=125:
            v=tuple(sorted(t-min(z) for t in z));freq.setdefault(v,0);freq[v]+=1
    assert set(freq)==set(old)
    out=[];memo={}
    for v,count in sorted(freq.items()):
        assert count==len(set(permutations(v)))
        g,ct=section(v);row=old[v];assert ct==row['content'];vals=[]
        for k in (1,2):
            G=g if k==1 else g.adjugate();G=lll(G);key=tuple(G)
            if key not in memo:memo[key]=poisson(G)
            s=memo[key]*sum((arb(1)/n**(k+1) for n in range(1,ct+1) if ct%n==0),arb(0))
            lo,hi=row['weight'][k-1];assert s.overlaps(arb(lo).union(arb(hi)))
            vals.append(list(map(float,bounds(s))))
        out.append(dict(u=list(v),norm5=row['norm5'],weight=vals,multiplicity=count))
    result=dict(radius=5,rows=out)
    (OUT/'poisson_masses.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(len(out),sum(freq.values()),len(memo),flush=True)


def gradients():
    doc=json.loads((OUT/'poisson_masses.json').read_text());P=np.eye(5)[:,:4]-np.eye(5)[:,[4]]
    raw=P.T@P;g0=np.eye(5);records=[]
    for p in (2,3):
        for q,x in ((1.385,[.12,.17,.22,.21]),(1.412,[.15,.34,.45,.48]),(1.449,[.38,.35,.48,.41])):
            a=q/2;k=p-1;d=5-p;h=1/(np.sqrt(5)*a**2);x=np.array(x);z=P@x
            M=g0.copy();M[:4,:4]=a*raw;M[4,4]=h*h;N=g0.copy();N[:4,4]=x
            G=N.T@M@N;H=G if p==3 else np.linalg.inv(G)
            assert abs(np.linalg.det(H)-1)<2e-12
            _,T=value_grad(H,'E3',6.,15.)
            if p==2:T=-H@T@H
            direct=2*(M@N@T)[:4,4];pred=np.zeros(4)
            for row in doc['rows']:
                freq=np.array(sorted(set(permutations(row['u']))),dtype=float);r=np.sqrt(row['norm5']/5)
                coeff=2*np.pi**2.5/(np.sqrt(5)*gamma(2.5)*zeta(5))*a**(-(5*k+d)/2)
                coeff*=np.mean(row['weight'][p-2])*(r/(np.sqrt(a)*h))**(p/2)*kv(p/2,2*np.pi*h*r/np.sqrt(a))
                pred-=2*np.pi*coeff*((np.sin(2*np.pi*(freq@z)))@(freq@P))
            err=float(max(abs(direct-pred)));assert err<5e-6,(p,q,err,direct,pred)
            records.append(dict(rank=p,q=q,x=x.tolist(),theta_gradient=direct.tolist(),fourier=pred.tolist(),difference=err))
    (OUT/'gradient_checks.json').write_text(json.dumps(records,indent=2)+'\n');print([r['difference'] for r in records],flush=True)


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--gradients',action='store_true');z=ap.parse_args();ctx.prec=152
    if z.gradients:gradients()
    else:masses()
