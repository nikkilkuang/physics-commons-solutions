"""Section 9.22, Theorem 16: small charge on a Myers-Perry black hole with arbitrary rotation parameters a1, a2 (not both zero).
 A (exact): the supergravity solution [CCLP] satisfies the Einstein equations of pure Einstein-Maxwell theory, and its Maxwell equation has the source (9.67);
            for fixed M, J1, J2 its metric has no term of order q, and the Maxwell equation of order q^3 has the source (2/m)(a1^2+a2^2, a1, a2)/Sigma^3
 B (exact): identities of the operator P (9.66), the formulas (9.68), (9.69) and the frame used in Lemma Sigma; the coefficient v of the forced logarithm
            (Remark 2) and its comparison with double power series (no assumption on the form of the solution); the solution z# regular at Sigma=0; equal
            rotation parameters
 C (numerical): nonlinear black holes with J1=J2 near Myers-Perry: monodromy of b around Sigma=0 against the prediction (needs script 37)
 D (numerical): the paths of part (3) of the proof; the solution w of P[w]=S that is regular at the horizon and at the axes and falls off, for unequal rotation
            parameters, and the coefficient of its logarithm at Sigma=0 against v
Usage: python3 39_small_charge_weyl.py A|B|C|D"""
import sys, time, random, os
import sympy as sp
t0=time.time(); res=[]; R=sp.Rational
def ck(name,ok,info=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ')+name+('  '+str(info) if info!='' else ''),flush=True)
x,Y,m,a1,a2,q=sp.symbols('x Y m a1 a2 q'); ze=(1-Y)/2
cc=lambda e: sp.cancel(sp.together(e))
fac=lambda M: M.applyfunc(lambda e: sp.factor(cc(e)))
def mp(m,a1,a2,x):                                   # Myers-Perry (7.12): G_jk, j,k=t,phi1,phi2
    Sig=x+a1**2*(1-ze)+a2**2*ze; p=sp.Matrix([1,-a1*ze,-a2*(1-ze)]); return sp.diag(-1,(x+a1**2)*ze,(x+a2**2)*(1-ze))+m/Sig*p*p.T, p, Sig
def cclp(m,b1,b2,q,x):                               # [CCLP] without cosmological constant, 2m -> m; potential in units of sqrt3/2
    G,p,Sig=mp(m,b1,b2,x); nu=sp.Matrix([0,b2*ze,b1*(1-ze)]); return G-q**2/Sig**2*p*p.T-q/Sig*(nu*p.T+p*nu.T), q*p/Sig, Sig
random.seed(39); rr=lambda lo=1,hi=30,d=12: R(random.randint(lo,hi),random.randint(1,d))

if 'A' in sys.argv[1:]:
    good=[0,0,0,0]; T=4; ctrl=0
    for i in range(T):
        P0={m:rr(20,60,3),a1:rr(1,9,5),a2:-rr(1,9,5),q:rr(1,9,5)}; b1,b2=P0[a1],P0[a2]
        G,A,Sig=cclp(P0[m],b1,b2,P0[q],x); De=(x+b1**2)*(x+b2**2)+P0[q]**2+2*b1*b2*P0[q]-P0[m]*x; Ups=1-Y**2
        good[0]+=cc(-G.det()-De*ze*(1-ze))==0
        pt={x:rr(7,40,3),Y:R(random.randint(-8,8),9)}; ev=lambda M: M.subs(pt)
        g,gx,gy,gxx,gyy=[ev(z) for z in (G,G.diff(x),G.diff(Y),G.diff(x,2),G.diff(Y,2))]; a,ax,ay,axx,ayy=[ev(z) for z in (A,A.diff(x),A.diff(Y),A.diff(x,2),A.diff(Y,2))]
        gi=g.inv(); D,Dp,U,Up=[z.subs(pt) for z in (De,De.diff(x),Ups,Ups.diff(Y))]
        E=D*gxx+Dp*gx+U*gyy+Up*gy-D*gx*gi*gx-U*gy*gi*gy+R(3,4)*(4*(D*ax*ax.T+U*ay*ay.T)-R(4,3)*(D*(ax.T*gi*ax)[0]+U*(ay.T*gi*ay)[0])*g)
        good[1]+=E==sp.zeros(3)
        gix,giy=-gi*gx*gi,-gi*gy*gi; Mx=D*(gix*ax+gi*axx)+Dp*gi*ax+U*(giy*ay+gi*ayy)+Up*gi*ay
        src=-2*P0[q]**2/Sig.subs(pt)**3*sp.Matrix([b1*b2,b2,b1]); good[2]+=Mx==src; ctrl+=(Mx!=sp.zeros(3,1))
        # expansion in q at fixed M, J1, J2 and fixed (X,Y); label = Myers-Perry coordinate x
        m0,al,be=P0[m],b1,b2; t1=(al-q/m0*be)/(1-q**2/m0**2); t2=(be-q/m0*al)/(1-q**2/m0**2)
        s=lambda c1,c2: m0-c1**2-c2**2; d2=s(t1,t2)**2-4*(t1*t2+q)**2; s00=s(al,be); d20=sp.expand(d2.subs(q,0))
        rt=sp.series(sp.sqrt(sp.together(d2/d20)),q,0,4).removeO()                                  # delta(q)/delta(0)
        xq=sp.series(s(t1,t2)/2+rt*(x-s00/2),q,0,4).removeO(); Gq,Aq,_=cclp(m0,t1,t2,q,xq)
        c=lambda M,n: M.applyfunc(lambda e: sp.factor(cc(sp.diff(e,q,n).subs(q,0)/sp.factorial(n))))
        G0,p,S0=mp(m0,al,be,x); nu=sp.Matrix([0,be*ze,al*(1-ze)]); g1=c(Gq,1); g2=c(Gq,2); A1,A2,A3=[c(Aq,n) for n in (1,2,3)]
        ok=g1==sp.zeros(3) and fac(c(Gq,0)-G0)==sp.zeros(3) and fac(A1-p/S0)==sp.zeros(3,1) and fac(A2-nu/(m0*S0))==sp.zeros(3,1)
        M0=G0.inv(); M2=-M0*g2*M0; De0=(x+al**2)*(x+be**2)-m0*x
        op=lambda M,w: (De0*M*w.diff(x)).diff(x)+((1-Y**2)*M*w.diff(Y)).diff(Y)
        lhs=(op(M0,A3)+op(M2,A1)).subs(pt); rhs=(2/m0/S0**3*sp.Matrix([al**2+be**2,al,be])).subs(pt)
        good[3]+=ok and all(cc(z)==0 for z in lhs-rhs)
    ck('[CCLP], two rotation parameters: -det G=Delta zeta(1-zeta) (exact, %d parameter sets)'%T,good[0]==T)
    ck('   first equation (9.40), i.e. the Einstein equations of pure Einstein-Maxwell theory, holds (exact, random rational points)',good[1]==T)
    ck('   Maxwell equation: source -2 q^2 (a1 a2, a2, a1)/Sigma^3 instead of 0 (exact, random rational points)',good[2]==T and ctrl==T)
    ck('for fixed M,J1,J2, at fixed (X,Y): G=G_0+O(q^2), A=q p/Sigma+q^2 nu/(m Sigma)+q^3 A_3+..., and P[A_3]+P_2[p/Sigma]=(2/m)(a1^2+a2^2,a1,a2)/Sigma^3',good[3]==T,'%d of %d'%(good[3],T))

if 'B' in sys.argv[1:]:
    t=sp.Symbol('t'); h=(a1**2-a2**2)/2; Ups=1-Y**2; x0=-(a1**2*(1-ze)+a2**2*ze); X=t+x0          # t=Sigma
    Pi=(X+a1**2)*(X+a2**2); De=Pi-m*X; p=sp.Matrix([1,-a1*ze,-a2*(1-ze)]); pY=p.diff(Y); r=sp.Matrix([-1,-a1/(X+a1**2),-a2/(X+a2**2)])
    H0=sp.diag(-1,(X+a1**2)*ze,(X+a2**2)*(1-ze)); Hi=sp.diag(-1,1/((X+a1**2)*ze),1/((X+a2**2)*(1-ze))); dx=lambda f: f.diff(t); dY=lambda f: f.diff(Y)+h*f.diff(t); Z=sp.zeros(3,1)
    M=Hi-m*Pi/(De*t)*r*r.T
    ck('G_0^{-1}=H^{-1}-(m Pi/(Delta Sigma)) r r^T, r=H^{-1}p depends on x only, p.r=-x Sigma/Pi, p_Y.r=-x h/Pi, G_0^{-1}p=(Pi/Delta) r',
       fac(M*(H0+m/t*p*p.T))==sp.eye(3) and fac(dY(r))==Z and cc((p.T*r)[0]+X*t/Pi)==0 and cc((pY.T*r)[0]+X*h/Pi)==0 and fac(M*p-Pi/De*r)==Z)
    def P(w): return dx(De*Hi*dx(w))+dY(Ups*Hi*dY(w))-m*dx(Pi*(r.T*dx(w))[0]/t*r)-m*r*dY(sp.Matrix([Ups*Pi*(r.T*dY(w))[0]/(De*t)]))[0]
    w=sp.Matrix([sp.Function('w%d'%i)(t,Y) for i in range(3)]); al=(r.T*dx(w))[0]; be=(r.T*dY(w))[0]; mm={m:R(7),a1:R(3,2),a2:R(-2,3)}
    dif=(P(w)-dx(De*M*dx(w))-dY(Ups*M*dY(w))); con_=(p.T*P(w))[0]-(dx(Pi*al)+dY(sp.Matrix([Ups*Pi*be/De]))[0]-m*Ups*h*X*be/(De*t)-Ups*(pY.T*Hi*dY(w))[0])
    jets={}; 
    def num(e):                                      # replace the derivatives of w by random numbers
        e=e.subs(mm).doit(); 
        for d in sorted(e.atoms(sp.Derivative),key=lambda z: -z.derivative_count): jets.setdefault(d,rr()); e=e.subs(d,jets[d])
        for f in e.atoms(sp.Function): jets.setdefault(f,rr()); e=e.subs(f,jets[f])
        return e.subs({t:R(5,7),Y:R(-3,8)})
    ck('formulas (9.68) for P[w] and p.P[w] (arbitrary w, random jets, exact)',all(num(e)==0 for e in dif) and num(con_)==0)
    ck('P[p/Sigma]=0',fac(P(p/t))==Z)
    om=2/(3*m); S=2/(m*t**3)*sp.Matrix([a1**2+a2**2,a1,a2]); St=fac(S-P(om*(p/t**2-sp.Matrix([1,0,0])/(m*t)))); kk=sp.Matrix([a1**2*ze+a2**2*(1-ze)+t/2,a1,a2])
    ck('S-P[(2/(3m))(p/Sigma^2-e_t/(m Sigma))]=(8/(3m Sigma^3))(a1^2 zeta+a2^2(1-zeta)+Sigma/2, a1, a2)',fac(St-8/(3*m*t**3)*kk)==Z,'(%.0f s)'%(time.time()-t0))
    S3=8/(3*m)*kk.subs(t,0); pS2=cc((p.T*St)[0]*t**2); Pi0=Pi.subs(t,0); De0=De.subs(t,0); rp0=r.diff(t).subs(t,0); H00=H0.subs(t,0)
    ck('   p.S~=4/(3m Sigma^2), p_Y.S~_{-3}=8h/(3m), r\'.H S~_{-3}=8/(3m) at Sigma=0; Pi=-h^2(1-Y^2), r\'.p=-x/Pi at Sigma=0',cc(pS2-R(4,3)/m)==0 and cc((pY.T*S3)[0]-8*h/(3*m))==0 and cc((rp0.T*H00*S3)[0]-R(8,3)/m)==0 and cc(Pi0+h**2*Ups)==0 and cc((rp0.T*p)[0]+x0/Pi0)==0)
    v=(pS2+(Ups*h*(pY.T*S3)[0]-Pi0*(rp0.T*H00*S3)[0])/(2*m*x0))/(2*x0); vf=-2*(m*x0+2*De0)/(3*m**2*x0**2)
    ck('coefficient of the logarithm v=-2(m x+2 Delta)/(3 m^2 x^2) at Sigma=0',cc(v-vf)==0,'= (2 m x_0+(a1^2-a2^2)^2(1-Y^2))/(3 m^2 x_0^2): %s'%(cc(vf-(2*m*x0+4*h**2*Ups)/(3*m**2*x0**2))==0))
    f2=sp.Matrix([0,a2*(X+a1**2),-a1*(X+a2**2)]); et=sp.Matrix([1,0,0]); TT=sp.Matrix.hstack(p,f2,et); NN=TT.T*M*TT; dd=(-1,0,1)
    Mh=sp.Matrix(3,3,lambda i,j: cc(NN[i,j]*t**R(dd[i]+dd[j],2))); fin=lambda e: e.is_rational_function(t) and cc(sp.denom(e).subs(t,0))!=0
    ck('frame (p,f_2,e_t), weights (t^{-1/2},1,t^{1/2}): determinant of the frame +-Pi at Sigma=0; the matrix of G_0^{-1} is analytic in t with determinant 4h^2 Pi/Delta at t=0',
       cc(TT.det().subs(t,0)**2-Pi0**2)==0 and all(fin(e) for e in Mh) and cc(Mh.applyfunc(lambda e: e.subs(t,0)).det()-4*h**2*Pi0/De0)==0)
    ck('n=(a1 a2,a2,a1): n.p=0 and n^T G_0 n=x(a1^2(1-zeta)+a2^2 zeta)',(lambda n: cc((n.T*(H0+m/t*p*p.T)*n)[0]+X*x0)==0 and cc((n.T*p)[0])==0)(sp.Matrix([a1*a2,a2,a1])))
    # (9.69): w=t^k(U0+U1 t+U2 t^2) with U_i depending on Y; first U0 arbitrary, then r.U0=0
    k=sp.Symbol('k'); y0=R(-3,8); pol=lambda: sum(rr()*Y**i for i in range(4)); vec=lambda: sp.Matrix([pol() for _ in range(3)]); sg=0
    for mm9 in ({m:R(7),a1:R(3,2),a2:R(-2,3)},{m:R(9,2),a1:R(1,3),a2:R(5,4)},{m:R(3),a1:R(1),a2:R(0)}):
        at0=lambda e: e.subs(t,0).subs(mm9); U1,U2=vec(),vec(); r0,p0_=at0(r),at0(p); H9=at0(Hi); e0=lambda e: cc(e.subs(Y,y0)); hh9=h.subs(mm9); m9=mm9[m]; x9,P9,D9,Y9=at0(x0),at0(Pi),at0(De),1-Y**2
        def low(U0,nn):                              # coefficients of t^{k-3}, ..., in P[w] and of t^{k-2},... in p.P[w]
            f=lambda M_: M_.subs(mm9); w_=(U0+U1*t+U2*t**2); D1=lambda F: F.diff(t)+k*F/t; DY_=lambda F: F.diff(Y)+hh9*D1(F)       # t^{-k} P[t^k w_]
            A_,B_=f(De*M),f(Ups*M); Pw=D1(A_*D1(w_))+DY_(B_*DY_(w_)); ev=lambda e: sp.series(cc(cc(e.subs(Y,y0))*t**3),t,0,nn).removeO()
            return [ev(e) for e in Pw],ev((p0_.T*Pw)[0])
        U0=vec(); a_,b_=low(U0,2); ru=e0((r0.T*U0)[0]); q0=e0(m9**2*x9*P9/D9)
        ok=all(cc(a_[i].coeff(t,0)-k*(k-2)*q0*ru*e0(r0[i]))==0 for i in range(3)) and cc(b_.coeff(t,0))==0 and cc(b_.coeff(t,1)-k*(2-k)*e0(m9*x9*P9/D9)*ru)==0
        U0=pol()*p0_+pol()*at0(f2) if mm9[a2]!=0 else pol()*p0_+pol()*sp.Matrix([0,0,1]); rp=at0(r.diff(t)); vs=e0((r0.T*U1)[0]+(rp.T*U0)[0]); a_,b_=low(U0,3); pY9=at0(pY)
        c2=lambda i: -m9*e0(x9)*k*(k-1)*e0((H9*U0)[i])+m9*e0(P9)*(k-1)*((k+1)*m9*e0(x9/D9)*vs+e0((rp.T*U0)[0]))*e0(r0[i])
        c3=(1-k**2)*m9*e0(x9*P9/D9)*vs-k*e0(((P9*rp+Y9*hh9*H9*pY9).T*U0)[0])
        ok=ok and e0((r0.T*U0)[0])==0 and all(cc(a_[i].coeff(t,0))==0 and cc(a_[i].coeff(t,1)-c2(i))==0 for i in range(3)) and cc(b_.coeff(t,0))==0 and cc(b_.coeff(t,1))==0 and cc(b_.coeff(t,2)-c3)==0; sg+=ok
    ck('formulas (9.69) for the lowest coefficients of P[w] and p.P[w], w=t^k(U_0+U_1 t+...), k symbolic (3 parameter sets incl. a2=0, random U_i)',sg==3,'(%.0f s)'%(time.time()-t0))
    zx=(t*pY-h*p)/De; zY=p/Ups
    ck('z#: z_x=(Sigma p_Y-h p)/Delta, z_Y=p/(1-Y^2) is integrable and P[z#]=0',fac(dY(zx)-dx(zY))==Z and fac(dx(De*M*zx)+dY(Ups*M*zY))==Z)
    # independent check of v: double power series
    from flint import fmpq, fmpq_mat
    def local(a,b,mu,Y0,W=2,kmin=-4,NL=4):         # poles up to t^kmin, powers ln^0, ..., ln^(NL-1); equations up to the order W
        a,b,mu,Y0=[fmpq(int(z.p),int(z.q)) for z in map(R,(a,b,mu,Y0))]; NT=W+8; F=fmpq
        mk=lambda d: {k:v for k,v in d.items() if v!=0 and k[0]<NT and k[1]<NT}
        def add(A,B,c=F(1)):
            C=dict(A)
            for k,v in B.items(): C[k]=C.get(k,F(0))+c*v
            return mk(C)
        def mul(A,B):
            C={}
            for (i,j),u in A.items():
                for (k,l),v in B.items():
                    if i+k+j+l<W+9: C[(i+k,j+l)]=C.get((i+k,j+l),F(0))+u*v
            return mk(C)
        def inv(A):
            B={(0,0):1/A[(0,0)]}
            for _ in range(5): T={k:-v for k,v in mul(A,B).items()}; T[(0,0)]=T.get((0,0),F(0))+2; B=mul(B,T)
            return B
        sc=lambda A,c: {k:v*c for k,v in A.items()}
        one={(0,0):F(1)}; tt={(1,0):F(1)}; Yv={(0,0):Y0,(0,1):F(1)}; z1=mk({(0,0):(1-Y0)/2,(0,1):F(-1,2)}); z2=mk({(0,0):(1+Y0)/2,(0,1):F(1,2)})
        xx=add(tt,add(sc(z2,a*a),sc(z1,b*b)),F(-1)); xa=add(xx,{(0,0):a*a}); xb=add(xx,{(0,0):b*b}); E=mul(xa,xb); Dx=add(E,xx,-mu); hh=(a*a-b*b)/2
        rv=[{(0,0):F(-1)},sc(inv(xa),-a),sc(inv(xb),-b)]; Hv=[{(0,0):F(-1)},inv(mul(xa,z1)),inv(mul(xb,z2))]; EoD=mul(E,inv(Dx))
        tM=[[add(mul(tt,Hv[i]) if i==j else {},mul(EoD,mul(rv[i],rv[j])),-mu) for j in range(3)] for i in range(3)]; omY=add(one,mul(Yv,Yv),F(-1)); g=add(Dx,sc(omY,hh*hh))
        A_=[[mul(g,z) for z in rw] for rw in tM]; C_=[[mul(omY,z) for z in rw] for rw in tM]; B_=[[sc(z,hh) for z in rw] for rw in C_]
        unk=[(L,i,k,l) for L in range(NL) for i in range(3) for k in range(kmin,W+1) for l in range(0,W-k+1)]; idx={u:n for n,u in enumerate(unk)}; n=len(unk); eqs={}
        def dt(f): return [(p_-1,q_,s,c*p_) for (p_,q_,s,c) in f if p_!=0]+[(p_-1,q_,s-1,c*s) for (p_,q_,s,c) in f if s>0]
        dy=lambda f:[(p_,q_-1,s,c*q_) for (p_,q_,s,c) in f if q_!=0]
        for (L,i,k,l),col in idx.items():                # w = t^k y^l (ln t)^L e_i, y=Y-Y0; derivatives at fixed x: d_Y+h d_t
            w0=[(k,l,L,F(1))]; wt=dt(w0); wy=dy(w0); mulc=lambda S_,f:[(p_+u-1,q_+v_,s,c*z) for (p_,q_,s,c) in f for (u,v_),z in S_.items()]
            for e in range(3):
                for f in (dt(mulc(A_[e][i],wt)),dt(mulc(B_[e][i],wy)),dy(mulc(B_[e][i],wt)),dy(mulc(C_[e][i],wy))):
                    for (p_,q_,s,c) in f:
                        if p_+3+q_<=W and c!=0: row=eqs.setdefault((s,e,p_,q_),{}); row[col]=row.get(col,F(0))+c
        kv=[a*a+b*b,a,b]; rows=[]
        for (L,i,p_,q_),row in sorted(eqs.items()):
            R_=[F(0)]*(n+1)
            for c,v_ in row.items(): R_[c]=v_
            if L==0 and p_==-3 and q_==0: R_[n]=2/mu*kv[i]
            rows.append(R_)
        rrf,rank=fmpq_mat(len(rows),n+1,[z for R_ in rows for z in R_]).rref(); piv=[next(j for j in range(n+1) if rrf[i,j]!=0) for i in range(rank)]; free=[j for j in range(n) if j not in piv]
        det={unk[j]:rrf[i,n] for i,j in enumerate(piv) if j<n and all(rrf[i,f]==0 for f in free)}; return n not in piv,det
    sets=[(2,1,R(27,2),R(1,3)),(R(3,2),R(-2,3),7,R(-3,8)),(1,0,3,R(1,3)),(R(1,5),R(1,7),20,R(-13,9)),(2,-1,10,R(-29,7))]; good=0; q_=lambda z: R(int(z.p),int(z.q))
    for (a_,b_,mu_,Y0) in sets:
        ok,det=local(a_,b_,mu_,Y0); sb={a1:a_,a2:b_,m:mu_,Y:Y0}; v0=cc(vf.subs(sb)); pv=p.subs(sb)
        good+=ok and v0!=0 and all((1,i,-1,0) in det and q_(det[(1,i,-1,0)])==v0*pv[i] for i in range(3)) and all(q_(det[(0,i,-2,0)])==om.subs(sb)*pv[i] for i in range(3)) and all((L,i,k,0) in det and det[(L,i,k,0)]==0 for i in range(3) for L in range(4) for k in range(-4,0) if (L,k) not in ((0,-2),(0,-1),(1,-1)))
    ck('double power series at %d points of Sigma=0 (incl. a2=0), poles of order <=4 and powers of ln Sigma up to 3 admitted: solvable; the coefficient of ln Sigma/Sigma is uniquely determined and equals v p, the leading term is (2/(3m))p/Sigma^2, all other terms with poles except the logarithm-free one of order 1 vanish'%len(sets),good==len(sets),'%d of %d'%(good,len(sets)))
    # equal rotation parameters, areal coordinate A=Sigma, potential b=(component along sigma_3)/sqrt3
    A,a=sp.symbols('A a',positive=True); D=A**2-m*A+m*a**2; B0=A/4+m*a**2/(4*A); L=lambda f: sp.diff(D*sp.diff(f,A)/B0,A)-4*f/A; y1=A-m*a**2/A; b1=-a/(4*A)
    src=2*a*(A**4-2*m*a**2*A**2-m**2*a**4)/(m*A**3*(A**2+m*a**2)**2); I1=(-2*a**5*m**2+4*a**3*m*A**2-6*a*A**4)/(3*a**2*m**2*A**3+3*m*A**5); g=cc(B0/(D*y1**2))
    lam3=4/(A*B0**2)*(-(b1/m)*B0/2-4*(a*m/4)*b1*(b1/m)+8*b1**3*B0)
    ck('a1=a2=a: homogeneous solution y=A-m a^2/A; source of order q^3 (from Section 8, lambda=1); w=y int I_1 B_0/(Delta y^2) dA with rational I_1',cc(L(y1))==0 and cc(lam3-src)==0 and cc(sp.diff(I1,A)-y1*src)==0)
    ser=sp.series(cc(I1*g)*A**2,A,0,2).removeO(); ck('   residue of the integrand at A=0: -1/(6 m^2 a^3), i.e. the logarithm ln A is present for every a!=0',cc(ser.coeff(A,1)+1/(6*m**2*a**3))==0)
    ck('   (9.60), (9.61) determine b^2, j^2, b\'^2 linearly from A, B: determinant 768',sp.Matrix([[32,0,4],[-16,4,-8],[24,2,6]]).det()==768)

if 'C' in sys.argv[1:]:
    here=os.path.dirname(os.path.abspath(__file__)); srct=open(os.path.join(here,'37_weyl_singularities.py'),encoding='utf8').read()
    i0=srct.index('# ---------------------------------------------------------------- numerical tools'); i1=srct.index("if 'B' in sys.argv[1:]:"); import numpy as np; exec(srct[i0:i1])
    for mu in (1.3,1.6):                              # A-coordinate 1 at the outer horizon of Myers-Perry: mu a^2=mu-1, x_-=mu-1
        ma2=mu-1; a=np.sqrt(ma2/mu); J=a*mu/4; de=2-mu; Xz=-mu/de; sz=np.arctanh(1/Xz)+1j*np.pi/2; rho=.10; n=48
        pts=[sz+rho*np.exp(1j*(np.pi/2+2*np.pi*i/n)) for i in range(n+1)]; rat=[]
        for q in (.08,.04,.02):
            z,rn=bh((.25*(1+ma2),-q*a/4),1.,q,J); y=horizon(1.,z[0],z[1],q,J,.93); st=np.arctanh(.93)+0j
            y0,s1=go(y,st,[st+1j*np.pi/2,pts[0]],.25); y1_,s1=go(y0,s1,pts[1:],.25); y2_,s1=go(y1_,s1,pts[1:],.25)
            b=lambda y: y[4]/y[3]*np.exp(y[9]/2); xx=np.exp(y0[8]); ex=lambda u,v: b(v)*(1 if abs(b(v)-b(u))<abs(b(v)+b(u)) else -1)-b(u)
            pred=2j*np.pi*q**3*(xx-ma2/xx)/(6*mu**2*a**3); c1=ex(y0,y1_)/pred; c2=ex(y0,y2_)/pred; rat.append(abs(c1-1))
            ck('m=%.1f a^2 (A=1 at the horizon), m a^2=%.1f, q=%.2f: change of b after one and two turns around X_0=%.4f, divided by the prediction of order q^3: %.5f%+.5fi, %.5f%+.5fi'%(mu,ma2,q,Xz,c1.real,c1.imag,c2.real,c2.imag),rn<1e-9 and con(y1_)<1e-6)
        ck('   the ratio tends to 1 (and to 2) like q^2',rat[2]<.05 and rat[1]/rat[2]>3 and abs(c2-2)<.1,'|ratio-1| = '+', '.join('%.1e'%v for v in rat))
if 'D' in sys.argv[1:]:
    import numpy as np
    # paths of part (3): f=2 Sigma=m+delta cosh((xi+eta)/2)-2h cosh((xi-eta)/2)
    rng=np.random.default_rng(39); good=[0,0]; T=60; mn=[9.,9.]
    for _ in range(T):
        b1,b2=sorted(rng.uniform(0,1,2))[::-1]; b2*=rng.choice([1,.1,0]); b2*=rng.choice([-1,1]); mm=(abs(b1)+abs(b2))**2*(1+rng.choice([.05,.3,1,5])*rng.uniform(.5,1)); h=(b1**2-b2**2)/2; de=np.sqrt((mm-b1**2-b2**2)**2-4*(b1*b2)**2)
        F=lambda xi,et: mm+de*np.cosh((xi+et)/2)-2*h*np.cosh((xi-et)/2); s0=np.arccosh((mm+de)/(2*h)); r=.3*min(1,s0,h*np.sinh(s0)/de); s=np.arccosh((mm+de*np.cosh(r))/(2*h)); c=np.array([r-s,r+s]); g=np.linspace(0,1,241)
        A=F(*np.meshgrid(g*c[1],g*c[1])); xi,et=np.meshgrid(c[0]*(1-g),g*c[1]); B=F(xi,et); far=np.hypot(xi-c[0],et-c[1])>.02*r; good[0]+=A.min()>0 and B[far].min()>0 and abs(F(*c))<1e-9*mm and de*np.sinh(r)/2-h*np.sinh(s)<0
        r1=r/3; e2=r1/20; e0=e2/4; r2=e2/3; seg=lambda P: np.concatenate([u+(v-u)*np.linspace(0,1,161) for u,v in zip(P[:-1],P[1:])]); worst=9.
        for _ in range(4):
            while True:
                d=r2*np.sqrt(rng.uniform(0,1,2))*np.exp(2j*np.pi*rng.uniform(0,1,2)); e=c+d
                if F(e[0],e[1]).real>.02*r2*h: break
            p1=seg([e0/2,-1j*e2,c[0]+r1-1j*e2,e[0]+r1,e[0]]); p2=seg([e0,2*e0-1j*e2,c[1]-r1-1j*e2,e[1]-r1,e[1]]); xi,et=np.meshgrid(p1,p2); W=np.abs(F(xi,et)); worst=min(worst,W.min()/W[-1,-1],np.abs(xi+et).min()/e0,(et.real-xi.real).min()/e0)
        good[1]+=worst>.05; mn[0]=min(mn[0],worst)
    ck('part (3)(c): Sigma>0 on the two rectangles except at c, and d_eta Sigma<0 at c (%d random parameter sets, grid)'%T,good[0]==T)
    ck('part (3)(e): on the product of the two polygonal paths Sigma, xi+eta and Re(eta-xi) do not vanish (%d random parameter sets, 4 end points each, grid)'%T,good[1]==T,'smallest ratio %.2f'%mn[0])
    def cheb(N,lo,hi):                               # Gauss nodes, differentiation matrix, transformation to Chebyshev coefficients
        th=(np.arange(N)+.5)*np.pi/N; T=np.cos(np.outer(th,np.arange(N))); dT=np.array([[n*np.sin(n*u)/np.sin(u) for n in range(N)] for u in th]); Ti=np.linalg.inv(T); return (lo+hi)/2+(hi-lo)/2*np.cos(th),dT@Ti*2/(hi-lo),Ti
    def solve(m,a1,a2,N,n):
        """P[w]=S for x>=x_+, u=(x_++b)/(x+b), w_phi1=zeta f1, w_phi2=(1-zeta) f2, w_t=-(1-u)e+r1 zeta f1+r2(1-zeta)f2 (regular at the horizon); e,f1,f2=u*(polynomials of degree <n); overdetermined collocation at N x N points, QR"""
        s=m-a1**2-a2**2; de=np.sqrt(s*s-4*(a1*a2)**2); xp,xm=(s+de)/2,(s-de)/2; b=.35*m; u,Du,Tu=cheb(N,0,1); y,Dy,Ty=cheb(N,-1,1); U,YY=[z.ravel() for z in np.meshgrid(u,y,indexing='ij')]; Id=np.eye(N); cs=np.cos(np.outer((np.arange(N)+.5)*np.pi/N,np.arange(n))); P1=np.kron(cs,cs)      # values at the points from the coefficients
        x=(xp+b)/U-b; DX=(-U**2/(xp+b))[:,None]*np.kron(Du,Id); DY=np.kron(Id,Dy); O=np.zeros_like(P1); d=lambda v,M: v[:,None]*M
        ze=(1-YY)/2; Up=1-YY**2; Pi=(x+a1**2)*(x+a2**2); D=(x-xp)*(x-xm); Sig=x+a1**2*(1-ze)+a2**2*ze; r1=-a1/(x+a1**2); r2=-a2/(x+a2**2)
        E=np.hstack([d((1-U)*U,P1),O,O]); f1=np.hstack([O,d(U,P1),O]); f2=np.hstack([O,O,d(U,P1)]); wt=-E+d(r1*ze,f1)+d(r2*(1-ze),f2)
        al=-DX@wt+d(r1*ze,DX@f1)+d(r2*(1-ze),DX@f2); be=DY@np.hstack([d(U/((x+b)*(x-xm)),P1),O,O]); A=DX@d(Pi/Sig,al); B=DY@d(Up*Pi/Sig,be); xx=1/U**2
        e0=-DX@d(D,DX@wt)-DY@d(Up,DY@wt)+m*(A+B)
        e1=DX@d(D/(x+a1**2),DX@f1)+d(1/(x+a1**2),DY@(d(Up,DY@f1)-d(1+YY,f1)))-m*(DX@d(Pi*r1/Sig,al)+d(r1,B))
        e2=DX@d(D/(x+a2**2),DX@f2)+d(1/(x+a2**2),DY@(d(Up,DY@f2)+d(1-YY,f2)))-m*(DX@d(Pi*r2/Sig,al)+d(r2,B))
        kv=2/m*np.array([a1**2+a2**2,a1,a2]); rhs=np.concatenate([xx*z/Sig**3 for z in kv]); M=np.vstack([d(xx,e0),d(xx,e1),d(xx,e2)]); del al,be,A,B,e0,e1,e2,E,DX,DY
        sc=1/np.abs(M).max(1); M*=sc[:,None]; cn=1/np.linalg.norm(M,axis=0); M*=cn; Rm=np.linalg.qr(np.column_stack([M,rhs*sc]),mode='r'); k=M.shape[1]; dr=np.abs(np.diag(Rm))[:k]; c=cn*np.linalg.solve(Rm[:k,:k],Rm[:k,k])
        return dict(xp=xp,xm=xm,de=de,b=b,C=[Tu@(z@c).reshape(N,N)@Ty.T for z in (wt,f1,f2)],cond=dr.min()/dr.max())
    from numpy.polynomial import chebyshev as Ch
    for (m,a1,a2,Xs) in ((1.,.93,.04,(1.2,1.5,2.)),(1.,np.sqrt(.9),0.,(1.2,1.5,2.)),(1.,.87,.1,(1.2,1.5,2.))):
        N,n=50,42; S=solve(m,a1,a2,N,n); h=(a1**2-a2**2)/2
        # residual of P[w]=S, with (9.66) in the original form, at points between the nodes
        def flux(x,Y):
            u=(S['xp']+S['b'])/(x+S['b']); z=2*u-1; ze=(1-Y)/2; ux=-u*u/(S['xp']+S['b']); V=[Ch.chebval2d(z,Y,C) for C in S['C']]; Vx=[Ch.chebval2d(z,Y,Ch.chebder(C,axis=0))*2*ux for C in S['C']]; Vy=[Ch.chebval2d(z,Y,Ch.chebder(C,axis=1)) for C in S['C']]
            wx=np.array([Vx[0],ze*Vx[1],(1-ze)*Vx[2]]); wy=np.array([Vy[0],ze*Vy[1]-V[1]/2,(1-ze)*Vy[2]+V[2]/2]); p=np.array([1,-a1*ze,-a2*(1-ze)]); Sg=x+a1**2*(1-ze)+a2**2*ze
            Gi=np.linalg.inv(np.diag([-1,(x+a1**2)*ze,(x+a2**2)*(1-ze)])+m/Sg*np.outer(p,p)); return (x-S['xp'])*(x-S['xm'])*Gi@wx,(1-Y*Y)*Gi@wy,2/(m*Sg**3)*np.array([a1**2+a2**2,a1,a2])
        rs=0; e=1e-4
        for (x,Y) in ((S['xp']+.03,-.71),(S['xp']+.4,.33),(S['xp']+2.,-.2),(S['xp']+.2,.9)): rs=max(rs,np.abs((flux(x+e,Y)[0]-flux(x-e,Y)[0])/(2*e)+(flux(x,Y+e)[1]-flux(x,Y-e)[1])/(2*e)-flux(x,Y)[2]).max()/np.abs(flux(x,Y)[2]).max())
        ck('m=%.0f a1=%.4f a2=%.2f: regular solution of P[w]=S, residual (relative) at 4 points between the nodes, equations in the form (9.66)'%(m,a1,a2),rs<1e-5,'%.1e; min/max of R in QR: %.2f'%(rs,S['cond']))
        out=[]
        for X in Xs:
            x=(S['xp']+S['xm']+S['de']*X)/2; z=2*(S['xp']+S['b'])/(x+S['b'])-1; YS=-(m+S['de']*X)/(2*h); v=-2*(m*x+2*(x-S['xp'])*(x-S['xm']))/(3*m**2*x**2); rho=-YS+np.sqrt(YS*YS-1); k=np.arange(n+3)
            l=np.zeros(n+3); l[1:]=2*(-1.)**(k[1:]+1)/k[1:]*rho**(-k[1:].astype(float)); times=lambda f: np.r_[Ch.chebmulx(f)-YS*np.r_[f,0]]; L=h*times(l)         # coefficients of ln(Y-Y_S) and of Sigma ln Sigma
            for (i,pi) in ((0,1.),(1,-a1)):          # F=Sigma^2 w_t and Sigma^2 f1; prediction F=v p_i Sigma ln Sigma+...
                c=np.cos(np.arange(N)*np.arccos(z))@S['C'][i]; F=h*h*times(times(c)); kk=np.arange(6,15); r=F[kk]/L[kk]; q=np.linalg.lstsq(np.array([1./kk**j for j in range(5)]).T,r,rcond=None)[0][0]; out.append((X,i,q,v*pi,r[-1]))
        ck('   ratio of the Chebyshev coefficients (in Y, fixed X) of Sigma^2 w and of Sigma ln Sigma, extrapolated n->infinity (n=6..14): v p, v=-2(mx+2 Delta)/(3m^2x^2)',all(abs(q/pr-1)<2e-3 for (_,_,q,pr,_) in out),'; '.join('X=%.2f %s: %.4f (n=14: %.3f), predicted %.4f'%(X,('w_t','w_phi1/zeta')[i],q,r,pr) for (X,i,q,pr,r) in out)+'; largest relative deviation %.1e  (%.0f s)'%(max(abs(q/pr-1) for (_,_,q,pr,_) in out),time.time()-t0))
print('ALL PASS' if res and all(res) else 'NOT ALL PASS',len(res),'checks, %.0f s'%(time.time()-t0))
