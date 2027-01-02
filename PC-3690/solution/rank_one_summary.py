"""Check the scale partitions, Fourier factors, and transport margins for the seven projections."""
from fractions import Fraction
import json
import random
import sympy as s
from flint import arb,ctx
from ambient import bounds
from lines import ball
from rank_one_shapes import OUT

FILES=['cover_0_0_1_16_4_5_0.06_0.016.json','d_cover_1_32_4_6.json','d_cover_2_16_5_4.json',
       *[f'cover_{i}_0_1_32_4_8_0.06_0.016.json' for i in (3,4,5,6)]]


def identities():
    z=s.symbols('z',positive=True)
    for n,f in [(2,2*s.pi*(1+z)/3),(4,4*s.pi**2/3)]:
        nu=s.Rational(5-n,2)
        b=2*s.pi**s.Rational(n,2)*(z/2)**nu*s.besselk(nu,z)/s.gamma(s.Rational(5,2))
        assert s.simplify(s.simplify(b.rewrite(s.besseli))-s.exp(-z)*f)==0
    a,b,c,v,w,t=s.symbols('a b c v w t', real=True)
    M=s.Matrix([[a,b],[b,c]])
    x=s.Matrix([v,w])
    assert s.expand((M+t*x*x.T).det()-M.det()-t*(x.T*M.adjugate()*x)[0])==0
    rng=random.Random(369053)
    for _ in range(24):
        T=s.eye(4)
        for i in range(4):
            for j in range(i+1,4):T[i,j]=rng.randrange(-2,3)
        d=[s.Rational(rng.randrange(2,8),rng.randrange(2,8)) for _ in range(3)]
        B=T.T*s.diag(*d,1/s.prod(d))*T
        u,v=[s.Rational(rng.randrange(3,9),rng.randrange(3,9)) for _ in range(2)]
        X,Y=[s.Matrix([s.Rational(rng.randrange(-6,7),5) for _ in range(4)]) for _ in range(2)]
        def gram(t,Q):
            N=s.eye(5);N[0,1:]=Q.T
            return N.T*s.diag(t**4,B/t)*N
        P=gram(u,X);Q=gram(v,Y)
        value=(P*Q.inv()+Q*P.inv()).trace()
        calc=(u/v)**4+(v/u)**4+4*(u/v+v/u)+(u**4*v+v**4*u)*((X-Y).T*B.inv()*(X-Y))[0]
        assert value==calc


def main():
    ctx.prec=144;identities()
    r=arb(1)/25
    floors=[arb(39)/32*(-(arb(4)/5).sqrt()*r).exp(),arb(151)/128*(-(arb(6)/5).sqrt()*r/2).exp()]
    assert floors[0]>arb(37)/32 and floors[1]>arb(73)/64
    bound=[arb('68.831070127')+arb('56.001')*r*r/2,arb('26.231529092')+arb('18.001')*r*r/2]
    assert bound[0]<arb('68.94') and bound[1]<arb('26.27')
    dist=(arb(21)/32).sqrt()+r
    assert dist<arb('0.8510813677153')
    result=[]
    for i,name in enumerate(FILES):
        data=json.loads((OUT/name).read_text())
        audit=json.loads((OUT/('audit_'+name)).read_text())
        rows=data['cells'];second=audit['cells'] if i in (1,2) else audit['lower']
        assert len(rows)==len(second)
        start=Fraction(39,32);worst=[100.,100.]
        for a,b in zip(rows,second):
            l,h=(a['l'],a['h']) if i in (1,2) else (a['lo'],a['hi'])
            assert Fraction(l)==start<Fraction(h)
            start=Fraction(h)
            if i in (1,2):b=b['low']
            for j in (0,1):worst[j]=min(worst[j],a['lower'][j],b[j])
        assert start==Fraction(11313,8000)
        assert all(arb(x)>t for x,t in zip(worst,bound)),(name,worst)
        for row in audit['samples']:
            for x,y in zip(row['fourier'],row['direct']):
                assert max(x[0],y[0])<=min(x[1],y[1])
        result.append(dict(shape=i,primary=name,replay='audit_'+name,cells=len(rows),minimum=worst,samples=len(audit['samples'])))
    out=dict(radius='1/25',scale=['39/32','11313/8000'],maximum_center_energy=list(map(lambda a:bounds(a)[1],bound)),distance=bounds(dist)[1],segment_floors=[bounds(z)[0] for z in floors],charts=result)
    (OUT/'census.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out)


if __name__=='__main__':main()
