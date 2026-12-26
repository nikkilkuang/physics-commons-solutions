"""STEP E (rigorous).  Constants of the existence theorem (Newton-Kantorovich for the bordered DSS equations, see solution.md):
   K2 = bound of the right inverse f -> delta of the linearisation at y_a=(q_a,H_a) in the norm sup_{S real}|.|_D (all steps follow the explicit formula),
   L  = bound of the second derivative of N on the ball of radius R/2 around y_a (Cauchy estimate on the complex ball of radius R),
   condition 2 L K2^2 eps<1  =>  exact solution (y_*,mu_*) with |y_*-y_a|<=2 K2 eps, |mu_*-mu_a|<=2 mu_a Keps eps   (eps=|r_a|/mu_a, s-time).
Then the same constants give |K_*-K_a| on the smaller ellipse D' and transfer the eigenvalue count from y_a to y_*.
usage: existence.py bgqH.txt background_cert.npz residual.json evolve.npz spectrum.json out.json"""
import sys,json,numpy as np
import fc,growth as gr,certify_background as cb,kmatrix as km; from fc import *
a=sys.argv; J=json.load(open(a[2].replace('.npz','.json'))); res=json.load(open(a[3])); ev=np.load(a[4]); sp=json.load(open(a[5])); d=np.load(a[2]); up_=lambda x:float(arb(x).upper())*(1+1e-12); INF=1+1e-6
semi1=tuple(J['semi']); semi=tuple(int(v) for v in ev['semi']); bb=tuple(J['b']); s1=J['strip'][0]/J['strip'][1]; _,mu,q,H=cb.approx(a[1],semi1,200); fc.setup(bb,semi1,200,(0,1)); rho=rho_of(bb,semi)          # strip (0,1): norms for real S
nD=lambda F:up_(F.norm(rho)); f={k:gr.unpack(d,k) for k in('i0','iq','phx','g','gq','kap','Psi','psx','m3','m5','m6','m7')}; b=float(X.b.mid()); mu=float(mu.mid()); s0=2*np.pi*mu*INF
ax=lambda s:np.sqrt(b*b/4+(s[0]/s[1])**2); ell=(b/2+ax(semi))*INF; d0=(ax(semi)-b/2)/INF; dD=(ax(semi1)-ax(semi))/INF                  # sup|eta|, dist(0,dD) (0 is a focus), dist(D,dD1)>=difference of the half axes (checked below)
th=np.linspace(0,2*np.pi,20001); P=lambda s,t:b/2+ax(s)*np.cos(t)+1j*s[0]/s[1]*np.sin(t); lipt=ax(semi1)*np.pi/20000
def dist(sa,sb): z=P(sa,th[::4]); w=P(sb,th); return min(abs(w-v).min() for v in z)-4*lipt
g=lambda e:e*(1+1e-9)
cq,cH,ci0,ciq,cphx,cg,cgq,ck,cPsi,cm3=nD(q),nD(H),nD(f['i0']),nD(f['iq']),nD(f['phx']),nD(f['g']),nD(f['gq']),nD(f['kap']),nD(f['Psi']),nD(f['m3']); cB=up_(2*trace(q,0).norm()); cqe,cHe=nD(deta(q)),nD(deta(H)); cqs,cHs=nD(q.dS())/mu*INF,nD(H.dS())/mu*INF; psi=mul(avg(q),f['phx']); cpsi=nD(psi); cxs=ell*cqs
print('sup norms on D (real S):',{k:float('%.4g'%v) for k,v in dict(q=cq,H=cH,i0=ci0,iq=ciq,phx=cphx,g=cg,gq=cgq,kap=ck,Psi=cPsi,m3=cm3,B=cB,q_eta=cqe,H_eta=cHe,q_s=cqs,H_s=cHs,psi=cpsi).items()})
eps=res['eps_residual']/mu*INF; B0=max(J['residual_q'],J['residual_H'])/mu*INF; Lm=np.log(B0/eps); r_s=Lm/s1*np.e*eps/mu*INF; r_e=eps/(dD*(1-1e-3))          # |r|,|r_s|,|r_eta| on D (three lines theorem / Cauchy)
Gam=float(ev['om_sup']/ev['om_inf']*np.exp(ev['exponent_plus']))*INF; bo=sp['bordered']
# ---- right inverse, |f_q|,|f_H|<=1
ciqe=ciq**2*cqe; fE=1+cHe*ciq*ell; gE=s0*Gam*fE; E0=bo['E1']*gE; da=bo['d1']*gE; E=Gam*(E0+s0*fE); e_=(1+ci0*cq)*E; G=ci0*cgq*ell*cm3*e_; Ge=cgq*ci0*cm3*e_+cq*ci0**2*cgq*cm3*e_/2; F=cB/2*ciq*G+ell*ciq; Fe=cB/2*(ciqe*G+ciq*Ge)+ciqe*ell+ciq; es=np.exp(s0)*INF
k=(es-1)*F; ke=s0*Fe; xq=cxs*ciq; xqe=cqs*ciq+cxs*ciqe; C=ke+da*xqe; epsh=(da+C)/s0; v1=k+da*xq; ve=ke+da*xqe+C
diam=(ax(semi)+b/2)*INF; diam1=max(abs(P(semi,th)-1))+lipt; d1=min(abs(P(semi,th)-1))-lipt; sch=0.; m=0
while True:
    t=diam1/d1*np.exp(-m*s0)
    if t<.5: sch+=t/(1-np.exp(-s0)); break
    sch+=min(1.,t); m+=1
