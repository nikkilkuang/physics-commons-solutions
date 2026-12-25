"""First-order (Fuchsian) form of the field equation in y=sqrt(nu), nu=1/X_1, regular at the AdS5 end y=0 (solution.md, Sec. 8.1).
 Unknowns: even  W, h=h11, P=Psi, Y=nu B11 ;  odd  w1=y W_nu, o=y h_nu, r=y P_nu, u=y Y_nu ;  A=W_{eta eta}, q=d_eta w1.
 System:   d_y(even)=2(odd) ,  d_y(odd)=(odd)/y+2 R_i ,  R_1..R_4 as in rsys() below (explicit, no negative power of y).
 Checks: (1) for arbitrary W(nu,eta), a!=b:  nu d_nu W_nu=R_1, nu d_nu h_nu=R_2, nu d_nu P_nu=R_3 and E[g]=-nu^3( nu d_nu Y_nu - R_4 ), exact at random jets;
         (2) derivative count: with levels A,q,h:0, o:1, P:2, r:3, Y:4, u:5 and +1 per d_eta, every monomial of R_i has total level <= 2i-2;
         (3) CCLP is W=0, h=y^2+s, o=y, P=r=Y=u=0."""
import random, sys
from toric import *
from check_twisted import pde, background
F3=Fr(1,3); F9=Fr(1,9); H=Fr(1,2)
def rsys(y,s,G,T,A,q,h,o,P,r,Y,u,e):
    """e = derivative with respect to eta. Returns R_1..R_4 and auxiliary functions"""
    k=h.inv(); v=G*(1+G*A).inv(); v2=v*v; q1=e(q); G2=1-T; hk=v*q*h
    zt=y-o+e(hk)                                                   # y*z
    R1=k-(y*y+s).inv()+v*q*q
    R2=2*P+G2-e(e(v))-2*e(v*e(h)*k)+2*F3*(zt*zt*k)-e(e(v2*q*q*h))+2*e(v*h*e(v*q*q)-v2*q*q1*h+v*q*o)
    dl=-1*R2+e(v*e(R1)*h-v2*q*q1*h+v*q*o)                          # nu d_nu z
    t=T-2*P
    X=2*F3*(zt*k*t)-F3*(y*zt*zt*k*k)                               # y*Xi
    xi=2*F3*(dl*k*t)-2*F3*(zt*o*k*k*t)-4*F3*(zt*r*k)-F3*(zt*zt*k*k)-2*F3*(y*zt*dl*k*k)+2*F3*(y*zt*zt*o*k*k*k)      # nu d_nu Xi
    U=-F3*(t*zt*zt*k*k)+2*F9*(y*zt*zt*zt*k*k*k)                    # nu*Upsilon
    Pe=e(e(P)); m=2*e(r)+e(X)
    R3=Y*k*k-xi-U+v*q*m-v2*q*q*Pe
    R1e=e(R1)
    be=v2*q*q1*Y-v*R1e*Y-v*q*u+H*((v*o-v2*h*q1)*m)+H*(h*v*(2*e(R3)+e(xi)))+2*(v2*v*q*q1*h*Pe)-v2*R1e*h*Pe-v2*q*o*Pe-v2*q*h*e(e(r))   # nu d_nu B12
    B22=v2*q*q*Y-v2*q*h*m+(v2+2*(v2*v*q*q*h))*Pe
    R4=-2*e(be)-e(e(B22))
    return (R1,R2,R3,R4),dict(zt=zt,X=X,B22=B22,v=v)
class PL:
    """polynomials in lambda (list of Fractions); used only for the level count"""
    __slots__=('c',)
    def __init__(s,c):
        c=list(c)
        while c and c[-1]==0: c.pop()
        s.c=c
    def __add__(s,o):
        o=o if isinstance(o,PL) else PL([Fr(o)]); n=max(len(s.c),len(o.c)); return PL([(s.c[i] if i<len(s.c) else 0)+(o.c[i] if i<len(o.c) else 0) for i in range(n)])
    __radd__=__add__
    def __mul__(s,o):
        if not isinstance(o,PL): return PL([x*o for x in s.c])
        if not s.c or not o.c: return PL([])
        c=[Fr(0)]*(len(s.c)+len(o.c)-1)
        for i,x in enumerate(s.c):
            for j,z in enumerate(o.c): c[i+j]+=x*z
        return PL(c)
    __rmul__=__mul__
    def __neg__(s): return s*(-1)
    def __eq__(s,o): return (s+(-o if isinstance(o,PL) else -Fr(o))).c==[]
    def __rtruediv__(s,o): assert len(s.c)==1; return PL([Fr(o)/s.c[0]])
    def __truediv__(s,o): assert len(o.c)==1; return s*(1/o.c[0])
