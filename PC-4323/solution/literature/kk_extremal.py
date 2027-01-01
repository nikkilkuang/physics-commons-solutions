#!/usr/bin/env python3
"""Extremal charged Kaluza-Klein black holes of Tomizawa-Mizoguchi, arXiv:1210.6723: when is the near-horizon geometry static?   (Section 9; not used in any proof; horizon sections S^3 and lens spaces)
These solutions are obtained from a seed (a black string, parameters m,a,b,d,g) by an SL(2,R) duality of the theory reduced along x5.  The duality does not change the 4D Einstein metric
   ds4^2 = -(D2/W)(dt+omega dphi)^2 + W( dr^2/D + dx^2/(1-x^2) + D(1-x^2)dphi^2/D2 ),   W^2 = Sigma/xi ,  D = r^2-2mr+a^2 ,  D2 = r^2-2mr+a^2x^2 .
(1) The seed as printed there does not satisfy the field equations if a d != 0 or a b != 0.  With three corrections it does: a s_d^3 instead of a s_d^2 in F5; a factor xi in the last term of B_phi;
    a factor F2 in the term (4mas_bc_bc_d^3 f(r+2s_b^2 m)/D2)(1-x^2) of A_phi.  Test: 5D Einstein and Maxwell equations by central differences with 60 digits.
(2) Extremal with a double zero of D at r = m = |a|: the rotation coefficient of the near-horizon geometry is not zero, so the near-horizon geometry is not static.
(3) Extremal limit m -> 0, a = j m, charges fixed: near the horizon W^2 = I(1-j^2x^2), omega = -+ j sqrt(I)(1-x^2)/r (g -> -infinity), or W, omega do not depend on x and omega = 0 (g fixed).
    So a static near-horizon geometry requires j = 0, and then the solution is spherically symmetric in four dimensions.
(4) These two cases are all limits with fixed charges Q, q, p of the seed and I4 = (16/(3 sqrt 3)) p^3 Q + (4/3) p^2 q^2 != 0: the first one has I4 < 0, the second one I4 > 0; for I4 = 0 the area of the horizon tends to 0."""
import mpmath as mp, sympy as sp, itertools, sys
mp.mp.dps=60; bad=[]
def report(t,ok): print(('OK    ' if ok else 'FAILED')+'  '+t); (None if ok else bad.append(t))
def functions(r,x,m,a,sb,cb,sd,cd,f,F5pow=3):
    F1=2*m*cd**2*(2*m*sb**2*(sb**2+sd**2*cb**2*f**2)+(cb**2+sb**2)*r+2*a*sd*sb*cb*f*x)
    F2=2*m*sd*cd*(2*m*sb*cb*f*(-1+(cb**2+sb**2)*cd**2)+2*sb*cb*f*r+a*sd*(cb**2+sb**2)*x)
    F3=2*m*cd*(2*m*sd*sb**2*(cb**2*(1+cd**2)*f**2-sb**2)-sd*(cb**2+sb**2)*r+2*a*sb*cb*f*x)
    F4=2*m*(2*m*((cb**2*sd**2+sb**2*cd**2)**2+sd**2*sb**2*cb**2*f**2)+(cb**2+sb**2)*(cd**2+sd**2)*r-2*a*sb*cb*sd*f*x)
    F5=2*m*(2*m*sb*cb*f*(-1+(cb**2+sb**2)*cd**4)+2*sb*cb*f*r-a*sd**F5pow*(cb**2+sb**2)*x)
    return F1,F2,F3,F4,F5
def omega_parts(r,m,a,sb,cb,cd,f):   # omega = (1-x^2)/D2 * ( cg*o1 - sg*o2 )
    return -2*m*a*cd**3*(2*m*sb**2*(cb**2+sb**2-4*cb**2*f**2)+r*(cb**2+sb**2)), 4*m*a*cb*sb*cd**3*f*(r+2*m*sb**2)
