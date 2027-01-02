"""Verify real-argument signs and a conditional shortest-vector lower bound by Arb."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from flint import arb, arb_poly, ctx

from ambient import bounds
from certify import PI,X4,X5,X2,CFP,XI2DER
from spectral_bound import rational_lag
from verify_spectral import A, scaled


def ins(source):
    return F(str(source))


class Radial:
    """A polynomial and coefficients of the scaled incomplete-gamma kernels S_j."""
    def __init__(self,poly=None,terms=None):
        self.p=arb_poly(poly or [])
        self.k={} if terms is None else {j:v for j,v in terms.items() if not arb(v).is_zero()}

    def scale(self,x):
        x=arb(x)
        return Radial(list(self.p*x),{k:v*x for k,v in self.k.items()})

    def plus(self,other):
        keys=set(self.k)|set(other.k)
        return Radial(list(self.p+other.p),{k:self.k.get(k,0)+other.k.get(k,0) for k in keys})

    def dilation(self,p):
        offset=p-1
        x=arb_poly([0,1])
        pol=x*(self.p.derivative()-self.p)-self.p*offset
        c=sum(self.k.values(),arb(0))
        return Radial(list(pol-c),{k:-(k+offset)*v for k,v in self.k.items()})

    def range(self,l,h):
        middle=(arb(l)+arb(h))/2;radius=abs(arb(h)-arb(l))/2
        pol=self.p(arb_poly([middle,1]))
        rad=arb(0)
        for j in range(len(pol)-1,0,-1):rad=(rad+abs(pol[j]))*radius
        v=pol[0]+arb(0,rad.upper())
        for k,c in self.k.items():
            v+=c*scaled(k,h).union(scaled(k,l))
        return v

    def above(self,T):
        shifted=self.p(arb_poly([T,1]))
        if any(not t>=0 for t in list(shifted)[1:]):return False
        low=shifted[0]
        for k,c in self.k.items():low+=min(c.lower(),arb(0))*scaled(k,T)
        return low>0


def combination(slot,a,b,c):
    p=1+(slot>=2);du=slot%2;coeff=a if p==1 else b
    base=[F(0)]*len(coeff)
    for j,v in enumerate(coeff):
        s=v*(1 if not du else -(-1)**j)
        for h,z in enumerate(rational_lag(j,F(5,2) if p==1 else F(3))):
            base[h]+=s*z
    summ=A(sum(b,F(0)))/2;alt=A(sum((v*(-1)**j for j,v in enumerate(b)),F(0)))/2
    cv,cp=c
    if p==1:
        terms=({1:cp+summ,1.5:-cp/4-alt,2.5:cv} if not du
               else {1.5:cp+summ,1:-cp/4-alt,0:cv})
    else:terms={4 if du else -1:2*cp}
    return Radial([A(t) for t in base],terms)


class Axis:
    def __init__(self,data):
        self.data=data;self.o=data['orientation']
        c=[ins(v) for v in data['coefficients']]
        n=data['degree']+1;d=data['derivative_degree']+1
        a,b,u,v=c[:n],c[n:2*n],c[2*n:2*n+d],c[2*n+d:2*n+2*d]
        tau=c[2*n+2*d] if data['stationary'] else F(0)
        cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if data['objective']=='Wilson' else (arb(0),1/(X5*X4))
        self.base=cv*(-arb(1)/5-CFP)+cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
        self.base-=sum((A(t) for j,t in enumerate(a) if j%2),arb(0))
        self.base+=sum((A(t)*(arb(5)/6-PI/6*(1+arb(2*j)/3)) for j,t in enumerate(b) if j%2),arb(0))
        self.r=[combination(s,[-z for z in a],[-z for z in b],(cv,cp)) for s in range(4)]
        self.der=[combination(s,u,v,(A(tau)*cv,A(tau)*cp)).dilation(1+(s>=2)) for s in range(4)]
        self.lo=A(ins(data['qlo']));self.hi=A(ins(data['qhi']));self.other=A(ins(data['opposite']))
        L=[self.lo,self.other] if self.o==0 else [self.other,self.lo]
        rad=[PI*x for x in L]+[2*PI*max(arb(513)/512,arb(3).sqrt()*x/2) for x in L]
        self.lower=[bounds(t)[0] for t in rad]

    def residual(self,s,m):
        p=1+(s>=2);sg=1 if s%2==self.o else -1
        return self.r[s].plus(self.der[s].scale(-sg*(arb(m)-arb(p)/5)/p))

    def top(self,s,l,h):
        if s>=2:return arb(1)
        if s==self.o:
            if not arb(h)<16*PI*self.lo:return arb(1)
            t=min(arb(1),arb(h)/(4*PI*self.lo),1-(arb(513)/512)**2*PI/(self.hi*arb(h)))
            return max(arb(0),t.upper())
        k=int((self.hi*arb(h)/PI).sqrt().upper().floor().unique_fmpz())
        return min(arb(1),(PI*k*k/(self.lo*arb(l))).upper())

    def signs(self):
        stats=[]
        for s in range(4):
            r0=self.residual(s,0);r1=self.residual(s,1)
            for T in (32,64,128,256,512,1024):
                if r0.above(T) and r1.above(T):break
            else:raise ArithmeticError(('infinite tail',s))
            stack=[(self.lower[s],float(T))];counts=0;least=float('inf')
            while stack:
                l,h=stack.pop()
                z=r0.range(l,h)
                m=self.top(s,l,h)
                z1=r1.range(l,h) if m==1 else self.residual(s,m).range(l,h)
                if z>0 and z1>0:
                    least=min(least,bounds(z)[0],bounds(z1)[0]);counts+=1;continue
                if h-l<3.e-10:raise ArithmeticError(('sign',s,l,h,str(z),str(z1)))
                mid=(l+h)/2;stack.extend([(l,mid),(mid,h)])
            stats.append(dict(tail=T,leaves=counts,minimum=least))
        return stats

    def marked_value(self,l,h):
        r=self.residual(self.o,1);v=self.base
        for j in (1,2,3):
            x=PI*j*j*arb(l).union(arb(h))
            z=r.range(bounds(x)[0],bounds(x)[1])
            v+=(-x).exp()*z
        return v

    def verify(self,bound,nsub=0):
        initial=(bounds(self.lo)[0],bounds(self.hi)[1]);stats=self.signs()
        stack=[initial];cells=[];mind=float('inf')
        while stack:
            l,h=stack.pop();low=self.marked_value(l,h)
            if low>bound and (not nsub or h-l<=1/nsub):
                v=bounds(low)[0];mind=min(mind,v);cells.append([l,h,v])
            elif h-l>1.e-9:
                mid=(l+h)/2;stack.extend([(l,mid),(mid,h)])
            else:raise ArithmeticError(('value',l,h,str(low)))
        return dict(positive_domains=self.lower,positive_covers=stats,marked_cover=cells,minimum=mind)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('spec',type=Path);ap.add_argument('--bound',required=True)
    ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    ctx.prec=192
    r=Axis(json.loads(args.spec.read_text())).verify(arb(args.bound))
    args.out.write_text(json.dumps(r,indent=2)+'\n');print(r['minimum'],r['positive_covers'],len(r['marked_cover']))
