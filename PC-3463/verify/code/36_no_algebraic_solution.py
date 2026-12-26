"""Theorem 13 (equal angular momenta: algebraic solutions, for all values of M, Q != 0, J != 0).
Exact computer algebra (sympy).  Usage: python3 36_no_algebraic_solution.py A|B|C|D
 A: the equations (9.56)-(9.58) follow from the field equations of Section 1; controls: Myers-Perry (q=0) and the supergravity solution [CCLP] (lambda=1)
 B: exponents at a pole of b: complete elimination (Groebner bases) for x0 != 0, x0 = 0, x0 = infinity; no admissible rational solution.
    Control: with the Chern-Simons terms, lambda^2=1, the leading coefficients have a common zero, and the exponents of [CCLP] are admissible
 C: solutions with constant B and b: classification, and direct check in the five-dimensional field equations (rational test points)
 D: part (ii): b, Db, V are algebraic over C(x,B,B',...,B'''') along every asymptotically flat solution with qJ != 0 (exact series, Groebner bases;
    independent numerical check of the Jacobian)"""
import sympy as sp, sys, time, itertools
t0=time.time(); R=sp.Rational; res=[]
def ck(name,ok,info=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ')+name+('  '+str(info) if info!='' else ''),flush=True)
x,J,q,lam=sp.symbols('x J q lambda')
def pots(B,b,la=0):
    j=J+R(3,2)*q*b-8*la*b**3; e=q/8-2*la*b**2
    w=B**2/2-x*B/2+6*B*b**2+j**2/(2*B)+6*e**2
    Sh=2*B**2-x*B/2-j**2/B+12*B*b**2
    SP=3*B**2-R(3,2)*x*B+12*e**2+24*B*b**2
    Rb=j*e-4*la*b*e*B+B**2*b
    return w,Sh,SP,Rb

if 'A' in sys.argv[1:]:
    h1,B,b,bp,V=sp.symbols('h1 B b bp V')          # h', B, b, b', V at a point: independent
    w,Sh,SP,Rb=pots(B,b)
    lnP=1/x-x*SP/(3*V)+4*x*bp**2/B                  # (P)
    h2=(Sh-12*V*bp**2/B)/V-lnP*h1                   # (h):  V h''+V (lnP)' h' = S_h - 12 V b'^2/B
    b2=Rb/V-(lnP-1/x-h1)*bp                         # (b)
    ck('(h),(b) as in Section 1', sp.simplify(V*h2+(V/x-x*SP/3+4*x*V*bp**2/B)*h1-Sh+12*V*bp**2/B)==0 and
       sp.simplify(V*b2+(-x*SP/3+4*x*V*bp**2/B-V*h1)*bp-Rb)==0 and sp.simplify(SP-2*w-Sh)==0)
    g=(3+x*h1)/2; g1=(h1+x*h2)/2
    U=V*g**2/x**2; U1=(U/g)*(h1+3/(2*x)-6*x*bp**2/B)-(g/x)*w          # (U)
    V1=(U1-V*2*g*g1/x**2+2*V*g**2/x**3)*x**2/g**2                       # V' from (U)
    F1=2*lnP-V1/V                                                        # F'/F, F = P^2/V
    B1=B*(h1+1/x)
    K=F1*B1/(2*B)+F1/x+B1/(x*B)+1/(2*x**2)-6*bp**2/B                     # A'/A = 1/x
    ck('(C): V K + w = 0', sp.simplify(sp.together(V*K+w))==0)
    a=x*lnP; m=x*F1; eta=x*h1; Deta=x*(h1+x*h2); y_=x**2*bp**2/B
    ck('(P): x^2 S_P/(3V) = 1-a+4y', sp.simplify(x**2*SP/(3*V)-(1-a+4*y_))==0)
    ck('(h): x^2 S_h/V = D eta+(a-1) eta+12 y', sp.simplify(x**2*Sh/V-(Deta+(a-1)*eta+12*y_))==0)
    ck('(C): -x^2 w/V = m(eta+3)/2+eta+3/2-6y', sp.simplify(sp.together(-x**2*w/V-(m*(eta+3)/2+eta+R(3,2)-6*y_)))==0)
    dot=lambda f: x*(sp.diff(f,x)+sp.diff(f,h1)*h2+sp.diff(f,B)*B1+sp.diff(f,b)*bp+sp.diff(f,bp)*b2+sp.diff(f,V)*V1)     # D along solutions
    H=dot(m)+Deta+(a-1)*(m+eta+2)-x**3*B/(2*V)
    ck('(H): x^3 B/(2V) = D(m+eta)+(a-1)(m+eta+2) (the Weyl radius is harmonic)', sp.cancel(sp.together(H))==0)
    ck('(9.57): 12 y = 3(1-a)-D eta-(a-1) eta+m(eta+3)+2 eta+3', sp.simplify(sp.together(12*y_-(3*(1-a)-Deta-(a-1)*eta+m*(eta+3)+2*eta+3)))==0)
    D=lambda f: x*sp.diff(f,x)
    # Myers-Perry with equal rotation parameters a, x = r^2+a^2
    mu,aa=sp.symbols('mu a',positive=True)
    Dm=x**2-mu*x+mu*aa**2; Bm=x/4+mu*aa**2/(4*x); Vm=(x**2+mu*aa**2)*Dm/16; Fm=Dm/(x**2+mu*aa**2)       # P = Dm/4
    w=pots(Bm,0*x)[0].subs(q,0); eta=D(sp.log(4*Bm/x)); m=D(sp.log(Fm)); a=(m+D(sp.log(Vm)))/2
    J2=sp.simplify(sp.solve(sp.Eq((x**2*w/Vm+m*(eta+3)/2+eta+R(3,2)).subs(J**2,sp.Symbol('JJ')).subs(x,7),0),sp.Symbol('JJ'))[0])
    r=[sp.simplify(sp.together(z.subs(q,0).subs(J**2,J2))) for z in 
       [x**2*pots(Bm,0*x)[2]/(3*Vm)-(1-a), x**2*pots(Bm,0*x)[1]/Vm-(D(eta)+(a-1)*eta), x**2*pots(Bm,0*x)[0]/Vm+m*(eta+3)/2+eta+R(3,2), x**3*Bm/(2*Vm)-D(m+eta)-(a-1)*(m+eta+2)]]
    ck('control: Myers-Perry satisfies the equations, J^2 =',r==[0,0,0,0],J2)
    # supergravity, lambda=1: b=b1/x, B=x/4+be/x-4 b1^2/x^2, be = -4 b1 (J+b1)/q
    b1=sp.Symbol('b1'); la=1; be=-4*b1*(J+la*b1)/q
    Bs=x/4+be/x-4*b1**2/x**2; bs=b1/x
    w,Sh,SP,Rb=pots(Bs,bs,la); h1=sp.diff(Bs,x)/Bs-1/x; bp=sp.diff(bs,x)
    Vs=sp.factor(sp.cancel((Rb+x*SP*bp/3)/(sp.diff(bp,x)+4*x*bp**3/Bs-h1*bp)))
    lnPs=sp.cancel(1/x-x*SP/(3*Vs)+4*x*bp**2/Bs); m=sp.cancel(2*x*lnPs-D(Vs)/Vs); a=x*lnPs; eta=x*h1; y_=x**2*bp**2/Bs
    E=[x**2*Sh/Vs-(D(eta)+(a-1)*eta+12*y_), x**2*w/Vs+m*(eta+3)/2+eta+R(3,2)-6*y_, x**3*Bs/(2*Vs)-D(m+eta)-(a-1)*(m+eta+2)]
    ck('control: lambda=1, b=b1/x, B=x/4+be/x-4b1^2/x^2, q be=-4 b1(J+b1): all equations hold',[sp.cancel(sp.together(z)) for z in E]==[0,0,0])
    m_,qc,th=sp.symbols('m q_c theta')          # [CCLP] with equal rotation parameters 2*theta, notation of script 04
    f=2*m_*x-qc**2; Bf=x/4+2*qc*th**2/x+f*th**2/x**2; sb={b1:-qc*th/2,q:-qc,J:-th*(2*m_+qc)/2}
    ck('control: this is the solution [CCLP] with equal rotation parameters', sp.simplify(Bf-Bs.subs(sb))==0)
    ck('   there V ~ x^(-1), F ~ x, P -> const at x=0 (exponents used as a control in part B)', sp.limit(sp.cancel(Vs*x),x,0)!=0 and sp.cancel(Vs*x).subs(x,0).is_finite is not False and
       sp.simplify(sp.limit(a,x,0))==0 and sp.simplify(sp.limit(m,x,0))==1)

if 'B' in sys.argv[1:]:
    L,nu,u,m,r,X,Z,s1,s2,s3,s4=V7=sp.symbols('L nu u m r X Z s1 s2 s3 s4')
    # (1) x0=0 or infinity.  k=2u+2-m; X!=0 => k=2+2nu; Z!=0 => k=3+nu; r!=0 => nu=2L; always L!=0
    E=lambda la: [X*(1+8*r+16*la*r**2)-Z/2-(-u+4*L**2*r), X*(2+12*r-64*la*r**3)-Z/2-(u*(nu-1)+12*L**2*r),
        -X*(R(1,2)+6*r+24*la*r**2+32*la*r**3)+Z/2-(m*(nu+2)/2+nu+R(1,2)-6*L**2*r), X*(1+8*la*r+16*la*r**2)-L*(L+u-nu), Z/2-u*(m+nu+1)]      # la=lambda^2
    # the coefficients for lambda!=0 follow from pots
    B_,c_=sp.symbols('B_ c_'); la_=sp.Symbol('la_')
    bb_=sp.Symbol('bb_'); PP=[z.subs({q:0,J:0,x:0}) for z in pots(B_,bb_,la_)]; PP[3]=PP[3]/bb_
    P4=[sp.expand(sp.cancel(sp.expand(sp.cancel(z)/B_**2).subs(bb_,sp.Symbol('s_')*sp.Symbol('S_')).subs(B_,sp.Symbol('S_')**2)).subs(sp.Symbol('s_'),sp.sqrt(r))) for z in PP]
    ck('leading coefficients of w, S_h, S_P, R_b/b (divided by B^2) for b^2/B -> r, with the Chern-Simons terms',
       [sp.simplify(z) for z in (P4[2]-3*(1+8*r+16*la_**2*r**2), P4[1]-(2+12*r-64*la_**2*r**3), P4[0]-(R(1,2)+6*r+24*la_**2*r**2+32*la_**2*r**3), P4[3]-(1+8*la_**2*r+16*la_**2*r**2))]==[0,0,0,0])
    found=[]; bad=False
    for zX,zZ,zr in itertools.product((0,1),repeat=3):      # 1: not zero
        eqs=E(0)+[s4*L-1]; sub={}
        gens=[s1,s2,s3,s4]
        eqs+= [s1*X-1, 2*u+2-m-(2+2*nu)] if zX else [X,s1]
        eqs+= [s2*Z-1, 2*u+2-m-(3+nu)] if zZ else [Z,s2]
        eqs+= [s3*r-1, nu-2*L] if zr else [r,s3]
        G=sp.groebner(eqs,s1,s2,s3,s4,X,Z,m,r,u,nu,L,order='lex')
        tag='X%s0 Z%s0 r%s0'%tuple('!=' if z else '=' for z in (zX,zZ,zr))
        if G.exprs==[1]: print('   %-18s no solution'%tag); continue
        last=[g for g in G.exprs if g.free_symbols<={L}]
        if not last:                                          # one-parameter family: only X=Z=r=0
            fam=[sp.factor(g) for g in G.exprs if g.free_symbols<={L,nu,u}]; print('   %-18s family: %s'%(tag,fam))
            ck('%s: b ~ B, so b^2/B is not bounded: excluded'%tag, (zX,zZ,zr)==(0,0,0) and sp.expand(sp.groebner(fam,u,nu,L,order='lex').reduce(nu-L)[1])==0); continue
        f=sp.factor(last[0]); rt=sp.roots(sp.Poly(last[0],L),filter='Q')
        sols=[]
        for L0 in rt:
            GG=sp.groebner([g.subs(L,L0) for g in G.exprs],s1,s2,s3,s4,X,Z,m,r,u,nu,order='lex')
            for sol in sp.solve(GG.exprs,[X,Z,m,r,u,nu],dict=True) or []:
                if all(v.is_rational for kk,v in sol.items() if kk in (m,u,nu)): sols.append({**sol,L:L0})
        print('   %-18s %s ; rational: %s'%(tag,f,[{str(k_):v for k_,v in sorted(z.items(),key=lambda t:str(t[0])) if k_ in (L,nu,u,m,r,X,Z)} for z in sols]))
        for z in sols:
            k=2*z[u]+2-z[m]; ex=2+2*z[nu]-k; ez=3+z[nu]-k         # exponents of x^2B^2/V and x^3B/V
            for pt in ('0','inf'):
                sg=1 if pt=='0' else -1                            # x^e -> 0 at the point iff sg*e>0
                pole=sg*z[L]<0 and sg*z[nu]<0
                bdd=(z[nu]==2*z[L]) if z.get(r,0)!=0 else sg*(2*z[L]-z[nu])>0
                okX=(ex==0) if z.get(X,0)!=0 else sg*ex>0
                okZ=(ez==0) if z.get(Z,0)!=0 else sg*ez>0
                if pole and bdd and okX and okZ: found.append((pt,z)); bad=True
    ck('x0=0 and x0=infinity: no rational exponents are compatible with a pole of b', not bad, found)
    # (2) x0 != 0, infinity
    p,n,l,mm=sp.symbols('p n l m0'); k0=2*l-mm; ok=True
    for zX,zr in itertools.product((0,1),repeat=2):
        eqs=[X*(1+8*r)-4*p**2*r, 2*X*(1+6*r)-(n*(l-1)+12*p**2*r), -X*(1+12*r)/2-(mm*n/2-6*p**2*r), X-p*(p-1+l-n), (l-1)*(mm+n), s4*p-1]
        eqs+=[s1*X-1, k0-(2+2*n)] if zX else [X,s1]
        eqs+=[s3*r-1, n-2*p] if zr else [r,s3]
        G=sp.groebner(eqs,s1,s3,s4,X,mm,r,l,n,p,order='lex')
        tag='X%s0 r%s0'%tuple('!=' if z else '=' for z in (zX,zr))
        if G.exprs==[1]: print('   x0 finite, %-10s no solution'%tag); continue
        print('   x0 finite, %-10s'%tag,[sp.factor(g) for g in G.exprs])
        # admissible only if n<=2p<0
        ok&= sp.expand(G.reduce(n*(n-p))[1])==0
    ck('x0 != 0, infinity: no solution, or n=p or n=0 in contradiction to n<=2p<0', ok)
    # control: lambda^2=1
    co=[1+8*r+16*r**2, 2+12*r-64*r**3, R(1,2)+6*r+24*r**2+32*r**3]
    G=sp.groebner(co+[1+8*r+16*r**2],r); ck('control lambda^2=1: the four leading coefficients have the common zero r=-1/4 (so x^2B^2/V need not be bounded: [CCLP])', len(G.exprs)==1 and sp.expand(G.exprs[0]-(r+R(1,4))**2)==0,[sp.factor(g) for g in G.exprs])

if 'C' in sys.argv[1:]:
    B0,b0,c=sp.symbols('B0 b0 c'); j0=J+R(3,2)*q*b0
    w,Sh,SP,Rb=pots(B0,b0)
    Js=sp.solve(Rb,J)[0]                                        # R_b=0
    cond=sp.factor(sp.together((SP-3*Sh).subs(J,Js)))
    print('   R_b=0: J =',sp.factor(Js),';  S_P-3S_h =',cond)
    ck('constant B, b: (B^2-q^2/16)(1-64 B b^2/q^2)=0', sp.simplify(cond+3*(B0**2-q**2/16)*(1-64*B0*b0**2/q**2))==0 or sp.simplify(cond-3*(B0**2-q**2/16)*(1-64*B0*b0**2/q**2))==0)
    # V from D V=(5/2)V-2x^2 S_h+x^2 w
    s=sp.Symbol('s',positive=True)                              # x=s^2
    al=sp.simplify(Sh+x*B0/2); bt=sp.simplify(w+x*B0/2)
    Vg=B0*x**3+c*x**R(5,2)+2*(2*al-bt)*x**2
    ck('general solution V=B x^3+c x^(5/2)+2(2 alpha-beta)x^2', sp.simplify(x*sp.diff(Vg,x)-R(5,2)*Vg+2*x**2*Sh-x**2*w)==0)
    for name,sb in (('I: B=q/4, b=-J/(2q)',{B0:q/4,b0:-J/(2*q)}),('II: b=q/(8 sqrt B), J=-B^(3/2)-3q^2/(16 sqrt B)',{b0:q/(8*sp.sqrt(B0)),J:-sp.sqrt(B0)**3-3*q**2/(16*sp.sqrt(B0))})):
        f=lambda z: sp.simplify(sp.together(z.subs(sb).subs(sb)))
        ck('family %s: R_b=0, S_P=3S_h, alpha=beta'%name, [f(Rb),f(SP-3*Sh),f(al-bt)]==[0,0,0], 'A0 = %s'%sp.simplify(f(al/(2*B0))))
    # five-dimensional check, exact rational arithmetic at test points: metric (1.1) with A=rho^2, F=1/G=1-2M/rho+A0/rho^2
    z_,rho,ps,ph,t=sp.symbols('z rho psi phi t'); M,A0,jj,qq,bb,BB=sp.symbols('M A0 j q_ b_ B_')
    Y=[t,rho,z_,ps,ph]                                          # z=cos(theta)
    def field5(sub):
        F=1-2*M/rho+A0/rho**2; sB=sub['sB']; om=-jj/(sB**3*rho); fi=-sp.sqrt(3)*qq/(8*sB*rho)
        e3=[-om,0,0,1,z_]; g=sp.zeros(5)
        g[0,0]-=F; g[1,1]+=1/F; g[2,2]+=rho**2/(1-z_**2); g[4,4]+=rho**2*(1-z_**2)
        for i in range(5):
            for k in range(5): g[i,k]+=BB*e3[i]*e3[k]
        A=[fi,0,0,sp.sqrt(3)*bb,sp.sqrt(3)*bb*z_]
        g=g.subs(sub['v']); A=[sp.sympify(z).subs(sub['v']) for z in A]; pt=sub['pt']
        gi=sp.simplify(g.inv()); dg=[[[sp.diff(g[i,k],Y[a]) for a in range(5)] for k in range(5)] for i in range(5)]
        Gam=[[[sum(gi[i,s_]*(dg[s_][k][a]+dg[s_][a][k]-dg[k][a][s_]) for s_ in range(5))/2 for a in range(5)] for k in range(5)] for i in range(5)]
        Fm=sp.Matrix(5,5,lambda i,k: sp.diff(A[k],Y[i])-sp.diff(A[i],Y[k]))
        at=lambda z: sp.simplify(sp.sympify(z).subs(pt))
        dG=[[[[at(sp.diff(Gam[i][k][a],Y[s_])) if s_ in (1,2) else sp.Integer(0) for s_ in range(5)] for a in range(5)] for k in range(5)] for i in range(5)]
        G0=[[[at(Gam[i][k][a]) for a in range(5)] for k in range(5)] for i in range(5)]; g0=g.applyfunc(at); gi0=gi.applyfunc(at); F0=Fm.applyfunc(at)
        Ric=sp.Matrix(5,5,lambda k,a: sum(dG[i][k][a][i]-dG[i][k][i][a] for i in range(5))+sum(G0[i][i][s_]*G0[s_][k][a]-G0[i][a][s_]*G0[s_][k][i] for i in range(5) for s_ in range(5)))
        FF=F0*gi0*F0.T; F2=sum(gi0[i,k]*FF[i,k] for i in range(5) for k in range(5))
        Ein=(Ric-2*(FF-g0*F2/6)).applyfunc(sp.simplify)
        sq=sp.sqrt(-g.det()); Fu=gi*Fm*gi.T
        Mx=[sp.simplify(at(sum(sp.diff(sq*Fu[i,k],Y[i]) for i in (1,2)))) for k in range(5)]
        return all(z==0 for z in Ein), all(z==0 for z in Mx)
    pt={rho:R(7,2),z_:R(3,5)}
    for name,(q0,B1,b1) in (('I',(4,1,R(1,3))),('II',(8,4,R(1,2)))):       # II: b=q/(8 sqrt B)
        sB=sp.sqrt(B1); j1=-8*b1*B1**2/sp.Integer(q0); A1=B1+6*b1**2-j1**2/(2*B1**2)
        v={M:R(5,3),A0:A1,jj:j1,qq:q0,bb:b1,BB:B1}
        r5=field5({'sB':sB,'v':v,'pt':pt}); ck('5D field equations (Einstein, Maxwell), family %s, q=%s, J=%s, M=5/3'%(name,q0,j1-R(3,2)*q0*b1),r5==(True,True),r5)
    v=dict(v); v[bb]=b1+R(1,10); r5=field5({'sB':sB,'v':v,'pt':pt}); ck('control: changed b violates them',r5!=(True,True),r5)

if 'D' in sys.argv[1:]:
    # Already B determines the solution: b, c=D b, v=x^2/V are algebraic over C(x,B,eta,D eta,D^2 eta,D^3 eta) along every asymptotically flat solution with qJ!=0
    from sympy import QQ, ring
    h=QQ(1,2)
    P0,x_,B,iB,e,g,b,c,v,q_,J_=ring('x,B,iB,e,g,b,c,v,q,J',QQ)          # e=eta, g=1/(eta+3), iB=1/B
    j=J_+QQ(3,2)*q_*b; y_=c**2*iB
    SP=3*B**2-QQ(3,2)*x_*B+24*B*b**2+QQ(3,16)*q_**2; Sh=2*B**2-h*x_*B+12*B*b**2-j**2*iB; w=h*B**2-h*x_*B+6*B*b**2+h*j**2*iB+QQ(3,32)*q_**2; Rb=q_*j*QQ(1,8)+B**2*b
    a1=4*y_-v*SP*QQ(1,3); m_=2*g*(-v*w-e-QQ(3,2)+6*y_)                     # a-1 from (P), m from (C)
    Psi=[v*Sh-a1*e-12*y_]                                                    # D eta from (h)
    gens=[x_,B,iB,e,g,b,c,v]; der=[x_,(1+e)*B,-(1+e)*iB,Psi[0],-g**2*Psi[0],c,v*Rb-(a1-1-e)*c,(-2*a1+m_)*v]
    def red(p):                                                              # B*iB=1
        d={}
        for mon,co in p.items():
            mon=list(mon); k=min(mon[1],mon[2]); mon[1]-=k; mon[2]-=k; mon=tuple(mon); d[mon]=d.get(mon,0)+co
        return P0.from_dict({k:z for k,z in d.items() if z})
    Dp=lambda p: red(sum((p.diff(z)*dz for z,dz in zip(gens,der)),P0.zero))
    Psi[0]=red(Psi[0]); Psi+=[Dp(Psi[0])]; Psi+=[Dp(Psi[1])]; print('   number of terms of D eta, D^2 eta, D^3 eta:',[len(z) for z in Psi])
    NN=10; S,b1,be,v1,qq,JJ=ring('b1,be,v1,q,J',QQ)
    class Ser:                                                               # Laurent series in 1/x
        def __init__(s,val,a): s.v=val; s.a=(list(a)+[S.zero]*NN)[:NN]
        def __add__(s,o):
            val=min(s.v,o.v); r=[S.zero]*NN
            for t in (s,o):
                for i in range(NN-(t.v-val)): r[i+t.v-val]+=t.a[i]
            return Ser(val,r)
        def __mul__(s,o):
            if not isinstance(o,Ser): return Ser(s.v,[z*o for z in s.a])
            r=[S.zero]*NN
            for i,z in enumerate(s.a):
                if z:
                    for k in range(NN-i):
                        if o.a[k]: r[i+k]+=z*o.a[k]
            return Ser(s.v+o.v,r)
        def D(s): return Ser(s.v,[z*QQ(-(s.v+i)) for i,z in enumerate(s.a)])
        def inv(s):
            i0=QQ(1)/s.a[0].coeff(1); r=[S.one*i0]
            for n in range(1,NN): r.append(-sum((s.a[i]*r[n-i] for i in range(1,n+1)),S.zero)*i0)
            return Ser(-s.v,r)
        def co(s,k):                                                         # coefficient of x^-k
            assert k-s.v<NN,'precision'
            return s.a[k-s.v] if k>=s.v else S.zero
    X=Ser(-1,[S.one]); con=lambda p: Ser(0,[S.one*p])
    def ev(p,sers):                                                          # sers[8]: table of powers
        cache=sers[8]
        def pw(i,k):
            if (i,k) not in cache: cache[(i,k)]=con(1) if k==0 else pw(i,k-1)*sers[i]
            return cache[(i,k)]
        gr={}
        for mon,co in p.items(): gr[mon[:8]]=gr.get(mon[:8],S.zero)+S.one*co*qq**mon[8]*JJ**mon[9]
        tot=None
        for mon,co in gr.items():
            t=con(1)
            for i,k in enumerate(mon):
                if k: t=t*pw(i,k)
            tot=t*co if tot is None else tot+t*co
        return tot
    def sers(Bn,bn,un):
        Bs,bs,vs=Ser(-1,Bn),Ser(1,bn),Ser(2,un); iBs=Bs.inv(); es=Bs.D()*iBs+con(-1); return [X,Bs,iBs,es,(es+con(3)).inv(),bs,bs.D(),vs,{}]
    def resid(*z):
        s=sers(*z); return [(s[3].D()+ev(Psi[0],s)*QQ(-1)),(s[6].D()+ev(red(der[6]),s)*QQ(-1)),(s[7].D()+ev(red(der[7]),s)*QQ(-1))]
    Bn=[S.one*QQ(1,4),S.zero,be]; bn=[b1]; un=[S.one*16,-16*v1]                # B=x/4+be/x+..., b=b1/x+..., V=x^4/16(1+v1/x+...)
    diag=[]; r=resid(Bn,bn,un); start=all(r[i].co(k)==0 for i,ks in ((0,(0,1,2)),(1,(0,1)),(2,(0,1,2,3))) for k in ks)
    for n in range(2,NN-1):
        Bn.append(S.zero); bn.append(S.zero); un.append(S.zero); r=resid(Bn,bn,un); base=[r[0].co(n+1),r[1].co(n),r[2].co(n+2)]
        dg=[QQ(4*(n-1)*(n+2)),QQ(n*n-1),QQ(-(n-1))]
        Bn[-1],bn[-1],un[-1]=[-z*(QQ(1)/d) for z,d in zip(base,dg)]
    r=resid(Bn,bn,un); ok=all(r[i].co(k)==0 for i,s_ in ((0,1),(1,0),(2,2)) for k in range(NN-2+s_+1))
    ck('formal solution at a flat end with free b1, beta1, v1; no obstruction at the resonance; recursion with 4(n-1)(n+2), n^2-1, -(n-1)',start and ok)
    s=sers(Bn,bn,un); M=[[ev(p.diff(z),s) for z in (b,c,v)] for p in Psi]
    neg=lambda z: z*QQ(-1)
    det=M[0][0]*(M[1][1]*M[2][2]+neg(M[1][2]*M[2][1]))+M[0][1]*(M[1][2]*M[2][0]+neg(M[1][0]*M[2][2]))+M[0][2]*(M[1][0]*M[2][1]+neg(M[1][1]*M[2][0]))
    C={k:det.co(k) for k in range(det.v,12)}; lead=min(k for k in C if C[k]); E={k:C[k].as_expr() for k in C}
    s_b1,s_be,s_v1,s_q,s_J=sp.symbols('b1 be v1 q J')
    print('   Jacobian: x^-%d (%s), x^-%d (%s)'%(lead,sp.factor(E[lead]),lead+1,sp.factor(E[lead+1])))
    ck('Jacobian begins with 18432 b1 beta1 (8qJ-b1 v1) x^-5', lead==5 and sp.expand(E[5]-18432*s_b1*s_be*(8*s_q*s_J-s_b1*s_v1))==0)
    z8=sp.factor(E[8].subs(s_b1,0)); z9=sp.factor(E[9].subs({s_b1:0,s_be:0})); z11=sp.factor(E[11].subs({s_b1:0,s_be:0,s_v1:0}))
    print('   b1=0: x^-8:',z8,'; beta1=0: x^-9:',z9,'; v1=0: x^-11:',z11)
    ck('b1=0: beta1=0, then v1=0, then the coefficient of x^-11 is not zero', sp.simplify(z8/(s_J**2*s_be*s_q**4)).is_number and sp.simplify(z9/(s_J**4*s_q**2*s_v1**2)).is_number and z11!=0 and sp.simplify(z11/(s_J**4*s_q**6)).is_number and all(E[k].subs(s_b1,0)==0 for k in (5,6,7)))
    t=sp.Symbol('t')
    F=[sp.expand(sp.cancel(E[k].subs(s_be,0).subs(s_J,1)/s_b1)) if sp.expand(E[k].subs({s_be:0,s_b1:0}))==0 else sp.expand(E[k].subs(s_be,0).subs(s_J,1)) for k in (7,8,9,10)]
    G=sp.groebner(F+[t*s_b1*s_q-1],t,s_v1,s_b1,s_q,order='grevlex'); ck('b1!=0, beta1=0 (J=1 by scaling): coefficients of x^-7,...,x^-10 have no common zero with q b1!=0',G.exprs==[1])
    vv=8*s_q*s_J/s_b1; bb=sp.solve(sp.cancel(E[6].subs(s_v1,vv)/(9216*s_b1*s_be)),s_be)[0]
    F=[sp.numer(sp.cancel(sp.together(E[k].subs({s_v1:vv,s_be:bb}).subs(s_q,1)))) for k in (7,8,9)]
    G=sp.groebner(F+[t*s_b1*s_J-1],t,s_b1,s_J,order='grevlex'); ck('b1!=0, beta1!=0: v1=8qJ/b1, beta1=-q^2(6J^2+b1^2)/(2b1^2) from x^-5, x^-6; then x^-7, x^-8, x^-9 have no common zero (q=1)',G.exprs==[1] and sp.simplify(bb+s_q**2*(6*s_J**2+s_b1**2)/(2*s_b1**2))==0)
    # independent numerical check of the Jacobian: Taylor expansion of solutions of (h),(b),(P),(C) with perturbed data
    import mpmath as mp
    mp.mp.dps=60; num=dict(b1=mp.mpf('0.7'),be=mp.mpf('-0.4'),v1=mp.mpf('-1.3'),q=mp.mpf('0.9'),J=mp.mpf('0.5')); K=6
    val=lambda p: mp.fsum(mp.mpf(int(cc.p))/int(cc.q)*mp.fprod(mp.mpf(num[n])**k for n,k in zip(('b1','be','v1','q','J'),mon)) for mon,cc in p.items())
    x0=mp.mpf(10)**5; at=lambda se: mp.fsum(val(z)*x0**(-(se.v+i)) for i,z in enumerate(se.a) if z)
    B0,e0,b0,c0,v0=[at(s[i]) for i in (1,3,5,6,7)]; qn,Jn=num['q'],num['J']
    def mul(p,r): return [mp.fsum(p[i]*r[n-i] for i in range(n+1)) for n in range(K)]
    def dv(p,r):
        z=[]
        for n in range(K): z.append((p[n]-mp.fsum(r[i]*z[n-i] for i in range(1,n+1)))/r[0])
        return z
    lin=lambda *tt: [mp.fsum(f*p[n] for f,p in tt) for n in range(K)]
    one=[mp.mpf(1)]+[mp.mpf(0)]*(K-1); xs=[x0/mp.factorial(n) for n in range(K)]          # x=x0 e^s
    def deta(b0,c0,v0):                                                                  # (D^k eta)(x0), k=1,2,3
        st=[[z]+[mp.mpf(0)]*(K-1) for z in (B0,e0,b0,c0,x0**2/v0)]
        for _ in range(K):
            Bq,eq,bq,cq,Vq=st; jq=lin((Jn,one),(1.5*qn,bq)); B2=mul(Bq,Bq); xB=mul(xs,Bq); Bb=mul(Bq,mul(bq,bq)); j2=dv(mul(jq,jq),Bq); x2V=dv(mul(xs,xs),Vq); yq=dv(mul(cq,cq),Bq)
            aq=lin((1,one),(4,yq),(-mp.mpf(1)/3,mul(x2V,lin((3,B2),(-1.5,xB),(24,Bb),(3*qn**2/16,one)))))
            mq=dv(lin((-1,mul(x2V,lin((.5,B2),(-.5,xB),(6,Bb),(.5,j2),(3*qn**2/32,one)))),(-1,eq),(-1.5,one),(6,yq)),lin((.5,eq),(1.5,one)))
            rhs=[mul(Bq,lin((1,one),(1,eq))), lin((1,mul(x2V,lin((2,B2),(-.5,xB),(12,Bb),(-1,j2)))),(-1,mul(lin((1,aq),(-1,one)),eq)),(-12,yq)), cq,
                 lin((1,mul(x2V,lin((qn/8,jq),(1,mul(B2,bq))))),(-1,mul(lin((1,aq),(-2,one),(-1,eq)),cq))), mul(Vq,lin((2,aq),(-1,mq)))]
            st=[[z[0]]+[r_[n]/(n+1) for n in range(K-1)] for z,r_ in zip(st,rhs)]
        return [mp.factorial(k)*st[1][k] for k in (1,2,3)]
    M=mp.matrix(3,3); z0=[b0,c0,v0]
    for l in range(3):
        dl=mp.mpf(10)**-20*abs(z0[l]); up=list(z0); dn=list(z0); up[l]+=dl; dn[l]-=dl; u_,d_=deta(*up),deta(*dn)
        for i in range(3): M[i,l]=(u_[i]-d_[i])/(2*dl)
    jac=mp.det(M); ex=mp.fsum(val(C[k])*x0**-k for k in C if C[k]); print('   numerical Jacobian at x=10^5: %s, series: %s'%(mp.nstr(jac,15),mp.nstr(ex,15)))
    ck('independent numerical Jacobian agrees with the series (relative deviation < 1e-20)',abs(jac/ex-1)<mp.mpf(10)**-20, mp.nstr(abs(jac/ex-1),3))
print('time %.0fs'%(time.time()-t0)); print('ALL PASS' if all(res) else 'NOT ALL PASS')