# ------------------------------------------------------------------ (1)
def seed(par,printed=False):
    m,a,b,d,g=[mp.mpf(v) for v in par]; sb,cb,sd,cd,sg,cg=mp.sinh(b),mp.cosh(b),mp.sinh(d),mp.cosh(d),mp.sinh(g),mp.cosh(g); f=1/mp.sqrt(1+3*cd**2)
    def at(r,x):
        D=r**2-2*m*r+a**2; D2=r**2-2*m*r+a**2*x**2; F1,F2,F3,F4,F5=functions(r,x,m,a,sb,cb,sd,cd,f,2 if printed else 3)
        xi=(F4+D2)*(F1+D2)-F2**2; k=F5*(F1+D2)-F2*F3; S=(sg*k+cg*xi)**2-sg**2*D2*(F1+D2)**3; o1,o2=[o*(1-x**2)/D2 for o in omega_parts(r,m,a,sb,cb,cd,f)]
        om=cg*o1-sg*o2; Bt=(-cg*sg*D2*(F1+D2)**3+(sg*k+cg*xi)*(cg*k+sg*xi))/S; Bp=(k*o1*(k*sg+cg*xi)-sg*D2*(F1+D2)**3*o1+(sg*k+cg*xi)*o2*(1 if printed else xi))/S
        e5=[Bt,0,0,Bp,1]; et=[1,0,0,om,0]; h=S/(xi*(F1+D2)**2); W=mp.sqrt(S/xi); c=(F1+D2)/W
        G=mp.matrix(5,5)
        for i in range(5):
            for j in range(5): G[i,j]=h*e5[i]*e5[j]-c*D2/W*et[i]*et[j]
        G[3,3]+=c*W*D*(1-x**2)/D2; G[1,1]+=c*W/D; G[2,2]+=c*W/(1-x**2)
        A=[-mp.sqrt(3)*(cg*F3+sg*F2)/(F1+D2),0,0,2*mp.sqrt(3)*m*cd**2/D2*(-2*sb*cb*f*D*x+a*sd*(2*m*sb**2*(6*cb**2*cd**2*f**2-1)+(cb**2+sb**2)*r)*(1-x**2))-mp.sqrt(3)/(F1+D2)*(o2*(1 if printed else F2)+F3*o1),-mp.sqrt(3)*(cg*F2+sg*F3)/(F1+D2)]
        return G,A
    return at
def residual(at,r,x,h=mp.mpf(10)**-12):
    n=5; I=(1,2); R=range(n); Z=mp.matrix(n,n); P={(i,j): at(r+i*h,x+j*h) for i in (-1,0,1) for j in (-1,0,1)}; G0,A0=P[0,0]; gi=G0**-1
    e={1:(1,0),2:(0,1)}; dG={q:(P[e[q]][0]-P[-e[q][0],-e[q][1]][0])/(2*h) for q in I}; dA={q:[(P[e[q]][1][k]-P[-e[q][0],-e[q][1]][1][k])/(2*h) for k in R] for q in I}
    ddG={(q,q):(P[e[q]][0]+P[-e[q][0],-e[q][1]][0]-2*G0)/h**2 for q in I}; ddA={(q,q):[(P[e[q]][1][k]+P[-e[q][0],-e[q][1]][1][k]-2*A0[k])/h**2 for k in R] for q in I}
    ddG[1,2]=ddG[2,1]=(P[1,1][0]-P[1,-1][0]-P[-1,1][0]+P[-1,-1][0])/(4*h**2); ddA[1,2]=ddA[2,1]=[(P[1,1][1][k]-P[1,-1][1][k]-P[-1,1][1][k]+P[-1,-1][1][k])/(4*h**2) for k in R]
    d=lambda q: dG.get(q,Z); dd=lambda p,q: ddG.get((p,q),Z); dgi={q:-gi*d(q)*gi for q in R}
    C=[[[mp.fsum(gi[k,l]*(d(i)[j,l]+d(j)[i,l]-d(l)[i,j]) for l in R)/2 for k in R] for j in R] for i in R]
    dC=lambda q,i,j,k: mp.fsum(dgi[q][k,l]*(d(i)[j,l]+d(j)[i,l]-d(l)[i,j])+gi[k,l]*(dd(q,i)[j,l]+dd(q,j)[i,l]-dd(q,l)[i,j]) for l in R)/2
    F=mp.matrix(n,n); dF={q:mp.matrix(n,n) for q in R}
    for i in I:
        for k in R:
            F[i,k]+=dA[i][k]; F[k,i]-=dA[i][k]
            for q in I: dF[q][i,k]+=ddA[q,i][k]; dF[q][k,i]-=ddA[q,i][k]
    Fu=gi*F*gi.T; F2=mp.fsum(F[i,j]*Fu[i,j] for i in R for j in R); FF=F*gi*F.T; E=[];S=[]
    for i in R:
        for j in range(i,n):
            Ric=mp.fsum(dC(k,i,j,k)-dC(j,i,k,k) for k in R)+mp.fsum(C[k][l][k]*C[i][j][l]-C[j][l][k]*C[i][k][l] for k in R for l in R); S.append(abs(Ric)); E.append(abs(Ric-FF[i,j]/2+G0[i,j]*F2/12))
    sq=mp.sqrt(-mp.det(G0)); M=[mp.fsum(sq*((dgi[q]*F*gi.T+gi*dF[q]*gi.T+gi*F*dgi[q].T)[q,j]+mp.fsum(gi[u,v]*d(q)[u,v] for u in R for v in R)/2*Fu[q,j]) for q in I) for j in R]; CS=[mp.mpf(0)]*n
    for p in itertools.permutations(R):
        s=1
        for i in R:
            for j in range(i+1,n): s=-s if p[i]>p[j] else s
        CS[p[0]]+=s*F[p[1],p[2]]*F[p[3],p[4]]
    return max(E)/max(S), min(max(abs(M[j]+t*CS[j]/(4*mp.sqrt(3))) for j in R) for t in (1,-1))/max(abs(v) for v in M)
