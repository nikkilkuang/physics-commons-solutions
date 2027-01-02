"""Direct ternary Dirichlet sums, an integer chamber grid, and physical shear gradients."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import ceil, gcd, isqrt
import json

import numpy as np
import sympy as sp
from flint import arb, ctx
from scipy.special import gamma, kv, zeta

from d4_local_fourier import OUT
from lines import lll
from ambient import bounds
from optimize import value_grad


def ball(x):
    q=Q(x)
    return arb(q.numerator)/q.denominator


def intersection(f):
    generators=sp.eye(4)
    generators[:,0]=sp.ones(4,1)/2
    v=sp.Matrix(f)
    row=list(map(int,v.T*generators))
    trans=sp.eye(4)
    for i in range(1,4):
        if row[i]==0:continue
        s,t,g=sp.gcdex(row[0],row[i])
        col,other=trans[:,0],trans[:,i]
        trans[:,0]=s*col+t*other
        trans[:,i]=(row[0]*other-row[i]*col)/g
        row[0],row[i]=int(g),0
    assert row[0]>0 and abs(trans.det())==1 and all(x.is_Integer for x in trans)
    basis=generators*trans[:,1:]
    assert v.T*basis==sp.zeros(1,3)
    gram=lll(basis.T*basis)
    assert 4*row[0]**2*gram.det()==v.dot(v)
    return gram,row[0]


def primitive_sum(gram, radius, k):
    den=int(sp.ilcm(1,*[sp.denom(x) for x in gram]))
    z=np.array(den*gram,np.int64)
    inv=gram.inv()
    H=[isqrt(int(sp.floor(radius**2*inv[i,i]))) for i in range(3)]
    assert 9*max(H)**2*max(abs(int(j)) for j in z.flat)<2**60
    assert den*radius**2<2**27
    s=np.arange(-H[1],H[1]+1,dtype=np.int64)[:,None]
    t=np.arange(-H[2],H[2]+1,dtype=np.int64)[None,:]
    b=z[1,1]*s*s+2*z[1,2]*s*t+z[2,2]*t*t
    u=2*(z[0,1]*s+z[0,2]*t)
    g=np.gcd(s,t)
    counts=np.zeros(den*radius**2+1,np.int64)
    for n in range(0,H[0]+1):
        ok=np.gcd(n,g)==1
        if n==0:ok &= ((s>0)|((s==0)&(t>0)))
        vals=(b+u*n+z[0,0]*n*n)[ok]
        vals=vals[vals<=den*radius**2]
        assert not len(vals) or min(vals)>0
        counts+=np.bincount(vals,minlength=len(counts))
    low=sum((arb(int(counts[h])*den**2)/int(h)**2 for h in np.flatnonzero(counts)),arb(0))
    ell=arb(1) if k==1 else arb(3).sqrt()/2
    d=1/(radius*ell)
    # Layer-cake beyond radius, using an envelope for total unoriented lines.
    err=4*d/radius**2+12*d**2+16*d/ell**2
    return low.lower().union((low+err).upper())


def direct_coeffs(radius=36):
    table={}
    for f in combinations_with_replacement(range(8),4):
        n=sum(v*v for v in f)
        if not(0<n<=49) or sum(f)%2:continue
        g,c=intersection(f)
        s=[]
        for k in (1,2):
            norm=g if k==1 else lll(g.adjugate())
            mul=sum((arb(1)/d**(k+1) for d in range(1,c+1) if c%d==0),arb(0))
            s.append(list(map(float,bounds(mul*primitive_sum(norm,radius,k)))))
        table[','.join(map(str,f))]=s
    return table


def coefficients(table, p, a,b):
    reference=arb(2).sqrt()
    num=arb(p)/2
    beta0=4*arb.pi()/ball(b)**(arb(5)/2)
    beta1=4*arb.pi()/ball(a)**(arb(5)/2)
    # Use direct Arb K at each endpoint. Its integral shows it decreases.
    def signed(f,side):
        return arb(table[','.join(map(str,f))][p-2][side])
    root=(0,0,1,1)
    den=[signed(root,0)*(beta1*reference).bessel_k(num),
         signed(root,1)*(beta0*reference).bessel_k(num)]
    v={}
    for k in table:
        f=tuple(map(int,k.split(',')))
        R=arb(sum(i*i for i in f)).sqrt()
        scale=(R/reference)**num
        if f==root:pair=[arb(1)]*2
        else:
            pair=[scale*signed(f,0)*(beta1*R).bessel_k(num)/den[1],
                  scale*signed(f,1)*(beta0*R).bessel_k(num)/den[0]]
        v[f]=pair
    return v


def ceil_hi(x):
    return int(x.upper().ceil().unique_fmpz())


UNIT=2**22


def cos_ranges(N):
    cs=[]
    for i in range(N+1):
        c=UNIT*(arb.pi()*i/N).cos()
        cs.append((-ceil_hi(-c),ceil_hi(c)))
    base=[(cs[i+1][0],cs[i][1]) for i in range(N)]
    second=[(-UNIT+2*(0 if a*b<=0 else min(a*a,b*b))//UNIT,
             -UNIT+(2*max(a*a,b*b)+UNIT-1)//UNIT) for a,b in base]
    return base,second


def cells(N):
    base,second=cos_ranges(N)
    ix=np.array([(i,j,k,l) for i in range(N) for j in range(i,N)
                 for k in range(j,N) for l in range(k,N) if i+j+k<=l+1],dtype=np.int64)
    c1=np.array(base)[ix]
    c2=np.array(second)[ix]
    return c1,c2


def mul_intervals(x,y):
    assert int(np.max(abs(x)))*int(np.max(abs(y)))<2**60
    prod=np.array([x[:,i]*y[:,j] for i in (0,1) for j in (0,1)])
    return np.stack([prod.min(axis=0)//UNIT,-((-prod.max(axis=0))//UNIT)],axis=-1)


def verify(p,table,N=24,steps=32):
    base,second=cells(N)
    n=len(base)
    shell={}
    counts={}
    R=7
    for m in product(range(-R,R+1),repeat=3):
        for h in range(1,R+1):
            f=tuple(sorted((*map(abs,m),h)))
            r=sum(i*i for i in f)
            if r>49 or sum(f)%2:continue
            counts[f]=counts.get(f,0)+h*h
            if r>6:continue
            term=np.full((n,2),UNIT*h,np.int64) if h==1 else 4*base[:,3,:].copy()
            assert h in (1,2)
            for j,c in enumerate(m):
                if c:term=mul_intervals(term,(base if abs(c)==1 else second)[:,j,:])
            shell[f]=shell.get(f,0)+term
    root=(0,0,1,1)
    first=np.maximum(shell[root][:,0],2*UNIT)
    ans=[]
    def as_q(s):return Q(s,100*steps)
    for j in range(steps):
        lo=as_q(146*steps+17*j)
        hi=as_q(146*steps+17*(j+1))
        v=coefficients(table,p,lo,hi)
        loss=sum((v[f][1]*n for f,n in counts.items() if sum(i*i for i in f)>6),arb(0))
        # Sum an independent packing envelope in shells of integer squared length
        # through radius 16. Use the elementary Bessel bound for the remaining radii.
        beta=4*arb.pi()/ball(hi)**(arb(5)/2);r0=arb(2).sqrt()
        S=arb(64) if p==2 else arb(1024)/9
        C=arb(table['0,0,1,1'][p-2][0])
        def weight(r,t):
            return (S/C*t**2*(t/r0)**(arb(p-1)/2)*(1+1/(beta*r))*(-beta*(r-r0)).exp()).upper()
        for u,c in tail_counts().items():
            r=arb(u).sqrt()
            loss+=c*weight(r,r)
        t=arb(17)
        ratio=(-beta).exp()*(arb(18)/17)**7
        loss+=(35**4)*weight(arb(16),t)/(2*(1-ratio))
        low=first*UNIT-ceil_hi(loss*UNIT**2)
        for f,vals in shell.items():
            if f==root:continue
            c=vals[:,0]
            high=ceil_hi(v[f][1]*UNIT);floor=-ceil_hi(-v[f][0]*UNIT)
            assert int(np.max(abs(low)))+int(np.max(abs(c)))*max(abs(high),abs(floor))<2**61
            low+=np.where(c<0,c*high,c*floor)
        floor=int(low.min())
        if floor<=0:raise ValueError((p,j,floor/UNIT**2))
        ans.append(floor)
    return dict(rank=p,angle_cells=n,scale_cells=steps,scale_lower='1.46',scale_upper='1.63',
                grid=N,unit=UNIT**2,min_integer=min(ans),lower=min(ans)/UNIT**2)


@lru_cache(None)
def tail_counts():
    # Number of unoriented integer frequencies with nonzero fourth coordinate.
    v={}
    for a,b,c in product(range(-16,17),repeat=3):
        t=a*a+b*b+c*c
        for h in range(1,17):
            q=t+h*h
            if 49<q<=256 and (a+b+c+h)%2==0:v[q]=v.get(q,0)+1
    return v


def gradients():
    doc=json.loads((OUT/'shells_7.json').read_text())
    shifts=[(.13,.03,.09,.31),(.01,.07,.18,.42),(.06,.11,.14,.375)]
    basis=np.eye(5);basis[:4,3]=.5
    details=[]
    for p in (2,3):
        for a,x in zip([1.46875,1.546875,1.625],shifts):
            k=p-1;d=5-p;h=2/a**2
            N=np.eye(5);N[:4,4]=x
            T=N@basis
            M=np.diag([a]*4+[h*h])
            G=T.T@M@T
            H=G if p==3 else np.linalg.inv(G)
            v,grad=value_grad(H,'E3',5.5,14.)
            if p==2:grad=-H@grad@H
            derivative=2*(M@T@grad@basis.T)[:4,4]
            phase=np.array(x)*2*np.pi
            prediction=np.zeros(4)
            coeff={tuple(z['v']):sum(z['coefficient'][p-2])/2 for z in doc['rows']}
            for f in product(range(-7,8),repeat=4):
                n=sum(t*t for t in f)
                if n==0 or n>49 or sum(f)%2:continue
                r=np.sqrt(n)
                b=2*np.pi*h/np.sqrt(a)
                s=coeff[tuple(sorted(map(abs,f)))]
                C=4*np.pi**2.5/gamma(2.5)/zeta(5)*a**(-(5*k+d)/2)
                C*=s*(r/(np.sqrt(a)*h))**(p/2)*kv(p/2,b*r)
                prediction-=2*np.pi*C*np.array(f)*np.sin(np.dot(f,phase))
            diff=float(np.max(abs(derivative-prediction)))
            assert diff<.0001,(p,a,derivative,prediction)
            details.append(dict(p=p,a=a,x=x,ewald=derivative.tolist(),
                                thin_fourier=prediction.tolist(),difference=diff))
    return details


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--direct',type=int,default=36)
    ap.add_argument('--grid',type=int,default=24)
    ap.add_argument('--steps',type=int,default=32)
    ap.add_argument('--gradients',action='store_true')
    opt=ap.parse_args();ctx.prec=120
    if opt.gradients:
        out=gradients()
        print([(z['p'],z['difference']) for z in out])
        (OUT/'ewald_gradients.json').write_text(json.dumps(out,indent=2)+'\n')
    else:
        file=OUT/f'direct_{opt.direct}.json'
        if file.exists():v=json.loads(file.read_text())
        else:
            v=direct_coeffs(opt.direct)
            file.write_text(json.dumps(v)+'\n')
        values=[verify(p,v,opt.grid,opt.steps) for p in (2,3)]
        print(values)
        (OUT/f'check_{opt.direct}_{opt.grid}_{opt.steps}.json').write_text(json.dumps(values,indent=2)+'\n')
