"""Rigorous evaluation of the tail estimate (Lemma 11.5): tau_2 and the constants d_i, from sup.json and the squares R_i^2 of the cut-offs."""
from fields import *
import json
def load_sup(): return json.load(open('sup.json'))
def acosh2(k): c=k.cosh(); return 1/(c*c)
def lam_H(A,R0):      # upper bound of lambda_H, lambda_H^2=max_k k sinh(2 k R0)/(2 cosh^2 k), k=m pi/A
    pi=arb.pi(); l=arb(0)
    for m in range(1,40): k=m*pi/A; l=arb(max(l.upper(),(k*(2*k*R0).sinh()/2*acosh2(k)).upper()))
    k=40*pi/A; l=arb(max(l.upper(),(k*(-2*k*(1-R0)).exp()).upper())); return arb(l.sqrt().upper())     # m>=40: k e^(-2k(1-R0)), decreasing
def tail(R2,A,rh,hX,sup,w=(1,1,.5),verb=False):
    """R2: lower bounds of the eigenvalues outside of the test spaces (for all a in I) ; A: ball containing I ; rh>=|r_h|_Y, hX>=|h_r|_X"""
    w=[arb(v) for v in w]; R=[arb(v).sqrt() for v in R2]; pi=arb.pi(); s={k:arb(v) for k,v in sup.items() if isinstance(v,(int,float))}; NB=len(sup['profile']); R0=arb(fmpq(*R0_)); prof=[arb(v) for v in sup['profile']]; assert NB==70 and sup['w']==WEIGHTS==[1,1,.5] and sup['R0']==R0_==[7,10] and sup['beta']==BET_
    C1=arb(2).sqrt()+(4/A**2+16).sqrt()/2; C2=arb(2).sqrt()+(4/A**2+4).sqrt()*A/pi; assert ((pi/A)**2).upper()<10
    kH=sum((acosh2(m*pi/A) for m in range(1,40)),arb(0))+4*(-80*pi/A).exp()/(1-(-2*pi/A).exp()); cH=((1+2*kH)/A).sqrt(); lamH=lam_H(A,R0)           # 1/cosh^2 k<=4e^(-2k)
    kmax=max(sup['profile']); kmax=arb(kmax); mo=s['ko']/R0*(A*fmpq(2,3)).sqrt()
    def h(Ri,phi,prof,r0):      # |k (f-f(O))/rho|_{Q_r0} for |f'|<=1/Ri, |P f|<=1 ; prof on bins of width 1/100
        nb=len(prof); E=1/(1-r0*r0).sqrt()/Ri; best=None
        for q in range(4,30,2):
            ep=arb(q)/10/Ri; ep=arb(ep.mid())
            if not ep<r0/2: continue
            I2=arb(0); A2=arb(0); k0=arb(0)
            for b in range(nb):
                lo,hi=arb(fmpq(b,100)),arb(fmpq(b+1,100))
                if lo<ep or not lo>ep: k0=arb(max(k0.upper(),prof[b].upper()))
                if not hi>ep: continue
                l0=(lo/ep).log() if lo>ep else arb(0); l1=(hi/ep).log(); I2+=prof[b]**2*(l1-l0); A2+=prof[b]**2*(l1*l1-l0*l0)/2
            km=max(p.upper() for p in prof); assert A2.sqrt()>=arb(km)/2
            G=(1+(2*ep/(1-ep*ep)/Ri if phi else 0))/(1-ep*ep).sqrt(); v=((k0*ep*G)**2/8+(ep/2*I2.sqrt()*G+A2.sqrt()*E)**2).sqrt().upper(); best=v if best is None or v<best else best
        return arb(best)
    def atO(f,Ri,phi):          # |f(O)| for tail functions, |f|<=f
        best=None
        for q in (20,30,40,50,60,70): r=arb(fmpq(q,100)); v=(2/pi.sqrt()*(f/r/(1-r*r).sqrt()+h(Ri,phi,[arb(1)]*q,r))).upper(); best=v if best is None or v<best else best
        return arb(best)
    f2=C2/R[1]**2; f3=1/(2*R[2]); hp,hl=h(R[1],True,prof,R0),h(R[2],False,prof,R0); d=[cH/R[0],3*atO(f2,R[1],True),atO(f3,R[2],False)]
    t1=(s['bT']+kmax*lamH/arb(8).sqrt()+s['ms']*arb(fmpq(2,3)).sqrt()+mo*cH)/R[0]+s['cT']*C1/R[0]**2; t2=s['bP']/R[1]+f2*(s['cP']+3*s['ms'])+3*hp+mo*d[1]; t3=s['ms']*f3+hl+mo*d[2]
    t=[(v+di*rh)/wi for v,di,wi in zip((t1,t2,t3),d,w)]; tau2=sum(v*v for v in t).sqrt(); dn=sum((di/wi)**2 for di,wi in zip(d,w)).sqrt(); RT=1+dn*hX
    if verb: print('R',[r.str(5) for r in R],'C1,C2',C1.str(5),C2.str(5),'lamH',lamH.str(5),'cH',cH.str(5),'mo',mo.str(4),'h*R',(hp*R[1]).str(4),(hl*R[2]).str(4),'d',[v.str(4) for v in d],'t/w',[v.str(4) for v in t],'tau2',tau2.str(6))
    return tau2.upper(),RT.upper(),d
if __name__=='__main__':
    sup=load_sup(); A=arb(fmpq(10400254877,10**10))+arb(0,1)*fmpq(3,10**8)
    for R in ((26.4,32.4,19),(28,34,21),(30,37,23),(32,40,25)): tail([r*r for r in R],A,arb(.02),arb(3),sup,verb=True)