pts=[((1,.6,.4,.3,.25),3.7,.35),((1,.9,-.7,.5,-.4),4.4,-.6),((.7,.7,.5,-.3,-.9),2.9,.1)]
for par,r0,x0 in pts:
    u=residual(seed(par),mp.mpf(r0),mp.mpf(x0)); v=residual(seed(par,True),mp.mpf(r0),mp.mpf(x0))
    report('(1) (m,a,b,d,g) = %s: relative residuals Einstein %s, Maxwell %s; as printed %s, %s'%(par,mp.nstr(u[0],2),mp.nstr(u[1],2),mp.nstr(v[0],2),mp.nstr(v[1],2)),max(u)<1e-18 and max(v)>1e-4)
# ------------------------------------------------------------------ (2)
r,x,m,sb,cb,sd,cd,sg,cg,f=sp.symbols('r x m sb cb sd cd sg cg f',real=True)
for s in (1,-1):
    o1,o2=omega_parts(r,m,s*m,sb,cb,cd,f); D2=r**2-2*m*r+m**2*x**2; om=(1-x**2)/D2*(cg*o1-sg*o2); w0=sp.factor(om.subs(r,m)); w1=sp.factor(sp.diff(om,r).subs(r,m))
    report('(2) a = %+dm: omega at r = m does not depend on x, and d omega/dr = %s'%(s,w1), not w0.has(x) and sp.simplify(w1-s*2*cd**3*(cg*(cb**2+sb**2)+2*sg*sb*cb*f))==0)
