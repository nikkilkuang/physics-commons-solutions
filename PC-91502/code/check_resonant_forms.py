# Section 3.3: the forms B_i(kappa,w), w=b_n(rho)Y, at ALL radii compatible with (A,C), also where mu_n(s)=0 (n>=2) or b_n(s)=0 (n!=1).
# (i) direct quadrature of the definition of B_i against formula (3.4): B_0=-g_n/s^2 (kappa,Y), B_1=-[k_n^-(cos*kappa_{n-1},Y)+k_n^+(cos*kappa_{n+1},Y)]/s^2,
#     g_n=lam s^2 F b_n-eta Y0 s b_n', k_n^-=lam s^2 X b_n-eta(Y1 s b_n'+(n+p)X b_n), k_n^+=lam s^2 X b_n-eta(Y1 s b_n'-n X b_n).
# (ii) facts used in Section 3.3: Y0!=0, b_1 mu_1!=0, F!=0 for lam=1;  g_1 = multiple of b_1^2 mu_1;  factorizations used in Lemma 3.4.
import mpmath as mp
mp.mp.dps=30
def b(d,n,x): return mp.besselj(n,x) if d==2 else mp.sqrt(mp.pi/(2*x))*mp.besselj(n+mp.mpf(1)/2,x)
def bp(d,n,x): return n*b(d,n,x)/x-b(d,n+1,x)
worst=mp.mpf(0); wf=mp.mpf(0)
def root(f,a0,step=mp.mpf(1)/50,m=600):
    x=mp.mpf(a0); fx=f(x)
    for _ in range(m):
        y=x+step; fy=f(y)
        if fx*fy<0: return mp.findroot(f,(x,y),solver='anderson')
        x,fx=y,fy
CASES=[(2,'mu',3,'0.6',6.0),(2,'mu',2,'1.7',5.0),(3,'mu',2,'0.45',6.2),(3,'mu',4,'2.2',8.0),(2,'b',3,'0.6',4.0),(2,'b',0,'1.7',2.0),(3,'b',2,'0.45',4.0),(3,'b',0,'2.2',2.0),(2,'b',4,'1',5.0),(3,'b',3,'1',5.0)]
for d,kind,N,lam,a0 in CASES:
    lam=mp.mpf(lam); p=d-2; eta=lam-1
    s=root((lambda x: (N+p)*b(d,N,x)+lam*x*bp(d,N,x)) if kind=='mu' else (lambda x: b(d,N,x)),a0)          # b_N mu_N=0 or b_N=0
    m0=p*b(d,0,s)+lam*s*bp(d,0,s); m1=(d-1)*b(d,1,s)+lam*s*bp(d,1,s)                                       # b_0 mu_0, b_1 mu_1
    c0=1/m0; c1=d*s/m1; F=c0*b(d,0,s); Y0=lam*c0*s*bp(d,0,s); X=c1*b(d,1,s); Y1=lam*c1*s*bp(d,1,s)
    wf=max(wf,abs(p*F+Y0-1),abs((d-1)*X+Y1-d*s),abs((lam*s**2*F*b(d,1,s)-eta*Y0*s*bp(d,1,s))-lam*c0*s*b(d,1,s)*m1),
           *[abs((lam*s**2*F*b(d,n,s)-eta*Y0*s*bp(d,n,s))-lam*c0*s**2*(b(d,0,s)*b(d,n,s)+eta*b(d,1,s)*bp(d,n,s))) for n in range(6)],
           *[abs((lam*s**2*X*b(d,n,s)-eta*(Y1*s*bp(d,n,s)+(n+p)*X*b(d,n,s)))-c1*(lam*s**2*b(d,1,s)*b(d,n,s)-eta*(lam*s**2*bp(d,1,s)*bp(d,n,s)+(n+p)*b(d,1,s)*b(d,n,s)))) for n in range(1,6)])
    Y=(lambda n,t: mp.cos(n*t)) if d==2 else (lambda n,t: mp.legendre(n,mp.cos(t)))
    dY=(lambda n,t: -n*mp.sin(n*t)) if d==2 else (lambda n,t: mp.diff(lambda u: mp.legendre(n,mp.cos(u)),t))
    w=(lambda t: 1) if d==2 else (lambda t: mp.sin(t)); I=lambda f: mp.quad(f,mp.linspace(0,mp.pi,7))
    for m,n in ((N,N),(N+1,N),(max(N-1,0),N),(N,N+1),(2,3)):
        bn,bnp=b(d,n,s),bp(d,n,s)
        B0=I(lambda t: w(t)*Y(m,t)*(eta*(Y0/s*bnp*Y(n,t))-lam*F*bn*Y(n,t)))
        B1=I(lambda t: w(t)*Y(m,t)*(eta*(Y1/s*mp.cos(t)*bnp*Y(n,t)+X/s**2*(-mp.sin(t))*bn*dY(n,t))-lam*X*mp.cos(t)*bn*Y(n,t)))
        f0=-(lam*s**2*F*bn-eta*Y0*s*bnp)/s**2*I(lambda t: w(t)*Y(m,t)*Y(n,t))
        k=(lam*s**2*X*bn-eta*(Y1*s*bnp+(n+p)*X*bn)) if m==n-1 else (lam*s**2*X*bn-eta*(Y1*s*bnp-n*X*bn)) if m==n+1 else 0
        f1=-k/s**2*I(lambda t: w(t)*mp.cos(t)*Y(m,t)*Y(n,t)) if k else mp.mpf(0)
        worst=max(worst,abs(B0-f0),abs(B1-f1))
    print('d=%d lam=%s %s_%d=0: s=%s  Y0=%s  b1*mu1=%s  F=%s'%(d,mp.nstr(lam,3),kind,N,mp.nstr(s,12),mp.nstr(Y0,4),mp.nstr(m1,4),mp.nstr(F,4)))
print('largest |B_i - formula (3.4)|:',mp.nstr(worst,3),'  largest residual of the identities:',mp.nstr(wf,3))
