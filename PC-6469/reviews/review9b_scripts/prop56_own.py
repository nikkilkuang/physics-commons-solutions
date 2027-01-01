"""Own checks for Props. 5, 6 (Kerr-AdS5 background, Hawking-Hunter-Taylor metric, own code)."""
import sympy as sp, numpy as np, sys
x,x0,a,b,O,r,th,t,p,q=sp.symbols('x x0 a b O r th t p q',real=True)
Xa,Xb=1-a**2,1-b**2; m2=(x0+a**2)*(x0+b**2)*(1+x0)/x0     # 2m
# plane theta=pi/2, BL frame rotating with -a at infinity: phi_nonrot=phi+a t
Del=(x+a**2)*(x+b**2)*(1+x)/x-m2; rho2=x+b**2
def g(u,v):
    e1=lambda w:w[0]-a/Xa*w[1]; e2=lambda w:a*w[0]-(x+a**2)/Xa*w[1]
    return -Del/rho2*e1(u)*e1(v)+(Xb/rho2+(1+x)*b**2/(x*rho2))*e2(u)*e2(v)
K=(1,O-a); F=(0,1)
det=sp.simplify(g(K,F)**2-g(K,K)*g(F,F)); K2=sp.simplify(-g(K,K))
qq=x+1+a**2+x0-b**2*(x0+a**2)*(1+x0)/(x0*(x+b**2))
print('det h:',sp.simplify(det-(x-x0)*qq/Xa**2),' |K|^2:',sp.simplify(K2-(1+(1-O**2)*(x+a**2)/Xa-m2*(1-a*O)**2/(Xa**2*(x+b**2)))))
print('q(x0)>0 <=> T>0:',sp.factor(sp.simplify(qq.subs(x,x0)*x0*(x0+b**2)-(x0**2*(1+2*x0+a**2+b**2)-a**2*b**2))))
# frame dragging in the non-rotating frame
tt=(1,-a); gtp=g(tt,F); gpp=g(F,F); wd=sp.simplify(-gtp/gpp); print('omega_d(x0)-Omega_c1 =',sp.simplify(wd.subs(x,x0)-a*(1+x0)/(x0+a**2)),'; omega_d =',sp.factor(wd))
# numerics: sample equilibria, charges from F=D|K|/(8T)
sys.path.insert(0,'scratch/review9/solution/code'); from gg_entropy import sstar_d,delta
rng=np.random.default_rng(777); n=400000
rp=10**rng.uniform(-2.5,1.5,n); ea=10**rng.uniform(-4,0,n); eb=10**rng.uniform(-4,0,n); sg=rng.choice([-1,1],n); A=sg*(1-ea); B=(1-eb)*rng.choice([0,1],n)
X0=rp**2; T=(rp*(1+X0)*(1/(X0+A*A)+1/(X0+B*B))-1/rp)/(2*np.pi); X=X0*(1+10**rng.uniform(-2,6,n)); M2=(X0+A*A)*(X0+B*B)*(1+X0)/X0; XA=1-A*A; XB=1-B*B
Q=X+1+A*A+X0-B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)); Qp=1+B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)**2); dl=1/(X-X0)+Qp/Q   # d ln det/dx
# |K|^2=al-be O^2+2 ga O: coefficients
al=1+(X+A*A)/XA-M2/(XA**2*(X+B*B)); be=(X+A*A)/XA+M2*A*A/(XA**2*(X+B*B)); ga=M2*A/(XA**2*(X+B*B))
dal=1/XA+M2/(XA**2*(X+B*B)**2); dbe=1/XA-M2*A*A/(XA**2*(X+B*B)**2); dga=-M2*A/(XA**2*(X+B*B)**2)
a2=-(dl*be+dbe); a1=2*(dl*ga+dga); a0=dl*al+dal; disc=a1*a1-4*a2*a0; ok=(T>0)&(disc>=0)
res=[]
for s in(1,-1):
    Om=(-a1+s*np.sqrt(np.maximum(disc,0)))/(2*a2); k2=al-be*Om**2+2*ga*Om; good=ok&(k2>1e-9*np.maximum(al,1)); res.append((Om[good],k2[good],np.where(good)[0]))
