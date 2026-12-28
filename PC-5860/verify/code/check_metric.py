"""Independent check of the summed metric: build g(t,phi,s,x) from the partial sum of the series (conformal_series.py),
compute its full 4D Ricci tensor from exact first and second derivatives (no use of the reduced equations), print Ric-lam*g.
usage: check_metric.py key M K bits"""
import sys, time
from conformal_series import *
def ricci(g,dg,ddg):   # g[a][b], dg[a][b][c], ddg[a][b][c][d]; coordinates 0,1 ignorable
    R=range(4); G=arb_mat([[g[a][b] for b in R] for a in R]).inv(); gi=[[G[a,b] for b in R] for a in R]
    low=[[[(dg[e][b][c]+dg[e][c][b]-dg[b][c][e])/2 for c in R] for b in R] for e in R]
    Gm=[[[sum((gi[a][e]*low[e][b][c] for e in R),arb(0)) for c in R] for b in R] for a in R]
    dgi=[[[-sum((gi[a][e]*dg[e][f][c]*gi[f][b] for e in R for f in R),arb(0)) for c in R] for b in R] for a in R]
    def dGm(a,b,c,d): return sum((dgi[a][e][d]*low[e][b][c]+gi[a][e]*(ddg[e][b][c][d]+ddg[e][c][b][d]-ddg[b][c][e][d])/2 for e in R),arb(0))
    return [[sum((dGm(a,b,c,a)-dGm(a,b,a,c) for a in R),arb(0))+sum((Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in R for e in R),arb(0)) for c in R] for b in R]
class J2:  # truncated Taylor jets in (s,x): value,s,x,ss,sx,xx
    __slots__=('c',)
    def __init__(o,c): o.c=[arb(q) for q in c]
    def __add__(o,p): p=p if isinstance(p,J2) else J2([p,0,0,0,0,0]); return J2([u+v for u,v in zip(o.c,p.c)])
    __radd__=__add__
    def __neg__(o): return J2([-u for u in o.c])
    def __sub__(o,p): return o+(-p if isinstance(p,J2) else -arb(p))
    def __mul__(o,p):
        if not isinstance(p,J2): return J2([u*p for u in o.c])
        a,b=o.c,p.c
        return J2([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])
    __rmul__=__mul__
    def fn(o,f,f1,f2): a=o.c; return J2([f,f1*a[1],f1*a[2],f2*a[1]**2+f1*a[3],f2*a[1]*a[2]+f1*a[4],f2*a[2]**2+f1*a[5]])
    def exp(o): e=o.c[0].exp(); return o.fn(e,e,e)
    def inv(o): i=1/o.c[0]; return o.fn(i,-i*i,2*i**3)
def rroot(tt,n):  # r=t^{1/n}; t<0 means r<0 (n odd): all functions are power series in r, so the same formulas give the metric on the other side of the horizon
    if float(arb(tt))>0: return arb(tt).root(n)
    assert n%2==1; return -(-arb(tt)).root(n)
def fields(S,K,tt,x):
    """jets of a,b,c,h at r=t^{1/n0}; s=log r"""
    x=arb(x); T,D,DD=cheb_table([x],2*S.M+2); M=S.M; o=1-x*x; out=[]
    for q in range(4):
        J=[arb(0)]*6
        for k in range(1,K+1):
            c=S.c[k-1][q*M:(q+1)*M]
            if q<3: v=[sum((c[j]*W[0][S.te(j)] for j in range(M)),arb(0)) for W in (T,D,DD)]
            else:
                p=[sum((c[j]*W[0][S.to(j)] for j in range(M)),arb(0)) for W in (T,D,DD)]; v=[o*p[0],-2*x*p[0]+o*p[1],-2*p[0]-4*x*p[1]+o*p[2]]
            n=arb(S.n0*k); tk=tt**k
            for i,u in enumerate((v[0],n*v[0],v[1],n*n*v[0],n*v[1],v[2])): J[i]+=tk*u
        out.append(J2(J))
    return out
def metric(S,K,tt,x):
    lam,d,E,z=S.lam,S.d,S.E,S.z; j=(3+z)/(3-z); w=z.sqrt(); xj=J2([x,0,1,0,0,0]); B=J2([1,0,0,0,0,0])+z*(xj*xj)
    p0=(J2([1,0,0,0,0,0])-xj*xj)*(J2([1,0,0,0,0,0])+d*(xj*xj)); r=rroot(tt,S.n0); rj=J2([r,r,0,r,0,0])
    a,b,c,h=fields(S,K,tt,x); X=(j*j)*(p0*B.inv())*(b+2*a).exp(); rho2X=E*(B*rj*rj)*(-1*b).exp()     # rho^2/X
    ek=(1/E)*B*(b+c).exp()                                                                            # e^kappa
    # A: A_s=(rho/X^2) Y_theta ; expand in powers r^{1+n0 k}: need (rho/X^2)Y_theta as a series -> done by order
    A=J2(Aseries(S,K,tt,x,r))
    G=[[None]*4 for _ in range(4)]; O=J2([0]*6)
    G[0][0]=-rho2X+X*A*A; G[0][1]=G[1][0]=-(X*A); G[1][1]=X; G[2][2]=ek; G[3][3]=ek*(E*p0.inv())
    for a_ in range(4):
        for b_ in range(4):
            if G[a_][b_] is None: G[a_][b_]=O
    return G
