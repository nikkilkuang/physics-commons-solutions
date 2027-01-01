# Independent test of Lemma 2.12: scalar curvature of the collar 3-metric computed directly (Christoffel symbols) from jets.
import mpmath as mp, random, itertools
mp.mp.dps=40
D=6; NV=3
MON=[m for m in itertools.product(range(D+1),repeat=NV) if sum(m)<=D]
class J:
    __slots__=('c',)
    def __init__(s,c=None): s.c=c if c is not None else {}
    @staticmethod
    def k(a): return J({(0,)*NV:mp.mpf(a)})
    @staticmethod
    def var(i,b=0):
        e=[0]*NV; e[i]=1
        return J({(0,)*NV:mp.mpf(b),tuple(e):mp.mpf(1)})
    def __add__(s,o):
        o=o if isinstance(o,J) else J.k(o); r=dict(s.c)
        for m,a in o.c.items(): r[m]=r.get(m,mp.mpf(0))+a
        return J(r)
    __radd__=__add__
    def __neg__(s): return J({m:-a for m,a in s.c.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,J) else -mp.mpf(o))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J): return J({m:a*o for m,a in s.c.items()})
        r={}
        for m,a in s.c.items():
            sm=sum(m)
            for n,b in o.c.items():
                if sm+sum(n)<=D:
                    q=(m[0]+n[0],m[1]+n[1],m[2]+n[2]); r[q]=r.get(q,mp.mpf(0))+a*b
        return J(r)
    __rmul__=__mul__
    def v(s): return s.c.get((0,)*NV,mp.mpf(0))
    def comp(s,ders):   # sum ders[n]/n! * (s-s0)^n
        h=J({m:a for m,a in s.c.items() if sum(m)>0}); r=J.k(ders[0]); p=J.k(1); f=mp.mpf(1)
        for n in range(1,D+1):
            p=p*h; f*=n; r=r+p*(ders[n]/f)
        return r
    def inv(s):
        a=s.v(); return s.comp([(-1)**n*mp.factorial(n)/a**(n+1) for n in range(D+1)])
    def sqrt(s):
        a=s.v(); d=[mp.sqrt(a)]; co=mp.mpf(1)
        for n in range(1,D+1):
            co*=(mp.mpf(1)/2-(n-1)); d.append(co*a**(mp.mpf(1)/2-n))
        return s.comp(d)
    def __truediv__(s,o): return s*(o.inv() if isinstance(o,J) else mp.mpf(1)/o)
    def d(s,i):
        r={}
        for m,a in s.c.items():
            if m[i]>0:
                q=list(m); q[i]-=1; r[tuple(q)]=a*m[i]
        return J(r)
def dot(a,b): return sum((x*y for x,y in zip(a,b)),J.k(0))
def inv2(g):
    det=g[0][0]*g[1][1]-g[0][1]*g[1][0]; i=det.inv()
    return [[g[1][1]*i,-g[0][1]*i],[-g[1][0]*i,g[0][0]*i]],det
def scal(g,n):   # scalar curvature at base point of an n-metric given by jets
    # inverse by adjugate for n=3 or n=2
    if n==2: gi,_=inv2(g)
    else:
        def cof(i,j):
            r=[a for a in range(3) if a!=i]; c=[a for a in range(3) if a!=j]
            m=g[r[0]][c[0]]*g[r[1]][c[1]]-g[r[0]][c[1]]*g[r[1]][c[0]]
            return m if (i+j)%2==0 else -m
        C=[[cof(i,j) for j in range(3)] for i in range(3)]
        det=g[0][0]*C[0][0]+g[0][1]*C[0][1]+g[0][2]*C[0][2]; di=det.inv()
        gi=[[C[j][i]*di for j in range(3)] for i in range(3)]
    dg=[[[g[i][j].d(k) for k in range(n)] for j in range(n)] for i in range(n)]
    Ga=[[[sum((gi[k][l]*(dg[j][l][i]+dg[i][l][j]-dg[i][j][l]) for l in range(n)),J.k(0))*mp.mpf('0.5') for j in range(n)] for i in range(n)] for k in range(n)]
    R=mp.mpf(0)
    for i in range(n):
        for j in range(n):
            ric=mp.mpf(0)
            for k in range(n):
                ric+=Ga[k][i][j].d(k).v()-Ga[k][i][k].d(j).v()
                for l in range(n):
                    ric+=Ga[k][k][l].v()*Ga[l][i][j].v()-Ga[k][j][l].v()*Ga[l][i][k].v()
            R+=gi[i][j].v()*ric
    return R