b0e=sch*ve; b0=v1/(es-1)+diam1*b0e; be=b0e+s0*Fe; bh=es*b0+(es-1)*F; aa=bh; bt=bh+diam1*aa; bte=be+aa; c=cqe*bt+bte; ap=be+aa
dH=E+aa*cHs+bt*cHe; dq=cqe*bt+cq*bte+aa*cqs+cq*c; y=epsh*s0*max(cqs,cHs); K2=(max(dH,dq)+y)*INF
dmr=4*epsh*eps; cys=max(cqs,cHs); cyss=max(nD(q.dS().dS()),nD(H.dS().dS()))/mu**2*INF; cyse=max(nD(deta(q.dS())),nD(deta(H.dS())))/mu*INF; er0,ers,ere=eps+dmr*cys,r_s+dmr*cyss,r_e+dmr*cyse     # r=D y_a-N(y_a) for |mu/mu_a-1|<=dmr: r=r_a+(1-mu/mu_a)y_s
rhoH=ap*er0+aa*ers+bt*ere; rhoq=(ap+c+bte)*er0+bt*ere*(1+cq)+aa*ers; EE=(max(rhoH,rhoq)+epsh*s0*ers)*INF; assert EE<1e-3 and dmr<1e-16; K2/=1-EE; Keps=epsh/(1-EE)*INF
# ---- second derivative of N: |N(y_a+z)-N(y_a)|<=MN for |z_q|,|z_H|<=R (complex), valid on D for every real S
def MN(R):
    iR=ci0/(1-ci0*R); p1=(1+iR*(cq+2*cH+R)); dP=R*p1; lg=np.log(ell/d0); dl=2*cpsi*cq*ci0*ell*dP+(.5+lg)*dP**2*(cq+R)*iR+cpsi**2*ell**2/2*(R*iR+cq*ci0*iR*R)+2*cpsi*ell*dP*(R*iR+cq*ci0*iR*R); dg=cg*(np.exp(dl)-1); dgq=dg*(cq+R)+cg*R; dI=dgq*2*(cpsi**2*ell/3+dP**2/d0)+cgq*(cpsi*dP+dP**2/d0); dk=iR**2/2*dI+ck*((1+iR*R)**2-1); dB=2*R
    nH=dB*(ck+dk)*(cPsi+dP)+cB*dk*(cPsi+dP)+cB*ck*dP; nq=2*dB*(ck+dk)*(cq+R)+2*cB*dk*(cq+R)+2*cB*ck*R; return max(nH,nq)*INF,dict(dPsi=dP,dg=dg,dkap=dk,iR=iR,dl=dl)