def polymul(p,q,K): 
    r=[arb(0)]*(K+1)
    for i,u in enumerate(p):
        for j,v in enumerate(q):
            if i+j<=K: r[i+j]+=u*v
    return r
def expser(u,K):
    e=[arb(1)]+[arb(0)]*K
    for k in range(1,K+1): e[k]=sum((j*u[j]*e[k-j] for j in range(1,k+1)),arb(0))/k
    return e
def Acoef(S,K,x):
    """coefficients A_k(x), k=0..K:  A=sum A_k r^{1+n0k}, from A_s=(rho/X^2) Y_theta only"""
    x=arb(x); z=S.z; j=(3+z)/(3-z); w=z.sqrt(); B=1+z*x*x; T,D,_=cheb_table([x],2*S.M+2); M=S.M; o=1-x*x; d=S.d; p0=o*(1+d*x*x); p1=-2*x*(1+d*x*x)+2*d*x*o; ps=p1/p0-2*z*x/B
    a=[arb(0)];b=[arb(0)];V=[2*w/B]                    # V = e^{-psi0} Y_x = 2w/B + (h_x+psi0_x h)
    for k in range(1,K+1):
        c=S.c[k-1]; a.append(sum((c[q]*T[0][S.te(q)] for q in range(M)),arb(0))); b.append(sum((c[M+q]*T[0][S.te(q)] for q in range(M)),arb(0)))
        g=sum((c[3*M+q]*T[0][S.to(q)] for q in range(M)),arb(0)); g1=sum((c[3*M+q]*D[0][S.to(q)] for q in range(M)),arb(0)); V.append(-2*x*g+o*g1+ps*o*g)
    # rho/X^2 * sqrt(p0/E) * X0 = [j sqrt(E p0) r e^{a}] sqrt(p0/E) X0/(X0^2 e^{2psi1}) = r (B/j) e^{a-2 psi1},  psi1=b+2a
    u=[a[k]-2*(b[k]+2*a[k]) for k in range(K+1)]; P=polymul(expser(u,K),V,K); return [B/j*P[k]/(1+S.n0*k) for k in range(K+1)]
def Aseries(S,K,tt,x,r):
    h=arb(2)**(-ctx.prec//5); f=[Acoef(S,K,x+i*h) for i in (-2,-1,0,1,2)]; J=[arb(0)]*6      # x-derivatives by central differences (error ~h^4)
    for k in range(K+1):
        rk=r*tt**k; n=arb(1+S.n0*k); v=f[2][k]; v1=(f[0][k]-8*f[1][k]+8*f[3][k]-f[4][k])/(12*h); v2=(-f[0][k]+16*f[1][k]-30*f[2][k]+16*f[3][k]-f[4][k])/(12*h*h)
        for i,u in enumerate((v,n*v,v1,n*n*v,n*v1,v2)): J[i]+=rk*u
    return J
def residual(S,K,tt,x):
    G=metric(S,K,tt,arb(x)); R=range(4); Z=arb(0)
    g=[[G[a][b].c[0] for b in R] for a in R]; dg=[[[Z,Z,G[a][b].c[1],G[a][b].c[2]] for b in R] for a in R]
    ddg=[[[[Z]*4,[Z]*4,[Z,Z,G[a][b].c[3],G[a][b].c[4]],[Z,Z,G[a][b].c[4],G[a][b].c[5]]] for b in R] for a in R]
    Ric=ricci(g,dg,ddg); gi=arb_mat(g).inv()
    # mixed components R^a_b - lam delta^a_b in the (t,phi) block scaled, all others too
    mix=[[sum((gi[a,e]*Ric[e][b] for e in R),arb(0))-(S.lam if a==b else 0) for b in R] for a in R]
    r=rroot(tt,S.n0); sc=[r,arb(1),arb(1),arb(1)]    # t-components carry powers of r
    return max(float(abs(mix[a][b]*sc[a]/sc[b])) for a in R for b in R)
if __name__=='__main__':
    key,M,K,bits=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); z0,l,n0=RES[key]; ctx.prec=bits; t=time.time()
    z=find_resonance(arb(z0),l,n0,max(M,48),bits); S=Series(z,n0,M,K); S.first()
    for k in range(2,K+1): S.step(k)
    print('series built %.1fs'%(time.time()-t),flush=True)
    for tt in ('0.05','0.1','0.2'):
        for x in ('0.0','0.31','0.77'):
            print('t=%s x=%s'%(tt,x),' '.join('K=%d: %.1e'%(q,residual(S,q,arb(tt),x)) for q in (0,1,2,4,K//2,K)),flush=True)
