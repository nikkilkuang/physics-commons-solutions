"""T1: Sec 1.1/1.2 formulas numerically with 40 digits, dlnS/dlnr>0 at fixed J/S, Prop. 3 by phase-agnostic maximisation"""
import numpy as np, mpmath as mp, time
from mykerr import *; from fastmax import smax
mp.mp.dps=40
def ch(r,a,b):
    X,Y=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); P=mp.pi
    return P*m*(2*X+2*Y-X*Y)/(4*X*X*Y*Y),P*a*m/(2*X*X*Y),P*b*m/(2*X*Y*Y),P**2*(r*r+a*a)*(r*r+b*b)/(2*r*X*Y)
rng=np.random.default_rng(0); w1=w2=0
for _ in range(200):
    r,a,b=[mp.mpf(float(z)) for z in (10**rng.uniform(-2,2),rng.uniform(.001,.999),rng.uniform(.001,.999))]
    T=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))/(2*mp.pi)-1/(2*mp.pi*r); O1=a*(1+r*r)/(r*r+a*a); O2=b*(1+r*r)/(r*r+b*b)
    for i in range(3):
        D=[mp.diff(lambda x:ch(*[x if j==i else (r,a,b)[j] for j in range(3)])[k],(r,a,b)[i]) for k in range(4)]; w1=max(w1,abs(D[0]-T*D[3]-O1*D[1]-O2*D[2])/abs(D[0]))
    c=ch(r,a,b); X,Y=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); w2=max(w2,abs(c[0]-c[1]-c[2]-mp.pi*m*(3+a+b-a*b)/(4*X*Y*(1+a)*(1+b)))/c[0])
print('first law max rel residual %.1e ; closed form of E-J1-J2 %.1e'%(w1,w2))
for a in (mp.mpf('.2'),mp.mpf('.7')):
    c=ch(mp.sqrt(a),a,mp.mpf(0)); print('rank2 a=%s: J1,E-J1,S residuals'%a,[mp.nstr(z,3) for z in (c[1]-mp.pi*a*a/(4*(1-a)**2),c[0]-c[1]-mp.pi*a*(3+a)/(8*(1-a)),c[3]-mp.pi**2*a**1.5/(2*(1-a)))])
    c=ch(mp.sqrt(a),a,a); print('rank4 a=%s: J,E-2J,S residuals'%a,[mp.nstr(z,3) for z in (c[1]-mp.pi*a*a/(4*(1-a)**3),c[0]-2*c[1]-mp.pi*a*(3-a)/(8*(1-a)**2),c[3]-mp.pi**2*a**1.5/(2*(1-a)**2))])
n=2000000; R=10**rng.uniform(-5,5,n); A=1-10**rng.uniform(-8,0,n); B=1-10**rng.uniform(-8,0,n); A[:n//4]=10**rng.uniform(-8,0,n//4)*.9999; B[:n//8]=10**rng.uniform(-8,0,n//8)*.9999
y=R*R; f=(1-y)/(1+y); da=A*f*(1-A*A)/(1+A*A); db=B*f*(1-B*B)/(1+B*B)
gA=(2*y+2*A*da)/(y+A*A)+2*A*da/(1-A*A); gB=(2*y+2*B*db)/(y+B*B)+2*B*db/(1-B*B)
print('min dlnS/dlnr at fixed J_i/S = %.6f ; min dlnA/dlnr=%.4f (A=(r^2+a^2)/Xi_a)'%((gA+gB-1).min(),gA.min()))
t=time.time(); rows=[]; phs={}
for i in range(60):
    d=10**rng.uniform(-2,2); j1=10**rng.uniform(-3,3) ; j2=0. if i%5==0 else 10**rng.uniform(-3,3); s,ph=sstar(d,j1,j2); sm,arg=smax(d,j1,j2,n=61,rounds=14); rows.append(sm/s-1); phs[ph]=phs.get(ph,0)+1
    if i<8: print('  d=%.4g J1=%.4g J2=%.4g phase %s S*=%.8g  direct/S*-1=%.2e at a,b=(%.4f,%.4f)'%(d,j1,j2,ph,s,sm/s-1,*arg))
print('direct maximisation over all holes (both signs of a,b) vs phases, 60 charges %s: max(direct/S*-1)=%.2e  min=%.2e (%.0fs)'%(phs,max(rows),min(rows),time.time()-t))