print('      cosh(2b) cosh(g) + f sinh(2b) sinh(g) >= (1-f) cosh(2b) cosh(g) > 0, because 0 < f = (1+3cosh(d)^2)^(-1/2) <= 1/2')
# ------------------------------------------------------------------ (3)
mu,be,ga,de,j,M=sp.symbols('mu beta gamma delta j M',real=True); mm=mu**2; B=sp.sqrt(be)/mu; Cb,Sb=(B+1/B)/2,(B-1/B)/2
def upto(e,n): e=sp.expand(e); return sum(e.coeff(mu,k)*mu**k for k in range(-20,n+1))
def limit0(e): e=sp.expand(e); assert all(sp.simplify(e.coeff(mu,k))==0 for k in range(-20,0)),'divergent'; return sp.expand(e.coeff(mu,0))
Dl=r**2-2*mm*r+(j*mm)**2*x**2
# g -> -infinity: e^{2b} = beta/m, e^g = gamma m, sinh d = delta m
Gg=ga*mm; Cg,Sg=(Gg+1/Gg)/2,(Gg-1/Gg)/2; ser=lambda e: sp.series(e,M,0,8).removeO().subs(M,mm); Cd=ser(sp.sqrt(1+de**2*M**2)); f1=ser(1/sp.sqrt(4+3*de**2*M**2)); Sd=de*mm
F=[upto(v,10) for v in functions(r,x,mm,j*mm,Sb,Cb,Sd,Cd,f1)]; xi=upto((F[3]+Dl)*(F[0]+Dl)-F[1]**2,8); k=upto(F[4]*(F[0]+Dl)-F[1]*F[2],8)
S=limit0(upto((Sg*k+Cg*xi)**2-Sg**2*Dl*(F[0]+Dl)**3,0)); W2=sp.cancel(sp.together(S/limit0(xi))); W2h=sp.factor(W2.subs(r,0)); I0=be**2/(16*ga**2)
report('(3) g -> -inf: W^2 at the horizon = (beta/(4 gamma))^2 (1 - j^2 x^2)',sp.simplify(W2h-I0*(1-j**2*x**2))==0)
o1,o2=omega_parts(r,mm,j*mm,Sb,Cb,Cd,f1); om=limit0(upto(Cg*o1-Sg*o2,0)); report('(3) g -> -inf: omega = -(beta j/(4 gamma)) (1-x^2)/r',sp.simplify(om+be*j*r/(4*ga))==0)
ch=lambda Sb,Cb,Sd,Cd,Sg,Cg,f: (mm*((1+3*Sd**2)*(Cb**2+Sb**2)*Sg*Cg+2*Sb*Cb*(Cg**2+Sg**2)*f), sp.sqrt(3)*mm*Sd*Cd*((Cb**2+Sb**2)*Cg-2*Sb*Cb*Sg*f), 2*sp.sqrt(3)*mm*Sb*Cb*Cd**2*f)
Q,q,p=[limit0(upto(v,0)) for v in ch(Sb,Cb,Sd,Cd,Sg,Cg,f1)]; I4=lambda Q,q,p: sp.Rational(16,9)*sp.sqrt(3)*p**3*Q+sp.Rational(4,3)*p**2*q**2
report('(3) g -> -inf: (beta/(4 gamma))^2 = -I4, I4 = (16/(3 sqrt 3)) p^3 Q + (4/3) p^2 q^2 in terms of the charges of the seed; for j = 0 W^2 does not depend on x',sp.simplify(I0+I4(Q,q,p))==0 and not W2.subs(j,0).has(x))
# g and d fixed, e^{2b} = beta/m
F=[limit0(v) for v in functions(r,x,mm,j*mm,Sb,Cb,sd,cd,f)]; o1,o2=omega_parts(r,mm,j*mm,Sb,Cb,cd,f)
report('(3) g, d fixed: the limits of F1,...,F5 do not depend on x, and omega -> 0',not any(v.has(x) for v in F) and limit0(cg*o1-sg*o2)==0)
xi=(F[3]+r**2)*(F[0]+r**2)-F[1]**2; k=F[4]*(F[0]+r**2)-F[1]*F[2]; S=(sg*k+cg*xi)**2-sg**2*r**2*(F[0]+r**2)**3; ok=True
for b0,g0,d0 in [(1.5,-.7,.3),(.8,.5,-.6),(2.1,-1.4,.9)]:
    g0,d0=mp.mpf(g0),mp.mpf(d0); vals={cg:mp.cosh(g0),sg:mp.sinh(g0),cd:mp.cosh(d0),sd:mp.sinh(d0),f:1/mp.sqrt(1+3*mp.cosh(d0)**2),be:mp.mpf(b0)}
    num=lambda e,r0=None: mp.mpf(sp.N(e.subs({**{a:sp.Float(str(b),60) for a,b in vals.items()},**({r:sp.Float(str(r0),60)} if r0 else {})}),55))
    Qn,qn,pn=[num(limit0(v)) for v in ch(Sb,Cb,sd,cd,sg,cg,f)]; ok=ok and abs(num(S/xi,mp.mpf(10)**-20)/abs(mp.mpf(16)/9*mp.sqrt(3)*pn**3*Qn+mp.mpf(4)/3*pn**2*qn**2)-1)<1e-15