def run(seed,sig0,ts):
    rng=random.Random(seed); rr=lambda s=1: mp.mpf(rng.uniform(-s,s))
    x,y,sg=J.var(0),J.var(1),J.var(2,sig0)
    mon=lambda i,j: _pow(x,i)*_pow(y,j)
    def _pow(a,n):
        r=J.k(1)
        for _ in range(n): r=r*a
        return r
    def poly(lo,hi,s): return sum((mon(i,j)*rr(s) for i in range(hi+1) for j in range(hi+1) if lo<=i+j<=hi),J.k(0))
    z=x*x*(-mp.mpf('0.7')+rr(.1))+y*y*(-mp.mpf('0.4')+rr(.1))+x*y*rr(.3)+x*rr(.3)+y*rr(.3)+poly(3,6,.4)
    f=[x,y,z]; fx=[[a.d(i) for a in f] for i in range(2)]
    # keep full accuracy: derivative lowers the order, D=6 is enough (f needs 4 derivatives, metric 2)
    gam=[[dot(fx[i],fx[j]) for j in range(2)] for i in range(2)]
    zx,zy=z.d(0),z.d(1); W=(zx*zx+zy*zy+1).sqrt()
    nu=[-zx/W,-zy/W,J.k(1)/W]
    A=[[dot([a.d(i) for a in nu],fx[j]) for j in range(2)] for i in range(2)]
    gi,det=inv2(gam); dA=det.sqrt()
    tr=lambda M,G=gi: sum((G[i][j]*M[i][j] for i in range(2) for j in range(2)),J.k(0))
    H=tr(A)
    P=[-x*1+poly(0,4,.3),-y*mp.mpf('.8')+poly(0,4,.3)]
    Pp=[poly(0,4,.8),poly(0,4,.8)]
    div=lambda V: ((dA*V[0]).d(0)+(dA*V[1]).d(1))/dA
    al=-div(P)/H; mu=-div(Pp)/al
    Lie=lambda V,g: [[sum((V[k]*g[i][j].d(k)+g[k][j]*V[k].d(i)+g[i][k]*V[k].d(j) for k in range(2)),J.k(0)) for j in range(2)] for i in range(2)]
    LP=Lie(P,gam); LPp=Lie(Pp,gam)
    T=[[al*A[i][j]*2+LP[i][j] for j in range(2)] for i in range(2)]
    nsq=lambda M: sum((gi[i][k]*gi[j][l]*M[i][j]*M[k][l] for i in range(2) for j in range(2) for k in range(2) for l in range(2)),J.k(0))
    grad=lambda h: [sum((gi[i][j]*h.d(j) for j in range(2)),J.k(0)) for i in range(2)]
    lap=lambda h: div(grad(h))
    AT=[[A[i][j]+(sg-1)*T[i][j]/al for j in range(2)] for i in range(2)]
    R0=-nsq(A)-nsq(AT)+(-lap(al)+P[0]*H.d(0)+P[1]*H.d(1))*2/al+(sg*sg*6-sg*6+1)*nsq(T)/(al*al)
    lim=(R0-mu*2/al).v()
    print('seed',seed,'sigma',sig0,' alpha=%s mu=%s H=%s trT=%s 2K-H^2+|A|^2=%s'%tuple(mp.nstr(q,8) for q in (al.v(),mu.v(),H.v(),tr(T).v(),scal(gam,2)-(H*H).v()+nsq(A).v())))
    for t in ts:
        t=mp.mpf(t)
        Tt=[[al*A[i][j]*2+LP[i][j]+LPp[i][j]*t+al*mu*gam[i][j]*t for j in range(2)] for i in range(2)]
        gs=[[gam[i][j]+(sg*sg-sg)*Tt[i][j]*t for j in range(2)] for i in range(2)]
        be=[(P[i]+Pp[i]*sg*t)*t for i in range(2)]
        bl=[sum((gs[i][j]*be[j] for j in range(2)),J.k(0)) for i in range(2)]
        g3=[[gs[0][0],gs[0][1],bl[0]],[gs[1][0],gs[1][1],bl[1]],[bl[0],bl[1],al*al*t*t+be[0]*bl[0]+be[1]*bl[1]]]
        R=scal(g3,3)
        # end data at sigma=0 or 1 (when sig0 is 0 or 1)
        As=[[ (gs[i][j].d(2)-Lie(be,gs)[i][j])/(al*2*t) for j in range(2)] for i in range(2)]
        gsi,_=inv2(gs); Hs=tr(As,gsi).v()
        ex=''
        if sig0==0: ex=' |metric-gamma|=%s H_0-H=%s'%(mp.nstr(max(abs((gs[i][j]-gam[i][j]).v()) for i in range(2) for j in range(2)),3),mp.nstr(Hs-H.v(),3))
        if sig0==1: ex=' |metric-gamma|=%s |A_1-A-t mu gam/2|=%s'%(mp.nstr(max(abs((gs[i][j]-gam[i][j]).v()) for i in range(2) for j in range(2)),3),mp.nstr(max(abs((As[i][j]-A[i][j]-mu*gam[i][j]*t/2).v()) for i in range(2) for j in range(2)),3))
        print('   t=%s R=%s limit=%s (R-limit)/t=%s%s'%(mp.nstr(t,3),mp.nstr(R,12),mp.nstr(lim,12),mp.nstr((R-lim)/t,7),ex))
import sys
for seed in (1,2,3):
    for s0 in (0,mp.mpf('0.3'),mp.mpf('0.75'),1):
        run(seed,s0,['1e-2','1e-4','1e-6'])
