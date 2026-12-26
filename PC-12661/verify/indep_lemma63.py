"""Worst case of the differential inequalities (6.5)-(6.7) in the proof of Lemma 6.3: starting at t_1 with A=yhat=A_0 and going down in t, Phi is
taken as large as (6.5) allows, A grows as slowly as (6.6) allows, yhat as fast as (6.7) allows.  Claim (iv): yhat<=2 A_0^(5/6) A^(1/6); claim (v): A
becomes infinite within a t-interval shorter than t_*.  A_0 and theta_1 as required in the proof (C1=5, C2=3, c_I=1).
Written by an independent reviewer (AI agent) of solution.md; the author only merged files, fixed the number of samples and added pass criteria.      usage: python3 indep_lemma63.py      Runtime: about 1 s."""
import numpy as np
def life(C1,C2,cI,delta,M,th1,A0,nmax=30000):
    lA=np.log(A0); y=A0; t=0.; worst=0
    for i in range(nmax):
        A=np.exp(lA); Phi=C1+C2*np.sqrt(y)+th1*A**(1/6)*np.sqrt(y)
        g=cI*A**(2/3)-np.sqrt(2)*Phi
        if g<=0: return np.inf,A,y,worst
        rA=delta/(np.sqrt(2)*Phi)*g*g; ry=3*np.sqrt(2)*M*Phi
        dt=0.02*min(A/rA,max(y,1)/ry); lA+=np.log1p(rA*dt/A); y=min(y+ry*dt,np.exp(lA)); t+=dt
        worst=max(worst,y/(2*A0**(5/6)*np.exp(lA/6)))
        if lA>250: return t,np.exp(lA),y,worst
    return np.nan,A,y,worst
C1,C2,cI=5.,3.,1.
for (delta,M) in [(.1,10.),(.02,50.)]:
    th=np.sqrt(delta*cI**2/(4*24*M*36)); Areq=(4*24*M*36*C2**2/(delta*cI**2)*1.05)**3
    t,A,y,w=life(C1,C2,cI,delta,M,min(th,cI/8),Areq,nmax=60000)
    print("delta=%g M=%g A0=%.2e theta1=%.2e: max yhat/(2A0^{5/6}A^{1/6})= %.4f (claim <=1, proof gives <=0.75); A infinite after %.3g, proof bound t_*=%.3g"%(delta,M,Areq,th,w,t,12*Areq**(-1/12)/(delta*cI**2/(4*np.sqrt(2))/( (C1+C2*np.sqrt(2)*Areq**(5/12)*Areq**(-1/6)+th*np.sqrt(2)*Areq**(5/12))) )),flush=True)
