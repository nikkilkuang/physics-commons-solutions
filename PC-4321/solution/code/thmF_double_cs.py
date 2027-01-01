#!/usr/bin/env python3
"""Type I horizons, second reflection (part F.4): values of h at which a CS mode with odd l AND a CS mode with even l (or a CS0 mode, l=0) both have integer order.
usage: thmF_double_cs.py LAMBDA2 NMAX LMAX     (LAMBDA2 = lambda^2 as a fraction, e.g. 1, 1/4, 0)
q(y)=K^2-2K(y^2+mu y+2-H/2)+(y^2-H)(y^2+2mu y), H=h^2, K=(2-H/2)l(l+1), mu=2 lambda/sqrt3; (CS): q(hn)=0 or q(-h(n+1))=0; (CS0): hn=-2mu or h(n+1)=2mu.  Range 4/3<h^2<4, both signs of h."""
import sys
from fractions import Fraction
from flint import arb_poly, acb_poly, arb, acb, ctx, fmpq, fmpz_poly, fmpq_poly
ctx.prec=200
l2=Fraction(sys.argv[1]); NM,LM=int(sys.argv[2]),int(sys.argv[3]); mu=2*(arb(l2.numerator)/l2.denominator/3).sqrt()
def roots(n,l,sgn):
    """real h with q(y)=0, y=h n (sgn=1) or y=-h(n+1) (sgn=-1)"""
    P=arb_poly; c=P([n if sgn==1 else -(n+1)]); L=P([l*(l+1)]); h=P([0,1]); H=h*h; T=P([2])-P([arb(1)/2])*H; K=T*L; y=c*h; q=K*K-P([2])*K*(y*y+P([mu])*y+T)+(y*y-H)*(y*y+P([2*mu])*y)
    c0=q.coeffs(); 
    while c0 and c0[0].contains(0): c0=c0[1:]                      # factor h^k
    out=[]
    for z in acb_poly(c0).roots(tol=arb("1e-45")):
        x=z.real
        if z.imag.contains(0) and float(abs(z.imag).upper())<1e-30 and 4/3<float(x)**2<4: out.append(x)
    return out
R={0:[],1:[]}
for l in range(1,LM+1):
    for n in range(1,NM+1):
        for s in (1,-1): R[l%2]+=[(float(x),x,'n=%d,l=%d,%s'%(n,l,'q(hn)' if s==1 else 'q(-h(n+1))')) for x in roots(n,l,s)]
if l2!=0:
    for n in range(1,NM+1):
        for x,t in ((-2*mu/n,'CS0 hn=-2mu'),(2*mu/(n+1),'CS0 h(n+1)=2mu')):
            if 4/3<float(x)**2<4: R[0].append((float(x),x,'n=%d,%s'%(n,t)))
ev=sorted(R[0],key=lambda t:t[0]); od=sorted(R[1],key=lambda t:t[0]); import bisect; keys=[t[0] for t in ev]; hit={}; gap=1.0
for x0,x,t in od:
    i=bisect.bisect_left(keys,x0-1e-9)
    for j in range(max(0,i-1),len(ev)):
        if ev[j][0]>x0+1e-9: gap=min(gap,abs(ev[j][0]-x0)); break
        if ev[j][1].overlaps(x): hit.setdefault(round(x0,12),[]).append((t,ev[j][2]))
        else: gap=min(gap,abs(float(ev[j][1]-x)))
print('lambda^2=%s, n<=%d, l<=%d: %d values of h with odd l, %d with even l (l=0 included); common values: %d; smallest non-zero distance seen %.1e'%(l2,NM,LM,len(od),len(ev),len(hit),gap))
for k in sorted(hit)[:8]: print('   h=%.10f, H=%.10f:'%(k,k*k),hit[k][:3])
