"""Lemma G1 in Section 9.13: the homogeneous radial equations (Delta Y'/x)'=V Y, V=n^2/x+sigma/x^2+3q^2/x^3, for ALL values of x_-/x_+ in (0,1).   Usage: python3 32_sector_classes.py A|B|C
 A exact algebra: solutions at x=0 and x_-, Wronskians, (9.37); positivity of V on (0,x_-]; polynomials (A,B) for an equivalence of two sectors with the levels n and n+2, (9.39), only for q^2>s^2/4; limit x_-->0 in (9.38)
 B (9.37): the trace of T_0T_- from the solution that is regular at x=0, compared with monodromy matrices computed by analytic continuation (30 digits)
 C double precision, levels n<=24, x_-/x_+ between 10^-4 and 0.99: P_*>0; n|sigma+2s|P_* increases with n for eps=+ (used in (c)) and for eps=- (not proved in the text), so tr T_0T_- is different for two sectors with the same sign; (9.38); for every pair (n,+),(m,-), n<m<=24, the two traces tr T_0T_- and tr T_-T_+ never agree at the same time"""
import os, sys, time
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v_,'1')
part=sys.argv[1]; t0=time.time(); allok=True
def report(name,ok):
    global allok; allok&=bool(ok); print('PASS' if ok else 'FAIL',name,flush=True)
