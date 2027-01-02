"""Arb and exact rational polynomial verification of a Poisson lower functional."""
from functools import lru_cache
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,argparse
from flint import arb,ctx
from certify import PI,X2,X4,X5,CFP,XI2DER
from spectral_bound import rational_lag
from planespace import DATA

def A(q):
    return arb(q.numerator)/q.denominator

@lru_cache(16384)
def scaled(j,x):
    x=arb(x)
    if j==1:return 1/x
    if j==4:return (1+3/x+6/x**2+6/x**3)/x
    if j in (1.5,2.5):
        t=(1+(PI/x).sqrt()*x.exp()*x.sqrt().erfc()/2)/x
        return t if j==1.5 else (1+3*t/2)/x
    if j in (0,-1):
        t=x.exp()*(-(-x).ei())
        return t if j==0 else 1-x*t
    return x.exp()*x.gamma_upper(j)/x**j

def simplify_small(ker):
    k=ker.copy()
    # s_b(x) >= s_a(x) for b>=a. Absorb negative coefficients at the
    # smaller order into the first available positive coefficient above it.
    for a in sorted(k):
        if k[a]>=0:continue
        for b in sorted(k):
            if b>a and k[b]>-k[a]:
                k[b]+=k[a];k[a]=arb(0);break
    return k

class Functional:
    def __init__(self,path):
        r=json.loads(Path(path).read_text());n=r.get('degree',len(r['coefficients'])//2-1);self.obj=r['objective']
        self.coeff=[F(str(x)) for x in r['coefficients']]
        a=self.coeff[:n+1];b=self.coeff[n+1:]
        alt=lambda arr:sum(x*(-1)**j for j,x in enumerate(arr))
        c1,c2=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if self.obj=='Wilson' else (arb(0),1/(X5*X4))
        self.ker=[{2.5:c1,1:c2-A(sum(b))/2,1.5:-c2/4+A(alt(b))/2},
                  {0:c1,1.5:c2-A(sum(b))/2,1:-c2/4+A(alt(b))/2},
                  {-1:2*c2},{4:2*c2}]
        assert all(c==0 or c>0 or c<0 for ker in self.ker for c in ker.values())
        self.pol=[]
        for slot in range(4):
            c=a if slot<2 else b
            delta=F(5,2) if slot<2 else F(3)
            pol=[F(0)]*(n+1)
            for j,p in enumerate(c):
                mul=-1 if slot%2==0 else (-1)**j
                for h,z in enumerate(rational_lag(j,delta)):
                    pol[h]+=p*mul*z
            self.pol.append(pol)
        self.constant=c1*(-arb(1)/5-CFP)+c2*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
        self.lower=self.constant-sum(A(v) for j,v in enumerate(a) if j%2)
        self.lower+=sum(A(v)*(arb(5)/6-PI/6*(1+arb(2*j)/3)) for j,v in enumerate(b) if j%2)
        self.apol=[[A(z) for z in p] for p in self.pol]

    def polynomial_lower(self,slot,l,r):
        mid=arb((l+r)/2);rad=max((arb(r)-mid).upper(),(mid-arb(l)).upper())
        # Synthetic Taylor shift at the exact dyadic center.
        c=self.apol[slot].copy()
        for d in range(len(c)-1):
            for i in range(len(c)-2,d-1,-1):
                c[i]+=mid*c[i+1]
        error=arb(0)
        for j in range(len(c)-1,0,-1):error=(error+abs(c[j]))*rad
        return c[0]-error

    def residual_lower(self,slot,l,r):
        p=self.polynomial_lower(slot,l,r)
        ker=self.ker[slot] if l else simplify_small(self.ker[slot])
        for k,c in ker.items():
            if c==0:continue
            if c>0:p+=c*scaled(k,r)
            elif l:p+=c*scaled(k,l)
            else:return None
        return p

    def tail(self,slot,t):
        p=self.pol[slot]
        coeff=[sum(p[j]*comb(j,h)*t**(j-h) for j in range(h,len(p))) for h in range(len(p))]
        if not all(c>=0 for c in coeff[1:]):return False
        return A(coeff[0])+sum(c*scaled(k,t) for k,c in self.ker[slot].items() if c<0)>0

    def verify(self,starts=(0,0,0,0)):
        results=[]
        for slot in range(4):
            for T in (32,64,128,256,512):
                if self.tail(slot,T):break
            else:raise ArithmeticError(f'tail sign {slot}')
            stack=[(float(starts[slot]),float(T))];leaves=0;dmin=float(T);minlower=None
            while stack:
                l,r=stack.pop();v=self.residual_lower(slot,l,r)
                if v is not None and v>0:
                    leaves+=1;dmin=min(dmin,r-l)
                    minlower=v.lower() if minlower is None else min(minlower,v.lower())
                else:
                    if r-l<1e-11:raise ArithmeticError((slot,l,r,str(v)))
                    mid=(l+r)/2
                    stack.extend([(mid,r),(l,mid)])
            results.append(dict(tail_begin=T,leaves=leaves,smallest_width=dmin,least_lower=str(minlower)))
        return results

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path)
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--starts',type=float,nargs=4);args=ap.parse_args()
    ctx.prec=192
    f=Functional(args.input);starts=args.starts or json.loads(args.input.read_text()).get('certified_starts',[0]*4);r=f.verify(starts)
    out=dict(objective=f.obj,certified_starts=starts,degree=len(f.coeff)//2-1,input=args.input.name,lower=str(f.lower),coefficients=list(map(str,f.coeff)),checks=r)
    args.out.write_text(json.dumps(out,indent=2)+'\n')
    print(out['lower'],r)
