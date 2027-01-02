# direct test of (0.1): 0 < X phi < omega lambda(X) for phi=arg W_*-beta S with the glued function W_* (one admissible cut-off, slope 1.05/ln 2),
# raw orbit, raw vector field, numerical differentiation of phi along the flow; no formula of sections 3-8
import sys, random
from raw import *
from orbit_raw import Orb
from check_outer import L1par
mp.dps=30
def cut(y):   # C^1, 1 for y<=0, 0 for y>=1, slope<=1.05
    h=mpf('1.05'); a=1-1/h
    if y<=0: return mpf(1)
    if y>=1: return mpf(0)
    if y<a: return 1-h*y*y/(2*a)
    if y>1-a: return h*(1-y)**2/(2*a)
    return 1-h*(y-a/2)
random.seed(int(sys.argv[1])); n=0; bad=0; lo=mpf(9); hi=mpf(9); rel={}
for it in range(int(sys.argv[2])):
    D=random.choice([random.uniform(.01,.99),random.uniform(.01,.12),random.uniform(.9,.999)]); c,kap,GL,RL=L1par(D); pc=findroot(lambda p:1/(4*p*p)-4*p-GL,(mpf('.21'),mpf('.25')))
    p=float(pc)*(1-random.choice([1e-6,1e-3,random.uniform(0,.1),random.uniform(0,.8)])); o=Orb(float(kap),p); P=Par(kap,p); lnt=mp.log(2)
    for _ in range(int(sys.argv[3])):
        s=random.uniform(.001,1.5695); mode=random.choice('BAONN'); uB=mpc(o.uB(s)); h_=1e-5
        duB=(mpc(o.uB(s+h_))-mpc(o.uB(s-h_)))/(2*h_)
        if mode in 'BAO':
            if mode=='B': u=uB+P.k*10**mpf(random.uniform(-4,-.6))*exp(1j*mpf(random.uniform(0,6.283)))
            elif mode=='A': u=P.k*mpf(random.uniform(.28,.62))*exp(1j*mpf(random.uniform(0,6.283)))
            else:
                u=P.k*mpf(random.uniform(.6,4))*exp(1j*mpf(random.uniform(0,6.283)))
                if u.imag>=P.k: continue
            Z,w,rho=point(P,mpf(-s),u); 
        else:      # near the neck
            e=10**random.uniform(-3,-.5); R=RL*(1-e)**2; ph=mp.pi-random.uniform(0,2*e); from check_outer import ypoint
            yp=ypoint(P,R,ph,mpf(random.uniform(0,6.283)))
            if yp is None: continue
            y,Z,w=yp; u=w/Z+1j*P.k; s=float(-arg(Z)); 
            if s<0: s=s+float(pi)      # phi=-2s mod 2 pi ; u_B has period pi, u_B(pi-s)=-conj u_B(s)
            ss=s if s<=1.5707 else float(pi)-s; uB=mpc(o.uB(min(max(ss,.0001),1.5706))); duB=(mpc(o.uB(ss+1e-5 if ss<1.57 else ss))-mpc(o.uB(ss-1e-5 if ss>2e-5 else ss)))/(2e-5)
            if s>1.5707: uB=-conj(uB); duB=conj(duB)
        th0=arg(Z)
        def W(a,q):
            v=q/a+1j*P.k; ub=uB+duB*(-(arg(a/Z))); ps=cut(mp.log(abs(v)/(P.k*mpf('.3')))/lnt)
            return a*v*(exp(ps*mp.log(1-ub/v)) if 0<ps<1 else (1-ub/v if ps==1 else 1))
        XZ,Xw=field(P,Z,w); L=lam(Z,w,XZ,Xw); XS=along(lambda a,q: re(conj(a)*q),Z,w,XZ,Xw); XW=im(along(W,Z,w,XZ,Xw)/W(Z,w)); G=XW-P.beta*XS; r=G/(P.om*L); n+=1
        lo=min(lo,r); hi=min(hi,1-r); rel[mode]=(min(rel.get(mode,(9,9))[0],float(r)),min(rel.get(mode,(9,9))[1],float(1-r)))
        if not(L>0 and 0<r<1): bad+=1; print('VIOLATION',D,p,s,u/P.k,mode,mp.nstr(r,8))
print('points',n,'violations',bad,'smallest ratio X phi/(omega lambda(X)):',mp.nstr(lo,5),' smallest 1-ratio:',mp.nstr(hi,5)); print({k:('%.4f'%a,'%.2e'%b) for k,(a,b) in rel.items()})
