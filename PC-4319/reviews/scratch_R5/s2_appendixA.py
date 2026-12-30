"""R5 script 2: (A.2)-(A.5) for arbitrary N,u,rho(r,theta,phi) by full nonlinear Ricci tensor (Christoffel), at random jets (exact rationals);
   (A.6), (A.7), eliminations symbolically."""
import sympy as sp, random, itertools
r,th,ph=sp.symbols('r theta phi',real=True); X3=[r,th,ph]
random.seed(5)
def jetpoly(name,pt):
    # random cubic polynomial around the point pt, value positive
    q=[X3[i]-pt[i] for i in range(3)]
    e=sp.Rational(random.randint(5,20),7)
    for d in range(1,4):
        for c in itertools.combinations_with_replacement(range(3),d):
            t=sp.Rational(random.randint(-9,9),random.randint(5,11))
            for i in c: t*=q[i]
            e+=t
    return e
def christ(g,X):
    n=len(X); gi=g.inv()
    return [[[sum(gi[c,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(n))/2 for b in range(n)] for a in range(n)] for c in range(n)]
def ricci(g,X):
    n=len(X); G=christ(g,X)
    R=sp.zeros(n,n)
    for a in range(n):
        for b in range(a,n):
            R[a,b]=sum(sp.diff(G[c][a][b],X[c])-sp.diff(G[c][a][c],X[b]) for c in range(n))+sum(G[c][c][d]*G[d][a][b]-G[c][b][d]*G[d][a][c] for c in range(n) for d in range(n)); R[b,a]=R[a,b]
    return R
tau=sp.symbols('tau')
for trial in range(2):
    pt=[sp.Rational(3),sp.Rational(1,1),sp.Rational(1,2)]
    N,u,rho=[jetpoly(n,pt) for n in 'Nur']
    # use exact point theta0=1 -> trig numbers: evaluate numerically with 40 digits
    s=sp.sin(th)
    g4=sp.diag(N**2,u**2,rho**2,rho**2*s**2); X4=[tau]+X3
    Ric=ricci(g4,X4)
    sub={r:pt[0],th:pt[1],ph:pt[2]}
    ev=lambda e: sp.N(e.subs(sub),40)
    Ricn=Ric.applyfunc(ev); g4n=g4.applyfunc(ev)
    Rs=sum(Ricn[i,i]/g4n[i,i] for i in range(4))
    Ein=Ricn-Rs*g4n/2
    # sphere quantities
    gS=sp.diag(rho**2,rho**2*s**2); GS=christ(gS,[th,ph]); XS=[th,ph]
    def hessS(F): return sp.Matrix(2,2,lambda i,j: sp.diff(F,XS[i],XS[j])-sum(GS[k][i][j]*sp.diff(F,XS[k]) for k in range(2)))
    lapS=lambda F: (lambda H: H[0,0]/gS[0,0]+H[1,1]/gS[1,1])(hessS(F))
    RicS=ricci(gS,XS); RSig=RicS[0,0]/gS[0,0]+RicS[1,1]/gS[1,1]
    nu=lambda F: sp.diff(F,r)/u
    k0=nu(sp.log(N)); k1=nu(sp.log(rho))
    h=sp.diag(u**2,rho**2,rho**2*s**2); RicH=ricci(h,X3); Rh=sum(RicH[i,i]/h[i,i] for i in range(3))
    A2=RSig-6*k1**2-4*nu(k1)-2*lapS(u)/u
    e1=ev(Rh-A2); e2=Ein[0,0]-ev(-N**2*A2/2)
    A3=2*k0*k1+k1**2-RSig/2+lapS(N)/N
    e3=Ein[1,1]/g4n[1,1]-ev(A3)
    e4=[Ricn[1,2+i]/ev(u)-ev(-sp.diff(k0+k1,XS[i])-(k0-k1)*sp.diff(sp.log(N),XS[i])) for i in range(2)]
    M=sp.Matrix(2,2,lambda i,j:Ricn[2+i,2+j])-(-hessS(N)/N-hessS(u)/u).applyfunc(ev)
    e5=[M[0,1], M[0,0]-M[1,1]/ev(s)**2]
    # warp check: R_Sigma formula
    lw=sp.log(rho); lapO=sp.diff(lw,th,2)+sp.cos(th)/s*sp.diff(lw,th)+sp.diff(lw,ph,2)/s**2
    e6=ev(RSig-(2-2*lapO)/rho**2)
    print('trial',trial,'A.2',[sp.N(v,3) for v in (e1,e2)],'A.3',sp.N(e3,3),'A.4',[sp.N(v,3) for v in e4],'A.5',[sp.N(v,3) for v in e5],'R_Sigma',sp.N(e6,3))
# ---- eliminations
L=sp.symbols('L'); f=1-2/r; fp=sp.diff(f,r); fpp=sp.diff(f,r,2)
A,B,J=[sp.Function(n)(r) for n in 'ABJ']
D=sp.diff
def Es(A,B,J,L):
    Ett=f*D(J,r,2)+(3*f/r+fp/2)*D(J,r)-(L-2)*J/(2*r**2)-f/r*D(B,r)-(f/r**2+fp/r+L/(2*r**2))*B
    Err=2*f/r*D(A,r)-L*A/r**2+(f/r+fp/2)*D(J,r)-(L-2)*J/(2*r**2)-(f/r**2+fp/r)*B
    Ert=-D(A,r)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-D(J,r)/2
    return Ett,Err,Ert
z=lambda e: sp.simplify(sp.expand(sp.together(e)))==0
print('f\'\' = -2f\'/r:',z(fpp+2*fp/r))
Ett,Err,Ert=Es(-B/2,B,J,L)
print('l>=2: 2E_rth:',z(2*Ert-(D(B,r)+fp/f*B-D(J,r))))
Jp=D(B,r)+fp/f*B
Err_s=Err.subs(D(J,r),Jp)
print('l>=2: 2r^2E_rr:',z(2*r**2*Err_s-(r**2*fp*D(B,r)+(L-2*f+r**2*fp**2/f)*B-(L-2)*J)))
Jsol=(r**2*fp*D(B,r)+(L-2*f+r**2*fp**2/f)*B)/(L-2)
Ett_s=Ett.subs(D(J,r,2),D(Jp,r)).subs(D(J,r),Jp).subs(J,Jsol)
target=D(r**2*f*D(B,r),r)/r**2-(L/r**2+fp**2/f)*B
print('l>=2: E_tautau:',z(Ett_s-target), ' times f = printed ODE:',z(f*target-(f/r**2*D(r**2*f*D(B,r),r)-(L*f/r**2+fp**2)*B)))
Ett,Err,Ert=Es(A,B,sp.Integer(0),2)
print('l=1:',z(2*r*(r-2)*Ert-(-2*r*(r-2)*D(A,r)+2*(r-3)*A+(r-1)*B)), z(r**2*Err-(2*(r-2)*D(A,r)-2*A-B)), z((r-1)*r**2*Err+2*r*(r-2)*Ert+2*((r-2)*D(A,r)+2*A)))
Ett,Err,Ert=Es(A,B,sp.Integer(0),0)
print('l=0:',z(r**2*Ett+D((r-2)*B,r)), z(r**2*Err-(2*(r-2)*D(A,r)-B)))
b0=r**2/(r-2); a0=r**2/(r-2)**2
print('b0,a0:',z(a0-(2*b0/r-D(b0,r))), z(2*f/r*a0-2*b0/r**2), z(fp*a0/2-1/(r-2)**2))
# l=0 residue computation
c1,c2,am,a_0,a_1,x=sp.symbols('c1 c2 am a0 a1 x'); a=am/x+a_0+a_1*x+x**2; R_=x+2
fr=lambda e: e.subs(r,R_)
As=c2-c1/x+fr(fp)*a/2; Bs=2*c1/x+2*fr(f)*sp.diff(a,x)+fr(fp)*a
print('l=0 residue of A:',sp.simplify(sp.limit(As*x,x,0)),'; 2A-B at r=2 with am=4c1:',sp.simplify(sp.limit((2*As-Bs).subs(am,4*c1),x,0)))
# (A.7) on harmonics
c,s=sp.cos(th),sp.sin(th); xx,yy,zz=s*sp.cos(ph),s*sp.sin(ph),c
for l,Y in [(1,xx),(2,xx*zz),(2,xx**2-yy**2),(3,zz*(xx**2-yy**2)),(3,xx**3-3*xx*yy**2)]:
    LL=l*(l+1); Om=sp.diag(1,s**2); Gm=christ(Om,[th,ph]); XS=[th,ph]
    dY=[D(Y,v) for v in XS]; st=[-dY[1]/s,s*dY[0]]
    def lie(w): return sp.Matrix(2,2,lambda i,j: D(w[j],XS[i])+D(w[i],XS[j])-2*sum(Gm[k][i][j]*w[k] for k in range(2)))
    def div(T):
        inv=[1,1/s**2]
        return [sum(inv[i]*(D(T[i,j],XS[i])-sum(Gm[k][i][i]*T[k,j]+Gm[k][i][j]*T[i,k] for k in range(2))) for i in range(2)) for j in range(2)]
    v1=div(lie(st)); v2=div(lie(dY)/2+sp.Rational(LL,2)*Y*Om)
    ok1=all(sp.simplify(v1[j]-(2-LL)*st[j])==0 for j in range(2)); ok2=all(sp.simplify(v2[j]-(1-sp.Rational(LL,2))*dY[j])==0 for j in range(2))
    print('A.7',l,ok1,ok2)
