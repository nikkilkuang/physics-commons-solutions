"""The deformed solutions are not CCLP (solution.md, Sec. 7.3): the scalar I=F_{mn}F^{mn} (l=1; fixed by the metric: R_5=I/3-20).
 (i)  a=b, g=g_NH+eps rho^{m+1}P_k on a resonance c(m,k;a)=0:  I = -3(1+5a)/(1-a) + eps alpha rho^m P_k + ...,   alpha(a,m,K) symbolic, K=k(k+1)
 (ii) alpha is not zero at any resonance with m>=1, k>=1, 0<a<1, a k^2<m^2;  m=1,K=0 (W=-s rho/2, CCLP) gives dI/drho=18(1+8a)s/(1-a)^2
 (iii) near-horizon geometry, a!=b:  I is not constant on the horizon.                                            Exact/symbolic."""
from sympy.polys.fields import field; from sympy import QQ, factor, symbols
import sympy as sp
F_,a,m,K=field('a,m,K',QQ); ND=12; q=lambda x,y=1:F_(QQ(x,y))
class T:                                          # Laurent series in d=1-eta: sum c[i] d^i, exact for i<=N
    __slots__=('c','N')
    def __init__(s,c,N=ND): s.c={i:v for i,v in c.items() if v!=0 and i<=N}; s.N=N
    def lo(s): return min(s.c) if s.c else 0
    def __add__(s,o): N=min(s.N,o.N); c=dict(s.c); 
    def __add__(s,o):
        o=o if isinstance(o,T) else T({0:F_(o)}); c=dict(s.c)
        for i,v in o.c.items(): c[i]=c.get(i,F_(0))+v
        return T(c,min(s.N,o.N))
    __radd__=__add__
    def __neg__(s): return T({i:-v for i,v in s.c.items()},s.N)
    def __sub__(s,o): return s+(-o if isinstance(o,T) else T({0:-F_(o)}))
    def __mul__(s,o):
        if not isinstance(o,T): return T({i:v*o for i,v in s.c.items()},s.N)
        N=min(s.N+o.lo(),o.N+s.lo()); c={}
        for i,v in s.c.items():
            for j,w in o.c.items():
                if i+j<=N: c[i+j]=c.get(i+j,F_(0))+v*w
        return T(c,N)
    __rmul__=__mul__
    def e(s): return T({i-1:-v*i for i,v in s.c.items() if i},s.N-1)      # d/d eta=-d/dd
    def inv(s):
        l=s.lo(); a0=s.c[l]; M=s.N-l; r=[1/a0]
        for n in range(1,M+1): r.append(-sum((s.c.get(l+j,F_(0))*r[n-j] for j in range(1,n+1)),F_(0))/a0)
        return T({i-l:v for i,v in enumerate(r)},M-l)
    def integ(s): assert s.c.get(-1,0)==0; return T({i+1:-v/(i+1) for i,v in s.c.items()},s.N+1)     # int d eta, zero at eta=1
class D:                                          # rho^p (A+eps rho^m B)
    __slots__=('p','A','B')
    def __init__(s,p,A,B): s.p=p; s.A=A; s.B=B
    def __add__(s,o): 
        if not isinstance(o,D): o=D(s.p,T({0:F_(o)}),T({}))
        if not s.A.c and not s.B.c: return o
        if not o.A.c and not o.B.c: return s
        assert s.p==o.p,(s.p,o.p); return D(s.p,s.A+o.A,s.B+o.B)
    def __neg__(s): return D(s.p,-s.A,-s.B)
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,D): return D(s.p,s.A*o,s.B*o)
        return D(s.p+o.p,s.A*o.A,s.A*o.B+s.B*o.A)
    __rmul__=__mul__
    def inv(s): i=s.A.inv(); return D(-s.p,i,-(i*i*s.B))
    def r(s): return D(s.p-1,s.A*F_(s.p),s.B*(m+s.p))       # d/d rho at fixed eta
    def e(s): return D(s.p,s.A.e(),s.B.e())
