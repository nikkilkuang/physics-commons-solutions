"""Independent series coefficients and interval replay for midpoint transport."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb,factorial,floor
import argparse
import json

from flint import arb,arb_poly,ctx

from ambient import bounds
from audit_hessian_displacement import analytic,ar,raw_heat,sg
from reflection_quartic import FOLDER


def generalized(a,h):
    result=Q(1)
    for i in range(h):result*=Q(a-i,i+1)
    return result


def add(out,key,value):
    out[key]=out.get(key,arb(0))+value


@lru_cache(None)
def coefficient(p,j,h,t):
    # [z^h] (1+z)^((j+1-p)/p) ((1+z)^(1/p)-1)^t times h!(-1)^t/t!
    return Q((-1)**t*factorial(h),factorial(t))*sum(Q((-1)**(t-i)*comb(t,i))*
              generalized(Q(j+1-p+i,p),h) for i in range(t+1))


def square_derivative(terms,p,h):
    result={}
    for (kind,j),mult in terms.items():
        for t in range(h+1):
            c=coefficient(p,j if kind=='x' else 0,h,t)
            if not c:continue
            c=mult*ar(c)
            if kind=='x':add(result,('x',j+t),c);continue
            # x^t S_(j+t) from x S_(b+1)=1+b S_b.
            for v in range(t-1,-1,-1):
                add(result,('x',v),c)
                c*=ar(Q(j)+v)
            add(result,('S',j),c)
    return result


@lru_cache(None)
def partitions(k):
    if k==0:return [(0,0,Q(1))]
    out=[]
    for orders in product(*(range(k//i+1) for i in range(1,k+1))):
        if sum((i+1)*n for i,n in enumerate(orders))!=k:continue
        h=sum(orders);odd=sum(orders[::2]);assert odd%2==0
        c=Q(factorial(k),2**(k//2))
        for i,n in enumerate(orders,1):c/=factorial(n)*factorial(i)**n
        out.append((h,odd//2,c))
    return out


def angular(n,i,d,k,h):
    # Bernstein control h for ((i+t)/n)^k by power expansion on [0,1].
    return sum(Q(comb(k,t)*i**(k-t)*comb(h,t),n**k*comb(d,t)) for t in range(min(k,h)+1))


def rebuild(z):
    obj=z['objective'];C,physical=analytic(obj);c=[Q(str(q)) for q in z['coeff']]
    labels=[(h,j,f) for h,degree in ((0,z['degree']),(2,z['second']),(4,z['fourth']))
            for j in range(degree+1) for f in (0,1)]
    if z['ceiling'] is not None:labels.append((-1,0,0))
    assert len(labels)==len(c)
    bound=arb(0)
    for (h,j,f),w in zip(labels,c):
        if h==0 and j%2:bound+=ar(w)*(1 if f==0 else arb.pi()*(3+2*j)/18-ar(Q(5,6)))
        if h==-1:
            assert w>=0
            bound+=ar(w)*(ar(z['ceiling'])-C)
    result=[]
    for s in range(4):
        p=1+s//2
        pol={}
        for (h,j,f),w in [((4,0,-1),Q(1)),*zip(labels,c)]:
            if w==0:continue
            target=f==-1 or h==-1
            terms=physical[s] if target else raw_heat(s,j,f)
            a=ar(w if h==-1 else -w)
            for power,ratio,m in partitions(max(h,0)):
                col=pol.setdefault((power,ratio),{})
                for key,value in square_derivative(terms,p,power).items():add(col,key,a*ar(m)*value)
        n,m=z['sigma'],z['ratio'];cs=set()
        for i,j,k,l in product(range(n),range(m),range(5),range(3)):
            cs.add(tuple(angular(n,i,4,r,k)*angular(m,j,2,v,l) for r,v in sorted(pol)))
        rows=[]
        for cvals in sorted(cs):
            row={}
            for v,idx in zip(cvals,sorted(pol)):
                for key,x in pol[idx].items():add(row,key,ar(v)*x)
            P=arb_poly([row.get(('x',d),arb(0)) for d in range(1+max(k for t,k in row if t=='x'))])
            S={j:v for (k,j),v in row.items() if k=='S' and not v.is_zero()}
            rows.append((P,S))
        result.append(rows)
    return bound,result


def count(x,plane):
    u=x/(arb.pi()*(2 if plane else 1))
    if plane:return (1+2*(4*u/3).sqrt())**5*(1+2*(u*u+u/3).sqrt())**5
    return (1+2*u.sqrt())**5


def finite_count(x,plane):
    if not plane:return count(x,False)
    # Count differences modulo an integer: inside a closed radius R with
    # separation 1 every residue class mod k is injective if k>2R.
    y=x/(2*arb.pi());a=(2*y/arb(3).sqrt()).sqrt()
    b=int((2*a).upper().floor().unique_fmpz())+1
    h=int(a.upper().floor().unique_fmpz());raw=0
    for k in range(1,h+1):
        # Index k in the saturated first line. Count projected vectors up to sign.
        c=int((2*y/k).upper().floor().unique_fmpz())+1
        raw=max(raw,k*(c**4-1)//2+int((k*(c**4-1))%2!=0))
    return arb((b**5//2)*raw)


def check(z):
    ctx.prec=196
    total,slots=rebuild(z);records=[];T=73
    for s,rows in enumerate(slots):
        p=1+s//2;left=bounds(p*arb.pi()*ar(z['area'] if s>=2 else z['q']))[0]
        assert Q(z['q'])>=1 and Q(z['area'])>=1
        losses={};nodes=0;tail=arb(0)
        for P,S in rows:
            second=P.derivative().derivative()
            # Bound the entire absolute tail without positivity assumptions.
            v=arb(T+1)
            mass=sum((abs(w)*v**j for j,w in enumerate(P)),arb(0))
            mass+=sum((abs(w)*sg(j,T) for j,w in S.items()),arb(0))
            ratio=(-arb(1)).exp()*(1+1/v)**(8+max(0,len(P)-1))
            assert ratio<1
            tail+=(((-arb(T)).exp()*count(v,p==2)*mass)/(1-ratio)).upper()
            for k in range(2*floor(left),2*T):
                l=max(left,k/2);h=(k+1)/2
                if h<=l:continue
                stack=[(l,h)]
                while stack:
                    l,h=stack.pop();a,b=arb(l),arb(h)
                    mj=(l+h)/2;mid=arb(mj);half=max((mid-a).upper(),(b-mid).upper())
                    # Direct midpoint, first derivative displacement, and a
                    # second derivative allowance on the full closed interval.
                    val=P(mid);first=P.derivative()(mid)
                    v=second(arb_poly([mid,half]));sd=sum((abs(x) for x in v),arb(0))
                    for j,w in S.items():
                        g=sg(j,mj);val+=w*g;first+=w*(g-sg(j+1,mj))
                        sd+=abs(w)*(sg(j+2,l)-2*sg(j+1,l)+sg(j,l))
                    low=val-abs(first)*half-sd*half**2/2
                    if low>0:nodes+=1;continue
                    if h-l<=1/256:
                        losses[k]=min(losses.get(k,0.),bounds(low)[0]);nodes+=1;continue
                    m=(l+h)/2;stack.extend([(l,m),(m,h)])
        error=sum(((-arb(v))*(-arb(k)/2).exp()*finite_count(arb(k+1)/2,p==2) for k,v in losses.items()),arb(0))
        total+=error+tail
        records.append(dict(controls=len(rows),radial=nodes,adverse=len(losses),finite=bounds(error)[1],tail=bounds(tail)[1]))
    return dict(objective=z['objective'],upper=bounds(total)[1],slots=records)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('tag');a=p.parse_args()
    z=check(json.loads((FOLDER/(a.tag+'.json')).read_text()))
    (FOLDER/(a.tag+'_audit.json')).write_text(json.dumps(z,indent=2)+'\n');print(z,flush=True)
