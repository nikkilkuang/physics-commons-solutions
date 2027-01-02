"""Directed scalar support and half-line bounds for a paired physical-matrix certificate."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from flint import arb, arb_poly, ctx
from ambient import bounds
from certify import CFP, PI, X2, X4, X5, XI2DER
from check_axis_functional import combination, ins
from geodesic_verify import normalized_b, tail_sign
from verify_spectral import A


def setup(record):
    n = record['degree'] + 1
    heat = list(map(ins, record['heat']))
    h, k = heat[:n], heat[n:]
    d = record['derivative'] + 1
    deriv = list(map(ins, record['gradient'])) or [F(0)]
    assert len(heat) == 2*n and len(deriv) == 2*d+1
    u, v, tau = deriv[:d] or [F(0)], deriv[d:2*d] or [F(0)], A(deriv[-1])
    cv, cp = ((arb(5).zeta()/X5, arb(5).zeta()*PI/(15*X5*X4))
              if record['objective'] == 'Wilson' else (arb(0), 1/(X5*X4)))
    base = cv*(-arb(1)/5-CFP) + cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
    base += sum((A(q) for j,q in enumerate(h) if j%2), arb(0))
    base -= sum((A(q)*(arb(5)/6-PI/6*(1+arb(2*j)/3)) for j,q in enumerate(k) if j%2), arb(0))
    kernels = [(combination(s,h,k,(cv,cp)),combination(s,u,v,(tau*cv,tau*cp)).dilation(1+s//2)) for s in range(4)]
    return base, kernels


def endpoints(y, p, shi):
    cm = shi/5
    if p == 1:
        z = (4*cm).sqrt()
        slope = z.exp()+(-z).exp()
        return [(y*y-1-cm*y,2*y-cm),(slope*y-2+cm*y,slope+cm)]
    z = (6*cm).sqrt()
    low, high = (-z).exp(), z.exp()
    ch = (shi/2).sqrt().cosh()
    G = lambda x: 2*x.sqrt()*(x-1)
    slope = (ch*G(high)-G(low))/(high-low)
    return [(G(y)-(ch-1)*4/(3*arb(3).sqrt())-2*cm*y, 3*y.sqrt()-1/y.sqrt()-2*cm),
            (G(low)+(slope*(y-low))+2*cm*y, slope+2*cm)]


def shell_check(b, N, p, f, g, coeff, lo, hi, shape, goal, depth, support=None):
    K = 4//p
    c = arb_poly([A(ins(v)) for v in coeff[:K+1]])
    e = arb_poly([A(ins(v)) for v in coeff[K+1:]])
    fp = f.dilation(p)
    gp = g.dilation(p).plus(g.scale(-p))
    def terms(y, deriv, choice):
        t = (b*y).root(p)
        x = PI*p*t
        xl,xh = bounds(x)
        w = N*(-x).exp()/t**(p-1)
        v0 = w*f.range(xl,xh) - c(y-1)
        v1 = w*g.range(xl,xh)/(p*y) - e(y-1)
        if deriv:
            f1 = w*fp.range(xl,xh)/(p*y) - c.derivative()(y-1)
            g1 = w*gp.range(xl,xh)/(p*p*y*y) - e.derivative()(y-1)
        vals=[]
        ends=endpoints(y,p,shape)
        if choice is not None:
            ends=[(m*y+b0,m) if use else old for (use,m,b0),old in zip(choice,ends)]
        for t0,t1 in ends:
            vals.append(f1+t0*g1+t1*v1 if deriv else v0+t0*v1)
        return vals
    stack=[(lo,hi,0)]; least=1.e80; count=0; deep=0
    while stack:
        l,h,k = stack.pop()
        count+=1;deep=max(deep,k)
        y = arb(l).union(arb(h))
        mid = (l+h)*.5
        choice=None
        if support is not None:
            old=endpoints(arb(mid),p,shape);lines=support.local(mid)
            choice=[((1-2*i)*(m*arb(mid)+b0-v[0])>0,m,b0) for i,((m,b0),v) in enumerate(zip(lines,old))]
        b0 = terms(arb(mid),False,choice)
        dp = terms(y,True,choice)
        v = min(bounds(a-abs(v)*max(arb(mid)-arb(l),arb(h)-arb(mid)))[0] for a,v in zip(b0,dp))
        if v >= goal or k >= depth:
            least=min(least,v)
        else:
            stack.extend([(mid,h,k+1),(l,mid,k+1)])
    return dict(lower=least,nodes=count,depth=deep)


def run(z, targets=None, slack=.000025, depth=19):
    ctx.prec=160
    base, kernels = setup(z)
    hi=A(ins(z['shape'][1]))
    from matrix_sector import rate_supports
    supports=rate_supports(z.get('physical_sector'),z['sector'],*z['shape'])
    cnt=[0]*4
    shells=[];tails=[]
    v=2*(4*hi/5).sqrt().sinh()+hi/5
    for k,(s,j,coeff) in enumerate(z['shells']):
        assert j==cnt[s]
        cnt[s]+=1
        p=1+s//2;side=s%2 ^ z['reverse']
        b,N = normalized_b(z['chart'],side,p,j)
        floor=A(ins(z['floors'][s%2]))
        if p==2:floor=max(A(ins(z.get('area_floor',513/512))),arb(3).sqrt()*floor/2)**2
        spread=(p*(5-p)*hi/5).sqrt()
        supp=supports[2*(p-1)+side] if supports else None
        l=max(floor/b,(-spread).exp() if supp is None else A(supp.lo))
        h=spread.exp() if supp is None else A(supp.hi)
        goal=(targets[k] if targets else 0.)-slack
        shells.append(shell_check(b,N,p,*kernels[s],coeff,bounds(l)[0],bounds(h)[1],hi,goal,depth,supp))
    for s,(f,g) in enumerate(kernels):
        p=1+s//2;side=s%2 ^ z['reverse']
        b,N = normalized_b(z['chart'],side,p,cnt[s])
        floor=A(ins(z['floors'][s%2]))
        if p==2:floor=max(A(ins(z.get('area_floor',513/512))),arb(3).sqrt()*floor/2)**2
        supp=supports[2*(p-1)+side] if supports else None
        b=b*((-(p*(5-p)*hi/5).sqrt()).exp() if supp is None else A(supp.lo))
        start=p*PI*(max(floor,b)).root(p)
        try:
            if supp is None:rc=tail_sign(f,g,v,start)
            else:rc=tail_sign(f,g,arb(1),start,(max(-v,A(supp.rate_lo)/p),min(v,A(supp.rate_hi)/p)))
        except ArithmeticError as exc:
            rc={'error':str(exc)}
        tails.append(rc)
    total=sum((arb(v['lower']) for v in shells),arb(0))
    return dict(base=bounds(base),shells=shells,lower=bounds(total)[0],tails=tails)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path);parser.add_argument('--targets',type=Path)
    parser.add_argument('--slack',type=float,default=.000025);parser.add_argument('--depth',type=int,default=19)
    parser.add_argument('--out',type=Path,required=True);a=parser.parse_args()
    z=json.loads(a.file.read_text())
    r=run(z,json.loads(a.targets.read_text())['marked'] if a.targets else None,a.slack,a.depth)
    a.out.write_text(json.dumps(r)+'\n')
    print(r['base'],r['lower'],sum(t['nodes'] for t in r['shells']),r['tails'],flush=True)
