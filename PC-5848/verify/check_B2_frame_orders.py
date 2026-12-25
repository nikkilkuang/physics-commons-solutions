#!/usr/bin/env python3
"""Check B2 (numerics): decay orders at scri^+ of the NP spin coefficients and of the curvature components for metrics g = gbar + k,
k in the function space of arXiv:2606.28253 (Defs 5.x/10.1) in the frame e0=(d_t+d_r)/2, e1=(d_t-d_r)/2, e_a :
   k00, k0a, tr k = O(r^-(1+2g)-) ,  k01 = O(r^-(1+d)), d=(1-e)g ,  k1a = O(r^-(1+g)) ,  k_ab^TF, k11 = O(r^-1),
with generic (non-vacuum) smooth coefficients.  Null frame of g by the algebraic construction of the text.
Prints  -log|X|/log r  slopes measured between r=10^8 and 10^12; claimed: deviations from the flat values are
   sigma: 2 ; kappa: 2+2g ; nu: 1+g ; tau, pi, gamma, eps, beta, alpha, mu, rho : >= 1+d ; lambda: 1 .
A-priori curvature orders:  R(e1,a,e1,b):1 ; R(e0,e1,a,e1): 1+2g ; all others 2 ."""
import mpmath as mp, itertools, sys
mp.mp.dps=90
g_,e_=mp.mpf('0.1'),mp.mpf('0.3'); d_=(1-e_)*g_; big=1+2*g_+mp.mpf('0.03')
sin,cos=mp.sin,mp.cos
def comps(p):
    u,r,th,ph=p
    F=lambda a,b,c,q: (mp.mpf(a)/10+sin(b*u/3+q)*cos(c*th+ph)+cos(u/2)*sin(th+2*ph+q)/3)
    k00=F(3,1,1,.1)*r**(-big); k01=F(2,2,1,.4)*r**(-1-d_); k11=F(4,1,2,.7)/r
    k02=F(1,2,2,.2)*r**(-big); k03=F(5,1,1,.9)*r**(-big); k12=F(2,1,3,.5)*r**(-1-g_); k13=F(3,2,1,.3)*r**(-1-g_)
    s=F(1,1,1,.6)/r; x=F(2,1,2,.8)/r; tr=F(3,2,2,.35)*r**(-big)
    k22=s+tr/2; k33=-s+tr/2; k23=x
    return [[k00,k01,k02,k03],[k01,k11,k12,k13],[k02,k12,k22,k23],[k03,k13,k23,k33]]
half=mp.mpf(1)/2
def flatframe(p):
    u,r,th,ph=p
    return [[0,half,0,0],[1,-half,0,0],[0,0,1/r,0],[0,0,0,1/(r*sin(th))]]    # rows e0,e1,e2,e3 in (u,r,th,ph)
eta=[[0,-half,0,0],[-half,0,0,0],[0,0,1,0],[0,0,0,1]]
def gframe(p):
    k=comps(p); return [[mp.mpf(eta[a][b])+k[a][b] for b in range(4)] for a in range(4)]
def coframe(p):
    M=mp.matrix(flatframe(p)); return M**-1
def metric(p):
    co=coframe(p); G=gframe(p)
    return [[sum(co[m,a]*G[a][b]*co[n,b] for a in range(4) for b in range(4)) for n in range(4)] for m in range(4)]
def nullframe(p):
    """returns rows l,n,m in coordinate components: l=2 e0, n=e1, m=(e2+i e3)/sqrt2 for the g-null frame"""
    G=gframe(p); ip=lambda a,b: sum(a[i]*G[i][j]*b[j] for i in range(4) for j in range(4))
    E=[[mp.mpf(i==j) for j in range(4)] for i in range(4)]
    comb=lambda *t: [sum(c*v[i] for c,v in t) for i in range(4)]
    # e1 = E1 + a E0 , null
    A,B,C=G[0][0],2*G[0][1],G[1][1]
    a=(-B-mp.sqrt(B*B-4*A*C))/(2*A) if abs(A)>0 else -C/B
    e1=comb((1,E[1]),(a,E[0]))
    b=-G[0][0]/(2*ip(E[0],e1)); e0=comb((1,E[0]),(b,e1)); c=-half/ip(e0,e1); e0=[c*v for v in e0]
    f=[comb((1,E[i]),(2*ip(E[i],e1),e0),(2*ip(E[i],e0),e1)) for i in (2,3)]
    h22,h23,h33=ip(f[0],f[0]),ip(f[0],f[1]),ip(f[1],f[1])
    # inverse square root of 2x2 matrix
    det=h22*h33-h23**2; s=mp.sqrt(det); t=mp.sqrt(h22+h33+2*s)
    S=[[ (h33+s)/(t*s), -h23/(t*s)],[-h23/(t*s),(h22+s)/(t*s)]]
    e2=comb((S[0][0],f[0]),(S[0][1],f[1])); e3=comb((S[1][0],f[0]),(S[1][1],f[1]))
    fl=flatframe(p); toc=lambda v: [sum(v[i]*fl[i][m] for i in range(4)) for m in range(4)]
    q=mp.sqrt(2)
    return toc([2*v for v in e0]),toc(e1),toc([(x+1j*y)/q for x,y in zip(e2,e3)])
