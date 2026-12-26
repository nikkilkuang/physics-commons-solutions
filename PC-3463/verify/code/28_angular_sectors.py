"""Computer-algebra inputs of Section 9.12-9.13 (Theorem 7).   Usage: python3 28_angular_sectors.py A|B|C|D
 A  odd equations (9.18), even modes (9.20), tensor modes, dimensions of the solution spaces, in the full linearised 5D Einstein-Maxwell equations, for random angular index
 B  coupling equations (9.23), (9.24) for (even mode) x (odd mode), scalar and tensor type, in the full 5D equations, for random angular indices
 C  symbolic: solutions (9.19), identity dG/dx = C (9.25), log part of the second-order solution, residues at infinity (9.27) for arbitrary n
 D  T^2-invariant harmonics: identity (9.28) and values on the axes, n<=8
B uses highest-weight vectors V=a db-b da, V'=a dc-c da of the types (1,0), (0,1) instead of V_+-; <V,V'>=2a^2, so that the tensor modes act there like c=4 tau; for the
normalisation (9.28) of the text the factor 2 is replaced by -1, i.e. c=-2 tau.
A,B: exact arithmetic in the field with 2^127-1 elements at random points (jets5d.py); identities that are polynomial in the data (functions, derivatives, index) are thereby proved up to
a probability < 1e-30 of accidental zeros."""
import sys, random, time
part=sys.argv[1]; t0=time.time(); allok=True
def report(name,ok):
    global allok; allok&=bool(ok); print('PASS' if ok else 'FAIL',name,flush=True)
if part in 'AB':
    from jets5d import *
    random.seed(20261223); rnd=lambda: random.randrange(1,P); nm=lambda v: str(v) if v<100 else 'random'
    u_,v_=rnd(),rnd(); xp,xm,q=u_*u_%P,v_*v_%P,u_*v_%P; s=(xp+xm)%P; dl=(xp-xm)%P; x0=rnd()
    X=J.var(0,x0); D=X*X-s*X+q*q; iX=X.inverse(); iD=D.inverse(); N2=D*iX*iX; H=fr(1,2)
    a,b,c,O,V,W=sphere(1,rnd(),rnd()); e_,d_,ed=J.const(1,1),J.const(1,2),J.const(1,3); zero=[ZERO]*5
    def build(n2,om,gxx,sph,A0,be):
        """metric -n2 (dt+om)^2 + gxx dx^2 + sph, potential/sqrt3 = A0 dt + be"""
        u=[ONE]+[om[i] for i in range(1,5)]; g=[[sph[i][j]-n2*u[i]*u[j] for j in range(5)] for i in range(5)]; g[1][1]=g[1][1]+gxx; return g,[A0]+[be[i] for i in range(1,5)]
    S3=[[X*o for o in r] for r in O]; GX=X*iD*fr(1,4); A0b=-q*iX*H
    nz=lambda R,mask: [k for k,v in R[0].items() if v[mask]]+['M%d'%i for i,v in enumerate(R[1]) if v[mask]]
    val=lambda j: j.c[0]; dx=lambda j: j.D(0); d1=lambda j: j.D(0).c[0]
    def coupled(n_,p_,c_,w1,b1,k1,k,w,wp,bb,bp):
        """w'',b'' at x0 from (9.23),(9.24); the homogeneous equations (9.18) are the case w1=b1=0"""
        U=D*iX*2; pr=iX*iX*(q*H%P); h1=dx(b1)-pr*w1; M=(k-k1)%P; t=n_*h1-c_*h1*H-dx(p_)*w1; wJ=J.fun(0,(w,wp,0)); hh=(bp-val(pr*wJ)+val(t))%P
        rM=(k*inv(2*x0)%P*(k*bb-M*val(p_*w1)+k1*val((n_+c_*H)*b1)))%P; hhp=(rM-d1(U)*hh)*inv(val(U))%P; bpp=(hhp-d1(t)+d1(pr*wJ))%P
        v=D*D*iX*iX*iX*2; T=(3*n_-c_*H)*dx(w1); rG=(k*val(D)%P*inv(2*x0**3)%P*(k*w+k1*val((3*n_+c_*H)*w1))+12*val(pr*U)*hh+12*val(dx(p_)*U*h1)-6*M*k1%P*val(p_*b1*iX))%P
        return ((rG-d1(v)*(wp+val(T)))*inv(val(v))-d1(T))%P,bpp
    def legendre(L,y0,y1):
        xi=(2*x0-s)*inv(dl)%P; w=inv(1-xi*xi); y=[y0,y1]
        for r in range(3): y.append(((2*r+2)*xi*y[r+1]-(L-r*(r+1))*y[r])*w%P)
        return y
    funxi=lambda y,k: J.fun(0,(y[k],y[k+1]*2*inv(dl),y[k+2]*4*inv(dl*dl)))
    def even(kind,m,y0,y1):
        """(9.20): n,p,c for a solution y of Legendre's equation of degree m with y(xi0)=y0, y'(xi0)=y1"""
        y=legendre(m*(m+1)%P,y0,y1); Y1,Y2=funxi(y,1),funxi(y,2); xi=(2*X-s)*inv(dl)
        if kind=='g': eta=(xi*xi-1)*Y2*fr(2,3)+xi*Y1*fr(1,3); return eta*(s*X-2*q*q)*iX*inv(dl),eta*D*iX*iX*(q*inv(dl)%P),2*Y1
        return D*Y1*iX*(2*q),D*(s*X-2*q*q)*Y1*iX*iX*H,ZERO
    def evenbg(n_,p_,c_,T,ze=None):
        ze=-n_-c_*H if ze is None else ze; return N2*(1+2*n_*T),GX*(1+(ze+c_)*T),[[X*o*(1+ze*T) for o in r] for r in O],A0b+p_*T
    def nullity(cols):
        rows=[list(r) for r in zip(*cols)]; rk=0; n=len(cols)
        for col in range(n):
            p=next((i for i in range(rk,len(rows)) if rows[i][col]%P),None)
            if p is None: continue
            rows[rk],rows[p]=rows[p],rows[rk]; iv=inv(rows[rk][col]); rows[rk]=[v*iv%P for v in rows[rk]]
            for i in range(len(rows)):
                if i!=rk and rows[i][col]: f=rows[i][col]; rows[i]=[(x-f*y)%P for x,y in zip(rows[i],rows[rk])]
            rk+=1
        return n-rk
    vec=lambda R,mask: [v[mask] for v in R[0].values()]+[v[mask] for v in R[1]]
