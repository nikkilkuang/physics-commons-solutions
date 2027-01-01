"""CHECK 4.  The explicit family (section 4 of solution.md) satisfies the covariant equations (1.4)-(1.6): SYMBOLIC identity in x and
in the parameters Gp,Gm,E.  Every quantity is N/(G^k E^m x^i y^j) with N a polynomial in (x,Gp,Gm,E); an equation holds iff N=0.
Coordinates (x,phi1,phi2), y=1-x, g2=Gp*Gm, E=e^2, C=1, xi=1:
  gam = Gam dx^2/(xy) + lam_ij dphi^i dphi^j,  A = sqrt((g2-E^2)/E) * ahat_i dphi^i   (so A_i A_j=(g2-E^2)/E ahat_i ahat_j)."""
from sympy.polys.rings import ring
from sympy import QQ
import time, sys
t0=time.time()
R,x,Gp,Gm,E=ring('x,Gp,Gm,E',QQ); y=1-x; g2=Gp*Gm
# Gam=G/E with G polynomial
G=E*(Gp*x**2+Gm*y**2)+(4*g2-2*E**2)*x*y
P=[R(1)]
def pw(b,k,cache={}):
    key=(id(b),k)
    if key not in cache: cache[key]=b**k
    return cache[key]
class F:
    """N / (G^k E^m x^i y^j)"""
    def __init__(s,N,k=0,m=0,i=0,j=0): s.N=R(N); s.e=(k,m,i,j)
    def lift(s,e):
        d=[a-b for a,b in zip(e,s.e)]; return s.N*pw(G,d[0])*pw(E,d[1])*pw(x,d[2])*pw(y,d[3])
    def __add__(s,o):
        o=o if isinstance(o,F) else F(o); e=tuple(max(a,b) for a,b in zip(s.e,o.e)); return F(s.lift(e)+o.lift(e),*e)
    __radd__=__add__
    def __neg__(s): return F(-s.N,*s.e)
    def __sub__(s,o): return s+(-(o if isinstance(o,F) else F(o)))
    def __mul__(s,o):
        o=o if isinstance(o,F) else F(o); return F(s.N*o.N,*[a+b for a,b in zip(s.e,o.e)])
    __rmul__=__mul__
    def d(s):
        k,m,i,j=s.e
        return F(s.N.diff(x)*G*x*y-k*s.N*G.diff(x)*x*y-i*s.N*G*y+j*s.N*G*x, k+1,m,i+1,j+1)
    def zero(s): return s.N==0
half=QQ(1,2)
Gam=F(G,0,1); iG=F(E,1); xy=F(x*y); ixy=F(1,0,0,1,1)
P1=Gp**3*x**3+3*E*Gp**2*x**2*y+3*Gp*(3*g2-2*E**2)*x*y**2+E**3*y**3
P2=Gm**3*y**3+3*E*Gm**2*y**2*x+3*Gm*(3*g2-2*E**2)*y*x**2+E**3*x**3
n12=12*x*y*(g2-E**2)*(Gp*x**2+Gm*y**2-E*x*y)
if len(sys.argv)>1 and sys.argv[1]=='control': n12=n12+E**3*x**2*y**2      # negative control
i2=iG*iG
lam=[[4*y*P1*i2,n12*i2],[n12*i2,4*x*P2*i2]]
ah=[2*y*(2*Gp*x-E*y)*iG,2*x*(2*Gm*y-E*x)*iG]
detl=lam[0][0]*lam[1][1]-lam[0][1]*lam[0][1]
FE,ID,OR=[],[],[]; v=(detl-16*E**3*x*y*iG).zero(); FE.append(v); print('det lam = 16 E^3 xy/Gam          :',v)
idet=Gam*F(QQ(1,16),0,3,1,1)               # 1/det lam
li=[[lam[1][1]*idet,-lam[0][1]*idet],[-lam[0][1]*idet,lam[0][0]*idet]]
sg=F(g2-E**2,0,1)
r=range(2)
up=[li[i][0]*ah[0]+li[i][1]*ah[1] for i in r]
u=sg*(up[0]*ah[0]+up[1]*ah[1])
# u at the axes: u=(g2-E^2)/E^2 at x=0,1
def at(f,x0):
    # cancel the powers of x or y, then evaluate
    k,m,i,j=f.e; N=f.N
    b,p=(x,i) if x0==0 else (y,j)
    for _ in range(p): N,rem=N.div([b]) if False else divmod(N,b); assert rem==0
    den=pw(G,k)*pw(E,m)*(pw(y,j) if x0==0 else pw(x,i))
    return N.subs(x,x0) if False else N.compose(x,R(x0)), den.compose(x,R(x0))
