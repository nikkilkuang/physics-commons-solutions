"""Direct test of the approximate solutions behind Theorem 3 (dyonic, S^3, n=2..16) and Theorem 5 (magnetic, #^3(S^1xS^2)) against the full five-dimensional field equations
     R_mn = 2( F_ma F_n^a - g_mn F^2/6 ) ,    d*F + (2/sqrt3) F^F = 0 ,   orientation dv^dr^vol_H .
Only the five-dimensional metric  Gamma(-r^2 dv^2+2 dv dr)+gamma  and  F = (sqrt3/2)(e dr^dv + *b)  enter; they are built from the stored coefficients (one_u1/data/ubar_n*.json with (10.1), (10.2);
connected_sum/ubar.json with (11.9), (11.10)) by truncated power series (mpmath, 50 digits), so all derivatives are exact derivatives of the stored functions. None of the reduced equations (10.3), (11.1) is used.
The residual is the truncation error of the stored functions; that exact solutions exist near them is proved in Sections 10 and 11, not here.
Controls: opposite orientation (dyonic case), and a change of gamma by one per cent of a smooth function."""
import json,random,sys,os
from itertools import permutations
import mpmath as mp
from mpmath import mpf
mp.mp.dps=50; N=4; HERE=os.path.dirname(os.path.abspath(__file__))
def fmax(v):                                # maximum; stops at nan and inf (Python's max ignores nan)
    v=list(v)
    if not all(mp.isfinite(t) for t in v): raise ArithmeticError('non-finite residual')
    return max(v)
# ---------- truncated power series in two variables, total degree <= N
IX=[(i,j) for i in range(N+1) for j in range(N+1-i)]
class S:
    __slots__=('c',)
    def __init__(s,c): s.c=c
    def __add__(s,o):
        if isinstance(o,S): return S({k:s.c[k]+o.c[k] for k in IX})
        c=dict(s.c); c[0,0]=c[0,0]+o; return S(c)
    __radd__=__add__
    def __neg__(s): return S({k:-v for k,v in s.c.items()})
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,S): return S({k:v*o for k,v in s.c.items()})
        c={k:mpf(0) for k in IX}
        for (i,j),v in s.c.items():
            if v!=0:
                for (k,l),w in o.c.items():
                    if i+j+k+l<=N and w!=0: c[i+k,j+l]+=v*w
        return S(c)
    __rmul__=__mul__
    def comp(s,co):       # sum_k co[k] (s-s0)^k
        h=S(dict(s.c)); h.c[0,0]=mpf(0); r=con(co[N])
        for k in range(N-1,-1,-1): r=r*h+co[k]
        return r
    def inv(s): a=s.c[0,0]; return s.comp([(-1)**k/a**(k+1) for k in range(N+1)])
    def __truediv__(s,o): return s*o.inv() if isinstance(o,S) else s*(1/mpf(o))
    def __rtruediv__(s,o): return s.inv()*o
    def d(s,q):           # derivative; the top degree is lost
        c={k:mpf(0) for k in IX}
        for (i,j),v in s.c.items():
            if q==0 and i>0: c[i-1,j]+=i*v
            if q==1 and j>0: c[i,j-1]+=j*v
        return S(c)
    def int0(s):          # integral over the first variable from the base point
        c={k:mpf(0) for k in IX}
        for (i,j),v in s.c.items():
            if i+j+1<=N: c[i+1,j]=v/(i+1)
        return S(c)
