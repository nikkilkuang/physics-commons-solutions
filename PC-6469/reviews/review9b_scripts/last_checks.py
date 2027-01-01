import numpy as np, sys
sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review9/solution/code'); from gg_entropy import sstar_d,kerr
P=np.pi; rng=np.random.default_rng(5150); n=400000
# q_r in the cone? sample equilibria around holes, all |Omega_c|
rp=10**rng.uniform(-2.5,1.5,n); A=rng.choice([-1,1],n)*(1-10**rng.uniform(-4,0,n)); B=(1-10**rng.uniform(-4,0,n))*rng.choice([0,1],n); X0=rp**2; T=(rp*(1+X0)*(1/(X0+A*A)+1/(X0+B*B))-1/rp)/(2*P); X=X0*(1+10**rng.uniform(-2,6,n)); M2=(X0+A*A)*(X0+B*B)*(1+X0)/X0; XA=1-A*A
Q=X+1+A*A+X0-B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)); Qp=1+B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)**2); dl=1/(X-X0)+Qp/Q
al=1+(X+A*A)/XA-M2/(XA**2*(X+B*B)); be=(X+A*A)/XA+M2*A*A/(XA**2*(X+B*B)); ga=M2*A/(XA**2*(X+B*B)); dal=1/XA+M2/(XA**2*(X+B*B)**2); dbe=1/XA-M2*A*A/(XA**2*(X+B*B)**2); dga=-M2*A/(XA**2*(X+B*B)**2)
a2=-(dl*be+dbe); a1=2*(dl*ga+dga); a0=dl*al+dal; disc=a1*a1-4*a2*a0; ok=(T>0)&(disc>=0); Oc=np.abs(A)*(1+X0)/(X0+A*A); O2=B*(1+X0)/(X0+B*B)
for s in(1,-1):
    Om=(-a1+s*np.sqrt(np.maximum(disc,0)))/(2*a2); k2=al-be*Om**2+2*ga*Om; g=ok&(k2>1e-7*np.maximum(al,1)); y=(2+(Om*(be*Om-ga)-np.abs(be*Om-ga))/k2)[g]   # (M_r-|J_r|)/F_r
    big=(Oc>1)[g]; print('branch',s,'min (M_r-|J_r|)/F_r: |Omega_c1|<=1: %.3f ; |Omega_c1|>1: %.3g, fraction negative %.4f ; sign(J_r)!=sign(Omega_r): %.4f'%(y[~big].min(),y[big].min(),(y[big]<0).mean(),(np.sign(be*Om-ga)!=np.sign(Om))[g][big].mean()))
# Lemma 4 on thin rings (T, charges) and on Kerr holes
u=10**rng.uniform(-3,4,40000); R=np.sqrt(u); e=10**rng.uniform(-3,np.log10(1/3),40000); m=e*R/np.sqrt(1+u)/2; d=P*m*R*(9*(1+u)**3-u*(1+3*u)*(2+3*u))/(3*(1+u)**1.5+R*np.sqrt((1+3*u)*(2+3*u))); j=P*m*u*np.sqrt((1+3*u)*(2+3*u)); S=8*P*P*m*m*R*np.sqrt(2+3*u); Tr=np.sqrt((1+u)/(2+3*u))/(8*P*m)
def lem4(d,j1,j2,S,T,name):
    k=2*P*T; Jh=P/4*((lambda K:2*K/((3+K)+np.sqrt((3+K)**2+4*K)))(8*d/P)/(1-(lambda K:2*K/((3+K)+np.sqrt((3+K)**2+4*K)))(8*d/P)))**2; W=d-T*S; q=np.maximum(k,2); aT=((q-np.sqrt(q*q-4))/2)**2
    b=np.where(k>=2,(W-P/8*aT)/T,P*(W-(1/P-T)*S-P/8)); use=(j1>=Jh)&(T>0)&(d>0); st=sstar_d(d[use],j1[use],j2[use]); print('Lemma 4,',name,': used %d (kappa<2: %d), max (bound-(S*-S))/S* = %.2e'%(use.sum(),(use&(k<2)).sum(),np.nanmax((b[use]-(st-S[use]))/st)))
lem4(d,j,0*j,S,Tr,'thin rings')
r=10**rng.uniform(-2,1.5,60000); a=1-10**rng.uniform(-3,0,60000); b=(1-10**rng.uniform(-3,0,60000))*rng.choice([0,1],60000); E,J1,J2,Sk,Tk,_,_=kerr(r,a,b); lem4(E-J1-J2,J1,J2,Sk,Tk,'Kerr holes'); lem4(E-J1-J2,J1,J2,.3*Sk,.5*Tk,'made-up data')
