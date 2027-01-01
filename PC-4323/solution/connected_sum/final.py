"""Collects all bounds and verifies the inequalities (11.19), (11.21) of Section 11 in ball arithmetic.  Input: sup.json sup2.json cover_disc.json finite.json residual.json ubar.json"""
from fields import *
import fields as FF, tailbound as TB, json
A=lambda v:arb(v) if not isinstance(v,float) else arb(v)
def U(v): return arb(v.upper())
def main():
    J=fetch; sup,sup2,cd,fin,res=J('sup.json'),J('sup2.json'),J('cover_disc.json')['data'],J('finite.json'),J('residual.json'); J('cover_fields.json'); J('cover_res.json'); d=FF.load('ubar.json'); need(fin['beta']==sup['beta']==BET_ and fin['w']==sup['w']==WEIGHTS,'data files do not match'); a0q,dq=d['a0q'],d['deltaq']; a0,de=arb(a0q),arb(dq); a=a0+de*arb(0,1); S=FF.sol(d,t=arb(0,1)); e0=U(S.e0); pi=arb.pi(); R0=arb(fmpq(7,10)); say=lambda *t:print(*t)
    # --- linear part at a0
    R2=[arb(fmpq(int(p),int(q))) for p,q in fin['tail']]; t1,rh,hX=arb(fin['tau1']),arb(fin['rh']),arb(fin['hX']); t2,RT,dd=TB.tail(R2,a0,rh,hX,sup,verb=True); t2,RT=arb(t2),arb(RT); tau0=U((t1*t1+t2*t2).sqrt()); Rn=U((arb(fin['RN_X'])**2+RT*RT).sqrt()); say('tau1',t1.str(7),'tau2',t2.str(7),'tau0 <=',tau0.str(7),' |R| <=',Rn.str(7))
    # --- constants of the embeddings (Lemma 11.2), N=|u|_X=1
    mu=U(2*a/3); sm=mu.sqrt(); k1=pi/a; c74=(2/k1+2*arb(2).sqrt()); s2=(2/k1**2+arb(2).sqrt()/k1)+2*(c74*(1/k1+2*arb(2).sqrt())).sqrt(); assert s2.upper()<arb(7.4); kap0=U((arb(2).log()/a+arb(7.4)*a/3).sqrt()); kphi=U(kap0+1/arb((2*a/3).lower()).sqrt()); kdel=4*kap0+3*kphi; ap=U(a/pi); q4=arb(1.01); rho_,dr=arb(sup2['rh']),arb(sup2['drh']); ph1,th1,kmax,zmax=[arb(sup2[k]) for k in ('phi1','th1','k','z')]
    K4=U((2*(2*(1/(4*a)+1)*(1+10+24)).sqrt()).sqrt()); ks=q4*e0*kdel; kphp=kphi+ks*rho_; ksig=kap0+kphp; g2=ap+ks*dr*sm; Gp=K4+ks*dr*sm.sqrt(); h2=half+g2+3*kphp*sm/2; Gs=K4+Gp+3*kphp*sm.sqrt()/2; th=th1; e=q4
    q1=Gp*Gs+Gs**2+2*e*th*ksig*h2+e*th**2*ksig**2*sm; b2=2*e*th**2*ksig**2*sm+4*e*th*ksig*h2+Gs**2; q2=Gp**2+e*th*ph1*ksig**2*sm+e*ksig*(ph1*h2+th*g2)+Gs*Gp+b2; q3=3*(Gp**2+b2)/2; Q=((q1+q2)**2+q2**2+q3**2/4).sqrt()
    lamH=TB.lam_H(a,R0); co=1/(1-R0**2).sqrt(); r8=arb(8).sqrt(); near=co*(half+R0/r8*2)+3*co*(ap/2+R0/r8*(1+2*R0/(1-R0**2)*ap))+lamH/r8/2; kH=kmax*near+2*arb(sup['ms'])*kdel*sm; kdp=kdel+2*ks*rho_; qE=e*kdp*(kH+2*ks*kmax*sm); qz=e0*q4/2*kdel**2*zmax*sm; q=U(arb(1.01)*(Q+qE+qz)); say('kappa_0',kap0.str(5),'kappa_delta',kdel.str(5),'K4',K4.str(5),'q: Q',Q.str(5),'qE',qE.str(5),'qz',qz.str(5),' q <=',q.str(6))
    # --- dependence on a
    ra=arb(cd['ra']); be=de/(ra-de); MB,Mc,Me,Mz,MG=[arb(cd[k]) for k in ('B','c','er','z','G')]; Me0=U(abs(FF.sol(d,t=acb(arb(0,1),arb(0,1))*(ra/de)).e0)); say('e0 <=',e0.str(7),' M_e0 <=',Me0.str(7)); hr=arb(fmpq(101,100))
    D1=arb(2.1)*de/a0*arb(6).sqrt(); D2=be*3*half*(hr*arb(2).sqrt()*MB*(half+ap)+Mc*(arb(fmpq(1,4))+ap**2+1)); D3=be*Me*(1+a*a).sqrt()*3*half*(near+2*kdel*sm/R0); D4=be*Me0*3*half*Mz*sm*kdel; Dn=U(D1+D2+D3+D4); tau=U(tau0+Dn*Rn); K=U(Rn/(1-tau)); say('|D_a| <=',Dn.str(4),' tau <=',tau.str(7),' K <=',K.str(6)); need(tau<1,'tau<1')
    epm=arb(fmax((res['+1']['eps'],res['-1']['eps'])))*arb(1.001); eI=U(epm+de**2*3*half*MG*sm/(ra-de)**2); r=2*eI; N0=K*r; say('eps_pm <=',epm.str(5),' eps_I <=',eI.str(5),' r=',r.str(5),' |u|_X <=',N0.str(5)); need((kdp*N0).upper()<arb(0.009) and (2*ksig*N0).upper()<arb(0.009),'exponentials')       # exponentials <= 1.01
    c1=4*q*K**2*eI; say('4 q K^2 eps_I =',c1.str(5)); need(c1.upper()<1,'4qK^2eps<1')
    # --- sign of J at the ends
    g=epm/(1-q*K**2*r); Ne=K*g; nup=a.sqrt()*fmpq(8,5)+ks*dr*a; nus=a.sqrt()*fmpq(8,5)+nup+3*kphp*a/2; l2p=2*(fmpq(64,25)+ks**2*dr**2*a); l2s=3*(fmpq(64,25)+l2p+fmpq(9,4)*kphp**2*a); CJ=3*half*(2*ph1*nup+2*th*nus+2*th**2*ksig*a)+e*kdp*kmax*pi/2*(1+a*a).sqrt()+3*half*Ne*(l2p+2*e*th**2*ksig**2*a+4*e*th*ksig*nus+l2s); dJ=U(arb(1.01)*CJ*Ne); say('at the ends: |g|_Y <=',g.str(5),' |u|_X <=',Ne.str(5),' C_J <=',CJ.str(6),' |J(u)-J(ubar)| <=',dJ.str(5)); Jm,Jp=arb(res['-1']['Jup']),arb(res['+1']['Jlo']); say('J(ubar-) <=',Jm.str(8),' J(ubar+) >=',Jp.str(8)); need((Jm+dJ).upper()<0 and (Jp-dJ).lower()>0,'signs of J')
    say('Gamma(O)=exp(phi(O)) in',(S.phiO+arb(0,1)*(kphi*N0)).exp().str(8))       # |phi'(O)|=|phi(O)|<=(kappa_0+mu^(-1/2))|u|_X
    say('ALL INEQUALITIES VERIFIED: tau=%s<1, 4qK^2eps=%s<1, J changes sign on [a0-delta,a0+delta]'%(tau.str(5),c1.str(3)))
if __name__=='__main__': main()
