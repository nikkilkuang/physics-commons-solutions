# non-axisymmetric harmonics, M=1, Lambda=0: all ten components, checked at random rational points with random polynomial radial functions (exact rational arithmetic up to algebraic theta)
import sympy as sp, sys, random, time
from lin import lin_einstein
t0=time.time()
ta,r,th,ph=sp.symbols('tau r theta phi',positive=True)
f=1-2/r; fp=sp.diff(f,r)
X=[ta,r,th,ph]
g=sp.diag(f,1/f,r**2,r**2*sp.sin(th)**2)
l,m=int(sys.argv[1]),int(sys.argv[2])
x=sp.symbols('x')
Pl=(1-x**2)**sp.Rational(m,2)*sp.diff(sp.legendre(l,x),x,m)
Y=sp.sin(th)**m*sp.diff(sp.legendre(l,x),x,m).subs(x,sp.cos(th))*(sp.cos(m*ph)+2*sp.sin(m*ph))
s,c=sp.sin(th),sp.cos(th)
L=l*(l+1)
random.seed(l*10+m)
def rf():
    return sum(sp.Integer(random.randint(-5,5))*r**(-j) for j in range(0,4))+sp.Integer(random.randint(1,4))*r/3
A,B,I,J,G,P,Q=[rf() for _ in range(7)]
if l==1: G=sp.Integer(0);Q=sp.Integer(0)
Yt,Yp=sp.diff(Y,th),sp.diff(Y,ph)
Htt=sp.diff(Y,th,2); Htp=sp.diff(Y,th,ph)-c/s*Yp; Hpp=sp.diff(Y,ph,2)+s*c*Yt
# star dY: (star v)_i = eps_i^j v_j ; eps_{th ph}=s : (star dY)_th = eps_th^ph Y_ph = s/(s^2) Y_ph = Y_ph/s ; (star dY)_ph = eps_ph^th Y_th = -s Y_th
v=[Yp/s, -s*Yt]
Ltt=2*sp.diff(v[0],th); Ltp=sp.diff(v[1],th)+sp.diff(v[0],ph)-2*c/s*v[1]; Lpp=2*(sp.diff(v[1],ph)+s*c*v[0])
def tens(A,B,I,J,G,P,Q,two=2):
    k=sp.zeros(4,4)
    k[0,0]=two*A*Y*f; k[1,1]=B*Y/f
    k[1,2]=k[2,1]=I*Yt+P*v[0]; k[1,3]=k[3,1]=I*Yp+P*v[1]
    k[2,2]=r**2*(J*Y+G*Htt+Q*Ltt); k[3,3]=r**2*(J*Y*s**2+G*Hpp+Q*Lpp); k[2,3]=k[3,2]=r**2*(G*Htp+Q*Ltp)
    return k
k=tens(A,B,I,J,G,P,Q)
_,_,_,_,dE=lin_einstein(g,k,X)
D=lambda e,n=1: sp.diff(e,r,n)
Ap,Bp,Ip,Jp,Gp=[D(u) for u in (A,B,I,J,G)]
App,Jpp,Gpp=D(A,2),D(J,2),D(G,2)
Ett=f*Jpp+(3*f/r+fp/2)*Jp-sp.Rational(L-2,2)/r**2*J-f/r*Bp-(f/r**2+fp/r+sp.Rational(L,2)/r**2)*B+L*(f/r**2*Ip+(f/r+fp/2)*I/r**2-f/2*Gpp-(3*f/(2*r)+fp/4)*Gp)
Err=2*f/r*Ap-L/r**2*A+(f/r+fp/2)*Jp-sp.Rational(L-2,2)/r**2*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*Gp)
Erth=-Ap+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-Jp/2+Gp/2
EO=f*App+(f/r+3*fp/2)*Ap-L/r**2*A-(f/(2*r)+fp/4)*Bp-(f/r**2+fp/r+sp.Rational(L-2,2)/r**2)*B+f/2*Jpp+(f/r+fp/2)*Jp+L*(f/r**2*Ip+fp/r**2*I-f/2*Gpp-(f/r+fp/2)*Gp)
Etf=(-A-B/2+f*Ip+fp*I)/r**2-f/2*Gpp-(f/r+fp/2)*Gp
Ph=P-r**2*D(Q)
Ers=sp.Rational(L-2,2)/r**2*Ph; Etfs=D(f*Ph)/(2*r**2)
exp=tens(Ett/2*sp.Integer(1),Err,Erth,EO,Etf,Ers,Etfs)
bad=0
for i in range(4):
    for j in range(i,4):
        d=dE[i,j]-exp[i,j]
        for trial in range(3):
            pt={r:sp.Rational(random.randint(21,60),10),th:sp.Rational(random.randint(3,28),10),ph:sp.Rational(random.randint(1,60),10)}
            val=sp.N(d.subs(pt),40); ref=sp.N(exp[i,j].subs(pt),20)
            if abs(val)>1e-30: bad+=1; print('BAD',i,j,val,ref)
print('l,m=',l,m,'bad=',bad,'time',time.time()-t0)