for x0 in (0,1):
    N,D=at(u,x0); v=N*E**2==(g2-E**2)*D; ID.append(v); print('u(x=%d) = (Gp Gm-E^2)/E^2          :'%x0,v)
lap=lambda f: (xy*iG*f.d()).d()              # sqrt(det gam)=4E^{3/2} is constant
v=(lap(Gam)+2-2*E*iG*(1+2*u)).zero(); FE.append(v); print('Gamma equation                   :',v)
# *A: A^i i_{d_i} vol, vol=4E^{3/2}dx^dphi1^dphi2, (2e/Gam)*4E^{3/2}=8E^2/Gam
for s in (1,-1): v=(ah[0].d()-s*8*E**2*iG*up[1]).zero() and (ah[1].d()+s*8*E**2*iG*up[0]).zero(); (FE if s==1 else OR).append(v); print('Maxwell dA=(2e/Gam)*A, orientation %+d:'%s,v)
dl=[[lam[i][j].d() for j in r] for i in r]
L=[[li[i][0]*dl[0][j]+li[i][1]*dl[1][j] for j in r] for i in r]        # lam^-1 lam_x
M=[[xy*iG*L[i][j] for j in r] for i in r]
Gx=Gam.d(); ok=[]
for i in r:
    for j in r:
        rhs=half*xy*i2*Gx*L[i][j]-6*E*i2*sg*up[i]*ah[j]
        if i==j: rhs=rhs+half*E*i2*(1+8*u)
        ok.append((-half*M[i][j].d()-rhs).zero())
FE+=ok; print('Ricci^i_j equations              :',ok)
# Ric^x_x for N^2dx^2+lam:  -(1/4)N^-2 tr(L^2) - (1/2) N^-1 (N^-1 tr L)_x ,  N^-2=xy/Gam ; N^-1(N^-1 f)_x = N^-2 f_x + (1/2)(N^-2)_x f
trL=L[0][0]+L[1][1]; trL2=L[0][0]*L[0][0]+2*L[0][1]*L[1][0]+L[1][1]*L[1][1]; w=xy*iG; ww=w.d()
Rxx=-QQ(1,4)*w*trL2-half*(w*trL.d()+half*ww*trL)
rxx=iG*(w*Gx.d()+half*ww*Gx)-half*w*i2*Gx*Gx+half*E*i2*(1+8*u)
v=(Rxx-rxx).zero(); FE.append(v); print('Ricci^x_x equation               :',v)
# axis data: lam11=4 y P1/Gam^2 etc.
v=(P1.compose(x,R(1))==Gp**3, P2.compose(x,R(1))==E**3, P2.compose(x,R(0))==Gm**3, P1.compose(x,R(0))==E**3, G.compose(x,R(1))==E*Gp, G.compose(x,R(0))==E*Gm); ID+=v
print('lam11/(4y)=Gp, lam22=4E^3/Gp^2 at x=1; lam22/(4x)=Gm, lam11=4E^3/Gm^2 at x=0; Gam(1)=Gp, Gam(0)=Gm:',*v)
# E^2=GpGm (Gp=a^2,Gm=b^2,E=ab): electric family; compare with eq (inhomS3) of 0907.0410 with beta=1, s1=2b,s2=2a, cos^2 theta=x, phi1<->phi2
S,X,a,b=ring('X,a,b',QQ); Y=1-X
def cp(p): return sum((c*X**m[0]*a**(2*m[1])*b**(2*m[2])*(a*b)**m[3] for m,c in p.terms()),S(0))
s=2*b*Y+2*a*X
v=(cp(G)==a*b*(a*X+b*Y)**2, cp(g2-E**2)==0, s*cp(4*y*P1)*QQ(1,1)*4==(2*a)**3*Y*4*(a*X+b*Y)**4 , s*cp(4*x*P2)*4==(2*b)**3*X*4*(a*X+b*Y)**4); ID+=v
print('E^2=GpGm: Gam=(a x+b y)^2, A=0 :',v[0],v[1],'; metric = (inhomS3) of 0907.0410:',v[2],v[3])
print('time %.1fs'%(time.time()-t0))
ctl=len(sys.argv)>1 and sys.argv[1]=='control'; good=all(ID) and not any(OR) and len(FE)==8 and (not any(FE) if ctl else all(FE))
print(('CONTROL DETECTED: every field equation fails' if ctl else 'ALL OK') if good else 'FAILED'); raise SystemExit(0 if good else 1)