if part=='A':
    report('RNT background',not nz(residual(*build(N2,zero,GX,S3,A0b,zero)),0))
    for name,F in (('(n,n-1)',V),('(n-1,n)',W)):                       # V_m=a^m2 V : kappa=m2+2 ; W: kappa=-(m2+2)
        for m2 in (0,2,rnd()):
            w,wp,bb,bp=[rnd() for _ in range(4)]; k=(m2+2)*(1 if F is V else -1)%P; wpp,bpp=coupled(ZERO,ZERO,ZERO,ZERO,ZERO,0,k,w,wp,bb,bp); S=power(a,m2)
            r=[nz(residual(*build(N2,[J.fun(0,(w,wp,wpp+e1))*S*v*d_ for v in F],GX,S3,A0b,[J.fun(0,(bb,bp,bpp+e2))*S*v*d_ for v in F])),2) for e1,e2 in ((0,0),(1,0),(0,1))]
            report('(9.18) for harmonics of type %s, |kappa|-2 = %s (controls detected)'%(name,nm(m2)),not r[0] and r[1] and r[2])
    cols=[]
    for f in range(2):
        for k in range(3): z=[ZERO]*2; z[f]=J.fun(0,[int(i==k) for i in range(3)]); cols.append(vec(residual(*build(N2,[z[0]*power(a,2)*d_*v for v in V],GX,S3,A0b,[z[1]*power(a,2)*d_*v for v in V])),2))
    report('odd sector: 4-dimensional solution space',nullity(cols)==4)
    for m in (1,2,5,rnd()):
        S=power(a,2*m)*e_
        for kind in 'ge':
            n_,p_,c_=even(kind,m,rnd(),rnd()); r=[]
            for e1 in (0,1): n2,gx,sp3,A0=evenbg(n_+J.const(e1),p_,c_,S); r.append(nz(residual(*build(n2,zero,gx,sp3,A0,zero)),1))
            report('(9.20) %s, degree m = %s (control detected)'%({'g':'gravitational type','e':'electromagnetic type'}[kind],nm(m)),not r[0] and r[1])
        cols=[]
        for f in range(4):
            for k in range(3):
                z=[ZERO]*4; z[f]=J.fun(0,[int(i==k) for i in range(3)]); n_,p_,gx,ze=z; cols.append(vec(residual(*build(N2*(1+2*n_*S),zero,GX*(1+gx*S),[[X*o*(1+ze*S) for o in r] for r in O],A0b+p_*S,zero)),1))
        full=nullity(cols); extra=[2*int(f==0)*int(k==0)+int(f==2)*int(k==0)+int(f==3)*int(k==0) for f in range(4) for k in range(3)]      # functional 2n+gx+zeta (value)
        cols2=[]
        for f in range(3):
            for k in range(3): z=[ZERO]*3; z[f]=J.fun(0,[int(i==k) for i in range(3)]); n2,gx,sp3,A0=evenbg(*z,S); cols2.append(vec(residual(*build(n2,zero,gx,sp3,A0,zero)),1))
        report('even sector, degree %s: the equations imply zeta=-n-c/2; then n\'\',p\'\',c,c\',c\'\' are functions of (n,n\',p,p\'), which are free: 4-dimensional solution space'%nm(m),nullity([c_+[x] for c_,x in zip(cols,extra)])==full and nullity(cols2)==4 and nullity([cols2[i] for i in (2,5,6,7,8)])==0)
    cols2=[]
    for f in range(3):
        for k in range(3): z=[ZERO]*3; z[f]=J.fun(0,[int(i==k) for i in range(3)]); n2,gx,sp3,A0=evenbg(*z,e_,ZERO); cols2.append(vec(residual(*build(n2,zero,gx,sp3,A0,zero)),1))
    report('even sector, degree 0 (zeta=0; c\'\' does not occur in the equations): n\'\',p\'\',c,c\' are functions of (n,n\',p,p\'), which are free',not any(cols2[8]) and nullity(cols2[:8])==4 and nullity([cols2[i] for i in (2,5,6,7)])==0)
    for m in (0,1,3,rnd()):
        for name,F in (('(m+2,m)',V),('(m,m+2)',W)):
            y=legendre((m+1)*(m+2)%P,rnd(),rnd()); tau=funxi(y,0); T=power(a,2*m)*e_
            r=[nz(residual(*build(N2,zero,GX,[[S3[i][j]+X*(tau+J.const(e1))*T*F[i]*F[j] for j in range(5)] for i in range(5)],A0b,zero)),1) for e1 in (0,1)]
            report('tensor modes %s, m = %s: (Delta tau\')\'=(m+1)(m+2) tau (control detected)'%(name,nm(m)),not r[0] and r[1])