eta=T({0:F_(1),1:F_(-1)}); Z=T({}); one=T({0:F_(1)}); et=D(0,eta,Z)
P={0:F_(1)}; 
for j in range(ND): P[j+1]=P[j]*(j*(j+1)-K)/(2*(j+1)**2)                 # Legendre: P_k=sum c_j d^j, c_{j+1}=c_j (j(j+1)-K)/(2 (j+1)^2)
P=T(P); G=(one-eta*eta)*a; G2=G.e().e(); G0=D(0,G,Z); W=lambda f:D(0,Z,f)
hrr=D(1,one,-(P*(m*m+m))); hre=D(0,Z,-(G*P.e()*m)); hee=D(-1,G,-(G*G*P.e().e()))
g11=hrr; g12=et*hrr+D(1,one,Z)*hre; g22=et*et*hrr+et*D(1,one,Z)*hre*F_(2)+D(2,one,Z)*hee; Gm=[[g11,g12],[g12,g22]]
ri=D(-1,one,Z); d1=lambda f:f.r()-ri*et*f.e(); d2=lambda f:ri*f.e(); d=(d1,d2)
Pi=[(d1(Gm[i][0])+d2(Gm[i][1]))*q(-1,2) for i in (0,1)]; R=(d1(Pi[0])+d2(Pi[1]))*F_(2); M=[[d[j](Pi[i]) for i in (0,1)] for j in (0,1)]; dR=[d1(R),d2(R)]
fl=[Gm[i][0]*dR[0]+Gm[i][1]*dR[1] for i in (0,1)]; lam=(d1(fl[0])+d2(fl[1]))*q(1,2)-(M[0][0]*M[1][1]-M[0][1]*M[1][0])*q(8,3); tr=R*R*q(1,4)+lam
A1=dR[1]*M[0][0]-dR[0]*M[1][0]-d2(tr); A2=dR[1]*M[0][1]-dR[0]*M[1][1]+d1(tr); L1=Gm[1][1]*A1-Gm[0][1]*A2; L2=Gm[0][0]*A2-Gm[0][1]*A1
Lt=D(1,one,Z)*(L1+et*L2); Le=D(1,one,Z)*L2; Lam=D(-1,Le.A.integ(),Le.B.integ()); assert Lt.p==-1 and not (Lt.A+Lam.A).c; clos=(Lt.B-Lam.B*(m-1))
det=g11*g22-g12*g12; di=det.inv(); GU=[[g22*di,-(g12*di)],[-(g12*di),g11*di]]
Ri=R.inv(); c0=R*q(1,8)+lam*Ri*q(1,2); LR=Lam*Ri*q(1,2)
# B_i^j = -(1/6) d^j P_i + (R/8+lambda1/(2R)) delta - f*(Lambda-terms); from f d^j omega_i with c=1/48, f=-24/R: d^1om_1 has +Lam GU01, d^1 om_2: -Lam GU00, d^2 om_1: +Lam GU11, d^2 om_2: -Lam GU01
Bm=[[M[0][0]*q(-1,6)+c0-LR*GU[0][1], M[0][1]*q(-1,6)+LR*GU[0][0]],[M[1][0]*q(-1,6)-LR*GU[1][1], M[1][1]*q(-1,6)+c0+LR*GU[0][1]]]     # Bm[j][i]
B2=None
for j in (0,1):
    for l in (0,1):
        for i in (0,1):
            for k in (0,1):
                t=Bm[j][i]*Bm[l][k]*Gm[j][l]*GU[i][k]*F_(2); B2=t if B2 is None else B2+t