def con(v): return S({k:(mpf(v) if k==(0,0) else mpf(0)) for k in IX})
def var(q,v): r=con(v); r.c[(1,0) if q==0 else (0,1)]=mpf(1); return r
def fexp(s): e=mp.exp(s.c[0,0]); return s.comp([e/mp.factorial(k) for k in range(N+1)])
def flog(s): a=s.c[0,0]; return s.comp([mp.log(a)]+[-(-1)**k/(k*a**k) for k in range(1,N+1)])
def fpow(s,p): a=s.c[0,0]; return s.comp([mp.binomial(p,k)*a**(p-k) for k in range(N+1)])
def ch(s): e=fexp(s); return (e+1/e)*mpf(.5)
def sh(s): e=fexp(s); return (e-1/e)*mpf(.5)
# ---------- 5D equations from the 2-jet of g and the 1-jet of F; X=(v,r,x2,x3,x4), the functions depend on r (explicitly) and on two of the last three coordinates
R5=range(5); Z0=mpf(0)
def residual(Gam,gam,e,A,vs,r):
    """gam: dict of series gamma_ab (a<=b in 2..4), A: dict of series A_a, vs: coordinates of the two series variables; returns residuals in units of the largest term"""
    ser={(0,0):(Gam,-r*r,-2*r,-2),(0,1):(Gam,mpf(1),Z0,Z0)}; ser.update({k:(v,mpf(1),Z0,Z0) for k,v in gam.items()})
    g=mp.zeros(5); dg=[[[Z0]*5 for _ in R5] for _ in R5]; d2=[[[[Z0]*5 for _ in R5] for _ in R5] for _ in R5]; e1=[(1,0),(0,1)]
    for (a,b),(f,p,p1,p2) in ser.items():
        for i,j in {(a,b),(b,a)}:
            g[i,j]=f.c[0,0]*p; dg[i][j][1]=f.c[0,0]*p1; d2[i][j][1][1]=f.c[0,0]*p2
            for q in (0,1):
                dg[i][j][vs[q]]=f.c[e1[q]]*p; d2[i][j][1][vs[q]]=d2[i][j][vs[q]][1]=f.c[e1[q]]*p1
                d2[i][j][vs[q]][vs[q]]=2*f.c[(2,0) if q==0 else (0,2)]*p
            d2[i][j][vs[0]][vs[1]]=d2[i][j][vs[1]][vs[0]]=f.c[1,1]*p
    k=mp.sqrt(3)/2; F=mp.zeros(5); dF=[[[Z0]*5 for _ in R5] for _ in R5]; F[1,0]=k*e; F[0,1]=-k*e
    for q in (0,1):
        for b in A:
            f=A[b].d(q); a=vs[q]              # d_a A_b dx^a^dx^b
            for (i,j,sg) in ((a,b,1),(b,a,-1)):
                F[i,j]+=sg*k*f.c[0,0]
                for q2 in (0,1): dF[i][j][vs[q2]]+=sg*k*f.c[e1[q2]]
    gi=g**-1; Gl=[[[(dg[a][b][c]+dg[a][c][b]-dg[b][c][a])/2 for c in R5] for b in R5] for a in R5]
    dGl=[[[[(d2[a][b][c][d]+d2[a][c][b][d]-d2[b][c][a][d])/2 for d in R5] for c in R5] for b in R5] for a in R5]
    Gu=[[[mp.fsum(gi[a,m]*Gl[m][b][c] for m in R5) for c in R5] for b in R5] for a in R5]
    riem=lambda a,b,c,d: dGl[a][b][d][c]-dGl[a][b][c][d]+mp.fsum(Gl[m][a][d]*Gu[m][b][c]-Gl[m][a][c]*Gu[m][b][d] for m in R5)
    nz=[(a,c) for a in R5 for c in R5 if gi[a,c]!=0]; Ric=mp.matrix(5,5)
    for b in R5:
        for d in R5: Ric[b,d]=mp.fsum(gi[a,c]*riem(a,b,c,d) for a,c in nz)
    FF=F*gi*F.T; F2=mp.fsum(gi[a,c]*FF[a,c] for a in R5 for c in R5)
    # orthonormal size: components are compared after division by sqrt(|g_aa g_bb|) (v,r: by the block Gam)
    w=[mp.sqrt(abs(g[0,0])+abs(g[0,1])),mp.sqrt(abs(g[0,1]))]+[mp.sqrt(g[a,a]) for a in (2,3,4)]
    E=fmax(abs(Ric[a,b]-2*(FF[a,b]-g[a,b]*F2/6))/(w[a]*w[b]) for a in R5 for b in R5); sc=fmax(abs(Ric[a,b])/(w[a]*w[b]) for a in R5 for b in R5)
    # d*F+(2/sqrt3)F^F=0  <=>  nabla_m F^{mn} = (1/(2 sqrt3 sqrt|g|)) [n a b c d] F_ab F_cd , (v,r,x2,x3,x4) positively oriented; the second number belongs to the opposite orientation
    cov=lambda m,n,c: dF[m][n][c]-mp.fsum(Gu[q][c][m]*F[q,n]+Gu[q][c][n]*F[m,q] for q in R5)
    div=[mp.fsum(gi[c,m]*cov(m,n,c) for m,c in nz) for n in R5]; up=[mp.fsum(gi[n,q]*div[q] for q in R5) for n in R5]; sq=mp.sqrt(abs(mp.det(g))); M=[]
    def eps(p): return (-1)**sum(p[i]>p[j] for i in R5 for j in range(i+1,5))
    cs=[mp.fsum(eps((n,)+p)*F[p[0],p[1]]*F[p[2],p[3]] for p in permutations([i for i in R5 if i!=n]))/(2*mp.sqrt(3)*sq) for n in R5]
    for sg in (-1,1): M.append(fmax(abs(up[n]+sg*cs[n])*w[n] for n in R5))
    return E,sc,M
