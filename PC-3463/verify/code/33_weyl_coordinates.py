"""Section 9.16 (Theorem 10): the metric as a function of the characteristic coordinates of the orbit space.   Usage: python3 33_weyl_coordinates.py A|B|C
 A exact algebra: the field equations (9.40) for g=G_ij dx^i dx^j+e^{2nu}(dr^2+dz^2), A=A_i dx^i, with arbitrary functions G_ij, nu, A_i of (r,z) (random jets, rational numbers); relation between F and the Ricci tensor; Liouville equation (Remark 1)
 B Weyl coordinates of RNT, (9.42) (exact), and of the second-order solution (7.3) for independent spins, (9.44): *d(rho) is closed at O(alpha^2), d zeta_2 is a polynomial in z=sin^2(theta) with coefficients in Q(x)[l]
 C 40 digits: rank of the functions Y_n(x)f_n(z) and their derivatives along a characteristic line at B points of the other family of characteristics: full rank for the sectors (n,+) and for Legendre functions;
   control: Chebyshev functions of the second kind (solutions of an equation that is integrable by the method of Darboux), where the rank must be bounded by K+1+B"""
import os, sys, time
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v_,'1')
part=sys.argv[1]; t0=time.time(); allok=True
def report(name,ok):
    global allok; allok&=bool(ok); print('PASS' if ok else 'FAIL',name,flush=True)
