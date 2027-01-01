from flint import arb,ctx
for pr in (2000,12000):
    ctx.prec=pr; al=arb(5)/2; kap=[arb(1),al]; pn=arb(1)/2; first=None; mn=9e9
    for n in range(1,6000):
        k=kap[n-1]; low=(n+arb(1)/2)*pn/2-arb(1)/100*abs(k); r=low/arb(n)**(arb(5)/4)
        if not bool(r>arb(248)/1000) and first is None: first=(n,str(r),str(k)[:40])
        mn=min(mn,float(r.mid())) if n>0 else mn
        pn=pn*(n+arb(1)/2)/n
        kap.append(((2*n+al)*kap[n]-(n+al)*kap[n-1])/(n+1))
    print("prec",pr,"first n not certified:",first," min of ((n+1/2)p_n/2-delta|kappa_n|)/n^{5/4} over certified range:",mn)
