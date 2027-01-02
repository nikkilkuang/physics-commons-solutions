"""Reconstruct four-shear comparisons by integer cubical counts and direct Fourier transforms."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from math import comb, gcd, isqrt
from pathlib import Path
from time import perf_counter

from flint import arb, arb_mat, ctx
import numpy as np
import sympy as sy

from ambient import bounds, symm
from certify import CFP, PI, X2, X3, X4, X5, XI2DER, integer_multiple, lattices, xi
from lines import ball
from rank_one_shapes import OUT
from validated_value import evaluate_ball


def ceiling(z):
    return int(z.upper().ceil().unique_fmpz())


def lines_in_cube(A, cap):
    inverse=A.inv()
    limits=[isqrt(int(cap*inverse[k,k])) for k in range(A.rows)]
    size=max(limits,default=0)
    M=np.asarray(A,np.int64)
    assert A.rows**2*size**2*int(abs(M).max())<2**58
    v=np.array(list(product(*[range(-m,m+1) for m in limits])),np.int64)
    v=v[v[np.arange(len(v)),np.argmax(v!=0,axis=1)]>0]
    q=((v@M)*v).sum(axis=1)
    ok=q<=cap
    return v[ok], q[ok]


def shells(A, normalized_cut):
    scale=ball(A.det())**(-arb(1)/A.rows)
    v,q=lines_in_cube(A,ceiling(arb(normalized_cut)/scale))
    return sorted(Counter(map(int,q)).items()),scale


def wedge_shells(A, cap):
    pairs=list(combinations(range(4),2))
    C=sy.Matrix([[A.extract(i,j).det() for j in pairs] for i in pairs])
    inv=C.inv()
    M=np.asarray(C,np.int64)
    totals=Counter()
    signs=[1,-1,1]
    for i in range(6):
        partner=5-i
        t=min(i,partner)
        other=[k for k in range(6) if k not in (i,partner)]
        lim=isqrt(int(cap*inv[i,i]))
        assert 36*lim**2*int(abs(M).max())<2**58
        for m in range(1,lim+1):
            shape=(2*m+1,)*4
            vv=np.zeros(((2*m+1)**4,6),np.int64)
            vv[:,other]=np.indices(shape,dtype=np.int64).reshape(4,-1).T-m
            vv[:,i]=m
            value=-signs[t]*sum(signs[j]*vv[:,j]*vv[:,5-j] for j in range(3) if j!=t)
            yes=(value%m)==0
            vv[:,partner]=value//m
            yes&=abs(vv[:,partner])<=m
            if i:yes&=np.all(abs(vv[:,:i])<m,axis=1)
            w=vv[yes]
            d=((w@M)*w).sum(axis=1)
            good=d<=cap
            for (k,g),count in Counter(zip(map(int,d[good]),map(int,np.gcd.reduce(abs(w[good]),axis=1)))).items():
                totals[k]+=count*sum(x for x in range(1,g+1) if g%x==0)
    return sorted(totals.items())


def J(x,k):
    if k==2:return (-x).exp()*(1+x)/x**2
    if k==1:return (-x).exp()/x
    if k==-arb(1)/2:return 2*((-x).exp()-(PI*x).sqrt()*x.sqrt().erfc())
    return x.gamma_upper(k)/x**k


@lru_cache(maxsize=1800)
def vector_series(key,twos):
    A=sy.Matrix(key)
    s=arb(twos)/2
    d=arb(A.rows)/2
    out=1/(2*s-2*d)-1/(2*s)
    for dual,B in enumerate((A,integer_multiple(A.inv()))):
        ws,scale=shells(B,17)
        for n,count in ws:
            out+=count*J(PI*n*scale,d-s if dual else s)
        least=ws[0][0]*scale
        e=2*((1+2*(arb(18)/least).sqrt())**A.rows/2)*(-17*PI).exp()
        out+=arb(0,e.upper())
    return out/xi(2*s)


def key(A):
    return tuple(tuple(int(v) for v in r) for r in integer_multiple(A).tolist())


def interval4(data,delta):
    A=sy.Matrix(data['gram'])
    lower=-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3
    central=lower
    for side,B in enumerate((A,integer_multiple(A.inv()))):
        vs,sc=shells(B,14)
        cap=ceiling((6/sc)**2)
        ps=wedge_shells(B,cap)
        assert dict(vs)==dict(data['vector_shells'][side]['shells'])
        assert dict(ps)==dict(data['plane_shells'][side])
        for n,count in vs:
            x=PI*n*sc
            central+=arb(2)*count/3*J(x,1)
            lower+=arb(2)*count/3*J(x*delta.exp(),1)
        for n,count in ps:
            a=arb(n).sqrt()*sc;b=a*delta.exp()
            k=-1 if side else 3
            central+=2*count/a*J(2*PI*a,k)
            lower+=2*count/b*J(2*PI*b,k)
        # The finite sums give a lower bound. Use direct rank-6 exterior
        # packing for an upper tail at the central form. All sublattice
        # multiplicities at radius y are bounded by (y/least_area)^2.
        least=vs[0][0]*sc
        C=sy.Matrix([[B.extract(i,j).det() for j in combinations(range(4),2)]
                     for i in combinations(range(4),2)])
        # C has determinant (det B)^3; its normalized squared lengths have factor sc^2.
        # For any integral exterior vector, some nonzero integral coordinate bounds its norm.
        sep=sc/(max(map(ball,C.inv().diagonal())).sqrt())
        count_v=(1+2*(arb(15)/least).sqrt())**4/2
        tail_v=2*count_v*(-14*PI).exp()
        count_p=(1+2*7/sep)**6/2*(7/sep)**2
        tail_p=2*count_p*(-12*PI).exp()  # 2/a <= 1 here.
        assert (-2*PI).exp()*(arb(8)/7)**8<arb(1)/2
        central+=arb(0,(tail_v+tail_p).upper())
    return (lower/(X4*X3)).lower(),central/(X4*X3)


def marks(data,shape):
    A=sy.Matrix(data['gram'])
    assert A==sy.Matrix(shape['raw'])
    targets=lattices()
    byname={}
    for row in shape['marks']:
        lab=row['name']
        base=targets[lab]
        G=integer_multiple((base.T*base).inv())
        assert G==sy.Matrix(row['gram'])
        P,U,V=map(sy.Matrix,[row['basis'],row['reduction'],row['congruence']])
        assert all(abs(m.det())==1 for m in (P,U,V))
        assert P[:,0]==sy.Matrix(row['vector'])
        D=P.T*G*P
        S=integer_multiple(D[1:,1:]-D[1:,:1]*D[:1,1:]/D[0,0])
        assert V.T*A*V==U.T*S*U
        byname.setdefault(lab,[]).append(tuple(row['vector']))
    for lab,vec in byname.items():
        B=targets[lab];G=integer_multiple((B.T*B).inv())
        v,g=lines_in_cube(G,int(min(G.diagonal())))
        assert set(vec)==set(map(tuple,v[g==g.min()]))


def grid_factory(N,K):
    B=2**23
    waves=np.empty((2,N,2*K+1),np.int64)
    for j in range(N):
        for k in range(-K,K+1):
            x=2*PI*j*k/N
            for a,c in enumerate((x.cos(),x.sin())):
                u=round(float(c.mid())*B)
                assert abs(c-arb(u)/B)<arb(1)/B
                waves[a,j,k+K]=u
    width=N-K-1
    # The equivalent autocorrelation from the elementary product-to-sum identity.
    rho=[]
    for h in range(K+1):
        count=width+1-h
        a=PI/(width+2)
        rho.append((count*(h*a).cos()-(count*a).sin()*((2+h+count-1)*a).cos()/a.sin())/(width+2))
    assert rho[0].contains(1) and all(x>0 for x in rho)
    return waves,rho


def integer_transform(c,v,N,K,waves):
    S=2**31;B=2**23;b=2*K+1
    slots=(b,)*4
    re=np.zeros(slots,np.int64)
    im=np.zeros_like(re)
    coefferr=arb(0);mass=arb(0)
    for ci,u in zip(c,v):
        m=round(float(ci.mid())*S/2)
        re[tuple(u+K)]=m;re[tuple(K-u)]=m
        coefferr+=abs(ci-arb(2*m)/S)
        mass+=abs(ci)
    z=np.zeros(slots,dtype=bool)
    for u in v:
        for p in (tuple(u+K),tuple(K-u)):
            assert not z[p]
            z[p]=True
    for axis in range(4):
        x=np.moveaxis(re,axis,-1);y=np.moveaxis(im,axis,-1)
        assert b*B*(int(np.max(abs(x)))+int(np.max(abs(y))))<2**62
        real=(x@waves[0].T-y@waves[1].T)//B
        imag=(x@waves[1].T+y@waves[0].T)//B
        re=np.moveaxis(real,-1,axis);im=np.moveaxis(imag,-1,axis)
    eps=arb(2)/B
    alias_error=mass*((1+eps)**4-1)+coefferr*(1+eps)**4
    round_error=arb(2)/S*sum((b*(1+eps))**j for j in range(4))
    return re,S,alias_error+round_error


def grid_bound(c,v,N,K,waves):
    grid,s,error=integer_transform(c,v,N,K,waves)
    return (arb(int(grid.min()))/s-error).lower()


def tail_integral(t,s):
    return sum(comb(4,j)*(2/s)**j*arb(t).gamma_upper(j+2) for j in range(1,5))/2


def directed_minimum(co,p,r,a,b):
    # Tangent to the convex function in log q, evaluated at both interval ends.
    x=(((a*b).sqrt()).log())
    v=co*(-p*x).exp()
    left=v+r*x+(r-p*v)*(a.log()-x)
    right=v+r*x+(r-p*v)*(b.log()-x)
    return min(left.lower(),right.lower())


class Audit:
    def __init__(self,packet,radius,N,K):
        self.A=A=sy.Matrix(packet['gram'])
        self.sc=sc=ball(A.det())**(-arb(1)/4)
        self.delta=delta=ball(radius)
        self.N=N;self.K=K
        self.waves,rho=grid_factory(N,K)
        self.hat,self.central_hat=interval4(packet,delta)
        vec=[vector_series(key(B),5) for B in (A,A.inv())]
        for u,(l,h) in zip(vec,packet['vector_levi']):
            assert u.overlaps(arb(l).union(arb(h)))
        self.central_vec=vec
        self.vec=[x*(-5*delta/2).exp() for x in vec]
        s3=[]
        for z in packet['ternaries']:
            u=sy.Matrix(z['u']);W=sy.Matrix(z['complement']);T=sy.Matrix(z['basis'])
            assert abs(u.row_join(W).det())==1 and abs(T.det())==1
            q=(u.T*A*u)[0]
            M=T.T*(q*W.T*A*W-W.T*A*u*u.T*A*W)*T
            assert M==sy.Matrix(z['gram'])
            s=vector_series(key(M),4)/(sc**2*ball(M.det()).root(3))**2
            assert s.overlaps(arb(z['epstein'][0]).union(arb(z['epstein'][1])))
            s3.append(s)
        self.ternary_series=s3
        cap=packet['raw_cutoff']
        maxd=ball(Fraction(packet['maximum_radius']))
        assert arb(cap)>=((arb(packet['cut'])/(2*PI))**2*ball(Fraction(11313,8000))**(arb(5)/4)*maxd.exp()/sc)
        vv,qq=lines_in_cube(A,cap)
        assert len(vv)==len(packet['rows'])
        remaining={tuple(map(int,v)):int(q) for v,q in zip(vv,qq)}
        self.norm={};self.totals={};self.frequency=[];self.positive=[]
        aut=np.asarray(packet['automorphisms'],np.int64)
        L=np.asarray(A,np.int64)
        assert 16*int(abs(L).max())*int(abs(aut).max())**2<2**60
        assert np.all(aut.transpose(0,2,1)@L@aut==L)
        W=8*PI**2/(3*arb(5).zeta())
        assert 4*int(abs(aut).max())*max(abs(k) for p in packet['ternaries'] for k in p['u'])*max(v[2] for v in packet['rows'])<2**60
        for v,q,g,j,t in packet['rows']:
            assert remaining.pop(tuple(v))==q and gcd(*v)==g
            u=aut[t]@np.array(packet['ternaries'][j]['u'],np.int64)
            assert tuple(g*u)==tuple(v) or tuple(-g*u)==tuple(v)
            divisors=[d for d in range(1,g+1) if g%d==0]
            f=W*sum(1/arb(d) for d in divisors)
            e=W/(2*PI)*sum(1/arb(d)**3 for d in divisors)*s3[j]
            if q not in self.totals:self.norm[q]=2*PI*(q*sc).sqrt();self.totals[q]=[arb(0),arb(0)]
            self.totals[q][0]+=f;self.totals[q][1]+=e*(4*delta).exp()
            if max(map(abs,v))<=K:
                r=arb(1)
                for a in v:r*=rho[abs(a)]
                self.frequency.append(v);self.positive.append((q,f,e*(-4*delta).exp(),1/r))
        assert not remaining
        self.frequency=np.asarray(self.frequency,np.int64)
        least=sc*int(qq.min())*(-delta).exp()
        s=2*PI*ball(Fraction(11313,8000))**(-arb(5)/8)*least.sqrt()
        I=tail_integral(packet['cut'],s)
        pa=arb(3).sqrt()*least/2
        self.tail=[W*I/s,W*I*arb(3).zeta()*arb(65)/(4*PI*pa**4)]
        self.packet=packet

    def polynomials(self,a,b,interpolate):
        a,b=map(ball,(a,b));delta=self.delta
        R=1/(2*X5);S=X2/(4*X4*X5)
        t1=directed_minimum(self.vec[1],arb(5)/8,R,a,b)
        t3=directed_minimum(self.vec[0],arb(15)/8,S,a,b)+X3/X5*self.hat
        mass=self.tail.copy();small={}
        for q,(f,e) in self.totals.items():
            z=self.norm[q]*b**(-arb(5)/8)*(-delta/2).exp()
            mass[0]+=f*(-z).exp();mass[1]+=e*(1+z)*(-z).exp()
            z=self.norm[q]*a**(-arb(5)/8)*(delta/2).exp()
            small[q]=((-z).exp(),(1+z)*(-z).exp())
        zeta=arb(5).zeta();base=[t3-mass[1],zeta*(t1-mass[0]+PI*(t3-mass[1])/15)]
        out=[]
        for side in range(2):
            co=[];pos=arb(0)
            for q,f,e,r in self.positive:
                u=e*small[q][1]
                if side:u=zeta*(f*small[q][0]+PI*u/15)
                low=u.lower();pos+=low;co.append(low*r if interpolate else low)
            out.append((base[side]+pos,co))
        return out

    def cell(self,a,b):
        out=[]
        for constant,coeff in self.polynomials(a,b,True):
            m=grid_bound(coeff,self.frequency,self.N,self.K,self.waves)
            out.append(float((constant+m).lower()))
        return list(np.nextafter(out,-np.inf))

    def sample(self,scale,shift):
        q=ball(scale)
        t1=self.central_vec[1]*q**(-arb(5)/8)+q.log()/(2*X5)
        t3=self.central_vec[0]*q**(-arb(15)/8)+X3/X5*self.central_hat+X2*q.log()/(4*X5*X4)
        P=self.packet;W=8*PI**2/(3*arb(5).zeta())
        for v,n,g,j,_ in P['rows']:
            d=[i for i in range(1,g+1) if g%i==0];z=2*PI*(self.sc*n).sqrt()*q**(-arb(5)/8)
            phase=(2*PI*ball(sum(i*a for i,a in zip(v,shift)))).cos()
            f=W*phase*(-z).exp()
            t1+=f*sum(1/arb(i) for i in d)
            s3=self.ternary_series[j]
            t3+=f*(1+z)*s3/(2*PI)*sum(1/arb(i)**3 for i in d)
        t1+=arb(0,self.tail[0].upper());t3+=arb(0,self.tail[1].upper())
        z=arb_mat(5,5);z[0,0]=q
        for i in range(4):
            z[0,i+1]=z[i+1,0]=q*ball(shift[i])
            for j in range(4):
                z[i+1,j+1]=q*ball(shift[i]*shift[j])+q**(-arb(1)/4)*self.sc*int(self.A[i,j])
        direct,_=evaluate_ball(symm(z.inv()),15,6.5)
        assert t1.overlaps(direct[0]) and t3.overlaps(direct[1])
        return dict(scale=str(scale),shift=list(map(str,shift)),fourier=[bounds(t1),bounds(t3)],direct=[bounds(v) for v in direct[:2]])


def run(file,samples):
    ctx.prec=136
    z=json.loads(file.read_text());i=z['shape'];P=json.loads((OUT/f'packet_{i}.json').read_text())
    shape=json.loads((OUT/'shapes.json').read_text())[i];marks(P,shape)
    start=perf_counter()
    audit=Audit(P,Fraction(z['radius']),z['N'],z['K'])
    lo=Fraction(39,32);ending=Fraction(11313,8000)
    result=[]
    for c in z['cells']:
        a,b=map(Fraction,(c['lo'],c['hi']))
        assert a==lo and a<b
        result.append(audit.cell(a,b));lo=b
    assert lo==ending
    comparisons=[]
    if samples:
        for q,x in ((Fraction(5,4),[Fraction(0)]*4),(Fraction(11,8),list(map(Fraction,['1/9','-2/7','3/11','1/2'])))):
            comparisons.append(audit.sample(q,x))
    minimum=np.min(result,axis=0).tolist()
    info=dict(source=file.name,labels=P['labels'],cells=len(result),lower=result,minimum=minimum,samples=comparisons,seconds=perf_counter()-start)
    out=OUT/('audit_'+file.name)
    out.write_text(json.dumps(info,separators=(',',':'))+'\n')
    print(file.name,len(result),minimum,info['seconds'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('files',nargs='+',type=Path);parser.add_argument('--samples',action='store_true')
    args=parser.parse_args()
    for f in args.files:run(f,args.samples)