if part=='A':
    import random
    from fractions import Fraction as Q
    # truncated Taylor series in (r,z), total degree <=2, exact rational coefficients: dict {(i,j):c}
    IDX=[(i,j) for i in range(3) for j in range(3-i)]
    def mul(a,b):
        c={k:Q(0) for k in IDX}
        for (i,j),u in a.items():
            if u:
                for (k,l),v in b.items():
                    if i+k+j+l<=2 and v: c[(i+k,j+l)]+=u*v
        return c
    add=lambda a,b,t=1:{k:a[k]+t*b[k] for k in IDX}; sc=lambda t,a:{k:t*a[k] for k in IDX}; one={k:Q(int(k==(0,0))) for k in IDX}; zero={k:Q(0) for k in IDX}
    def inv(a):
        i=1/a[(0,0)]; n=add(one,sc(i,a),-1); return sc(i,add(add(one,n),mul(n,n)))
    def D(a,m): return {(i,j):((i+1)*a.get((i+1,j),Q(0)) if m==0 else (j+1)*a.get((i,j+1),Q(0))) for i,j in IDX}          # valid through degree 1
    def det(M):
        n=len(M)
        if n==1: return M[0][0]
        s=zero
        for j in range(n): s=add(s,mul(M[0][j],det([[M[i][k] for k in range(n) if k!=j] for i in range(1,n)])),(-1)**j)
        return s
    def inverse(M):
        n=len(M); d=inv(det(M)); return [[sc((-1)**(i+j),mul(d,det([[M[a][b] for b in range(n) if b!=i] for a in range(n) if a!=j]))) for j in range(n)] for i in range(n)]
    ok1=ok2=ok3=ok4=ok5=True
    for seed in range(3):
        random.seed(seed); rnd=lambda:{k:Q(random.randint(-9,9),random.randint(1,7)) for k in IDX}
        g=[[zero]*5 for _ in range(5)]; G=[[None]*3 for _ in range(3)]
        for i in range(3):
            for j in range(i,3):
                e=rnd(); e[(0,0)]=Q([-3,2,5][i]) if i==j else Q(random.randint(-3,3),7); G[i][j]=G[j][i]=e; g[i][j]=g[j][i]=e
        E=rnd(); E[(0,0)]=Q(3,2); g[3][3]=g[4][4]=E; A=[rnd() for _ in range(3)]                                        # E=e^{2 nu}
        gi=inverse(g); d=lambda a,m: D(a,m-3) if m>=3 else zero; r5=range(5); r3=range(3)
        dg=[[[d(g[a][b],m) for m in r5] for b in r5] for a in r5]
        Gam=[[[None]*5 for _ in r5] for _ in r5]                                                                          # Gamma^a_{bc}, through degree 1
        for a in r5:
            for b in r5:
                for c in range(b,5):
                    s=zero
                    for e in r5:
                        t=add(add(dg[e][b][c],dg[e][c][b]),dg[b][c][e],-1); s=add(s,mul(gi[a][e],t))
                    Gam[a][b][c]=Gam[a][c][b]=sc(Q(1,2),s)
        at=lambda a:a[(0,0)]
        def Ric(b,c):
            s=Q(0)
            for a in r5:
                s+=at(d(Gam[a][b][c],a))-at(d(Gam[a][b][a],c))
                for e in r5: s+=at(Gam[a][a][e])*at(Gam[e][b][c])-at(Gam[a][c][e])*at(Gam[e][b][a])
            return s
        Gi=inverse(G); mm=lambda X,Y:[[add(add(mul(X[i][0],Y[0][j]),mul(X[i][1],Y[1][j])),mul(X[i][2],Y[2][j])) for j in range(len(Y[0]))] for i in r3]
        dd=sc(Q(-1),det(G)); ddi=inv(dd); e0=at(E)
        for i in r3:
            for j in r3:
                X=Q(0)
                for m in (3,4): X+=at(d(d(G[i][j],m),m))+at(d(dd,m))*at(ddi)*at(d(G[i][j],m))/2-at(mm(mm([[d(G[a][b],m) for b in r3] for a in r3],Gi),[[d(G[a][b],m) for b in r3] for a in r3])[i][j])
                ok1&=Ric(i,j)==-X/(2*e0)
            ok2&=all(Ric(i,m)==0 for m in (3,4))
        F=[[zero]*5 for _ in r5]                                                                                          # F_{mu nu}=d_mu A_nu-d_nu A_mu
        for m in (3,4):
            for i in r3: F[m][i]=d(A[i],m); F[i][m]=sc(Q(-1),F[m][i])
        FF=[[sum(at(F[a][c])*at(gi[c][e])*at(F[b][e]) for c in r5 for e in r5) for b in r5] for a in r5]; F2=sum(at(gi[a][b])*FF[a][b] for a in r5 for b in r5)
        S=[[sum(at(d(A[i],m))*at(d(A[j],m)) for m in (3,4)) for j in r3] for i in r3]; s_=sum(at(Gi[i][j])*S[i][j] for i in r3 for j in r3)
        ok3&=all(FF[i][j]==S[i][j]/e0 for i in r3 for j in r3) and F2==2*s_/e0
        for j in r3:                                                                                                      # Maxwell: nabla_mu F^{mu j}
            # sqrt(-g)=sqrt(dd)*E ; F^{m j}=E^{-1}G^{jk}d_m A_k
            t=Q(0)
            for m in (3,4):
                f=zero
                for k in r3: f=add(f,mul(Gi[j][k],d(A[k],m)))
                t+=at(d(f,m))+at(d(dd,m))*at(ddi)*at(f)/2
            lo=Q(0)                                                                                                       # direct: d_mu F^{mu j}+Gamma^mu_{mu nu}F^{nu j}+Gamma^j_{mu nu}F^{mu nu}
            Fu=lambda a,b:[mul(mul(gi[a][c],F[c][e]),gi[e][b]) for c in r5 for e in r5]
            def tot(L):
                s=zero
                for q_ in L: s=add(s,q_)
                return s
            for m in (3,4): lo+=at(d(tot(Fu(m,j)),m))
            for m in r5:
                for n in (3,4): lo+=at(Gam[m][m][n])*at(tot(Fu(n,j)))
            ok4&=lo==t/e0
        # algebra: R_ab=2(FF_ab-g_ab F2/6) <=> F2=3R, FF_ab=(R_ab+R g_ab)/2 in five dimensions
        Rm=[[2*(FF[a][b]-at(g[a][b])*F2/6) for b in r5] for a in r5]; R=sum(at(gi[a][b])*Rm[a][b] for a in r5 for b in r5); ok5&=F2==3*R and all(FF[a][b]==(Rm[a][b]+R*at(g[a][b]))/2 for a in r5 for b in r5)
    # an equation that is integrable by the method of Darboux: Liouville's equation u_wv=e^u, U=e^u=2f'g'/(f+g)^2, random polynomials f(w), g(v)
    import sympy as sp
    w,v=sp.symbols('w v'); ok6=True
    for seed in range(3):
        random.seed(100+seed); f=sum(random.randint(1,9)*w**k for k in range(6)); g=sum(random.randint(1,9)*v**k for k in range(6)); U=2*sp.diff(f,w)*sp.diff(g,v)/(f+g)**2
        lw=sp.cancel(sp.diff(U,w)/U); I=sp.cancel(sp.together(sp.diff(lw,w)-lw**2/2)); ok6&=sp.cancel(sp.together(sp.diff(lw,v)-U))==0 and not I.has(v) and I.has(w)
    report('R_ij=-(1/2)e^{-2nu}[ rho^{-1}d_a(rho d_a G)-d_a G G^{-1} d_a G ]_ij, rho^2=-det G, for random G,nu (3 samples)',ok1)
    report('R_ir=R_iz=0',ok2)
    report('F_{i mu}F_j^mu=e^{-2nu}d_a A_i d_a A_j, F^2=2e^{-2nu}d_a A^T G^{-1} d_a A',ok3)
    report('nabla_mu F^{mu j}=e^{-2nu}rho^{-1}d_a(rho G^{jk}d_a A_k)',ok4)
    report('R_ab=2(F_acF_b^c-g_ab F^2/6) implies F^2=3R, F_acF_b^c=(R_ab+R g_ab)/2',ok5)
    report('Liouville equation: u_ww-u_w^2/2 does not depend on v (relation (9.43) with B=2), 3 random solutions',ok6)