report('(3) g, d fixed: W^2 at the horizon = |I4| (three parameter sets)',ok)
# ------------------------------------------------------------------ (4) these are all limits m -> 0 with fixed charges and I4 != 0
# charges of the seed: Q = m((1+3sinh(d)^2)cosh(2b)sinh(g)cosh(g)+f sinh(2b)cosh(2g)), q = sqrt3 m sinh(d)cosh(d)(cosh(2b)cosh(g)-f sinh(2b)sinh(g)), p = sqrt3 m sinh(2b) cosh(d)^2 f ;  (b,g) -> (-b,-g) changes the signs of Q and p only
def charge(sd,cd,sg,cg,t,f): return (1+3*sd**2)*sg*cg+f*t*(cg**2+sg**2), sp.sqrt(3)*sd*cd*(cg-f*t*sg), sp.sqrt(3)*t*cd**2*f       # divided by m cosh(2b), t = tanh(2b)
c1,s1,ff,s2,ta,ep,B2=sp.symbols('c1 s1 ff s2 tau eps B2',positive=True)
Q1,q1,p1=charge(s1,c1,sg,cg,1,ff); e=sp.expand(I4(Q1,q1,p1)-sp.Rational(4,3)*p1**2*c1**2*(sg+(1-2*ff**2)/ff*cg)**2)
e=sp.simplify(sp.expand(sp.expand(e.subs(s1,sp.sqrt(c1**2-1))).subs(cg,sp.sqrt(1+sg**2))).subs(ff,1/sp.sqrt(1+3*c1**2)))
report('(4) g bounded: I4 = (4/3) (m cosh 2b)^2 p^2 cosh(d)^2 (sinh(g)+((1-2f^2)/f)cosh(g))^2 in the limit; positive, because (1-2f^2)/f >= 1 for 0 < f <= 1/2',e==0 and sp.simplify((1-2*ff**2)/ff-1-(1-2*ff)*(1+ff)/ff)==0)
# |g| -> infinity (b > 0): finite q gives sinh(d) = O(e^-|g|), finite Q gives g < 0 and 1-tanh(2b) = O(e^-2|g|):   sinh(d) = s2 eps, tanh(2b) = 1 - tau eps^2, eps = e^g
sd1=s2*ep; cd1=sp.sqrt(1+sd1**2); Q1,q1,p1=charge(sd1,cd1,(ep-1/ep)/2,(ep+1/ep)/2,1-ta*ep**2,1/sp.sqrt(4+3*sd1**2)); lim=sp.limit(sp.series(sp.expand(Q1),ep,0,1).removeO(),ep,0); L=[sp.limit(v,ep,0) for v in (q1,p1)]
report('(4) |g| -> infinity: I4/(m cosh 2b)^4 -> -tau/2 <= 0, and = 0 only for m e^|g| -> 0',sp.simplify(I4(lim,L[0],L[1])+ta/2)==0)
# area of the horizon in the 4D metric = 4 pi |a omega(r+)|, r+ = m(1+w), w^2 = 1-j^2  (at D = 0: g_xx g_phiphi = -D2 omega^2/(1-x^2), D2 = -a^2(1-x^2))
w=sp.Symbol('w',nonnegative=True); rp=mm*(1+w)
o1,o2=omega_parts(rp,mm,j*mm,Sb,Cb,cd,f); ar=limit0((cg*o1-sg*o2)/(j*mm)); Qn,qn,pn=[limit0(v) for v in ch(Sb,Cb,sd,cd,sg,cg,f)]
e=sp.expand(sp.expand(ar**2-I4(Qn,qn,pn)).subs(sd,sp.sqrt(cd**2-1))); e=sp.simplify(sp.expand(e.subs(cg,sp.sqrt(1+sg**2))).subs(f,1/sp.sqrt(1+3*cd**2)))
report('(4) area of the horizon -> 4 pi sqrt(I4) for g bounded',e==0)
o1,o2=omega_parts(rp,mm,j*mm,Sb,Cb,Cd,f1); ar=limit0(upto((Cg*o1-Sg*o2)/(j*mm),0)); report('(4) area of the horizon -> 4 pi sqrt(|I4| (1-j^2)) for |g| -> infinity, m e^|g| -> 1/gamma; it tends to 0 for I4 -> 0',sp.simplify(ar**2-I0*w**2)==0)
import random
rnd=random.Random(3); ok=True
for _ in range(2000):
    b,d,g=[mp.mpf(rnd.uniform(-4,4)) for _ in range(3)]; Q,q,p=charge(mp.sinh(d),mp.cosh(d),mp.sinh(g),mp.cosh(g),mp.tanh(2*b),1/mp.sqrt(1+3*mp.cosh(d)**2)); q,p=[mp.mpf(str(sp.N(v,50))) for v in (q,p)]; ok=ok and abs(q)>=mp.sqrt(3)/2*abs(mp.sinh(d))*abs(p)*(1-mp.mpf(10)**-14)
report('(4) |q| >= (sqrt3/2) |sinh d| |p|  (2000 random parameter values)',bool(ok))
print('ALL OK' if not bad else 'FAILED: %d'%len(bad)); sys.exit(1 if bad else 0)