if part=='A':
    import sympy as sp
    x,s,q,n,sg,k,l,mu,xp,xm=sp.symbols('x s q n sigma k l mu x_p x_m'); D=x**2-s*x+q**2; V=n**2/x+sg/x**2+3*q**2/x**3; rel=sg*(sg+2*s)-3*(n**2-1)*q**2
    L=lambda Y: sp.diff(D*sp.diff(Y,x)/x,x)-V*Y; zero=lambda e: sp.rem(sp.expand(sp.numer(sp.together(e))),rel,sg)==0
    report('L(x^k)=(k^2-n^2)x^(k-1)-(s k(k-1)+sigma)x^(k-2)+q^2(k-3)(k+1)x^(k-3)',sp.simplify(sp.expand(sp.powsimp(sp.expand(L(x**k)/x**(k-3))))-((k*k-n*n)*x**2-(s*k*(k-1)+sg)*x+q**2*(k-3)*(k+1)))==0)
    # second solution at 0: Yt = 1/x + a0 + 0 x + a2 x^2 + mu ln(x) x^3(1+c x) + a4 x^4 + ... ; the coefficients of x^-4..x^0 in L(Yt) decide a0,a1,a2,mu
    a0=-(sg+2*s)/(3*q**2); a2=n**2*(sg+2*s)/(9*q**4); m0=n**2*(sg+2*s)**2/(36*q**6); Y=1/x+a0+a2*x**2; e=sp.expand(L(Y)+m0*(2*D*3*x**2/x**2+x**3*sp.diff(D/x**2,x)))
    report('solution x^-1-(sigma+2s)/(3q^2)+0 x+n^2(sigma+2s)x^2/(9q^4)+...+mu ln(x) Y_[0], mu=n^2(sigma+2s)^2/(36q^6)',all(zero(sp.expand(e*x**4).coeff(x,j)) for j in range(0,5)))
    W=lambda Y,Z: D/x*(Y*sp.diff(Z,x)-sp.diff(Y,x)*Z); d=xp-xm
    report('Wronskians <Y_[0],second solution>=-4q^2, <Y_[-],Y_[-]ln(x-x_-)+...>=-delta/x_-',sp.limit(sp.simplify(W(x**3,1/x)),x,0)==-4*q**2 and sp.simplify(sp.limit((x-xp)*(x-xm)/x/(x-xm),x,xm)+d/xm)==0)
    a,b,u1,u2,v1,v2=sp.symbols('a b u1 u2 v1 v2'); w=lambda y,z:y[0]*z[1]-y[1]*z[0]; T=lambda c,u: sp.Matrix(2,2,lambda i,j:int(i==j)-c*u[i]*w(u,((1,0),(0,1))[j])); al,be=2*sp.pi*sp.I*m0/(4*q**2),2*sp.pi*sp.I*xm/d; P=sp.Symbol('P')
    report('tr T_0T_-=2-alpha beta<Y_[0],Y_[-]>^2, i.e. (9.37)',sp.expand((T(a,(u1,u2))*T(b,(v1,v2))).trace()-2+a*b*w((u1,u2),(v1,v2))**2)==0 and sp.simplify(-al*be*P**2-sp.pi**2*xm/(36*q**8*d)*(n*(sg+2*s)*P)**2)==0)
    N,R,X=sp.symbols('N R X'); R2=(xp+xm)**2+3*N*xp*xm; V3=(N+1)*xm**2-(xp+xm+R)*xm+3*xp*xm
    report('positivity of V_{n,-}: x^3V at x_- is x_-(2x_++Nx_--R), (2x_++Nx_-)^2-R^2=3x_+^2+(N-2)x_+x_-+(N^2-1)x_-^2; double zero condition 3X^2-4sX+3q^2<=0',sp.expand(V3-xm*(2*xp+N*xm-R))==0 and sp.expand((2*xp+N*xm)**2-R2-3*xp**2-(N-2)*xp*xm-(N**2-1)*xm**2)==0 and sp.expand((2*X-s)**2-(s**2+X**2-3*q**2)-(3*X**2-4*s*X+3*q**2))==0)
    # (c), n'=n+2: Yh=A Y+B P, Ph=C Y+E P, B=b x^2 ; R_n=eps sqrt(s^2+3(n^2-1)q^2), R_m=-eps' sqrt(s^2+3(m^2-1)q^2) with arbitrary signs, only R_n^2 and R_m^2 are used
    q2,Rn,Rm,A0,c0,vs,ka,t=sp.symbols('q2 R_n R_m A_0 c_0 varsigma kappa t'); D=x**2-s*x+q2; m=n+2; a=n+1; V1=n**2/x+(Rn-s)/x**2+3*q2/x**3; V2=m**2/x-(Rm+s)/x**2+3*q2/x**3; B=b*x**2; U=sp.expand(V2-V1); S1=Rn+Rm; K1=(Rm-Rn)/2
    Ap=sp.expand((U*B-sp.diff(D*sp.diff(B,x)/x,x))/2); A=A0+sp.integrate(Ap,x); C=D/x*(Ap+B*V1); E=A+D*sp.diff(B,x)/x; z=lambda e: sp.simplify(sp.expand(e))==0
    report("formulas for A',C,(A+D)' in the case n'=n+2",z(Ap-b*(2*n*x+s-S1/2)) and z(C-b*D*(a**2-1-K1/x+3*q2/x**2)) and z(sp.diff(A+E,x)-b*(4*a*x-S1)))
    report('(9.39): (A+D)^2-4(AD-BC)=4b^2 Delta (a^2x^2-(s+kappa)x+4q^2)',z((A+E)**2-4*(A*E-B*C)-4*b**2*D*(a**2*x**2-(s+K1)*x+4*q2)))
    a=sp.Symbol('a'); F=sp.Poly(sp.expand((2*a*x**2-vs*x+c0)**2-4*D*(a**2*x**2-(s+ka)*x+4*q2)),x); f3,f2,f1=[F.coeff_monomial(x**j) for j in (3,2,1)]
    report('coefficients of x^3,x^2,x',z(f3+4*(a*vs-(a**2+1)*s-ka)) and z(f2-(vs**2+4*a*c0-4*((a**2+4)*q2+s*(s+ka)))) and z(f1+2*(vs*c0-2*q2*(5*s+ka))))
    kk=a*vs-(a**2+1)*s; qq=vs*kk/(6*a); r=sp.together((vs**2+4*a*2*qq*(5*s+kk)/vs-4*((a**2+4)*qq+s*(s+kk)))); r1,r2=2*a*s,2*(a**4-4)*s/(a*(2*a**2-5)); Q1,Q2=(a**2-1)*s**2/3,(a**4-4)*(a**2-1)*s**2/(a**2*(2*a**2-5)**2)
    report('elimination: (varsigma-2as)(a(2a^2-5)varsigma-2(a^4-4)s)=0 and the two values of q^2',sp.simplify(sp.factor(sp.numer(r)/((vs-2*a*s)*(a*(2*a**2-5)*vs-2*(a**4-4)*s)))).free_symbols<={a} and z(qq.subs(vs,r1)-Q1) and z(sp.together(qq.subs(vs,r2)-Q2)))
    report('second value minus s^2/4 for a=2+e: numerator 4(a^4-4)(a^2-1)-a^2(2a^2-5)^2=(4a^2-3a-4)(4a^2+3a-4) has only positive coefficients in e, so it is positive for a>=2; first value >=s^2',z(4*(a**4-4)*(a**2-1)-a**2*(2*a**2-5)**2-(4*a**2-3*a-4)*(4*a**2+3*a-4)) and all(c>0 for c in sp.Poly(sp.expand(((4*a**2-3*a-4)*(4*a**2+3*a-4)).subs(a,2+t)),t).all_coeffs()) and Q1.subs(a,2)==s**2)
    ok=True
    for nn in range(1,7):                      # all conditions for the existence of the polynomials (A,B), including R_n^2=s^2+3(n^2-1)q^2: only the first value remains
        eq=[c for c in sp.Poly(sp.expand((sp.diff(C,x)+E*V1-V2*A)*x**4).subs({n:nn,b:1,s:1}),x).coeffs() if sp.expand(c)!=0]+[Rn**2-1-3*(nn**2-1)*q2,Rm**2-1-3*((nn+2)**2-1)*q2]
        G=sp.groebner(eq,A0,Rn,Rm,q2,order='lex'); p=[g for g in G.exprs if g.free_symbols<={q2}]; ok&=len(p)==1 and set(sp.roots(p[0],q2))=={sp.Rational(nn*(nn+2),3)}
    report('complete elimination for n<=6, all signs: an equivalence of sectors with the levels n, n+2 requires q^2=n(n+2)s^2/3',ok)
    # (e): limit x_- -> 0
    y,t=sp.symbols('y t'); lim=lambda sig,Y: sp.series(sp.diff((1-y)*sp.diff(Y,y)/y,y)-(sig*y+3)*Y/y**3,y,0,24).removeO(); f=lambda Y: sp.series(Y,y,0,30).removeO()
    Y0=sum(sp.rf(2,j)*sp.rf(3,j)/(sp.rf(5,j)*sp.factorial(j))*y**(3+j) for j in range(30)); Y1=sum(sp.Rational(4,j+4)*y**(j+3) for j in range(30))
    report('solutions y^3 2F1(2,3;5;y), sigma=0, and (4/y)int_0^y t^3/(1-t)dt, sigma=-2, of the limit equation; limits 12=Gamma(5)/(Gamma(2)Gamma(3)) and 4',sp.expand(lim(0,Y0))==0 and sp.expand(lim(-2,Y1))==0 and sp.gamma(5)/sp.gamma(3)==12)
    v=sp.Symbol('v',positive=True); st=1+v; RR=sp.sqrt(st**2+3*(n**2-1)*v)
    report('sigma_++2s=2+O(x_-), |sigma_-+2s|=(3/2)(n^2-1)x_-+O(x_-^2)',sp.limit(st+RR,v,0)==2 and sp.simplify(sp.limit((RR-st)/v,v,0)-sp.Rational(3,2)*(n**2-1))==0)
