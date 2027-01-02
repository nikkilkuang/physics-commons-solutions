"""Minkowski diagonal bounds implied by the two local-minimum systole certificates."""
from flint import arb,ctx

ctx.prec=160
gamma=[arb(1),arb(1),(arb(4)/3).sqrt(),arb(2).root(3),arb(4).root(4),arb(8).root(5)]
for n in (69,71):
    q=arb(n)/64;b=[]
    for k in range(5):
        m=5-k
        c=min((gamma[m]**2/q).upper(),
              (gamma[m]*(gamma[k]/q)**(arb(k)/m)).upper())
        b.append(c+sum(b,arb(0))/4)
    assert max(v.upper() for v in b)<3
    print(n,'/64',*[str(x) for x in b])
