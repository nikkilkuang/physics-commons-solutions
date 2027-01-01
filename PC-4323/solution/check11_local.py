"""Exact checks for Section 12 (completeness of D near its members without symmetry).  Rational arithmetic (python-flint, sympy); about 60 s.
 (a) the explicit family D solves (12.1) (exact in x, rational parameters)
 (b) first variation of the functional (12.2), order by order for random polynomial fields
 (c) dimensions of the spaces of invariant cubics/quartics (characters)
 (d) W_3 and W_4 at AdS2 x S^3: exact values at 18 points, fit to the invariants (over-determined, exact), identity (12.6)
 (e) W_6 on the directions (0,w x S)
 (f) kernel of dQ at the points of C_D with mu != 0 (Lemma 12.3(2))
Frame: e_k = left-invariant fields on the unit sphere S^3 of unit quaternions, [e_i,e_j]=-2 eps_ijk e_k; metric ghat = 4(delta+h)."""
import sys,time,random,itertools
from multiprocessing import Pool
from flint import fmpq_mpoly_ctx,Ordering,fmpq,fmpq_mat
import sympy as sp
r3=range(3); EPS={}
for i,j,k in ((0,1,2),(1,2,0),(2,0,1)): EPS[i,j,k]=1; EPS[j,i,k]=-1
def ep(i,j,k): return EPS.get((i,j,k),0)
def dfac(n): return 1 if n<=0 else n*dfac(n-2)
OK=True
def report(name,ok):
    global OK; OK=OK and bool(ok); print(('ok   ' if ok else 'FAIL ')+name); sys.stdout.flush()
