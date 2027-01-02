"""Check strict sublattice-volume inequalities throughout both comparison sublevels."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache

from flint import arb, ctx

from ambient import bounds
from lines import DATA
from verify_spectral import A, Functional
from certify import PI

UNIMODULAR_FLOOR=F(513,512)
REF={'Wilson':'26.231529092','E3':'68.831070127'}
OLD={'Wilson':[F(1009,1000),F(995,1000)],'E3':[F(989,1000),F(1012,1000)]}


def radial_lower(function,slot,l,r):
    left=bounds(PI*arb(l))[0];right=bounds(PI*arb(r))[1]
    residual=function.residual_lower(slot,left,right)
    assert residual is not None
    return max(arb(0),(residual*(-arb(right)).exp()).lower())


def prior_starts(obj):
    vals=list(map(A,OLD[obj]))
    xs=[PI*x for x in vals]+[PI*arb(3).sqrt()*x for x in vals]
    return [int((x*1024).lower().floor().unique_fmpz())/1024 for x in xs]


def vector_check(obj,orientation,spec):
    # Every included vector m*v is counted once up to sign in the residual measure.
    f=Functional(spec)
    initial=prior_starts(obj);proof=f.verify(initial)
    lo=OLD[obj][orientation];hi=UNIMODULAR_FLOOR**2
    threshold=arb(REF[obj])
    if lo>=hi:
        return dict(already_implied=True)
    l=bounds(A(lo))[0];r=bounds(A(hi))[1]
    stack=[(l,r)];cells=[]
    while stack:
        a,b=stack.pop()
        low=f.lower
        for m in (1,2,3):
            left=bounds(arb(a)*m*m)[0];right=bounds(arb(b)*m*m)[1]
            low+=radial_lower(f,orientation,left,right)
        if low>threshold:
            cells.append([a,b,bounds(low)[0]])
        else:
            assert b-a>1e-9,(obj,orientation,a,b,str(low))
            mid=(a+b)/2
            stack.extend([(a,mid),(mid,b)])
    return dict(positive_starts=initial,sign_covers=proof,base=str(f.lower),cells=cells)


class Envelope:
    def __init__(self,func,slot):
        self.func,self.slot=func,slot
        self.scale=2048
        self.data=[]
        # Beyond the table use the original nonnegative half-line certificate.
        for i in range(3*self.scale//2):
            lo=1+i/self.scale;hi=1+(i+1)/self.scale
            val=bounds(radial_lower(func,slot,lo,hi))[0]
            if self.data:val=min(val,self.data[-1])
            self.data.append(max(0.,val))

    def __call__(self,t):
        # Monotone lower bound for every actual squared length in [1,t].
        top=int(((arb(t)-1)*self.scale).upper().ceil().unique_fmpz())
        assert top>=0
        if top>len(self.data):return arb(0)
        return arb(self.data[max(0,top-1)])


def binary_check(obj,src):
    f=Functional(src);floor=A(UNIMODULAR_FLOOR)
    ev=[Envelope(f,s) for s in (0,1)]
    amax=int((2*floor/arb(3).sqrt()*1024).upper().ceil().unique_fmpz())/1024
    complement=4*floor**(arb(2)/3)/3
    output=[]
    for s in (0,1):
        opposite=ev[1-s](complement)
        leaves=[]
        def verify(a,b,t,u,code):
            # A^2/a + a*t^2 and A^2/a + a*(1-t)^2, enlarged at A=floor.
            second=floor**2/arb(a)+arb(b)*arb(u)**2
            third=floor**2/arb(a)+arb(b)*(1-arb(t))**2
            if second<arb(a):
                leaves.append([code,'order']);return
            lower=f.lower+opposite+ev[s](arb(b))+ev[s](second)+ev[s](third)
            if lower>arb(REF[obj]):
                leaves.append([code,bounds(lower)[0]]);return
            assert len(code)<26,(obj,s,a,b,t,u,str(lower))
            if len(code)%2==0:
                mid=(a+b)/2
                verify(a,mid,t,u,code+'0');verify(mid,b,t,u,code+'1')
            else:
                mid=(t+u)/2
                verify(a,b,t,mid,code+'0');verify(a,b,mid,u,code+'1')
        verify(1.,amax,0.,.5,'')
        output.append(dict(rank_two_in=s,amax=amax,complement=str(complement),leaves=leaves))
    return output


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--prepare',action='store_true')
    args=ap.parse_args()
    ctx.prec=192
    out={}
    specs=DATA/'stable_functionals'
    if args.prepare:
        specs.mkdir(exist_ok=True)
        from spectral_bound import exchange
        for obj,orientation in [('Wilson',1),('E3',0)]:
            proposal=specs/f'{obj}_proposal.json'
            result=exchange(11,obj,proposal,prior_starts(obj),short=(orientation,1.))
            print(obj,'proposal',result,flush=True)
            r=json.loads(proposal.read_text())
            factor=F(1999,2000) if obj=='E3' else F(1)
            (specs/f'{obj}.json').write_text(json.dumps(dict(objective=obj,degree=11,
                coefficients=[str(factor*F(str(v))) for v in r['coefficients']]),indent=2)+'\n')
    for obj,orientation in [('Wilson',1),('E3',0)]:
        vector=vector_check(obj,orientation,specs/f'{obj}.json')
        print(obj,'vector',len(vector['cells']),min(v[2] for v in vector['cells']),flush=True)
        source=DATA/('lower_Wilson_19.json' if obj=='Wilson' else 'lower_E3_compact_19.json')
        binary=binary_check(obj,source)
        print(obj,'binary',[(len(p['leaves']),min(v for _,v in p['leaves'] if isinstance(v,float))) for p in binary],flush=True)
        out[obj]=dict(new_vector_slot=orientation,binary=binary,vector=vector)
    (DATA/'stable_sublevels.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
