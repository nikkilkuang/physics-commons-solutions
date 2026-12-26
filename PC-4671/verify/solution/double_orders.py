"""Exact exclusion certificate for the double-horizon three-rod family.

Bounds use only rational arithmetic. The four surviving order pairs pass
to the remaining existence problem; no existence claim is made for them.
"""
from fractions import Fraction as F
from math import gcd


def rows(p,q):
    a=p+q-1
    t=F(-2*a*a,p*q)
    # Linear forms on (g1,g2,rho1,rho2,1), with L_i/(sqrt(3) ell S).
    electric=(F(1,q),F(1,p),0,0,t)
    l1=(0,F(2*a,3*p*p),F(-1,q),F(q-1,p*p),F(2*a,9*p)*t)
    l2=(F(2*a,3*q*q),0,F(p-1,q*q),F(-1,p),F(2*a,9*q)*t)
    eta=F(1) if (p+q)%2 else F(6,7)
    signs=[(1,0),(-1,0),(0,1),(0,-1)]
    signs.extend((u,v) for u in (eta,-eta) for v in (eta,-eta))
    return [tuple(2*y-(1+m)*j-(1+n)*h for y,j,h in zip(electric,l1,l2)) for m,n in signs]


def data(x):
    return x*(x+6),2*x*x+4*x**3/9


def possible(order_rows,lo1,hi1,lo2,hi2):
    g1,r1=data(lo1)
    g2,r2=data(lo2)
    G1,R1=data(hi1)
    G2,R2=data(hi2)
    lower=(g1,g2,r1,r2,1)
    upper=(G1,G2,R1,R2,1)
    return all(sum(c*(b if c>=0 else a) for c,a,b in zip(row,lower,upper))>=0 for row in order_rows)


def certificate(p,q):
    forms=rows(p,q)
    edge=F(99,40)
    stack=[(F(0),edge,F(0),edge,0)]
    visited=depth=0
    while stack:
        x,X,y,Y,level=stack.pop()
        visited+=1
        depth=max(level,depth)
        if not possible(forms,x,X,y,Y):
            continue
        assert level<24,(p,q,x,X,y,Y)
        if level%2==0:
            mid=(x+X)/2
            stack.extend([(x,mid,y,Y,level+1),(mid,X,y,Y,level+1)])
        else:
            mid=(y+Y)/2
            stack.extend([(x,X,y,mid,level+1),(x,X,mid,Y,level+1)])
    return visited,depth


def coarse_test(p,q):
    a=p+q-1
    return 2*(2-F(2*a,9*q))*a*a < (2-F(2*a,3*q))*F(85,4)*p+(F(85,2)+F(175,9))*q


def spherical_resonances():
    import sympy as sp
    from indicial import eigenvalue

    k=sp.symbols("k")
    low=sp.Rational(2,7)
    high=sp.Rational(825141479804,10**12)
    assert (1-high)*28-high>4
    roots={}
    for n in range(1,28):
        for angular in range(1,n+1,2):
            poly=sp.Poly(eigenvalue(n+1,angular*(angular+1),k),k)
            for factor,_ in poly.factor_list()[1]:
                key=factor.monic().as_expr()
                for (a,b),_ in factor.intervals(inf=low,sup=high,eps=sp.Rational(1,10**15)):
                    roots.setdefault((key,a,b),[]).append((n,angular))
    positions=sorted(roots,key=lambda v:v[1])
    assert len(positions)==18
    assert all(a[2]<b[1] for a,b in zip(positions,positions[1:]))
    factor,a,b=positions[-1]
    assert sp.Rational(817901594718,10**12)<a<=b<sp.Rational(817901594719,10**12)
    assert sp.expand(2904*factor)==2904*k**3-10396*k**2+12034*k-4477
    assert roots[positions[-1]]==[(10,9)]
    print("The smaller spherical parameter belongs to 18 isolated odd resonances; largest lies in (0.817901594718, 0.817901594719).")
    print("Isolating intervals (numerator / 10^12), with (radial grade, angular degree):")
    for key,a,b in positions:
        print(f"  [{sp.floor(10**12*a)}, {sp.ceiling(10**12*b)}] {roots[key,a,b]}")


if __name__=="__main__":
    survivors={(1,1),(1,2),(1,3),(2,3)}
    candidates=[(p,q) for q in range(1,34) for p in range(1,q+1) if gcd(p,q)==1 and coarse_test(p,q)]
    assert survivors.issubset(candidates)
    checked=[certificate(p,q) for p,q in candidates if (p,q) not in survivors]
    print(f"Coarse rational bound leaves {len(candidates)} coprime pairs with p <= q <= 33.")
    print(f"Exact rectangle exclusions for {len(checked)} pairs: {sum(v for v,h in checked)} rectangles, maximum bisection depth {max(h for v,h in checked)}.")
    print("Only (1,1), (1,2), (1,3), (2,3) remain up to exchange of axes.")
    spherical_resonances()