R=min(np.geomspace(1e-9,1e-2,141),key=lambda R:MN(R)[0]/R**2 if ci0*R<.5 and MN(R)[1]['dl']<1 else np.inf); mn=MN(R)[0]; L=16*mn/R**2*INF; crit=2*L*K2**2*eps; dy=2*K2*eps; dmu=2*mu*Keps*eps; assert 2*Keps*eps<=dmr
print('Gamma=%.3g; |E|<=%.3g, |bh|<=%.3g, |bh_eta|<=%.3g; K2=%.3g, |eps^|<=%.3g, |E-operator|<=%.1e; Schwarz sum %.3f'%(Gam,E,bh,be,K2,Keps,EE,sch)); print('eps=%.3g (s-time), R=%.2g, sup|N-N(y_a)|<=%.3g, L=%.3g :  2 L K2^2 eps = %.3g  %s'%(eps,R,mn,L,crit,'< 1  EXISTENCE OK' if crit<1 and dy<R/2 else 'FAILS')); print('|y_*-y_a| <= %.3g,  |mu_*-mu_a| <= %.3g; mu-interval |mu/mu_a-1|<=%.3g; |y_s|,|y_ss|,|y_s,eta|<=%.3g,%.3g,%.3g'%(dy,dmu,dmr,cys,cyss,cyse))
out=dict(K2=K2,Keps=Keps,L=L,R=R,eps=eps,crit=crit,dist_y=dy,dist_mu=dmu,Gamma=Gam)
# ---- echo period of the exact solution: T=int_0^{2pi} mu(1+B kap(1)) dS
import flint; from flint import arb; i0_=MN(dy)[1]; dT=2*np.pi*(dmu*(1+cB*ck)+mu*1.01*(2*dy*(ck+i0_['dkap'])+cB*i0_['dkap']))*INF; flint.ctx.prec=400; Ta=arb(res['T_a']); Ts=Ta+arb(0,dT); print('T_* = T_a +- %.2e = %s'%(dT,Ts.str(60))); print('Delta = 2T =',(2*Ts).str(60)); out['T']=Ts.str(100); out['dT']=dT
# ---- transfer of the spectrum to y_*: operators on X_{D'}, D_0 c D' c D
semp=(60,1000); dp=dist(semp,semi); assert dp>1e-3; assert dist(semi,semi1)>0; w0=1+np.exp(-2*np.pi*mu*(1-1e-6))*(P(semi,th)-1); assert np.max(abs(w0)+abs(w0-b))+2*lipt<2*ax(semp)/INF     # D_0=conv(0,1+e^{-s0}(D-1)) c D' (D' convex, 0 in D')
r0=float(np.exp(0)); M_,inf=MN(dy); dps=inf['dPsi']/d0; dphx=dps*inf['iR']+cpsi*ci0*inf['iR']*dy; dpsx=dy/dp*2*ciq+cHe*2*ciq**2*dy+dphx; dgq=inf['dg']*(cq+dy)+cg*dy; mm=mu*(1+1e-12)
bn=[cq,ci0,cm3,cgq,nD(f['m5']),nD(f['m6']),nD(f['m7'])]; rm=dmu/mu; er=[dy,ci0*inf['iR']*dy,2*(dphx*(cq+dy)+cphx*dy),dgq,mm/2*(cB*dpsx+2*dy*(nD(f['psx'])+dpsx))+rm*bn[4],mm/2*(cB*(dphx*(cg+inf['dg'])+cphx*inf['dg'])+2*dy*(cphx+dphx)*(cg+inf['dg']))+rm*bn[5],mm*(cB*inf['dkap']+2*dy*(ck+inf['dkap']))+rm*bn[6]]; dK=km.chain(bn,er,ell)[1]+rm*1.2*cHe
Rz=sp['sup_resolvent']; r=sp['r']; Rp=(1/r+Gam/r**2+Gam**2*Rz/(1-sp['eps']*Rz)/r**2)*INF; dS=2*np.pi*Gam**2*1.01*dK*INF; print("transfer to y_*: |K_*-K_a|<=%.2e on D' (semi-minor %.3f, distance %.4f), |S_*-S_B|<=%.2e, |(z-S_B)^-1|_{D'}<=%.2e on |z|=%.2f: product %.2e  %s"%(dK,semp[0]/semp[1],dp,dS,Rp,r,Rp*dS,'OK' if Rp*dS<1 else 'FAILS')); out.update(dK=dK,dS=dS,Rprime=Rp,product=Rp*dS,er=max(er+[mm*(2*dy*2*ciq+cB*2*ciq**2*dy)+rm*mu*cB*ciq]))      # er: largest change of a multiplier (last entry: mu B/(2q))
json.dump({k:(v if isinstance(v,str) else float(v)) for k,v in out.items()},open(a[6],'w'),indent=1)
