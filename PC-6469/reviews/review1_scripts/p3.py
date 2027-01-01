# Prop. 3 ingredients: (i) S-chart monotonicity A*B/r in y; (ii) at T=0 C_J>0 (dT/dS|_J>0) ; (iii) T changes sign once along fixed J ; (iv) S->0 as r->0 with T>=0, E bounded
import numpy as np, sympy as sp
r,a,b=sp.symbols('r a b',positive=True); P=sp.pi
Xa,Xb=1-a**2,1-b**2; m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2)
J1=P*a*m/(2*Xa**2*Xb); J2=P*b*m/(2*Xa*Xb**2); S=P**2*(r**2+a**2)*(r**2+b**2)/(2*r*Xa*Xb); T=r*(1+r**2)/(2*P)*(1/(r**2+a**2)+1/(r**2+b**2))-1/(2*P*r)
v=(r,a,b); G=lambda f:[sp.diff(f,t) for t in v]
fJ=sp.lambdify(v,[J1,J2,S,T],'numpy'); fG=sp.lambdify(v,[G(J1),G(J2),G(S),G(T)],'numpy')
rng=np.random.default_rng(0); worst=9; detmin=9; n=0
for _ in range(20000):
    A,B=1-10**rng.uniform(-6,0),1-10**rng.uniform(-6,0)
    if A<=0 or B<=0: continue
    # extremal radius: y^2(1+2y+a^2+b^2)=a^2b^2
    ys=np.roots([2,1+A*A+B*B,0,-A*A*B*B]); y=[z.real for z in ys if abs(z.imag)<1e-9 and z.real>0][0]; R=np.sqrt(y)
    g=np.array(fG(R,A,B),float); M=g[:3]        # d(J1,J2,S)
    # direction with dJ1=dJ2=0
    k=np.cross(g[0],g[1]); dS=g[2]@k; dT=g[3]@k; val=dT/dS*(np.array(fJ(R,A,B))[2])   # S dT/dS|_J
    worst=min(worst,val); n+=1
print('extremal holes tested %d: min S dT/dS|_J = %.3e (must be >0)'%(n,worst))
# (iii) sign changes of T along fixed J1,J2, scanning S (use closed chart)
def chart(S,j1,j2):
    k1=(2*np.pi*j1/S)**2; k2=(2*np.pi*j2/S)**2; lo,hi=-40.,40.
    f=lambda L:(lambda y:(((y-1)+np.sqrt((y-1)**2+4*y*(1+k1)))/2,((y-1)+np.sqrt((y-1)**2+4*y*(1+k2)))/2))(np.exp(2*L))
    for _ in range(80):
        mid=(lo+hi)/2; A,B=f(mid)
        if A*B/np.exp(mid)>2*S/np.pi**2: hi=mid
        else: lo=mid
    y=np.exp(2*lo); A,B=f(lo); x1=(1+y)/(1+A); x2=(1+y)/(1+B); return np.sqrt(y),np.sqrt(max(1-x1,0)),np.sqrt(max(1-x2,0))
mx=0
for _ in range(300):
    j1,j2=10**rng.uniform(-4,4,2); Ts=[]
    for L in np.linspace(-8,10,160):
        S0=np.exp(L)*(j1*j2)**.5
        R,A,B=chart(S0,j1,j2)
        if A<1 and B<1: Ts.append(fJ(R,A,B)[3])
    s=np.sign(Ts); mx=max(mx,(np.diff(s)!=0).sum())
print('max number of sign changes of T along fixed (J1,J2):',mx)
y,k=sp.symbols('y k',positive=True); A=((y-1)+sp.sqrt((y-1)**2+4*y*(1+k)))/2
print('dlnA/dlny - (A+1)/(2A-y+1) =',sp.simplify(y*sp.diff(A,y)/A-(A+1)/(2*A-y+1)),' ; >1/2 iff y+1>0, so dln(AB/r)/dln y>1/2: (S,J1,J2)<->(r,a,b) is a global chart')
