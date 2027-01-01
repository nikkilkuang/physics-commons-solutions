#!/usr/bin/env python3
"""Electric case without a Killing field (Section 14, obstructions): exact, sympy.  For solutions of (16.1), psi*Lap(psi) = psi^-2 - 1 - |d psi|^2, Ric = (2/psi) Hess(psi) + g/(2 psi^4), consider the vector fields
     J = w cof(S)p + g S p + f p ,   p = d psi , S = Hess(psi) , X = |p|^2 ,   w, g, f arbitrary functions of (psi, X).
Their divergence Q contains no third derivatives of psi.  Statement: if Q has one sign for all values of S that satisfy the trace condition, and Q = 0 on the 2009 family, then Q = 0 identically and J is a constant multiple of the
current J0 with J0.n = Gauss curvature of the level sets of psi (n = p/|p|).
Frame at a point: n, e2, e3;  S = [[L/2+mu, v1, v2],[v1, tau/2+s1, s2],[v2, s2, tau/2-s1]], L = tr S, tau = L/2-mu, |sigma|^2 = 2(s1^2+s2^2).
Exit status 0 only if every line is OK."""
import sys
import sympy as sp
bad=[]
def report(name,ok):
    print(('OK    ' if ok else 'FAILED')+'  '+name,flush=True)
    if not ok: bad.append(name)
H=sp.Rational(1,2); psi,X=sp.symbols('psi X',positive=True); mu,v1,v2,s1,s2=V=sp.symbols('mu v1 v2 s1 s2',real=True)
L=(psi**-2-1-X)/psi; tau=L/2-mu; S=sp.Matrix([[L/2+mu,v1,v2],[v1,tau/2+s1,s2],[v2,s2,tau/2-s1]]); p=sp.Matrix([sp.sqrt(X),0,0]); I=sp.eye(3)
Ric=2/psi*S+I/(2*psi**4); G=Ric-I*Ric.trace()/2; cof=S.adjugate().T
def div(w,g,f,wrong=0):
    # d psi = p , dX = 2Sp , div cof(S) = tr(SG)p - GSp , div S = d(tr S) + Ric p , d(tr S) = L_psi p + 2 L_X S p
    d=lambda h: sp.diff(h,psi)*p+sp.diff(h,X)*2*S*p
    a=(d(w).T*cof*p)[0]+w*((S*cof).trace()+(S*G).trace()*X-(1+wrong)*(p.T*G*S*p)[0])
    b=(d(g).T*S*p)[0]+g*((S*S).trace()+(p.T*d(L))[0]+(p.T*Ric*p)[0])
    return sp.expand(sp.simplify(a+b+(d(f).T*p)[0]+f*L))
# ---- the formula for div cof(S), with an explicit metric and an explicit function, exact rational arithmetic at one point
r=range(3); x=sp.symbols('x1:4'); pt=dict(zip(x,[sp.Rational(1,3),-sp.Rational(2,5),sp.Rational(3,7)]))
gm=sp.Matrix([[1+x[0]**2+x[1],x[2]*x[0]/3,x[1]**2/5],[x[2]*x[0]/3,2+x[1]*x[2],x[0]/7],[x[1]**2/5,x[0]/7,1+x[2]**2+x[0]*x[1]/4]]); F=x[0]**3+x[0]*x[1]*x[2]+x[1]**2-2*x[2]+x[2]**3*x[0]
gi=gm.inv(); Ga=[[[sum(gi[i,l]*(sp.diff(gm[l,j],x[k])+sp.diff(gm[l,k],x[j])-sp.diff(gm[j,k],x[l])) for l in r)/2 for k in r] for j in r] for i in r]
HF=sp.Matrix(3,3,lambda i,j: sp.diff(F,x[i],x[j])-sum(Ga[k][i][j]*sp.diff(F,x[k]) for k in r)); M=gi*HF; T=M.trace(); C=I*((T**2-(M*M).trace())/2)-T*M+M*M          # C^i_j
val=lambda e: sp.Rational(sp.sympify(e).subs(pt)); divC=[val(sum(sp.diff(C[i,j],x[i]) for i in r)+sum(Ga[i][i][k]*C[k,j]-Ga[k][i][j]*C[i,k] for i in r for k in r)) for j in r]
Rc=sp.Matrix(3,3,lambda j,k: val(sum(sp.diff(Ga[i][j][k],x[i])-sp.diff(Ga[i][j][i],x[k])+sum(Ga[i][i][l]*Ga[l][j][k]-Ga[i][k][l]*Ga[l][j][i] for l in r) for i in r)))
gin=gi.applyfunc(val); Gm=gin*Rc; Gm=Gm-I*Gm.trace()/2; Hn=HF.applyfunc(val); pn=sp.Matrix([val(sp.diff(F,a)) for a in x]); rhs=((gin*Hn*Gm).trace()*pn.T-(gin*pn).T*(Hn*Gm))
report('div cof(S) = tr(SG)p - GSp  (explicit metric, one point)',all(divC[j]==rhs[j] for j in r) and any(divC))
# ---- contracted Bianchi identity as a test of the two field equations
d=lambda h: sp.diff(h,psi)*p+sp.diff(h,X)*2*S*p
report('contracted Bianchi identity div Ric = dR/2 (polynomial identity in S)',(2/psi*(d(L)+Ric*p)-2/psi**2*S*p-2/psi**5*p-d(2*L/psi+3*H*psi**-4)/2).applyfunc(sp.simplify)==sp.zeros(3,1))
# ---- the 2009 family: psi = sqrt(Gamma), D(a,1/a,1), Section 4; it satisfies mu = 0, v = 0, |sigma|^2 = X/(2psi^4) + L^2/8 , and P = psi(X+1+psi^-2) is constant
a,t=sp.symbols('a t',positive=True); y=1-t; Gam=a*t**2+y**2/a+2*t*y; P1=a**3*t**3+3*a**2*t**2*y+3*a*t*y**2+y**3; P2=y**3/a**3+3*y**2*t/a**2+3*y*t**2/a+t**3     # E = Gp*Gm = 1: 3Gp Gm - 2E^2 = 1, Gp Gm - E^2 = 0
gxx=Gam/(t*y); g11=4*y*P1/Gam**2; g22=4*t*P2/Gam**2; ps=sp.sqrt(Gam); Xf=sp.diff(ps,t)**2/gxx; Snn=sp.diff(Xf,t)/(2*sp.diff(ps,t)); k1,k2=[sp.diff(ps,t)*sp.diff(sp.log(h),t)/(2*gxx) for h in (g11,g22)]
Lf=L.subs(X,Xf).subs(psi,ps)
report('2009 family: trace condition, mu = 0, |sigma|^2 = X/(2 psi^4) + L^2/8, P = psi(X+1+psi^-2) constant',sp.simplify(Snn+k1+k2-Lf)==0 and sp.simplify(Snn-Lf/2)==0 and sp.simplify((k1-k2)**2/2-Xf/(2*Gam**2)-Lf**2/8)==0 and sp.simplify(sp.diff(ps*(Xf+1+1/Gam),t))==0
       and sp.simplify((ps*(Xf+1+1/Gam)).subs(t,1)-sp.sqrt(a)-1/sp.sqrt(a))==0)