Om=np.concatenate([z[0] for z in res]);k2=np.concatenate([z[1] for z in res]);I=np.concatenate([z[2] for z in res])
print('equilibria',len(Om),'min |Omega_ring|-1 = %.3e'%(np.abs(Om)-1).min())
# Prop 6: margin for a thin ring, r0->0: rate of S*_K minus S_c at first order; direct test with small r0 using own inequality S*_K>=S_K(q_c+(delta_r,0,0))
D=np.sqrt((X-X0)*Q)[I]/np.abs(XA[I]); k=np.sqrt(k2); Jk=(ga[I]-be[I]*Om)*-1   # K.d_phi = be*Om-ga
r0=1e-3*np.minimum(1,np.minimum(np.sqrt(X[I]/(1+X[I])),(np.sqrt(X[I])-rp[I])/np.sqrt(1+X[I]))); Tr=k/(4*np.pi*r0); Fr=D*k/(8*Tr); Jr=D*Jk/(8*Tr*k); Sr=Fr/Tr
dr=2*Fr+(np.abs(Om)-1)*np.abs(Jr); print('sign(J_r)=sign(Omega_r) where |Omega_c1|<=1:',bool(np.all((np.sign(Jr)==np.sign(Om))[np.abs(A[I]*(1+X0[I])/(X0[I]+A[I]**2))<=1])))
Oc=np.maximum(np.abs(A)*(1+X0)/(X0+A*A),B*(1+X0)/(X0+B*B))[I]; le=Oc<=1
print('|Omega_c|<=1: %d; min delta_r/(T_c S_r) = %.3g at eps=1e-3'%(le.sum(),(dr[le]/(T[I][le]*Sr[le])).min()))
# full comparison
Sc=np.pi**2*(X0+A*A)*(X0+B*B)/(2*rp*XA*XB); m=M2/2; J1c=np.pi*A*m/(2*XA**2*XB); J2c=np.pi*B*m/(2*XA*XB**2); dc=delta(rp,1-np.abs(A),1-np.abs(B))
J1=J1c[I]+Jr; J2=J2c[I]; d=dc[I]+dr+np.abs(J1c[I])+np.abs(Jr)-np.abs(J1)
st=sstar_d(d,J1,J2); z=(st-Sc[I]-Sr)/Sr; fin=np.isfinite(z); rel=(st-Sc[I]-Sr)/st
print('S*_K-S_c-S_r: finite',fin.sum(),'of',len(z),' negative beyond rounding:',(rel[fin]<-1e-9).sum(),' min (S*-Sc-Sr)/Sr where margin resolvable: %.3g'%(z[fin&(np.abs(rel)>1e-7)]).min())
# remark 5.2: smallest delta of holes with J2=5, T>=0
rr=10**rng.uniform(-1,1.3,3000000); e1=10**rng.uniform(-3,0,3000000); a_=1-e1
# solve J2=5 for b by bisection
lo=np.zeros_like(rr);hi=np.ones_like(rr)*(1-1e-12)
for _ in range(60):
    mid=(lo+hi)/2; mm=(rr**2+a_**2)*(rr**2+mid**2)*(1+rr**2)/(2*rr**2); up=np.pi*mid*mm/(2*(1-a_**2)*(1-mid**2)**2)>5; hi=np.where(up,mid,hi);lo=np.where(up,lo,mid)
b_=(lo+hi)/2; TT=rr*(1+rr**2)*(1/(rr**2+a_**2)+1/(rr**2+b_**2))-1/rr; dd=delta(rr,e1,1-b_); k=TT>=0; i=np.argmin(np.where(k,dd,9e9)); print('min delta over holes with J2=5: %.4f at r=%.3f a=%.4f b=%.4f'%(dd[i],rr[i],a_[i],b_[i]),' S*(11,5,5)=%.4f'%sstar_d(1.,5.,5.)[0])