H=lambda p,k: mp.mpf(10)**(-22)*(p[1] if k==1 else 1)
def pd(F,p,k):
    h=H(p,k); q=[list(p) for _ in range(4)]; q[0][k]+=h;q[1][k]-=h;q[2][k]+=2*h;q[3][k]-=2*h
    v=[F(x) for x in q]
    def lin(a,b,c,d): return [lin(*z) for z in zip(a,b,c,d)] if isinstance(a,(list,tuple)) else (8*(a-b)-(c-d))/(12*h)
    return lin(*v)
def christoffel(p):
    G=mp.matrix(metric(p))**-1; dg=[pd(metric,p,k) for k in range(4)]
    return [[[sum(G[l,s]*(dg[n][s][m]+dg[m][s][n]-dg[s][m][n]) for s in range(4))/2 for n in range(4)] for m in range(4)] for l in range(4)]
def spin(p,frame=nullframe):
    Gm=christoffel(p); g=metric(p); e=list(frame(p)); e.append([mp.conj(c) for c in e[2]])
    de=[pd(lambda q:[list(v) for v in frame(q)],p,k) for k in range(4)]
    def cov(i,j,k):  # g(nabla_{e_j} e_i , e_k)
        s=mp.mpc(0)
        for l in range(4):
            v=sum(e[j][m]*((de[m][i][l] if i<3 else mp.conj(de[m][2][l]))+sum(Gm[l][m][n]*e[i][n] for n in range(4))) for m in range(4))
            s+=v*sum(g[l][q]*e[k][q] for q in range(4))
        return s
    L,N,M,B=0,1,2,3
    return dict(kappa=cov(L,L,M),sigma=cov(L,M,M),rho=cov(L,B,M),tau=cov(L,N,M),nu=cov(N,N,B),lam=cov(N,B,B),mu=cov(N,M,B),pi=cov(N,L,B),
        eps=(cov(L,L,N)-cov(M,L,B))/2,gamma=(cov(L,N,N)-cov(M,N,B))/2,beta=(cov(L,M,N)-cov(M,M,B))/2,alpha=(cov(L,B,N)-cov(M,B,B))/2)
def flatspin(p):
    def fr(q):
        f=flatframe(q); s=mp.sqrt(2); return [2*c for c in f[0]],list(f[1]),[(a+1j*b)/s for a,b in zip(f[2],f[3])]
    global comps
    old=comps; comps=lambda q: [[mp.mpf(0)]*4 for _ in range(4)]
    try: return spin(p,fr)
    finally: comps=old
def riem(p):
    G=christoffel(p); dG=[pd(christoffel,p,k) for k in range(4)]; g=metric(p)
    up=lambda r,s,m,n: dG[m][r][n][s]-dG[n][r][m][s]+sum(G[r][m][l]*G[l][n][s]-G[r][n][l]*G[l][m][s] for l in range(4))
    U=[[[[up(r,s,m,n) for n in range(4)] for m in range(4)] for s in range(4)] for r in range(4)]
    return [[[[sum(g[a][r]*U[r][s][m][n] for r in range(4)) for n in range(4)] for m in range(4)] for s in range(4)] for a in range(4)]
if __name__=="__main__":
    base=[mp.mpf('0.7'),None,mp.mpf('1.1'),mp.mpf('0.4')]
    rs=[mp.mpf(10)**8,mp.mpf(10)**12]
    val=[]
    for r in rs:
        p=list(base); p[1]=r; s=spin(p); f=flatspin(p); val.append({k:abs(s[k]-f[k]) for k in s})
    claim=dict(kappa=2+2*g_,sigma=2,nu=1+g_,lam=1,tau=1+d_,pi=1+d_,gamma=1+d_,eps=1+d_,beta=1+d_,alpha=1+d_,mu=1+d_,rho=1+d_)
    ok=True
    for k in claim:
        sl=-mp.log(val[1][k]/val[0][k])/mp.log(rs[1]/rs[0]); good=sl>claim[k]-mp.mpf('0.02'); ok&=bool(good)
        print("%-6s measured order of deviation from flat value %s   claimed >= %s  %s"%(k,mp.nstr(sl,5),mp.nstr(claim[k],4),"OK" if good else "FAIL"))
    if len(sys.argv)>1 and sys.argv[1]=='curv':
        vv=[]
        for r in rs:
            p=list(base); p[1]=r; R=riem(p); l,n,m=nullframe(p); mb=[mp.conj(c) for c in m]
            C=lambda a,b,c,d: abs(sum(R[i][j][k][q]*a[i]*b[j]*c[k]*d[q] for i in range(4) for j in range(4) for k in range(4) for q in range(4)))
            vv.append(dict(Psi4=C(n,mb,n,mb),Psi3=C(l,n,mb,n),R0101=C(l,n,l,n),Psi2=C(l,m,mb,n),Psi1=C(l,n,l,m),Psi0=C(l,m,l,m)))
        cl=dict(Psi4=1,Psi3=1+2*g_,R0101=1+2*g_,Psi2=2,Psi1=2,Psi0=2)
        for k in cl:
            sl=-mp.log(vv[1][k]/vv[0][k])/mp.log(rs[1]/rs[0]); good=sl>cl[k]-mp.mpf('0.02'); ok&=bool(good)
            print("%-6s measured order %s  claimed >= %s  %s"%(k,mp.nstr(sl,5),mp.nstr(cl[k],4),"OK" if good else "FAIL"))
    print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