elif part=='B':
    import sympy as sp
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    import uneq as U
    x,z,l=U.x,U.z,U.l; s,q,De,f=U.s,U.q,U.De,U.f; dx=U.dx; jL,jR=sp.symbols('j_L j_R'); xp,xm=U.xp,U.xm
    val={U.u:sp.Rational(3,2),U.v:sp.Rational(4,5)}; rat=lambda e: sp.cancel(sp.together(e))
    # RNT: rho^2=Delta z(1-z), zeta=(x-s/2)(1-2z)/2, conformal; inverse map x=s/2+R_++R_-, 1-2z=2(R_--R_+)/delta, R_+-^2=(w-+delta/4)(wb-+delta/4)
    ze=(x-s/2)*(1-2*z)/2; r2=De*z*(1-z); dl=xp-xm
    report('RNT: d(zeta)=-*d(rho) for rho^2=Delta z(1-z), zeta=(x-s/2)(1-2z)/2',rat(sp.diff(ze,x)-sp.diff(r2,z)/(2*De))==0 and rat(sp.diff(ze,z)+sp.diff(r2,x)/(2*z*(1-z)))==0)
    Rp2,Rm2=(ze-dl/4)**2+r2,(ze+dl/4)**2+r2
    report('RNT: R_+-=(x-s/2)/2-+(delta/4)(1-2z)',rat(Rp2-((x-s/2)/2-dl*(1-2*z)/4)**2)==0 and rat(Rm2-((x-s/2)/2+dl*(1-2*z)/4)**2)==0)
    # second order: g=-N^2(dt+w)^2+g_ab dphi dphi+g_xx dx^2+g_zz dz^2 with N^2=f(1+e n), g_ab=x(gamma_ab+e k_ab): rho^2=-det G=Delta z(1-z)(1+e E2), E2=n+k_11/z+k_22/(1-z);  u=3/2, v=4/5; the three coefficients of e=alpha^2 separately
    N=lambda e: sp.cancel(sp.together(sp.sympify(e).subs(val))) if sp.sympify(e).has(x) or sp.sympify(e).has(z) else sp.sympify(e).subs(val)
    def split(e):                                                                            # polynomial in l, lp, z with coefficients in Q(x)
        P=sp.Poly(sp.expand(sp.sympify(e).subs(val)),l,U.lp,z); return {m:sp.cancel(sp.together(c)) for m,c in P.terms()}
    def join(d): return sum(c*l**m[0]*U.lp**m[1]*z**m[2] for m,c in d.items())
    ddx=lambda e: sp.diff(e,x)+sp.diff(e,l)*U.dl.subs(val); DE=De.subs(val); okc=True; okp=True; res=[]
    def clean(e):
        P=sp.Poly(sp.expand(e),l,U.lp,z); return {m:sp.cancel(sp.together(c)) for m,c in P.terms()}
    for name,F in (('j_L^2',U.LL(U.VL)),('j_R^2',U.LL(U.VR)),('j_Lj_R',U.LR())):
        k0,k1=[sp.expand(sp.sympify(F['k'][i][i])) for i in range(2)]
        E2=F['n']+sum(sp.cancel(sp.Poly(k,z).quo(sp.Poly((z,1-z)[i],z)).as_expr()) for i,k in enumerate((k0,k1)))
        assert all(sp.Poly(k,z).rem(sp.Poly((z,1-z)[i],z)).is_zero for i,k in enumerate((k0,k1)))
        H=join(split(E2))/2; m=join(split(F['gx']-F['gz']))/2
        # d zeta=-*d rho: d_x zeta=sqrt(g_xx/g_zz)d_z rho, d_z zeta=-sqrt(g_zz/g_xx)d_x rho; terms of order e
        zx=clean(sp.Rational(1,2)*(1-2*z)*(m+H)+z*(1-z)*sp.diff(H,z)); zz=clean(-(sp.diff(DE,x)/2*(H-m)+DE*ddx(H)))
        cl=clean(sp.diff(join(zx),z)-ddx(join(zz))); okc&=all(c==0 for c in cl.values()); dg=[max([k[2] for k,c in D_.items() if c!=0]+[0]) for D_ in (zx,zz)]; okp&=max(dg)<=3
        ax={k[:2]:c for k,c in zx.items() if k[2]==0 and c!=0}                               # d zeta_2/dx on the axis z=0
        A=sp.integrate(sp.apart(ax.get((1,0),sp.S(0)),x),x); r=None
        if not A.has(sp.log): r=sorted({str(g) for g in sp.integrate(sp.apart(sp.cancel(sp.together(ax.get((0,0),0)-A*U.dl.subs(val))),x),x).atoms(sp.log)})
        res.append((name,'deg_z',dg,'log. in the primitive of the coefficient of l' if A.has(sp.log) else 'further logarithms: %s'%r))
    report('second order: d(*d rho)=0 at O(alpha^2), all three coefficients',okc)
    report('second order: d zeta_2 is a polynomial in z with coefficients in Q(x)[l]',okp)
    for t in res: print('   zeta_2, coefficient of',*t)