f=Ri*F_(-24); fi=R*q(-1,24); df=[d1(f),d2(f)]; df2=Gm[0][0]*df[0]*df[0]+Gm[0][1]*df[0]*df[1]*F_(2)+Gm[1][1]*df[1]*df[1]
F2=(fi*df2*F_(-2)+f*f*B2)*q(3,4); assert F2.p==0 and set(F2.A.c)=={0} and F2.A.c[0]==(15*a+3)/(a-1); print('(i) I on the horizon: -3(1+5a)/(1-a): PASS')
A_,M_,K_,Y_=sp.symbols('a m K Y'); al=F2.B.c.get(0,F_(0)); Yk=M_**2-A_*K_; c=sp.expand(sp.Rational(1,2)*(Yk*(Yk-1)-(1+2*A_)*A_*K_)**2-sp.Rational(2,3)*(1+2*A_)*(Yk-1)**2*M_**2)
divides=lambda x: x==0 or sp.rem(sp.numer(sp.together(x.as_expr())),c,K_)==0
assert all(divides(clos.c.get(i,F_(0))) for i in range(4)),'dLambda closed on the resonance'
assert all(divides(F2.B.c.get(i,F_(0))-al*P.c.get(i,F_(0))) for i in range(4)),'I_m proportional to P_k'
B=2*Y_**2+(4*A_+2*M_-1)*Y_-10*A_*M_**2-8*A_*M_-2*A_-2*M_**2-3*M_
assert sp.simplify(al.as_expr()-9*(Yk+M_)*B.subs(Y_,Yk)/(1-A_)**2)==0; print('    alpha = 9 (Y+m) [2Y^2+(4a+2m-1)Y-10am^2-8am-2a-2m^2-3m]/(1-a)^2 , Y=m^2-aK : PASS')
assert al.as_expr().subs({A_:sp.Rational(1,6),M_:1,K_:6})==-108; assert sp.simplify(al.as_expr().subs({M_:1,K_:0})*sp.Rational(-1,2)-18*(1+8*A_)/(1-A_)**2)==0; print('    alpha(1/6;1,2)=-108;  CCLP: dI/drho=18(1+8a)s/(1-a)^2 : PASS')
# (ii) Y+m>0 because a k^2<m^2 gives a k(k+1)<m^2+m.  Common zeros of c and the bracket:
cY=sp.expand(c.subs(K_,(M_**2-Y_)/A_)); r=sp.factor_list(sp.resultant(sp.numer(sp.together(cY)),B,Y_)); fac=[f for f,e in r[1]]; q4=[f for f in fac if sp.degree(f,M_)==4][0]
rest=[f for f in fac if f!=q4]; assert all(sp.simplify(f/g).is_number for f,g in zip(sorted(rest,key=str),sorted([A_-1,M_,M_+1],key=str))),rest
q4=q4*sp.sign(-q4.subs({A_:sp.Rational(1,2),M_:3})); p1=sp.Poly(q4.subs(M_,1),A_); assert all(x>0 for x in p1.all_coeffs())
# m>=3: with 0<a<1, a^3<a^2:  q4 <= a^2 u2(m)+a u1(m)+u0(m), and u_i(3+t) has only negative coefficients
co=sp.Poly(q4,A_).all_coeffs()[::-1]; t=sp.symbols('t'); assert all(x>0 for x in sp.Poly(co[3],M_).all_coeffs())
for u in (co[2]+co[3],co[1],co[0]): assert all(x<0 for x in sp.Poly(sp.expand(u.subs(M_,3+t)),t).all_coeffs())
p2=sp.Poly(q4.subs(M_,2),A_); roots=[z for z in p2.real_roots() if 0<z.evalf(30)<1]; assert len(roots)==1; z=roots[0].evalf(50)
Ys=[y for y in sp.Poly(B.subs({A_:z,M_:2}),Y_).nroots(n=50)]; res=[(abs(cY.subs({A_:z,M_:2,Y_:y}).evalf(50)),(4-y)/z) for y in Ys]; res.sort(key=lambda x:x[0]); Kc=res[0][1]; assert res[0][0]<1e-40 and res[1][0]>1e-3
print('(ii) alpha=0 and c=0 together: impossible for m=1 and m>=3; for m=2 only a=%s with k(k+1)=%s'%(sp.N(z,12),sp.N(Kc,12))); assert abs(Kc-round(Kc))>0.01 or Kc<0
print('    not of the form k(k+1): PASS')
# (iii) a!=b near-horizon geometry, coefficients in Q(a,b,eta)
F3,a3,b3,e3=field('a,b,eta',QQ); g_=(1-e3**2)*((1+e3)*a3+(1-e3)*b3)/2
class H:
    __slots__=('p','A')
    def __init__(s,p,A): s.p=p; s.A=A
    def __add__(s,o): assert s.p==o.p or s.A==0 or o.A==0; return H(o.p if s.A==0 else s.p,s.A+o.A)
    def __neg__(s): return H(s.p,-s.A)
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o): return H(s.p+o.p,s.A*o.A) if isinstance(o,H) else H(s.p,s.A*F3(QQ(o.numerator,o.denominator) if hasattr(o,'numerator') else o))
    __rmul__=__mul__
