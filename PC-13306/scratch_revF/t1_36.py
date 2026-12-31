# own numerical test of (3.5) -> (3.6) incl. B_ik and S_i with an exterior field that is NOT divergence free
from mpmath import mp, mpf, quad, sin, cos, exp, diff
mp.dps=20
al=mpf(1)/6; th=[mpf('1.0'),mpf('0.7')]; sg=[-1,1]; r=mpf('0.7')
f=[lambda x: mpf('-0.12')+mpf('0.05')*sin(3*x)+mpf('0.03')*x**2, lambda x: mpf('0.11')+mpf('0.04')*cos(4*x+1)-mpf('0.02')*x**3]
f1=[lambda x: mpf('0.15')*cos(3*x)+mpf('0.06')*x, lambda x: -mpf('0.16')*sin(4*x+1)-mpf('0.06')*x**2]
f2=[lambda x: -mpf('0.45')*sin(3*x)+mpf('0.06'), lambda x: -mpf('0.64')*cos(4*x+1)-mpf('0.12')*x]
U1=lambda x,y: sin(x+2*y)+mpf('0.3')*x*y; U2=lambda x,y: cos(2*x-y)+mpf('0.2')*y*y+x
U1x=lambda x,y: cos(x+2*y)+mpf('0.3')*y; U1y=lambda x,y: 2*cos(x+2*y)+mpf('0.3')*x
U2x=lambda x,y: -2*sin(2*x-y)+1; U2y=lambda x,y: sin(2*x-y)+mpf('0.4')*y
K=lambda X,Y:(X*X+Y*Y)**(-al)
KY=lambda X,Y:-2*al*Y*(X*X+Y*Y)**(-1-al)
def I(g,x):   # integral over x' in [-r,r] with singular point x
    pts=[-r,x-mpf('0.1'),x-mpf('0.01'),x-mpf('0.0001'),x,x+mpf('0.0001'),x+mpf('0.01'),x+mpf('0.1'),r]
    return quad(g,pts)
def v(i,x):
    s=0
    for k in range(2):
        s+=sg[k]*th[k]*I(lambda xp:K(x-xp,f[i](x)-f[k](xp))*(f1[k](xp)-f1[i](x)),x)
    return s+U2(x,f[i](x))-f1[i](x)*U1(x,f[i](x))
def rhs(i,x):
    s=0
    for k in range(2):
        d=lambda xp:f[i](x)-f[k](xp)
        A=I(lambda xp:K(x-xp,d(xp))*(f2[k](xp)-f2[i](x)),x)
        B=I(lambda xp:KY(x-xp,d(xp))*(f1[k](xp)-f1[i](x))**2,x)
        bd=lambda xp:K(x-xp,d(xp))*(f1[k](xp)-f1[i](x))
        s+=sg[k]*th[k]*(A-B-(bd(r)-bd(-r)))
    y=f[i](x);p=f1[i](x)
    S=U2x(x,y)+p*(U2y(x,y)-U1x(x,y))-p*p*U1y(x,y)
    return s-f2[i](x)*U1(x,y)+S
for i in range(2):
    for x in (mpf('0.13'),mpf('-0.21')):
        h=mpf('0.002')
        D=(-v(i,x+2*h)+8*v(i,x+h)-8*v(i,x-h)+v(i,x-2*h))/(12*h)
        R=rhs(i,x)
        print(i+1,x,mp.nstr(D,12),mp.nstr(R,12),mp.nstr(D-R,3))