elif part=='C':
    import mpmath as mp
    mp.mp.dps=40; mpf=mp.mpf
    K,B,nmax=2,4,22; xm=mpf(3)/10; xp=mpf(1); s=xp+xm; q2=xp*xm; dl=xp-xm
    w0=mp.mpc('0.31','0.52'); cb=[mp.mpc('0.27','-0.55'),mp.mpc('0.36','-0.47'),mp.mpc('0.22','-0.44'),mp.mpc('0.41','-0.58')]
    # truncated series in dw of length K+1
    def smul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(K+1)]
    def ssqrt(a):
        r=[mp.sqrt(a[0])]
        for k in range(1,K+1): r.append((a[k]-sum(r[i]*r[k-i] for i in range(1,k)))/(2*r[0]))
        return r
    def comp(F,h):                                    # F: Taylor coefficients at h[0]; h series
        d=[mpf(0)]+h[1:]; r=[mpf(0)]*(K+1); p=[mpf(1)]+[mpf(0)]*K
        for c in F[:K+1]:
            r=[u+c*v for u,v in zip(r,p)]; p=smul(p,d)
        return r
    pts=[]
    for c in cb:
        Rp=ssqrt([(w0-dl/4)*(c-dl/4),(c-dl/4)]+[mpf(0)]*(K-1)); Rm=ssqrt([(w0+dl/4)*(c+dl/4),(c+dl/4)]+[mpf(0)]*(K-1))
        xs=[u+v for u,v in zip(Rp,Rm)]; xs[0]+=s/2; ys=[2*(v-u)/dl for u,v in zip(Rp,Rm)]; pts.append((xs,ys))          # x(w), y=1-2z
    print('   points: x =',[mp.nstr(p[0][0],6) for p in pts],' 1-2z =',[mp.nstr(p[1][0],6) for p in pts])
    # (x-dependent) second-order ODE  a(x)Y''+b(x)Y'+c(x)Y=0 with polynomial coefficients: Taylor method
    def shift(p,x0):                                  # polynomial p (ascending) re-expanded at x0
        out=[mpf(0)]*len(p)
        for i,cf in enumerate(p):
            for j in range(i+1): out[j]+=cf*mp.binomial(i,j)*x0**(i-j)
        return out
    def taylor(P,x0,y0,y1,M):
        a,b,c=[shift(p,x0) for p in P]; Y=[y0,y1]
        for k in range(M-2):
            t=mpf(0)
            for j in range(1,len(a)):
                if k-j>=-1 and k-j+2<len(Y): t+=a[j]*(k-j+2)*(k-j+1)*Y[k-j+2]
            for j in range(len(b)):
                if 0<=k-j+1<len(Y): t+=b[j]*(k-j+1)*Y[k-j+1]
            for j in range(len(c)):
                if 0<=k-j<len(Y): t+=c[j]*Y[k-j]
            Y.append(-t/(a[0]*(k+2)*(k+1)))
        return Y
    def transport(P,sing,x0,x1,y0,y1):
        while True:
            rad=min(abs(x0-t) for t in sing); h=x1-x0
            if abs(h)>rad/3: h=h/abs(h)*rad/3
            Y=taylor(P,x0,y0,y1,85); y0=sum(c*h**k for k,c in enumerate(Y)); y1=sum(k*c*h**(k-1) for k,c in enumerate(Y) if k); x0=x0+h
            if x0==x1 or abs(x1-x0)<mpf(10)**-38: return y0,y1
    def rows(Px,Py,singx,singy,xb0,yreg):
        """for the two solutions of the x-equation and the polynomial solution of the y-equation: derivatives of Y(x(w))f(y(w)) at the B points"""
        out=[]
        for init in ((mpf(1),mpf(0)),(mpf(0),mpf(1))):
            row=[]
            for xs,ys in pts:
                a,b=transport(Px,singx,xb0,xs[0],*init); F=taylor(Px,xs[0],a,b,K+2); g=yreg; G=[mpf(0)]*(K+2)
                gs=shift(g,ys[0]); G=gs[:K+2]+[mpf(0)]*max(0,K+2-len(gs)); row+=smul(comp(F,xs),comp(G,ys))
            out.append(row)
        return out
    def poly_sol(n,rec):                              # polynomial in y of degree n from a three-term recurrence p_{k+1}=(a_k y p_k - c_k p_{k-1})
        p0,p1=[mpf(1)],rec(0,None,[mpf(1)])
        if n==0: return p0
        for k in range(1,n): p0,p1=p1,rec(k,p0,p1)
        return p1
    def case(name,maker,n0):
        M=[]
        for n in range(n0,nmax+1):
            Px,Py,sx,yreg=maker(n)
            for r in rows(Px,Py,sx,None,mpf('1.45'),yreg):
                m=max(abs(t) for t in r); M.append([t/m for t in r])
        A=mp.matrix(M); C=A.cols
        for j in range(C):                            # column scaling
            m=max(abs(A[i,j]) for i in range(A.rows))
            for i in range(A.rows): A[i,j]/=m
        # rank by Gram-Schmidt with column pivoting
        cols=[[A[i,j] for i in range(A.rows)] for j in range(C)]; diag=[]
        nrm=lambda v: mp.sqrt(sum(abs(t)**2 for t in v))
        for _ in range(C):
            j=max(range(len(cols)),key=lambda j_:nrm(cols[j_])); v=cols.pop(j); N=nrm(v); diag.append(N)
            if N<mpf(10)**-36: diag+= [mpf(0)]*len(cols); break
            v=[t/N for t in v]
            for _r in range(2): cols=[[a-c*b for a,b in zip(u,v)] for u in cols for c in [sum(mp.conj(b)*a for a,b in zip(u,v))]]
        rk=sum(1 for t in diag if t>mpf(10)**-25)
        print('   %s: %d columns (K=%d, B=%d), pivots %s'%(name,C,K,B,' '.join(mp.nstr(t,2) for t in diag[:C]))); return rk,C
    lin=lambda a,p: [mpf(0)]+[a*t for t in p]
    def padd(p,r,c):
        n=max(len(p),len(r)); return [(p[i] if i<len(p) else 0)+c*(r[i] if i<len(r) else 0) for i in range(n)]
    def bh(n):                                        # sector (n,+): (Delta Y'/x)'=(n^2/x+sigma/x^2+3q^2/x^3)Y ;  times x^3:  x^2 Delta Y''+(x^3-q2 x)Y'... ; f_n: z((1-z)f')'+n^2 f=0
        sg=-s+mp.sqrt(s*s+3*(n*n-1)*q2); a=[mpf(0),mpf(0),q2,-s,mpf(1)]; b=[mpf(0),-q2,mpf(0),mpf(1)]; c=[-3*q2,-sg,-mpf(n*n)]
        # f(z)=sum f_k z^k: f_1=1, k(k+1)f_{k+1}=(k^2-n^2)f_k ;  z=(1-y)/2
        f=[mpf(0),mpf(1)]
        for k in range(1,n): f.append((k*k-n*n)*f[k]/(k*(k+1)))
        p=[mpf(0)]; pw=[mpf(1)]
        for cf in f: p=padd(p,pw,cf); pw=padd([t/2 for t in pw],lin(mpf(1)/2,pw),-1)
        return (a,b,c),None,[mpf(0),xm,xp],p
    X0=s/2; H=dl/2                                     # xi=(x-s/2)/(delta/2)
    def leg(n):                                       # ((xi^2-1)y')'=n(n+1)y
        P=lambda c0,c1,c2: [c0-c1*X0/H+c2*X0**2/H**2,c1/H-2*c2*X0/H**2,c2/H**2]
        a=[H*H*t for t in P(mpf(-1),mpf(0),mpf(1))]; b=[H*t for t in P(mpf(0),mpf(2),mpf(0))]; return (a,b,[-mpf(n*(n+1))]),None,[xm,xp],poly_sol(n,lambda k,p0,p1: lin(mpf(1),p1) if k==0 else padd(lin(mpf(2*k+1)/(k+1),p1),p0,-mpf(k)/(k+1)))
    def che(n):                                       # (xi^2-1)y''+3 xi y'=n(n+2)y : Chebyshev, second kind
        P=lambda c0,c1,c2: [c0-c1*X0/H+c2*X0**2/H**2,c1/H-2*c2*X0/H**2,c2/H**2]
        a=[H*H*t for t in P(mpf(-1),mpf(0),mpf(1))]; b=[H*t for t in P(mpf(0),mpf(3),mpf(0))]; return (a,b,[-mpf(n*(n+2))]),None,[xm,xp],poly_sol(n,lambda k,p0,p1: lin(mpf(2),p1) if k==0 else padd(lin(mpf(2),p1),p0,-1))
    r1,C=case('sectors (n,+), Y_n(x)V_n^+(d_phi1)(z)',bh,2); r2,_=case('Legendre functions y_n(xi)P_n(1-2z)',leg,2); r3,_=case('control: Chebyshev, second kind',che,2)
    report('sectors (n,+), 2<=n<=%d: rank %d = B(K+1)=%d, no relation of order <=K between the values on the lines through B points'%(nmax,r1,C),r1==C)
    report('Legendre functions: rank %d = %d'%(r2,C),r2==C)
    report('control (integrable by the method of Darboux): rank %d <= K+1+B = %d'%(r3,K+1+B),r3<=K+1+B)
print('ALL PASS' if allok else 'SOME FAILED','  time %.0f s'%(time.time()-t0))