# ---------- Theorem 3
def load3(n):
    d=json.load(open(os.path.join(HERE,'one_u1/data/ubar_n%d.json'%n))); lf=mp.loggamma; out={}
    for nm in 'tsr': out[nm]={int(j):[mpf(float.fromhex(c))*mp.exp((lf(l+int(j)*(n+1)+1)+lf(l+1)-lf(l+int(j)+1)-lf(l+int(j)*n+1))/2) for l,c in enumerate(v)] for j,v in d[nm].items()}
    return out,d['K']
def ev3(co,n,x0,th0):       # t, s, r as power series at (x0,th0)
    x=var(0,x0); y=1-x; z=2*x-1; th0=mpf(th0); js=sorted({j for nm in 'tsr' for j in co[nm]}); f={nm:con(0) for nm in 'tsr'}
    for j in js:
        a,b=j,j*n; Lm=max(len(co[nm].get(j,[])) for nm in 'tsr'); acc={nm:con(0) for nm in 'tsr' if j in co[nm]}; p0=None; p=con(1)
        for l in range(Lm):
            for nm in acc:
                if l<len(co[nm][j]): acc[nm]=acc[nm]+p*co[nm][j][l]
            q=l+1
            if q==1: p0,p=p,(a+1)+(z-1)*(mpf(a+b+2)/2)
            else:
                h=2*q+a+b; p0,p=p,((z*(h*(h-2))+(a*a-b*b))*p*(h-1)-p0*(2*(q+a-1)*(q+b-1)*h))/(2*q*(q+a+b)*(h-2))
        cs=S({k:(mpf(j)**k[1]/mp.factorial(k[1])*mp.cos(j*th0+k[1]*mp.pi/2) if k[0]==0 else Z0) for k in IX}); pre=(fpow(x,mpf(j*n)/2)*fpow(y,mpf(j)/2) if j else con(1))*cs
        for nm in acc: f[nm]=f[nm]+acc[nm]*pre
    return f
def horizon3(co,n,x0,th0,pert=0):   # (10.1), (10.2), (10.4); coordinates (tau,x,theta) = 2,3,4
    f=ev3(co,n,x0,th0); t,s,r=f['t'],f['s'],f['r']; x=var(0,x0); y=1-x; L=n*y+x; m=2*mp.sqrt(n); c=ch(r); V=m/c; al=m*sh(r)/c; Gam=fexp(t)*c; om=fexp(s)*c
    if pert: om=om*(1+x*x*mpf(pert))
    kap=(-m*m-3*al*al)/(Gam*V*V*V); W=(kap*om/(2*L)).int0(); gxx=om/(4*x*y); gthth=om*x*y/(L*L); H=Gam/(2*V)
    gam={(2,2):V*V,(2,4):V*V*W,(4,4):V*V*W*W+gthth,(3,3):gxx}
    A={2:al,3:H*L/(2*x*y)*al.d(1),4:al*W-H*(2*x*y/L)*al.d(0)}
    return Gam,gam,mpf(1),A,(3,4)
# ---------- Theorem 5
def load5():
    d=json.load(open(os.path.join(HERE,'connected_sum/ubar.json'))); return {k:[mpf(int(v))/mpf(2)**80 for v in d[k]] for k in 'ABC'},d['m'],d['mq'],mpf(d['a0_frac'][0])/d['a0_frac'][1]
def leg(t,n):
    P=[t*0+1,t]
    for k in range(1,n): P.append((t*P[k]*(2*k+1)-P[k-1]*k)/(k+1))
    return P