def fields(Gm):
    d1=lambda f:H(f.p-1,f.A*f.p-e3*f.A.diff(e3)); d2=lambda f:H(f.p-1,f.A.diff(e3)); h=QQ(1,2); eta=H(0,e3)
    P=[(d1(Gm[i][0])+d2(Gm[i][1]))*(-h) for i in (0,1)]; R=(d1(P[0])+d2(P[1]))*QQ(2); M=[[d(P[i]) for i in (0,1)] for d in (d1,d2)]; dR=[d1(R),d2(R)]
    fl=[Gm[i][0]*dR[0]+Gm[i][1]*dR[1] for i in (0,1)]; lam=(d1(fl[0])+d2(fl[1]))*h-(M[0][0]*M[1][1]-M[0][1]*M[1][0])*QQ(8,3); tr=R*R*QQ(1,4)+lam
    A1=dR[1]*M[0][0]-dR[0]*M[1][0]-d2(tr); A2=dR[1]*M[0][1]-dR[0]*M[1][1]+d1(tr); L1=Gm[1][1]*A1-Gm[0][1]*A2; L2=Gm[0][0]*A2-Gm[0][1]*A1
    Lam=-(H(1,F3(1))*(L1+eta*L2)); assert Lam.p==-1 and Lam.A.diff(e3)==(H(1,F3(1))*L2).A; assert Lam.A.evaluate(e3,1)==0 and Lam.A.evaluate(e3,-1)==0
    det=Gm[0][0]*Gm[1][1]-Gm[0][1]*Gm[0][1]; di=H(-det.p,1/det.A); GU=[[Gm[1][1]*di,-(Gm[0][1]*di)],[-(Gm[0][1]*di),Gm[0][0]*di]]; Ri=H(-R.p,1/R.A); c0=R*QQ(1,8)+lam*Ri*h; LR=Lam*Ri*h; s=QQ(-1,6)
    Bm=[[M[0][0]*s+c0-LR*GU[0][1],M[0][1]*s+LR*GU[0][0]],[M[1][0]*s-LR*GU[1][1],M[1][1]*s+c0+LR*GU[0][1]]]; B2=H(0,F3(0))
    for j in (0,1):
        for l in (0,1):
            for i in (0,1):
                for k in (0,1): B2=B2+Bm[j][i]*Bm[l][k]*Gm[j][l]*GU[i][k]*QQ(2)
    f=Ri*QQ(-24); fi=R*QQ(-1,24); df=[d1(f),d2(f)]; df2=Gm[0][0]*df[0]*df[0]+Gm[0][1]*df[0]*df[1]*QQ(2)+Gm[1][1]*df[1]*df[1]; return (fi*df2*QQ(-2)+f*f*B2)*QQ(3,4)
r1=H(1,F3(1)); I0=fields([[r1,H(1,e3)],[H(1,e3),H(1,e3**2+g_)]]); assert I0.p==0
num=I0.A*(2-a3-b3-3*(a3-b3)*e3)**4/48; assert num.diff(e3).diff(e3)==0; c1=num.diff(e3); c0=num-c1*e3; assert c1==3*(a3-b3)*(a3+b3+1)*(a3-2*b3+1)*(2*a3-b3-1)
v=lambda x,A: sp.factor(sp.together(x.as_expr()).subs(sp.symbols('a'),A)); b_=sp.symbols('b'); print('(iii) I|_H=48(c1 eta+c0)/(2-a-b-3(a-b)eta)^4, c1=3(a-b)(a+b+1)(a-2b+1)(2a-b-1): PASS;  c0 at a=2b-1:',v(c0,2*b_-1),', at a=(1+b)/2:',v(c0,(1+b_)/2))
assert v(c0,2*b_-1)==81*b_**2*(b_-1)**2 and sp.expand(v(c0,(1+b_)/2)-81*((1+b_)/2)**2*((1-b_)/2)**2)==0
print('    so for a!=b I|_H is not constant: PASS')