if part=='B':
    for me,kind,m2 in ((1,'g',0),(1,'e',0),(1,'g',rnd()),(1,'e',rnd()),(2,'g',4),(rnd(),'g',rnd()),(rnd(),'e',rnd())):
        n_,p_,c_=even(kind,me,rnd(),rnd()); k1,k=(m2+2)%P,(m2+2*me+2)%P; j1=[rnd() for _ in range(4)]; w2,b2=coupled(ZERO,ZERO,ZERO,ZERO,ZERO,0,k1,*j1); w1,b1=J.fun(0,(j1[0],j1[1],w2)),J.fun(0,(j1[2],j1[3],b2))
        S,S1,Sk=power(a,2*me),power(a,m2),power(a,m2+2*me); j=[rnd() for _ in range(4)]; wpp,bpp=coupled(n_,p_,c_,w1,b1,k1,k,*j); n2,gx,sp3,A0=evenbg(n_,p_,c_,S*e_); r=[]
        for e1,e2 in ((0,0),(1,0),(0,1)):
            w,bb=J.fun(0,(j[0],j[1],wpp+e1)),J.fun(0,(j[2],j[3],bpp+e2)); R=residual(*build(n2,[(w1*S1*d_+w*Sk*ed)*v for v in V],gx,sp3,A0,[(b1*S1*d_+bb*Sk*ed)*v for v in V])); r.append([nz(R,k_) for k_ in range(4)])
        report('(9.23),(9.24): %s even mode of degree %s x odd mode with kappa_1-2 = %s (controls detected)'%({'g':'gravitational','e':'electromagnetic'}[kind],nm(me),nm(m2)),not any(r[0]) and r[1][3] and r[2][3])
    for m2 in (0,2,rnd()):
        for name,F,G,sg in (('V_+ x V_+',V,W,1),('V_- x V_-',W,V,-1)):
            y=legendre(2,rnd(),rnd()); tau=funxi(y,0); k1,k=-sg*(m2+2)%P,sg*(m2+4)%P; j1=[rnd() for _ in range(4)]; w2,b2=coupled(ZERO,ZERO,ZERO,ZERO,ZERO,0,k1,*j1); w1,b1=J.fun(0,(j1[0],j1[1],w2)),J.fun(0,(j1[2],j1[3],b2))
            S1,Sk=power(a,m2),power(a,m2+2); j=[rnd() for _ in range(4)]; wpp,bpp=coupled(ZERO,ZERO,4*tau,w1,b1,k1,k,*j); sp3=[[S3[i_][j_]+X*tau*F[i_]*F[j_]*e_ for j_ in range(5)] for i_ in range(5)]; r=[]
            for e1,e2 in ((0,0),(1,0),(0,1)):
                w,bb=J.fun(0,(j[0],j[1],wpp+e1)),J.fun(0,(j[2],j[3],bpp+e2)); R=residual(*build(N2,[w1*S1*d_*G[i]+w*Sk*ed*F[i] for i in range(5)],GX,sp3,A0b,[b1*S1*d_*G[i]+bb*Sk*ed*F[i] for i in range(5)])); r.append([nz(R,k_) for k_ in range(4)])
            report('tensor mode %s x odd mode of the other chirality, |kappa_1|-2 = %s: (9.23),(9.24) with (n,p,c)=(0,0,4 tau) (controls detected)'%(name,nm(m2)),not any(r[0]) and r[1][3] and r[2][3])