if __name__=='__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 5); n=lambda f:f.d(0); e=lambda f:f.d(1)
    eq=lambda x,z: len((x-z).c)==0 or all(c==0 for c in (x-z).c.values())
    for tr in range(4):
        a,b,s=Fr(random.randint(10,80),97),Fr(random.randint(10,80),97),Fr(random.randint(20,200),97); y0=Fr(random.randint(60,120),97); n0=y0*y0; e0=Fr(random.randint(-60,60),97); N=8
        W=S(N+2,{(i,d-i):Fr(random.randint(-9,9),60) for d in range(2,11) for i in range(d+1)}); nu,eta,A0,G=background(N+2,a,b,s,n0,e0)
        y=S(N+2,{(0,0):y0}); 
        for _ in range(5): y=(y+nu*y.inv())*H                         # Newton iteration for sqrt(nu)
        assert eq(y*y,nu)
        hs=[[A0+n(n(W)),n(e(W))],[n(e(W)),G.inv()+e(e(W))]]; lhs,x=pde(N,hs,G,n0,a,b); di=(hs[0][0]*hs[1][1]-hs[0][1]*hs[0][1]).inv(); ni=nu.inv()
        h=x['h11']; P=x['Psi']; h12=-1*(hs[0][1]*di)*ni; T=1-e(e(G))
        # Y=nu B11 with B11 from its definition (check_twisted.py)
        z=x['z']; Z=x['Z']; k=h.inv(); Xi=-2*F3*(Z*z*k)+4*F9*(nu*z*z*z*k*k)+2*F3*(T*z*k)-F3*(nu*z*z*k*k); Up=F3*(Z*z*z*k*k)-2*F9*(nu*z*z*z*z*k*k*k)-F3*(T*z*z*k*k)+2*F9*(nu*z*z*z*k*k*k)
        m11=n(n(P))+n(Xi)+Up; m12=2*n(e(P))+e(Xi); Y=nu*(h*h*m11+h*h12*m12+h12*h12*e(e(P)))
        R,aux=rsys(y,s,G,T,e(e(W)),y*n(e(W)),h,y*n(h),P,y*n(P),Y,y*n(Y),e)
        assert eq(nu*n(n(W)),R[0]) and eq(nu*n(n(h)),R[1]) and eq(nu*n(n(P)),R[2]) and eq(aux['X'],y*Xi)
        assert (nu*n(n(Y))-R[3]).v()==lhs.v(), 'R4'                    # lhs = -E/nu^3 by check_twisted.py
    print('(1) the first-order system is equivalent to E[g]=0: exact at 4 random jets (a!=b): PASS')
    for tr in range(3):
        a,b,s,y0,e0=[Fr(random.randint(10,80),97) for _ in range(5)]; N=12; eta=S(N,{(0,0):PL([e0]),(0,1):PL([Fr(1)])}); one=PL([Fr(1)])
        G=(1-eta*eta)*((1+eta)*a+(1-eta)*b)*H; e=lambda f:f.d(1); T=1-e(e(G)); y=S(N,{(0,0):PL([y0])})
        V=lambda l:S(N,{(0,m):PL([Fr(0)]*(l+m)+[Fr(random.randint(1,30),29*(m+1))]) for m in range(N+1)})
        R,_=rsys(y,s,G,T,V(0),V(0),V(0),V(1),V(2),V(3),V(4),V(5),e); dg=[len(R[i].v().c)-1 for i in range(4)]; assert dg==[0,2,4,6],dg
    print('(2) total level of R_1..R_4 at most',dg,': PASS')
    for tr in range(2):
        a,b,s,y0,e0=[Fr(random.randint(10,80),97) for _ in range(5)]; N=10; eta=S(N,{(0,0):e0,(0,1):Fr(1)}); G=(1-eta*eta)*((1+eta)*a+(1-eta)*b)*H; e=lambda f:f.d(1); T=1-e(e(G)); c=lambda x:S(N,{(0,0):Fr(x)})
        R,_=rsys(c(y0),s,G,T,c(0),c(0),c(y0*y0+s),c(y0),c(0),c(0),c(0),c(0),e); assert all(all(x==0 for x in f.c.values()) for f in R)
    print('(3) CCLP: R_1=..=R_4=0 at W=0, h=y^2+s, o=y, P=r=Y=u=0: PASS')