print('      so for every psi > 0, X > 0 there is a member (a^(1/2)+a^(-1/2) = P >= psi+1/psi >= 2) with these values of psi and X, and there |sigma|^2 > 0, mu = 0, v = 0.')
# ---- necessary conditions
w0=sp.Function('w0')(psi); f0=sp.Function('f0')(psi); W,g,f=[sp.Function(n)(psi,X) for n in ('w','g','f')]
Q=div(W,g,f); c3=sp.Poly(Q,*V).coeff_monomial(mu**3)
report('1. coefficient of mu^3 = (3w + 2X w_X)/4 ; a polynomial of one sign has no cubic part, so w = w0(psi) X^(-3/2)',sp.simplify(c3-(3*W+2*X*sp.diff(W,X))/4)==0)
w=w0*X**sp.Rational(-3,2); Q=sp.Poly(div(w,g,f),*V); report('   then Q has degree 2 in (mu, v, sigma)',Q.total_degree()==2)
cs=sp.simplify(Q.coeff_monomial(s1**2)); gs=sp.solve(cs,g)[0]
report('2. on mu = v = 0, Q = c |sigma|^2 + const vanishes at a positive value of |sigma|^2, so c = 0: g = (psi w0\' - 4 w0)/(2 psi sqrt X), and then the constant term vanishes',sp.simplify(gs-(psi*sp.diff(w0,psi)-4*w0)/(2*psi*sp.sqrt(X)))==0 and sp.simplify(cs-Q.coeff_monomial(s2**2))==0)
Q=sp.Poly(div(w,gs,f),*V); C1=Q.coeff_monomial(mu); fX=sp.solve(C1,sp.diff(f,X))[0]; fs=sp.integrate(sp.expand(sp.simplify(fX)),X)+f0
report('3. no term linear in mu: f = f0(psi) + an explicit function',sp.simplify(sp.diff(fs,X)-fX)==0)
Q=sp.Poly(sp.expand(sp.simplify(div(w,gs,fs).doit())),*V); con=sp.expand(sp.simplify(Q.coeff_monomial(1))*sp.sqrt(X)); q=sp.symbols('q',positive=True); pc=sp.Poly(sp.expand(con.subs(X,q**2)),q); w1=sp.diff(w0,psi)
rest=sp.simplify(Q.as_expr()-Q.coeff_monomial(1)-w1/(2*sp.sqrt(X))*(mu**2+v1**2+v2**2))
report('   then Q = w0\'/(2 sqrt X) (mu^2+|v|^2) + constant term',rest==0)
report('4. sqrt(X)*constant term is a polynomial in sqrt X with lowest coefficients -(psi^2-1)^2 w0\'/(8 psi^6), -(psi^2-1) f0/psi^3',sp.simplify(pc.coeff_monomial(1)+(psi**2-1)**2*w1/(8*psi**6))==0 and sp.simplify(pc.coeff_monomial(q)+(psi**2-1)*f0/psi**3)==0)
print('      so w0\' = 0 and f0 = 0 .')
one=lambda e: sp.simplify(e.subs(f0,0).subs(w0,1).doit()); wo,go,fo=X**sp.Rational(-3,2),one(gs),one(fs)
Jn=(wo*(p.T*cof*p)[0]+go*(p.T*S*p)[0]+fo*X)/sp.sqrt(X); KS=(Ric.trace()-2*Ric[0,0])/2+(S[1,1]*S[2,2]-S[1,2]**2)/X
report('5. w0 = 1, f0 = 0: div J = 0 identically and J.n = Gauss curvature of the level sets',sp.simplify(div(wo,go,fo))==0 and sp.simplify(Jn-KS)==0)
report('control: a wrong coefficient in div cof(S) is detected',sp.simplify(div(wo,go,fo,wrong=1))!=0)
print('ALL OK' if not bad else 'FAILED: %d'%len(bad)); sys.exit(1 if bad else 0)