if part=='B':
    import mpmath as mp
    mp.mp.dps=30
    def step(F,x0,h,n,sg,s,q2,N=70):           # Taylor step for x-derivatives of (Y,P): Delta Y'=xP, x^3P'=(n^2x^2+sigma x+3q^2)Y
        d0=x0*x0-s*x0+q2; d1=2*x0-s; x3=[x0**3,3*x0**2,3*x0,mp.mpf(1)]; p=[n*n*x0*x0+sg*x0+3*q2,2*n*n*x0+sg,mp.mpf(n*n)]; out=[[None]*2 for _ in range(2)]; g=lambda L,i: L[i] if i>=0 else 0
        for c in range(2):
            Y=[F[0][c]]; Z=[F[1][c]]
            for k in range(N):
                yk=(x0*Z[k]+g(Z,k-1)-d1*k*Y[k]-(k-1)*g(Y,k-1))/(d0*(k+1)); zk=(p[0]*Y[k]+p[1]*g(Y,k-1)+p[2]*g(Y,k-2)-x3[1]*k*Z[k]-x3[2]*(k-1)*g(Z,k-1)-x3[3]*(k-2)*g(Z,k-2))/(x3[0]*(k+1)); Y.append(yk); Z.append(zk)
            out[0][c]=mp.polyval(Y[::-1],h); out[1][c]=mp.polyval(Z[::-1],h)
        return out
    def mono(n,sg,s,q2,sing,pts):
        F=[[mp.mpf(1),mp.mpf(0)],[mp.mpf(0),mp.mpf(1)]]
        for a,b in zip(pts[:-1],pts[1:]):
            while True:
                d=min(abs(a-z) for z in sing); st=b-a; last=abs(st)<=d/3; h=st if last else st/abs(st)*d/3; F=step(F,a,h,n,sg,s,q2); a=a+h
                if last: break
        return mp.matrix(F)
    def Pstar(n,sg,xm,xp):                     # -<Y_[0],Y_[-]>, evaluated with the power series at 0 and at x_-
        s,q2=xm+xp,xm*xp; r=min(xm,xp-xm); X0=xm-r/2; K=int(75/abs(mp.log10(max(X0/xm,mp.mpf(1)/2))))//2+60; y=[mp.mpf(0)]*(K+3); y[3]=mp.mpf(1)
        for p in range(2,K): y[p+2]=-((p*p-n*n)*y[p]-(s*p*(p+1)+sg)*y[p+1])/(q2*(p-1)*(p+3))
        De=(X0-xm)*(X0-xp)/X0; Y=mp.fsum(y[k]*X0**k for k in range(3,K)); P=De*mp.fsum(k*y[k]*X0**(k-1) for k in range(3,K))
        mul=lambda A,B:[mp.fsum(A[i]*B[k-i] for i in range(len(A)) if 0<=k-i<len(B)) for k in range(len(A)+len(B)-1)]; X=[xm,mp.mpf(1)]; D=[mp.mpf(0),xm-xp,mp.mpf(1)]; X2=mul(X,X); A=mul(X2,D); B1=mul(X2,[xm-xp,mp.mpf(2)]); B2=mul(X,D)
        B=[B1[i]-(B2[i] if i<len(B2) else 0) for i in range(len(B1))]; C=[n*n*c for c in X2]; C[0]+=sg*xm+3*q2; C[1]+=sg; z=[mp.mpf(1)]
        for m in range(1,K):
            e=mp.mpf(0)
            for j in range(2,len(A)):
                if 0<=m+1-j<m: e+=A[j]*(m+1-j)*(m-j)*z[m+1-j]
            for j in range(1,len(B)):
                if 0<=m-j<m: e+=B[j]*(m-j)*z[m-j]
            for j in range(len(C)):
                if 0<=m-1-j<m: e-=C[j]*z[m-1-j]
            z.append(-e/(A[1]*m*(m-1)+B[0]*m))
        t=-r/2; Z=mp.fsum(z[k]*t**k for k in range(K)); Q=De*mp.fsum(k*z[k]*t**(k-1) for k in range(1,K)); return -(Y*Q-P*Z)
    for v in ('0.1','0.25','0.4','0.7'):
        xm=mp.mpf(v); xp=mp.mpf(1); s=xm+xp; q2=xm*xp; de=xp-xm; sing=[mp.mpf(0),xm,xp]; base=xm/2; worst=mp.mpf(0); out=[]
        for n,e in ((1,1),(2,1),(2,-1),(3,1),(3,-1),(5,1),(5,-1)):
            sg=-s+e*mp.sqrt(s*s+3*(n*n-1)*q2) if n>1 else mp.mpf(0); r1=min(xm/2,de/2)
            T0=mono(n,sg,s,q2,sing,[base*mp.expjpi(mp.mpf(k)/8) for k in range(17)]); T1=mono(n,sg,s,q2,sing,[base]+[xm-r1*mp.expjpi(mp.mpf(k)/8) for k in range(17)]+[base]); M=T0*T1
            tr=M[0,0]+M[1,1]; f=2+mp.pi**2*xm/(36*q2**4*de)*(n*(sg+2*s)*Pstar(n,sg,xm,xp))**2; worst=max(worst,abs(tr/f-1)); out.append('(%d,%s) %s'%(n,'+-'[e<0],mp.nstr(f,8)))
        print('   x_-/x_+=%s: tr T_0T_- ='%v,' '.join(out)); report('x_-/x_+=%s: (9.37) agrees with the monodromy matrices, relative difference %s'%(v,mp.nstr(worst,2)),worst<mp.mpf(10)**-22)
