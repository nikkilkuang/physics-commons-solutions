"""Independent incomplete-gamma and angular tests of the annular scalar tables."""
import json
from fractions import Fraction as F
import numpy as np
import mpmath as mp
from flint import ctx
from geodesic_verify import config, normalized_b, radial_tables,hermite_table,GRID
from flat_support import DATA

mp.mp.dps=52
M=lambda x:mp.mpf(str(x))
xi=lambda z:mp.pi**(-mp.mpf(z)/2)*mp.gamma(mp.mpf(z)/2)*mp.zeta(z)


def functions(record,s,j):
    p=1+s//2
    side=s%2 ^ record['reverse']
    _,N=normalized_b(record['chart'],side,p,j)
    from perfect_envelope import representative_data
    rr=representative_data()[record['chart']]
    u,v,_=rr['perfect_shells' if side else 'inverse_shells'][p-1][j]
    dt=F(rr['det'])
    b=mp.mpf(u)/v*(mp.mpf(dt.numerator)/dt.denominator)**(mp.mpf((1-2*side)*p)/5)
    cn=list(map(M,record['coefficients']));g=list(map(M,record['gradient']))
    n=record['degree']+1;dg=record['derivative'];bp=mp.sqrt(mp.mpf(p*(5-p))/5)
    cv,cp=(mp.zeta(5)/xi(5),mp.zeta(5)*mp.pi/(15*xi(5)*xi(4))) if record['objective']=='Wilson' else (0,1/(xi(5)*xi(4)))
    def scalar(y,c,d,tau):
        t=(b*y)**(mp.mpf(1)/p);z=mp.pi*p*t
        J=lambda h:mp.gammainc(h,z,mp.inf)/z**h
        ex=mp.exp(-z)
        du=s%2
        def lag(i,D):
            return ex*mp.hyp1f1(-i,D,2*z)
        if p==1:
            f=tau*(cv*J(0 if du else mp.mpf('2.5'))+cp*(J(mp.mpf('1.5'))-J(1)/4 if du else J(1)-J(mp.mpf('1.5'))/4))
            for i,k in enumerate(c):f+=k*(-(-1)**i if du else 1)*lag(i,mp.mpf('2.5'))
            for i,k in enumerate(d):
                f+=k*(J(mp.mpf('1.5'))-(-1)**i*J(1) if du else J(1)-(-1)**i*J(mp.mpf('1.5')))/2
        else:
            f=2*tau*cp*J(4 if du else -1)
            for i,k in enumerate(d):f+=k*(-(-1)**i if du else 1)*lag(i,3)
            f/=t
        return N*f
    def A(y):return scalar(y,[-c for c in cn[:n]],[-c for c in cn[n:]],1)
    def B(y):return bp*mp.diff(lambda x:scalar(x,g[:dg],g[dg:2*dg],g[-1]),y)
    return A,B


def main():
    ctx.prec=176
    result=[];nodes=0;curvature=0
    files=['wide.json','sos_inner_w.json','sos_inner_e.json']
    for name in files:
        path=DATA/'geodesic_exchange'/name
        z=json.loads(path.read_text());_,raw=config(z,path)
        for s in range(4):
            p=1+s//2;j=0;side=s%2 ^ z['reverse']
            b,N=normalized_b(z['chart'],side,p,0)
            from flint import arb
            bp=(arb(p*(5-p))/5).sqrt()
            T,off,C,i0=radial_tables(*raw[s],b,bp,N,p,.85,1.16,128,32)
            A,B=functions(z,s,0)
            for tick in [112,126,145]:
                y=mp.mpf(tick)/128
                vals=[A(y),B(y),mp.diff(A,y),mp.diff(B,y)]
                for v,cell in zip(vals,T[tick-off]):
                    assert mp.mpf(cell[0])<=v<=mp.mpf(cell[1]),(name,s,tick,float(v),cell)
                    nodes+=1
            for y in [M('.923'),M('1.074')]:
                vals=[mp.diff(A,y,2),mp.diff(B,y,2),mp.diff(B,y)]
                for v,bound in zip(vals,C[int(y*32)-i0]):
                    assert abs(v)<=mp.mpf(bound);curvature+=1
            result.append([name,s])
    rng=np.random.default_rng(369051);angular=0
    for r in [.234375,.51,.78125]:
        rho=mp.mpf(r);from flint import arb
        tab=hermite_table([arb(r),arb(r)])
        for _ in range(40):
            t=[M(c) for c in rng.uniform(-1,1,5)];w=[M(c) for c in rng.uniform(.03,1.,5)]
            w=[c/sum(w) for c in w]
            moments=[sum(a*x**k for a,x in zip(w,t)) for k in range(4)]
            g=sorted(map(int,rng.choice(2*GRID+1,2,replace=False)));h=int(rng.integers(1,2*GRID))
            for k in (0,1):
                aa=tab[0,k,0,g[0],g[1]];bb=tab[0,k,1,h,h]
                lo=sum(mp.mpf(v)*u for v,u in zip(aa,moments))
                hi=sum(mp.mpf(v)*u for v,u in zip(bb,moments))
                val=sum(a*x**k*mp.exp(rho*x) for a,x in zip(w,t))
                assert lo-M('1e-12')<=val<=hi+M('1e-12');angular+=1
    out=dict(tables=result,node_derivatives=nodes,curvature=curvature,hermite=angular)
    (DATA/'annular_scalar_replay.json').write_text(json.dumps(out)+'\n')
    print(nodes,curvature,angular)


if __name__=='__main__':main()