if part=='C':
    import sympy as sp
    x,s,q=sp.symbols('x s q',positive=True); n=sp.symbols('n',positive=True); s1,sg=sp.symbols('sigma_1 sigma'); D=x**2-s*x+q**2; R=sp.Rational; z0=lambda e: sp.simplify(e)==0
    # (9.19): b=2qY, w=12q^2/(sigma+2s)(xY)' , (Delta Y'/x)'=(n^2/x+sigma/x^2+3q^2/x^3)Y , sigma(sigma+2s)=3(n^2-1)q^2 ; elements A Y+B Z, Z=Delta Y'/x
    def der(e,n2,sig): A,B=e; return (sp.diff(A,x)+B*(n2/x+sig/x**2+3*q**2/x**3), sp.diff(B,x)+A*x/D)
    mul=lambda f,e:(f*e[0],f*e[1]); add=lambda *es:(sum(e[0] for e in es),sum(e[1] for e in es)); n2=1+sg*(sg+2*s)/(3*q**2); d=lambda e: der(e,n2,sg)
    w,b=mul(12*q**2/(sg+2*s),d((x,sp.Integer(0)))),(2*q,sp.Integer(0)); h=add(d(b),mul(-q/(2*x**2),w))
    report('(9.19) solves (9.18)',all(z0(e) for e in add(d(mul(2*D/x,h)),mul(-2*n2/x,b))+add(d(mul(2*D**2/x**3,d(w))),mul(-2*n2*D/x**3,w),mul(-12*q*D/x**3,h))))
    # identity (9.25) for arbitrary functions
    f=lambda nm: sp.Function(nm)(x); w1,b1,ws,bs,w,b,N,p,c=[f(k) for k in ('w1','b1','ws','bs','w','b','N','p','c')]; k1,k=sp.symbols('kappa_1 kappa'); M=k-k1; dd=lambda e: sp.diff(e,x); hf=lambda w,b: dd(b)-q*w/(2*x**2)
    t=(N-c/2)*hf(w1,b1)-dd(p)*w1; Pw=2*D**2/x**3*(dd(w)+(3*N-c/2)*dd(w1)); Pb=2*D/x*(hf(w,b)+t)
    Pbp=k/(2*x)*(k*b-M*p*w1+k1*(N+c/2)*b1); Pwp=k*D/(2*x**3)*(k*w+k1*(3*N+c/2)*w1)+12*q*D/x**3*(hf(w,b)+t)+24*D/x*dd(p)*hf(w1,b1)-6*M*k1/x*p*b1
    Qw=2*D**2/x**3*dd(ws); Qb=2*D/x*hf(ws,bs); Qwp=k**2*D/(2*x**3)*ws+6*q/x**2*Qb; Qbp=k**2/(2*x)*bs          # homogeneous equations for (ws,bs)
    def cubic(N,p,c,w1,b1,ws,bs,k1,k,hf=hf): return 2*D**2/x**3*(3*N-c/2)*dd(w1)*dd(ws)+k*k1*D/(2*x**3)*(3*N+c/2)*w1*ws-24*D/x*((N-c/2)*hf(w1,b1)*hf(ws,bs)-dd(p)*(w1*hf(ws,bs)+hf(w1,b1)*ws))-6*k*k1/x*(N+c/2)*b1*bs+6*(k-k1)*p/x*(k*w1*bs-k1*b1*ws)
    dG=Pwp*ws+Pw*dd(ws)-12*Pbp*bs-12*Pb*dd(bs)-Qwp*w-Qw*dd(w)+12*Qbp*b+12*Qb*dd(b)
    report('(9.25): dG/dx = C for arbitrary functions',z0(sp.expand(dG-cubic(N,p,c,w1,b1,ws,bs,k1,k))))
    # log part of (7.4) and (2.3)
    xp,xm=sp.symbols('x_+ x_-',positive=True); N2=-(64/(3*q**2))*(2*x-s+2*q**2/x); G2=(64/(3*q**2))*(x-2*s+q**2/x); E2=(64/(3*q**2))*(x+s+q**2/x); F2=32*D/(3*q*x**2)
    ns,ps,cs=-(32/(3*q**2))*(2*x-s+2*q**2/x),32*D/(3*q*x**2),-64*s/q**2; ts=-(32/q**2)*(2*x-s)
    report('log part of (7.4): n*=N2/2, p*=Phi2, c*=G2-E2, and E2=-n*-c*/2',z0(ns-N2/2) and z0(ps-F2) and z0(cs-(G2-E2)) and z0(E2+ns+cs/2))
    dl2=s**2-4*q**2; g_=((2*x-s)/3*(s*x-2*q**2)/x,(2*x-s)/3*q*D/x**2,2*dl2); e_=(2*q*D/x,D*(s*x-2*q**2)/(2*x**2),0); K=-32*s/(q**2*dl2)                # (9.20) for y=xi (m=1), times delta^2 resp. 1
    report('it is the combination -(32s/(q^2 delta^2)) [ delta^2 (grav., y=xi) - (4q/(3s)) (e.m., y=xi) ] of the modes (9.20)',all(z0(K*(u-4*q/(3*s)*v)-w_) for u,v,w_ in zip(g_,e_,(ns,ps,cs))))
    report('log part of h2 (2.3): tau* solves (Delta tau\')\'=2 tau',z0(dd(D*dd(ts))-2*ts))
    # Laurent series at infinity and residues (9.27)
    def ser(nn,sig,N0,num=6):
        co=[sp.Integer(1)]
        for i in range(1,num+1):
            m=N0-i; t=(s*(m+1)*m+sig)*co[i-1]-(q**2*(m-1)*(m+3)*co[i-2] if i>=2 else 0); co.append(sp.factor(t/(m**2-nn**2)))
        return co
    class L:
        def __init__(z,N0,c): z.N=N0; z.c=c
        def D(z): return L(z.N-1,[ci*(z.N-i) for i,ci in enumerate(z.c)])
        def shift(z,k): return L(z.N+k,z.c)
        def times(z,f): return L(z.N,[f*ci for ci in z.c])
        def plus(z,o):
            r=int(sp.simplify(z.N-o.N)); return o.plus(z) if r<0 else L(z.N,[z.c[i]+(o.c[i-r] if i>=r else 0) for i in range(min(len(z.c),len(o.c)+r))])
    def fields(nn,sig,N0): Y=L(N0,ser(nn,sig,N0)); return Y.shift(1).D().times(12*q**2/(sig+2*s)),Y.times(2*q)
    hL=lambda w,b: b.D().plus(w.shift(-2).times(-q/2))
    def coeff(N,p,c,u1,us,k1,k):
        """coefficients of x^j, j>=-1, of C(u1,us)"""
        w1,b1=u1; ws,bs=us; h1,hs=hL(w1,b1),hL(ws,bs); M=k-k1; p1=sp.diff(p,x)
        terms=[(2*D**2/x**3*(3*N-c/2),w1.D(),ws.D()),(k*k1*D/(2*x**3)*(3*N+c/2),w1,ws),(-24*D/x*(N-c/2),h1,hs),(24*D/x*p1,w1,hs),(24*D/x*p1,h1,ws),(-6*k*k1/x*(N+c/2),b1,bs),(6*M*k*p/x,w1,bs),(-6*M*k1*p/x,b1,ws)]; tot={}
        for fct,A,B in terms:
            Pn=sp.Poly(sp.expand(sp.cancel(sp.together(fct*x**8))),x); base=int(sp.simplify(A.N+B.N)); m=min(len(A.c),len(B.c))
            for (e,),v in Pn.terms():
                for i in range(m):
                    for j in range(m-i):
                        if e-8+base-i-j>=-1: tot[e-8+base-i-j]=tot.get(e-8+base-i-j,0)+v*A.c[i]*B.c[j]
        return tot
    def reduce(e):
        a,b=sp.fraction(sp.cancel(sp.together(e*(s1+2*s)*(sg+2*s)))); return sp.factor(sp.rem(sp.rem(sp.expand(a),s1**2+2*s*s1-3*(n**2-1)*q**2,s1),sg**2+2*s*sg-3*((n+1)**2-1)*q**2,sg)/b/((s1+2*s)*(sg+2*s)))
    dec,gro=fields(n,s1,-n),fields(n,s1,n); zd,zg=fields(n+1,sg,-n-1),fields(n+1,sg,n+1)
    for name,mode,sig,want in (('scalar type (n*,p*,c*), kappa_1=2n',(ns,ps,sp.Integer(0)+cs),1,-4096*q**2),('tensor type (0,0,-2 tau*), kappa_1=-2n',(sp.Integer(0),sp.Integer(0),-2*ts),-1,-12288*q**2)):
        r1=reduce(coeff(*mode,dec,zg,sig*2*n,2*n+2)[-1]); r2=coeff(*mode,gro,zd,sig*2*n,2*n+2); print('  ',name,': residue on (Y_dec,zeta_gr) =',r1,'; coefficients of x^j, j>=-1, on (Y_gr,zeta_dec):',[sp.factor(sp.simplify(v)) for v in r2.values()])
        report('(9.27) '+name,z0(r1-want) and all(z0(v) for v in r2.values()) and max(r2)==-1)