def horizon5(D,x0,Y0,pert=0):       # (11.9), (11.10); coordinates (psi,x,Y) = 2,3,4
    c,m,mq,a=D; ij=[(i,j) for i in range(mq) for j in range(mq) if i+j<mq]; x=var(0,x0); Y=var(1,Y0); one=con(1)
    NN=lambda P,j: P[0] if j==0 else P[2*j+2]-P[2*j]*(mpf((2*j+2)*(2*j+3))/((2*j)*(2*j+1)))
    TT=lambda P,j: P[2*j+3]-P[2*j+1]*(mpf((2*j+3)*(2*j+4))/((2*j+1)*(2*j+2))); DD=lambda P,j: P[2*j+2]-P[2*j]; nl=2*m+4
    Px,PY,P1,P0=leg(x/a,nl),leg(Y,nl),leg(mpf(1),nl),leg(mpf(0),nl)
    def fac(co,B,P,skip=()):        # for each i the sum over j
        return [sum((B(P,j)*co[i*m+j] for j in range(m) if (i,j) not in skip),P[0]*0) for i in range(m)]
    def two(co,B,P,skip=()): v=fac(co,B,P,skip); return sum((NN(Px,i)*v[i] for i in range(m)),con(0))
    q2=lambda co: sum((fpow(x/a,2*i)*fpow(Y,2*j)*co[k] for k,(i,j) in enumerate(ij)),con(0)); n2=m*m; sb=c['B'][n2]; Cq=[sb]+c['C'][n2+1:]
    rho2=x*x+Y*Y; re=fpow(rho2,mpf(.5))*fpow(1-x*x/(a*a),2)*fpow(1-Y*Y,2)
    sT=two(c['A'],TT,PY)+re*Y*q2(c['A'][n2:]); phi=two(c['B'],NN,PY)+re*q2(c['B'][n2:]); sT1,phi1=two(c['A'],TT,P1),two(c['B'],NN,P1)
    # C_00 from 2 lim rho e^(Lam-3 phi) = -sb at O
    at=lambda co,B,P,skip=(): sum(NN(P0,i)*v for i,v in enumerate(fac(co,B,P,skip))); lam0=mp.log(1+1/(2*a*a))/2+2*at(c['B'],NN,P1)+2*at(c['A'],TT,P1)+1+at(c['C'],DD,P0,((0,0),))
    C00=(mp.log(-sb/2)-lam0+3*at(c['B'],NN,P0))/DD(P0,0)
    Nf=lambda Y_: (x*x+Y_*Y_)*(1-(x*x-Y_*Y_)/(2*a*a)); Lam=flog(Nf(Y)/Nf(one))*mpf(-.5)+2*phi1+2*sT1+1+two(c['C'],DD,PY,((0,0),))+DD(PY,0)*C00+re*q2(Cq)
    sig=flog((1-Y)/(1+Y))+Y/2+sT; Gam=fexp(phi); V=1/ch(sig); om=fexp(Lam-2*phi)
    if pert: om=om*(1+x*x*mpf(pert))
    return Gam,{(2,2):V*V,(3,3):om,(4,4):om},mpf(0),{2:-1*sh(sig)*V},(3,4)      # *b = V dpsi^dtheta = d(cos(theta) ... ) : cos theta = -tanh sigma
def test3(n):
    rnd=random.Random(100+n); co,K=load3(n); wE=wM=br=oth=0; lo=mp.inf
    for q in range(5):
        x0,th0=mpf(rnd.randint(8,92))/100,mpf(rnd.randint(-300,300))/100; h=horizon3(co,n,x0,th0); E,sc,M=residual(*h,mpf('0.7')); wE=max(wE,E); wM=max(wM,M[0]); lo=min(lo,sc); oth=max(oth,M[1]); br=max(br,abs(h[3][2].c[0,1]))
    Ep=residual(*horizon3(co,n,x0,th0,.01),mpf('0.7'))[0]; ok=wE<1e-5 and wM<1e-5 and oth>100*wM and Ep>100*wE; f=lambda v: mp.nstr(v,2)
    return ok,'Theorem 3, n=%2d (K=%d): Einstein %-8s Maxwell %-8s | Ricci >= %-6s max|d_theta A(K)| %-6s | controls: opposite orientation %-7s gamma_B changed by 1%% %-7s | %s'%(n,K,f(wE),f(wM),f(lo),f(br),f(oth),f(Ep),'ok' if ok else 'FAILED')
def test5(_):
    rnd=random.Random(7); D=load5(); wE=wM=0; lo=mp.inf; f=lambda v: mp.nstr(v,2)
    for q in range(8):
        x0,Y0=D[3]*rnd.randint(8,92)/100,mpf(rnd.randint(8,92))/100; E,sc,M=residual(*horizon5(D,x0,Y0),mpf('0.7')); wE=max(wE,E); wM=max(wM,max(M)); lo=min(lo,sc)
    Ep=residual(*horizon5(D,x0,Y0,.01),mpf('0.7'))[0]; ok=wE<1e-5 and wM<1e-5 and Ep>100*wE
    return ok,'Theorem 5:             Einstein %-8s Maxwell %-8s | Ricci >= %-6s | control: gamma_B changed by 1%% %-7s | %s'%(f(wE),f(wM),f(lo),f(Ep),'ok' if ok else 'FAILED')
def job(t): return test5(0) if t==0 else test3(t)
if __name__=='__main__':
    from multiprocessing import Pool
    ns=[int(v) for v in sys.argv[1:]] or list(range(2,17)); bad=0
    print('largest residuals of the 5D Einstein and Maxwell-Chern-Simons equations at random points, orthonormal scale')
    with Pool(4) as p:
        for ok,l in p.imap(job,ns+[0]): print(l,flush=True); bad+=not ok
    print('ALL OK' if not bad else 'FAILED'); raise SystemExit(bool(bad))
