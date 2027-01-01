import numpy as np, sys
sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review9/solution/code'); from gg_entropy import sstar_d,kerr
P=np.pi
# (i) is S_ring/S*_K monotone in eps at fixed R, chi (used in the Corollary)?
R=np.logspace(-3,3,61)[:,None,None]; c=np.array([0,.3,.6,.9,1.])[None,:,None]; e=np.logspace(-4,np.log10(1/3),80)[None,None,:]; u=R*R; m=e*R/np.sqrt(1+u)/2
num=9*(1+u)**3-u*(1+3*u)*(2+3*u); d0=P*m*R*num/(3*(1+u)**1.5+R*np.sqrt((1+3*u)*(2+3*u))); j1=P*m*u*np.sqrt((1+3*u)*(2+3*u)); j2=2*P*R*m*m*c*np.sqrt(2+3*u); S=4*P*P*m*m*R*np.sqrt(2+3*u)*(1+np.sqrt(1-c*c))
d0,j1,j2,S=np.broadcast_arrays(d0,j1,j2,S); q=S/sstar_d((d0-j2).ravel(),j1.ravel(),j2.ravel()).reshape(S.shape); D=np.diff(np.log(q),axis=-1); print('(i) min d ln(ratio) per step %.3e (positive = monotone), nan %d'%(np.nanmin(D),np.isnan(q).sum()))
# (ii) strut table 4.1a
Rv=np.logspace(-3,4,200001)
for O in(1.,.9,0.):
    f=lambda r:r*np.sqrt(1+r*r)*np.sqrt(1+(1-O*O)*r*r); h=1e-5*Rv; L=(f(Rv+h)-f(Rv-h))/(2*h)/(2*Rv); print('(ii) Omega1=%.1f min Lambda=%.4f at R=%.2f'%(O,L.min(),Rv[L.argmin()]))
# (iii) amplification factor of 4.3
w=(1+2*Rv**2)/(Rv**2*(2+3*Rv**2)); O=np.sqrt(1+w); K=np.sqrt((1+Rv**2)/(2+3*Rv**2)); lu=(1+Rv**2-O*Rv**2)/K; lz=np.sqrt(np.maximum(lu**2-1,0)); D_=Rv*np.sqrt(1+Rv**2); a1=lu/K; a2=.5*lz*O*Rv**2/(D_*K); k=Rv<1e3; print('(iii) amplification min %.4f max %.4f'%(((a1+a2)/(a1-a2))[k].min(),((a1+a2)/(a1-a2))[k].max()))
# (iv) Jacobian of (S,J1,J2) for thin rings: full rank?
import sympy as sp
r,mu,ch=sp.symbols('R mu chi',positive=True); SS=4*sp.pi**2*mu**2*r*sp.sqrt(2+3*r**2)*(1+sp.sqrt(1-ch**2)); A=sp.pi*mu*r**2*sp.sqrt((1+3*r**2)*(2+3*r**2)); B=2*sp.pi*r*mu**2*ch*sp.sqrt(2+3*r**2)
print('(iv) d(S,J1,J2)/d(R,mu,chi) =',sp.factor(sp.simplify(sp.Matrix([SS,A,B]).jacobian([r,mu,ch]).det())))
# (v) uniformity in R of the gas-carried bound: S*_K(q_c+q_r) >= S_K(E_c+delta_r,J_c); rank-2 seed hole a=.3,b=0 + ring at fixed J_r=1, R->inf
a=.3; Ec,J1c,J2c,Sc,Tc,O1,O2=kerr(np.sqrt(a),a,0.)
for RR in (3.,10.,30.,100.):
    uu=RR*RR; j=1.; mm=j/(P*uu*np.sqrt((1+3*uu)*(2+3*uu))); nn=9*(1+uu)**3-uu*(1+3*uu)*(2+3*uu); dr=P*mm*RR*nn/(3*(1+uu)**1.5+RR*np.sqrt((1+3*uu)*(2+3*uu))); Sr=8*P*P*mm**2*RR*np.sqrt(2+3*uu); st=sstar_d(Ec-J1c+dr,J1c+j,0.)[0]
    print('(v) R=%5.0f r0=%.1e: (S_c+S_r)/S*_K=%.7f, (S*-Sc-Sr)*T_c/delta_r=%.4f, delta_r/(T_c S_r)=%.3g'%(RR,2*mm,(Sc+Sr)/st,(st-Sc-Sr)*Tc/dr,dr/Tc/Sr))