if part=='D':
    import sympy as sp
    z=sp.symbols('z'); S=1-2*z
    def harmonic(n,e):
        """f dphi1+g dphi2 with *dV=2n e V: 2n e f=-2z g', 2n e g=2(1-z)f' ; f=z*polynomial"""
        c=sp.symbols('c0:%d'%n); f=z*sum(ci*z**i for i,ci in enumerate(c)); g=sp.expand((1-z)*sp.diff(f,z)/(n*e)); eq=sp.expand(n*e*f+z*sp.diff(g,z)); v=sp.Matrix([[sp.diff(eq.coeff(z,i),ci) for ci in c] for i in range(n+2)]).nullspace(); assert len(v)==1
        sub=dict(zip(c,v[0]/v[0][0])); return sp.expand(f.subs(sub)),sp.expand(g.subs(sub))
    ip=lambda A,B: sp.integrate(sp.expand(sp.cancel(A[0]*B[0]/z+A[1]*B[1]/(1-z))),(z,0,1)); pt=lambda A,B: sp.cancel(A[0]*B[0]/z+A[1]*B[1]/(1-z)); top=lambda A,H: ip(A,H)/ip(H,H)
    Vs={1:(z,1-z),-1:(z,z-1)}; Vn={(1,e):Vs[e] for e in Vs}; report('V_1^+- = z dphi1 +- (1-z) dphi2',all(harmonic(1,e)==tuple(sp.expand(t) for t in Vs[e]) for e in Vs))
    for n in range(1,9):
        ok=True
        for e in (1,-1):
            H=harmonic(n+1,e); c=top([S*t for t in Vn[n,e]],H); ok&=c!=0 and top([S*t for t in Vn[n,e]],harmonic(n+1,-e))==0; Vn[n+1,e]=tuple(sp.expand(c*t) for t in H)
        for e in (1,-1): ok&=top([sp.cancel(pt(Vs[e],Vn[n,-e])*t) for t in Vs[e]],Vn[n+1,e])==-1
        P,Mi=Vn[n+1,1],Vn[n+1,-1]; ok&=P[0].subs(z,1)==Mi[0].subs(z,1)!=0 and P[1].subs(z,0)==-Mi[1].subs(z,0)!=0
        report('n=%d: top[V_+-<V_+-,V_n^-+>] = -V_{n+1}^+- , V_{n+1}^+-:=top[S V_n^+-]; axis values equal resp. opposite, non-zero'%n,ok)
print('ALL PASS' if allok else 'SOME FAIL','%.0f s'%(time.time()-t0))