# ---------------------------------------------------------------- polynomials on S^3
class S3:
    """functions = polynomials in x in S^3 modulo |x|^2=1; e_k x = -x q_k ; R_{ak}(x) = a-component of x q_k xbar, e_k R_al = -2 eps_klm R_am"""
    def __init__(s):
        s.ctx=fmpq_mpoly_ctx.get(['x0','x1','x2','x3'],Ordering.degrevlex); s.x=x=s.ctx.gens(); c=s.ctx.constant; s.one,s.zero=c(1),c(0); s.r=s.one-x[1]*x[1]-x[2]*x[2]-x[3]*x[3]; s.rp=[s.one]
        def mul(p,q): return [p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3],p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2],p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1],p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0]]
        un=lambda k,sg=1:[c(sg if a==k+1 else 0) for a in range(4)]; xb=[x[0],-x[1],-x[2],-x[3]]
        s.D=[mul(x,un(k,-1)) for k in r3]; Q=[mul(mul(x,un(k)),xb) for k in r3]; s.R=[[s.red(Q[k][a+1]) for k in r3] for a in r3]
    def red(s,p):
        if p==0: return p
        out={}; hi={}
        for m,c in p.to_dict().items():
            if m[0]<2: out[m]=out.get(m,0)+c
            else: hi.setdefault(m[0]//2,{})[(m[0]%2,)+tuple(m[1:])]=c
        q=s.ctx.from_dict(out)
        for a,dct in hi.items():
            while len(s.rp)<=a: s.rp.append(s.rp[-1]*s.r)
            q+=s.ctx.from_dict(dct)*s.rp[a]
        return q
    def e(s,k,p):
        if p==0: return p
        return s.red(sum((p.derivative(l)*s.D[k][l] for l in range(4)),s.zero))
    def avg(s,p):                 # average over the unit sphere
        t=fmpq(0)
        for m,c in p.to_dict().items():
            if any(a%2 for a in m): continue
            num=den=1
            for a in m: num*=dfac(a-1)
            for j in range(sum(m)//2): den*=4+2*j
            t+=c*fmpq(num,den)
        return t
M=S3(); z=M.zero; R=M.R
class Ser:
    """truncated power series in t with coefficients in the ring of functions"""
    def __init__(a,n,c): a.n=n; a.c=(list(c)+[z]*(n+1))[:n+1]
    def lift(a,b): return b if isinstance(b,Ser) else Ser(a.n,[M.ctx.constant(b)])
    def __add__(a,b): b=a.lift(b); return Ser(a.n,[x+y for x,y in zip(a.c,b.c)])
    __radd__=__add__
    def __neg__(a): return Ser(a.n,[-x for x in a.c])
    def __sub__(a,b): return a+(-a.lift(b))
    def __mul__(a,b):
        if not isinstance(b,Ser): return Ser(a.n,[x*b for x in a.c])
        r=[z]*(a.n+1)
        for i,x in enumerate(a.c):
            if x==0: continue
            for j in range(a.n+1-i):
                if b.c[j]!=0: r[i+j]+=x*b.c[j]
        return Ser(a.n,[M.red(x) for x in r])
    __rmul__=__mul__
    def inv(a):                   # constant term 1
        assert a.c[0]==M.one; r=[M.one]
        for n in range(1,a.n+1): r.append(M.red(sum((-(a.c[i]*r[n-i]) for i in range(1,n+1) if a.c[i]!=0),z)))
        return Ser(a.n,r)
    def exp(a):                   # constant term 0
        assert a.c[0]==0; r=[M.one]
        for n in range(1,a.n+1): r.append(M.red(sum((a.c[i]*r[n-i]*i for i in range(1,n+1) if a.c[i]!=0),z))*fmpq(1,n))
        return Ser(a.n,r)
    def sqrt(a):                  # constant term 1
        assert a.c[0]==M.one; r=[M.one]
        for n in range(1,a.n+1): r.append((a.c[n]-M.red(sum((r[i]*r[n-i] for i in range(1,n)),z)))*fmpq(1,2))
        return Ser(a.n,r)
    def e(a,k): return Ser(a.n,[M.e(k,x) for x in a.c])
def geom(h):
    n=h[0][0].n; O=Ser(n,[]); one=Ser(n,[M.one]); q=[[(one if i==j else O)+h[i][j] for j in r3] for i in r3]
    cof=[[q[(i+1)%3][(j+1)%3]*q[(i+2)%3][(j+2)%3]-q[(i+1)%3][(j+2)%3]*q[(i+2)%3][(j+1)%3] for j in r3] for i in r3]; det=sum((q[0][j]*cof[0][j] for j in r3),O); di=det.inv(); qi=[[cof[j][i]*di for j in r3] for i in r3]
    C=[[[sum((q[l][k]*(-2*ep(i,j,l)) for l in r3 if ep(i,j,l)),O) for k in r3] for j in r3] for i in r3]; dq=[[[q[i][j].e(k) for k in r3] for j in r3] for i in r3]        # C_ijk=g([e_i,e_j],e_k)/4
    low=[[[(dq[j][k][i]+dq[i][k][j]-dq[i][j][k]+C[i][j][k]-C[j][k][i]+C[k][i][j])*fmpq(1,2) for k in r3] for j in r3] for i in r3]                                   # Koszul: g(nabla_i e_j,e_k)/4
    G=[[[sum((low[i][j][k]*qi[k][l] for k in r3),O) for l in r3] for j in r3] for i in r3]; T=[sum((G[i][m][i] for i in r3),O) for m in r3]; Ric=[[None]*3 for _ in r3]
    for k in r3:
        for j in r3:              # Ric(e_k,e_j)=theta^i( R(e_i,e_j)e_k )
            s=O
            for i in r3: s=s+G[j][k][i].e(i)-G[i][k][i].e(j)
            for m in r3:
                s=s+G[j][k][m]*T[m]
                for i in r3:
                    s=s-G[i][k][m]*G[j][m][i]
                    if ep(i,j,m): s=s-G[m][k][i]*(-2*ep(i,j,m))
            Ric[k][j]=s
    return q,qi,det.sqrt(),G,Ric
def curl(A,n): return [A[k]*2+sum((A[j].e(i)*ep(k,i,j) for i in r3 for j in r3 if ep(k,i,j)),Ser(n,[])) for k in r3]        # dA(e_i,e_j)=eps_ijk curl_k
def density(h,u,A,g=None):
    """integrand of (12.2) with respect to the volume of the unit sphere, divided by 8"""
    q,qi,sq,G,Ric=g or geom(h); n=u.n; O=Ser(n,[]); du=[u.e(k) for k in r3]; c=curl(A,n); tr=lambda T:sum((qi[i][j]*T(i,j) for i in r3 for j in r3),O)*fmpq(1,4)
    return (tr(lambda i,j:Ric[i][j])-tr(lambda i,j:du[i]*du[j])*fmpq(3,2)-(u*(-3)).exp()*2+(u*(-4)).exp()*fmpq(3,2)+(u*(-2)).exp()*tr(lambda i,j:A[i]*A[j])*6)*sq-sum((A[k]*c[k] for k in r3),O)*fmpq(3,8)
def eqs(h,u,A,g=None):
    """left minus right sides of (12.1): EE_ij, FF, GG_k (GG=(1/2)GG_k eps_kij theta^i theta^j)"""
    q,qi,sq,G,Ric=g or geom(h); n=u.n; O=Ser(n,[]); du=[u.e(k) for k in r3]; E2,E3,E4=(u*(-2)).exp(),(u*(-3)).exp(),(u*(-4)).exp(); V=(E3*2-E4*fmpq(3,2))*4; c=curl(A,n)
    EE=[[Ric[i][j]-du[i]*du[j]*fmpq(3,2)+E2*A[i]*A[j]*6-V*q[i][j] for j in r3] for i in r3]
    lap=sum((qi[i][j]*(du[j].e(i)-sum((G[i][j][l]*du[l] for l in r3),O)) for i in r3 for j in r3),O)*fmpq(1,4); a2=sum((qi[i][j]*A[i]*A[j] for i in r3 for j in r3),O)*fmpq(1,4)
    return EE,lap+E3*2-E4*2-E2*a2*4,[c[k]-E2*sq*sum((qi[k][m]*A[m] for m in r3),O)*4 for k in r3]
def state(n,h,u,A): return [[Ser(n,h[min(i,j)][max(i,j)]) for j in r3] for i in r3],Ser(n,u),[Ser(n,a) for a in A]
# ---------------------------------------------------------------- (a)
def part_a():
    x,a1,a2=sp.symbols('x a1 a2'); y=1-x; good=True
    for gp,c in ((sp.Rational(3,2),sp.Rational(2,3)),(sp.Rational(1,2),sp.Rational(5,4)),(sp.Rational(7,5),0)):
        E=1; gm=(1+c**2)/gp; Gam=gp*x**2+gm*y**2+(4*gp*gm-2)*x*y; P1=gp**3*x**3+3*gp**2*x**2*y+3*gp*(3*gp*gm-2)*x*y**2+y**3; P2=gm**3*y**3+3*gm**2*x*y**2+3*gm*(3*gp*gm-2)*x**2*y+x**3
        g=sp.diag(Gam/(x*y),0,0); g[1,1]=4*y*P1/Gam**2; g[2,2]=4*x*P2/Gam**2; g[1,2]=g[2,1]=12*x*y*c**2*(gp*x**2+gm*y**2-x*y)/Gam**2; A=sp.Matrix([0,2*c*y*(2*gp*x-y)/Gam,2*c*x*(2*gm*y-x)/Gam])
        gh=(g*Gam**2).applyfunc(sp.cancel); gi=gh.inv().applyfunc(sp.cancel); X=(x,a1,a2); Ga=[[[sp.cancel(sum(gi[l,k]*(sp.diff(gh[k,i],X[j])+sp.diff(gh[k,j],X[i])-sp.diff(gh[i,j],X[k])) for k in r3)/2) for j in r3] for i in r3] for l in r3]
        Ric=lambda i,j:sum(sp.diff(Ga[l][i][j],X[l])-sp.diff(Ga[l][i][l],X[j])+sum(Ga[l][l][m]*Ga[m][i][j]-Ga[l][j][m]*Ga[m][i][l] for m in r3) for l in r3)
        du=sp.diff(Gam,x)/Gam; A2=sp.cancel((A.T*gi*A)[0]); rt=4*Gam**3; good&=sp.cancel(gh.det()-rt**2)==0        # sqrt(det ghat)=4 Gam^3 (E=1), orientation dx dphi1 dphi2
        for i in r3:
            for j in range(i,3): good&=sp.cancel(Ric(i,j)-(sp.Rational(3,2)*du**2 if i==j==0 else 0)+6*A[i]*A[j]/Gam**2-(2/Gam**3-sp.Rational(3,2)/Gam**4)*gh[i,j])==0
        lap=sp.cancel(sp.diff(rt*gi[0,0]*du,x)/rt); good&=sp.cancel(lap+2/Gam**3-2/Gam**4-4*A2/Gam**2)==0
        up=gi*A; good&=sp.cancel(sp.diff(A[1],x)-2/Gam**2*rt*up[2])==0 and sp.cancel(-sp.diff(A[2],x)-2/Gam**2*rt*up[1])==0 and sp.cancel(up[0])==0      # (dA)_{x1}=2e^{-2u} sqrt(g) A^2 , (dA)_{2x}=... A^1
    report('(a) members of D (three parameter values, one electric) solve (12.1), exactly in x',good)
# ---------------------------------------------------------------- (b)
def part_b():
    rnd=random.Random(1); mon=[M.one]+[M.red(M.x[i]*M.x[j]) for i in range(4) for j in range(i,4) if (i,j)!=(0,0)]; rp=lambda:sum((mon[rnd.randrange(len(mon))]*rnd.choice([-1,1,2]) for _ in range(2)),z); n=4; good=True
    for rep in range(2):
        s=state(n,[[[z,rp(),rp()] if i<=j else None for j in r3] for i in r3],[z,rp(),rp()],[[z,rp(),rp()] for k in r3]); h,u,A=s; g=geom(h); q,qi,sq,_,_=g; E=[M.avg(c) for c in density(h,u,A,g).c]; EE,FF,GG=eqs(h,u,A,g); O=Ser(n,[])
        dt=lambda f:Ser(n,[f.c[k]*k for k in range(1,n+1)]); tr=sum((qi[i][j]*EE[i][j] for i in r3 for j in r3),O)*fmpq(1,4); up=lambda T:[[sum((qi[i][a]*qi[j][b]*T[a][b] for a in r3 for b in r3),O) for j in r3] for i in r3]
        N=[[EE[i][j]-q[i][j]*tr*2 for j in r3] for i in r3]; Nu=up(N)      # EE-(1/2)tr(EE) ghat, ghat=4q ; <dghat,N>=(1/16)(4 dh)_{ij}N^{ij}
        dens=(sum((dt(h[i][j])*Nu[i][j] for i in r3 for j in r3),O)*fmpq(-1,4)+dt(u)*FF*3)*sq-sum((dt(A[k])*GG[k] for k in r3),O)*fmpq(6,8)
        good&=all(E[k]*k==M.avg(dens.c[k-1]) for k in range(1,n+1))
    report('(b) d/dt F(s(t)) = -int<dg,EE-tr/2>+3 int du FF-6 int dA^GG, orders 1..4, random polynomial fields',good)
# ---------------------------------------------------------------- (c)
def part_c():
    """number of invariants of SO(3)xSO(3) in Sym^i(1x1) x Sym^j(1x2), by weights"""
    from collections import Counter
    def sym(w,k):
        c=Counter({(0,0,0):1})
        for (a,b) in w:
            d=Counter()
            for (p,q,n),v in c.items():
                for j in range(k-n+1): d[p+j*a,q+j*b,n+j]+=v
            c=d
        return Counter({(p,q):v for (p,q,n),v in c.items() if n==k})
    Wm=[(a,b) for a in (-1,0,1) for b in (-1,0,1)]; Wa=[(a,b) for a in (-1,0,1) for b in (-2,-1,0,1,2)]
    def inv(i,j):
        A,B=sym(Wm,i),sym(Wa,j); c=Counter()
        for (p,q),v in A.items():
            for (r,s),w in B.items(): c[p+r,q+s]+=v*w
        return c[0,0]-c[1,0]-c[0,1]+c[1,1]
    d=[inv(3,0),inv(1,2),inv(4,0),inv(2,2),inv(0,4)]; report('(c) invariants: m^3:%d m a^2:%d | m^4:%d m^2a^2:%d a^4:%d'%tuple(d),d==[1,1,2,5,3])
# ---------------------------------------------------------------- (d)
ix=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
MON=[M.ctx.from_dict({m:1}) for d in (0,2,4) for m in itertools.product(range(d+1),repeat=4) if sum(m)==d and m[0]<=1]
E5=[[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]],[[1,0,0],[0,-1,0],[0,0,0]],[[1,0,0],[0,1,0],[0,0,-2]]]
def kerf(m): return sum((R[a][k]*fmpq(m[a][k]) for a in r3 for k in r3),z)
def kera(S): return [sum((R[a][k]*fmpq(S[a][k][l]) for a in r3 for k in r3),z) for l in r3]
def ka(a,B): return [sum((R[a][k]*E5[B][k][l] for k in r3),z) for l in r3]
BAS=[('h',i,q) for i in range(6) for q in range(len(MON))]+[('u',0,q) for q in range(len(MON))]+[('A',i,q) for i in r3 for q in range(len(MON))]+[('kf',a,k) for a in r3 for k in r3]+[('ka',a,B) for a in r3 for B in range(5)]
def vec(EE,FF,GG,o): return [EE[i][j].c[o] for i,j in ix]+[FF.c[o]]+[GG[i].c[o] for i in r3]
def column(b):
    kind,i,q=b
    if kind=='kf': v=[z]*6+[R[i][q]]+[z]*3
    elif kind=='ka': v=[z]*7+ka(i,q)
    else:
        h={}; u=z; A=[z]*3
        if kind=='h': h[ix[i]]=MON[q]
        elif kind=='u': u=MON[q]
        else: A[i]=MON[q]
        v=vec(*eqs(*state(1,[[[z,h.get((i,j),z)] if i<=j else None for j in r3] for i in r3],[z,u],[[z,A[k]] for k in r3])),1)
    return {(c,)+tuple(m):w for c,p in enumerate(v) for m,w in (p.to_dict().items() if p!=0 else ())}
def st2(v,n,h2={},u2=None,A2=None):
    m,S=v; f=kerf(m); al=kera(S); return state(n,[[[z,z,h2.get((i,j),z)] if i<=j else None for j in r3] for i in r3],[z,f,z if u2 is None else u2],[[z,al[k],z if A2 is None else A2[k]] for k in r3])
def gram(p,q): return M.avg(M.red(p*q))
def value(a):
    v,sol=a; h2={i:z for i in ix}; u2=z; A2=[z]*3
    for c,b in zip(sol,BAS):
        if b[0]=='h': h2[ix[b[1]]]+=MON[b[2]]*c
        elif b[0]=='u': u2+=MON[b[2]]*c
        elif b[0]=='A': A2[b[1]]=A2[b[1]]+MON[b[2]]*c
    for a in r3:                                           # w_2 orthogonal to N_0
        for k in r3: u2-=R[a][k]*(gram(u2,R[a][k])*3)
        for B in range(5): e=ka(a,B); nn=sum((gram(e[l],e[l]) for l in r3),fmpq(0)); c=sum((gram(A2[l],e[l]) for l in r3),fmpq(0))/nn; A2=[A2[l]-e[l]*c for l in r3]
    return [M.avg(c)*16 for c in density(*st2(v,4,h2,u2,A2)).c]                # value/pi^2 by order: 8*2pi^2*average
def cofm(m): return [[m[(a+1)%3][(k+1)%3]*m[(a+2)%3][(k+2)%3]-m[(a+1)%3][(k+2)%3]*m[(a+2)%3][(k+1)%3] for k in r3] for a in r3]
def algebra(m,S,O):
    """cof m, P, T, sums of squares; works for numbers and for polynomials (O=zero)"""
    J=lambda k,s:[[sum((s[l][j]*(-ep(k,i,l))+s[i][l]*ep(k,l,j) for l in r3),O) for j in r3] for i in r3]                       # [L_k,S], (L_k)_ij=-eps_kij
    ip=lambda s,t:sum((s[i][j]*t[i][j] for i in r3 for j in r3),O); lin=lambda cs,ts:[[sum((c*t[i][j] for c,t in zip(cs,ts)),O) for j in r3] for i in r3]; c=cofm(m); JS=[[J(k,S[b]) for k in r3] for b in r3]
    P=[[ip(S[(a+1)%3],JS[(a+2)%3][k]) for k in r3] for a in r3]                                                                  # (1/2)eps_abc<S^b,[L_k,S^c]>
    ma=[[lin(m[a],JS[b]) for b in r3] for a in r3]; mx=[lin([m[(a+1)%3][k],-m[(a+2)%3][k]],[S[(a+2)%3],S[(a+1)%3]]) for a in r3 for k in r3]
    T=[[[ma[(b+2)%3][(b+1)%3][i][j]*(-1)*(-1)*ep((b+2)%3,b,(b+1)%3)+ma[(b+1)%3][(b+2)%3][i][j]*ep((b+1)%3,b,(b+2)%3) for j in r3] for i in r3] for b in r3]          # T^b=eps_abc [m_a.L,S^c]
    I=[sum((ip(q,q) for r in ma for q in r),O),sum((ip(q,q) for q in mx),O),sum((ip(t,t) for t in T),O)]; wed=sum((ip(S[a],S[a])*ip(S[b],S[b])-ip(S[a],S[b])*ip(S[a],S[b]) for a in r3 for b in range(a+1,3)),O)
    dot=lambda p,q:sum((p[a][k]*q[a][k] for a in r3 for k in r3),O); return c,P,T,I,wed,dot,ip
def part_d(pool):
    rnd=random.Random(3); sy=lambda c:[[sum(c[B]*E5[B][i][j] for B in range(5)) for j in r3] for i in r3]; Z=[[0]*3]*3; g=lambda:rnd.choice([-2,-1,0,0,1,2])
    pts=[([[1,0,0],[0,1,0],[0,0,1]],[Z,Z,Z]),(Z,[sy([1,0,0,0,0]),sy([0,1,0,0,0]),sy([0,0,1,0,0])]),(Z,[sy([0,0,0,1,0]),sy([0,0,0,0,1]),Z])]+[([[g() for k in r3] for a in r3],[sy([g() for B in range(5)]) for a in r3]) for _ in range(15)]
    cols=pool.map(column,BAS,chunksize=8); rhs=[{(c,)+tuple(m):-w for c,p in enumerate(vec(*eqs(*st2(v,2)),2)) for m,w in (p.to_dict().items() if p!=0 else ())} for v in pts]; nb=len(BAS); al=cols+rhs; keys=sorted(set().union(*[set(c) for c in al]))
    first=all(all(p==0 for p in vec(*eqs(*st2(v,1)),1)) for v in pts); A=fmpq_mat(len(keys),nb+len(pts),[al[j].get(k,0) for k in keys for j in range(nb+len(pts))]); Q,rk=A.rref(); piv=[next(j for j in range(nb+len(pts)) if Q[i,j]!=0) for i in range(rk)]
    L=fmpq_mat(len(keys),nb-24,[cols[j].get(k,0) for k in keys for j in range(nb-24)]); report('(d) N_0 solves the linearised equations; kernel on polynomials of degree <=4: %d = 99+24; second order solvable modulo N_0'%(nb-24-L.rank()),first and nb-24-L.rank()==123 and max(piv)<nb)
    sols=[]
    for q in range(len(pts)):
        s=[fmpq(0)]*nb
        for i,j in enumerate(piv): s[j]=Q[i,nb+q]
        sols.append(s)
    W=pool.map(value,list(zip(pts,sols))); rows3=[]; rows4=[]; good=all(w[0]==16 and w[1]==w[2]==0 for w in W)
    for (m,S),w in zip(pts,W):
        m=[[fmpq(x) for x in r] for r in m]; S=[[[fmpq(x) for x in r] for r in s] for s in S]; c,P,T,I,wed,dot,ip=algebra(m,S,fmpq(0)); a2=sum((ip(s,s) for s in S),fmpq(0)); m2=dot(m,m)
        rows3+=[sum((m[0][k]*c[0][k] for k in r3),fmpq(0)),dot(m,P),w[3]]; rows4+=[dot(c,c),dot(c,P),*I,dot(P,P),wed,m2*m2,m2*a2,a2*a2,w[4]]
    X,rk=fmpq_mat(len(pts),3,rows3).rref(); c3=[X[i,2] for i in range(2)]; report('    W_3/pi^2 = %s det m + %s <m,P>   (18 points, rank %d)'%(c3[0],c3[1],rk),rk==2 and c3==[-112,8])
    X,rk=fmpq_mat(len(pts),11,rows4).rref(); c4=[X[i,10] for i in range(10)]; ex=[fmpq(38),fmpq(-10,3),fmpq(-2),fmpq(-2,3),fmpq(5,3),fmpq(-1,6),fmpq(-1,3),0,0,0]; report('    W_4/pi^2 = (%s).(|cof m|^2,<cof m,P>,I1,I2,I3,|P|^2,|a^a|^2,|m|^4,|m|^2|a|^2,|a|^4)   (rank %d)'%(', '.join(map(str,c4)),rk),rk==10 and c4==ex and good)
    # identity (12.6) and the gradient of W_3 as polynomial identities in the 24 coordinates
    names=['m%d%d'%(a,k) for a in r3 for k in r3]+['s%d%d'%(a,B) for a in r3 for B in range(5)]; ctx=fmpq_mpoly_ctx.get(names,Ordering.degrevlex); gen=ctx.gens(); O=ctx.constant(0); m=[[gen[3*a+k] for k in r3] for a in r3]; s=[[gen[9+5*a+B] for B in range(5)] for a in r3]
    S=[[[sum((s[a][B]*E5[B][i][j] for B in range(5)),O) for j in r3] for i in r3] for a in r3]; c,P,T,I,wed,dot,ip=algebra(m,S,O); W3=sum((m[0][k]*c[0][k] for k in r3),O)*(-112)+dot(m,P)*8
    dm=[[c[a][k]*(-112)+P[a][k]*8 for k in r3] for a in r3]; good=all(W3.derivative(3*a+k)==dm[a][k] for a in r3 for k in r3) and all(W3.derivative(9+5*a+B)==ip(T[a],[[ctx.constant(E5[B][i][j]) for j in r3] for i in r3])*8 for a in r3 for B in range(5))
    F=fmpq; W4=dot(c,c)*38-dot(c,P)*F(10,3)-I[0]*2-I[1]*F(2,3)+I[2]*F(5,3)-dot(P,P)*F(1,6)-wed*F(1,3); Sig=dot(c,c)*F(124,3)+I[0]*2+I[1]*F(2,3)+wed*F(1,3)
    report('    gradient of W_3 and identity (12.6), as polynomial identities',good and W4==-Sig-dot(c,dm)-dot(dm,dm)*F(1,384)+I[2]*64*F(5,192))
# ---------------------------------------------------------------- (e)
def solve(basis,op,rhs):
    cols=[op(b) for b in basis]+[rhs]; keys={}
    for j,v in enumerate(cols):
        for q,p in enumerate(v):
            if p!=0:
                for m,c in p.to_dict().items(): keys.setdefault((q,)+tuple(m),{})[j]=c
    nb=len(basis); X,rk=fmpq_mat(len(keys),nb+1,[r.get(j,0) for r in keys.values() for j in range(nb+1)]).rref(); s=[fmpq(0)]*nb
    for i in range(rk):
        j=next(j for j in range(nb+1) if X[i,j]!=0)
        if j==nb: return None
        s[j]=X[i,nb]
    return s
def w6(q):
    S=[[q[0],0,0],[0,q[1],0],[0,0,-q[0]-q[1]]]; n=[R[2][k] for k in r3]; al=[sum((n[k]*S[k][l] for k in r3),z) for l in r3]; m2=[M.one]+[M.red(p) for p in (n[1]*n[1],n[2]*n[2],n[0]*n[1],n[0]*n[2],n[1]*n[2])]; m3=n+[M.red(n[i]*n[j]*n[k]) for i in r3 for j in range(i,3) for k in range(j,3) if not i==j==0]
    st=lambda h2,u2,A1,A3,N:state(N,[[[z,z,h2.get((i,j),z)] if i<=j else None for j in r3] for i in r3],[z,z,u2],[[z,A1[k],z,A3[k]] for k in r3]); b2=[('h',i,p) for i in ix for p in m2]+[('u',0,p) for p in m2]; b3=[(i,p) for i in r3 for p in m3]
    s=solve(b2,lambda b:vec(*eqs(*st({b[1]:b[2]} if b[0]=='h' else {},b[2] if b[0]=='u' else z,[z]*3,[z]*3,2)),2)[:7],[-p for p in vec(*eqs(*st({},z,al,[z]*3,2)),2)[:7]])
    if s is None: return None
    h2={i:z for i in ix}; u2=z
    for c,b in zip(s,b2):
        if b[0]=='h': h2[b[1]]+=b[2]*c
        else: u2+=b[2]*c
    s=solve(b3,lambda b:[g.c[1] for g in eqs(*st({},z,[b[1] if k==b[0] else z for k in r3],[z]*3,1))[2]],[-g.c[3] for g in eqs(*st(h2,u2,al,[z]*3,3))[2]])
    if s is None: return None
    A3=[z]*3
    for c,(i,p) in zip(s,b3): A3[i]=A3[i]+p*c
    f=st(h2,u2,al,A3,6); r=eqs(*[f[0],f[1],f[2]]); assert all(p==0 for o in range(4) for p in vec(*r,o)); return [M.avg(c)*16 for c in density(*f).c]
def part_e(pool):
    qs=[(1,-1),(1,1),(2,1),(3,1),(1,-2)]; W=pool.map(w6,qs); D=[((a-b)*(b+a+b)*(-a-b-a))**2 for a,b in qs]; good=all(w is not None and w[0]==16 and all(x==0 for x in w[1:6]) and w[6]==fmpq(-4,15)*d for w,d in zip(W,D)); report('(e) W_6(0,w x S)/pi^2 = -(4/15) Disc(S): values %s, Disc %s'%([str(w[6]) for w in W],D),good)
# ---------------------------------------------------------------- (f)
def part_f():
    names=['m%d%d'%(a,k) for a in r3 for k in r3]+['s%d%d'%(a,B) for a in r3 for B in range(5)]; good=True
    ctx=fmpq_mpoly_ctx.get(names,Ordering.degrevlex); gen=ctx.gens(); O=ctx.constant(0); m=[[gen[3*a+k] for k in r3] for a in r3]; S=[[[sum((gen[9+5*a+B]*E5[B][i][j] for B in range(5)),O) for j in r3] for i in r3] for a in r3]; c,P,T,I,wed,dot,ip=algebra(m,S,O); Sig=dot(c,c)*fmpq(124,3)+I[0]*2+I[1]*fmpq(2,3)+wed*fmpq(1,3)
    for mu,lam in ((1,0),(1,1),(2,-3),(-1,5)):
        pt=[fmpq(0)]*24; pt[8]=fmpq(mu); pt[23]=fmpq(lam); ev=lambda p:sum((co*prod(pt,mm) for mm,co in p.to_dict().items()),fmpq(0)) if p!=0 else fmpq(0)
        H=fmpq_mat(24,24,[ev(Sig.derivative(i).derivative(j)) for i in range(24) for j in range(24)]); good&=H.rank()==18 and ev(Sig)==0
    report('(f) Hessian of Sigma at (mu e3e3, lam e3xS3), mu!=0: rank 18 = 24-6',good)
def prod(pt,mm):
    r=fmpq(1)
    for x,e in zip(pt,mm):
        if e: r*=x**e
    return r
if __name__=='__main__':
    t0=time.time(); part_c(); part_f(); part_b(); part_a()
    with Pool(8) as pool: part_e(pool); part_d(pool)
    print('ALL OK' if OK else 'FAILED','%.0fs'%(time.time()-t0)); sys.exit(0 if OK else 1)