if part=='C':
    import numpy as np
    from scipy.integrate import solve_ivp
    NM=24; S=[(n,1) for n in range(1,NM+1)]+[(n,-1) for n in range(2,NM+1)]; nn=np.array([a for a,_ in S],float); ee=np.array([b for _,b in S],float); idx={k:i for i,k in enumerate(S)}
    def series(p0,p1,p2,r0,x0,t):              # regular solution (value 1) at the singular point x0 of the equation x^2 D Y''+(x^2D'-xD)Y'=(n^2x^2+sg x+3q2)Y ; D=t(d+t), values of Y and P at x0+t
        d,sg,q2=p0,p1,p2; x=[x0,1.0]; mul=np.polynomial.polynomial.polymul; D=np.array([0.0,d,1.0]); X2=mul(x,x); A=mul(X2,D); B=mul(X2,[d,2.0]); B[:4]-=mul(x,D); C=[nn*nn*x0*x0+sg*x0+3*q2,2*nn*nn*x0+sg,nn*nn]; z=[np.ones(len(nn))]
        for m in range(1,60):
            e=0.0
            for j in range(2,5): e=e+(A[j]*(m+1-j)*(m-j)*z[m+1-j] if m+1-j>=0 else 0)
            for j in range(1,4): e=e+(B[j]*(m-j)*z[m-j] if m-j>=0 else 0)
            for j in range(3): e=e-(C[j]*z[m-1-j] if m-1-j>=0 else 0)
            z.append(-e/(A[1]*m*(m-1)+B[0]*m))
        Y=sum(z[k]*t**k for k in range(60)); Yp=sum(k*z[k]*t**(k-1) for k in range(1,60)); return Y,t*(d+t)/(x0+t)*Yp
    def data(v):
        """F=n|sigma+2s|P_* and w=pi(q/delta)<Y_[-],Y_[+]> for all sectors, x_+=1, x_-=v ; tr T_0T_-=2+pi^2x_-F^2/(36q^8 delta), tr T_-T_+=2-4w^2"""
        s,q2,d=1+v,v,1-v; sg=-s+ee*np.sqrt(s*s+3*(nn*nn-1)*q2); r=min(v,d)
        rhs=lambda x,Z: np.concatenate([x/((x-1)*(x-v))*Z[len(nn):],(nn*nn/x+sg/x**2+3*q2/x**3)*Z[:len(nn)]])
        go=lambda a,b,Y,P: np.split(solve_ivp(rhs,(a,b),np.concatenate([Y,P]),method='DOP853',rtol=1e-11,atol=1e-300).y[:,-1],2) if a!=b else (Y,P)
        y={2:np.zeros(len(nn)),3:np.ones(len(nn))}; T=.15                                  # Y_[0]=x^3(1+..), scaled coefficients y_k x_-^(k-3)
        for p in range(2,48): y[p+2]=-((p*p-nn*nn)*y[p]*v*v-(s*p*(p+1)+sg)*y[p+1]*v)/(q2*(p-1)*(p+3))
        x0=T*v; Y=sum(y[k]*T**k for k in range(3,48)); P=(x0-1)*(x0-v)/x0*sum(k*y[k]*T**(k-1) for k in range(3,48))/v
        a=series(v-1,sg,q2,None,v,-.1*r); Y,P=go(x0,v-.1*r,Y,P); Ps=-(Y*a[1]-P*a[0])*v**3
        xc=min(max(np.sqrt(v),v+.1*r),1-.1*r); a=series(v-1,sg,q2,None,v,.1*r); b=series(1-v,sg,q2,None,1.0,-.1*min(1,d)); a=go(v+.1*r,xc,*a); b=go(1-.1*min(1,d),xc,*b)
        return nn*np.abs(sg+2*s)*Ps,np.pi*np.sqrt(q2)/d*(a[0]*b[1]-a[1]*b[0])
    grid=np.concatenate([np.exp(np.linspace(np.log(1e-4),np.log(.5),110)),1-np.exp(np.linspace(np.log(.49),np.log(.01),40))]); F=[];W=[]
    for v in grid: a,b=data(v); F.append(a); W.append(b)
    F,W=np.array(F),np.array(W); Fp,Fm=F[:,:NM],F[:,NM:]
    report('P_*>0; n(sigma+2s)P_* increasing in n for eps=+; smaller for (n,-) than for (n,+)  (n<=%d, %d values of x_-/x_+ in [%.0e,%.2f])'%(NM,len(grid),grid[0],grid[-1]),np.all(F>0) and np.all(np.diff(Fp,axis=1)>0) and np.all(Fm<Fp[:,1:]))
    report('n|sigma+2s|P_* increasing in n for eps=- as well (same levels and values of x_-/x_+): smallest quotient of neighbours %.3f'%np.min(Fm[:,1:]/Fm[:,:-1]),np.all(np.diff(Fm,axis=1)>0))
    v=1e-4; a,b=data(v); a2,_=data(v/2); lp=lambda c,k: 2*c[1]/(v/2)**k-c[0]/v**k; N=nn*nn-1; lead=np.where(ee>0,lp((a,a2),2)/(24*nn),lp((a,a2),3)/np.where(ee>0,1,6*nn*N)); few=nn<=6
    report('(9.38): leading coefficients 24n and 6n(n^2-1), n<=6, extrapolated from x_-=1e-4, 5e-5: relative error %.0e'%max(abs(lead[few]-1)),max(abs(lead[few]-1))<1e-4)
    res=[]; lF=np.log(F)
    for n in range(1,NM):
        for m in range(n+1,NM+1):
            i,j=idx[n,1],idx[m,-1]; g=lF[:,i]-lF[:,j]; rt=np.abs(W[:,i])/np.maximum(np.abs(W[:,j]),1e-300)
            for k in np.nonzero(g[:-1]*g[1:]<0)[0]: th=g[k]/(g[k]-g[k+1]); wi=abs(W[k,i]+th*(W[k+1,i]-W[k,i])); wj=abs(W[k,j]+th*(W[k+1,j]-W[k,j])); res.append((wi/wj,n,m,np.exp(np.log(grid[k])+th*np.log(grid[k+1]/grid[k]))))
    pairs={(r[1],r[2]) for r in res}; lo,hi=min(res),max(res)
    print('   coincidences of tr T_0T_- for (n,+) and (m,-): %d, for %d of %d pairs; |<Y_-,Y_+>(n,+)/<Y_-,Y_+>(m,-)| there between %.3f (n=%d,m=%d,x_-/x_+=%.4f) and %.3f (n=%d,m=%d,x_-/x_+=%.4f)'%(len(res),len(pairs),NM*(NM-1)//2,*lo,*hi))
    report('where the traces of T_0T_- of (n,+) and (m,-) agree, those of T_-T_+ differ; with the monotonicity for equal signs: no equivalent sectors with levels <=%d in this range'%NM,len(res)>0 and lo[0]>1.02)
print('ALL PASS' if allok else 'SOME FAIL','%.0f s'%(time.time()-t0))
