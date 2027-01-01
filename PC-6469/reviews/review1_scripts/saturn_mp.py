# Independent high-precision evaluation of thin Saturns vs the author's vectorised saturns(): direct from the metric components
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, mpmath as mp, scan_thin_saturn as A
mp.mp.dps=60
def ring(rp,a,b,x,chi,r0f,sign2):
    m=(rp**2+a**2)*(rp**2+b**2)*(1+rp**2)/(2*rp**2); Xa=1-a*a
    tt=lambda x:-(1+x)/Xa+2*m/(Xa**2*(x+b*b)); tp=lambda x:-2*m*a/(Xa**2*(x+b*b)); pp=lambda x:(x+a*a)/Xa+2*m*a*a/(Xa**2*(x+b*b))
    d=lambda f:mp.diff(f,x)
    D2=lambda x:tp(x)**2-tt(x)*pp(x); D2x=d(D2)
    # d(D2*N)=0, N=-(tt+2 O tp+O^2 pp): quadratic in O
    qa=D2x*pp(x)+D2(x)*d(pp); qb=2*(D2x*tp(x)+D2(x)*d(tp)); qc=D2x*tt(x)+D2(x)*d(tt)
    disc=qb**2-4*qa*qc; out=[]
    if disc<0: return out
    for s in (1,-1):
        O=(-qb+s*mp.sqrt(disc))/(2*qa); N=-(tt(x)+2*O*tp(x)+O*O*pp(x))
        if N<=0: continue
        D=mp.sqrt(D2(x)); R=mp.sqrt(pp(x)); r0=r0f(R,x); mu=r0/2
        sN=mp.sqrt(N); sq=mp.sqrt(1-chi**2)
        # charges by direct integration of T^{ab}=mu u u-mu/2(h^{ab}+u u)
        ut=1/sN; uph=O/sN; hi_tt=pp(x)/(-D2(x)); hi_tp=-tp(x)/(-D2(x))
        Ttt=mu*ut*ut-mu/2*(hi_tt+ut*ut); Ttp=mu*ut*uph-mu/2*(hi_tp+ut*uph)
        M=-(Ttt*tt(x)+Ttp*tp(x))*2*mp.pi*D; J=(Ttt*tp(x)+Ttp*pp(x))*2*mp.pi*D
        S=2*mp.pi*D*ut*2*mp.pi*mu**2*(1+sq); J2=sign2*2*mp.pi*D*ut*chi*mu**2; T=sN*sq/(4*mp.pi*mu*(1+sq))
        out.append((O,M,J,J2,S,T,N,r0))
    return out
rng=np.random.default_rng(11); n=300
s=A.sample(n,rng); chi=np.where(rng.uniform(size=n)<.5,0,rng.uniform(0,.99,n)); eps=10**rng.uniform(-3,np.log10(.3),n); s2=rng.choice([-1,1],n)
res=A.saturns(*s,eps,chi,s2); ix={k:i for i,k in enumerate(A.NAMES)}
rp,sa,ea,sb,eb,y=s; tot=0; err=[0]*6; miss=0
found={}
for root in (0,1):
    for i,row in zip(*res[root]): found.setdefault(int(i),[]).append(row)
for i in range(n):
    RP=mp.mpf(rp[i]); a=sa[i]*(1-mp.mpf(ea[i])); b=sb[i]*(1-mp.mpf(eb[i])); x=RP**2*(1+mp.mpf(y[i]))
    T_c=RP*(1+RP**2)*(1/(RP**2+a*a)+1/(RP**2+b*b))/(2*mp.pi)-1/(2*mp.pi*RP)
    if T_c<=0: continue
    f=lambda R,x: mp.mpf(eps[i])*min(min(R/mp.sqrt(1+R*R),1),(mp.sqrt(x)-RP)/mp.sqrt(1+x))
    mine=[o for o in ring(RP,a,b,x,mp.mpf(chi[i]),f,int(s2[i])) if o[0]>0]; au=found.get(i,[])
    if len(mine)!=len(au): miss+=1; print('count mismatch',i,len(mine),len(au),float(rp[i]),float(a),float(b),float(x),[mp.nstr(o[0],8) for o in mine]); continue
    for o in mine:
        q=min(au,key=lambda r:abs(r[ix['w']]-float(o[0]-1))); tot+=1
        O,M,J,J2,S,T,N,r0=o
        cmp=[(q[ix['w']],O-1),(q[ix['Mr']]-q[ix['Jr']] if abs(q[ix['Mr']]-q[ix['Jr']])>1e-6*abs(q[ix['Mr']]) else float(M-J),M-J),(q[ix['Jr']],J),(q[ix['Sr']],S),(q[ix['N']],N),(q[ix['r0']],r0)]
        for k,(u,v) in enumerate(cmp): err[k]=max(err[k],abs(float((u-v)/v)))
        # convention for T: author T is chi=0 temperature
print('compared',tot,'equilibria; mismatched counts',miss,'; max rel err (w, M-J, J, S, N, r0):',['%.1e'%e for e in err])
print('--- mismatched cases in detail')
from gg_entropy import sstar_d
def hole(rp,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(rp**2+a*a)*(rp**2+b*b)*(1+rp**2)/(2*rp**2); pi=mp.pi
    E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(rp**2+a*a)*(rp**2+b*b)/(2*rp*Xa*Xb)
    T=rp*(1+rp**2)*(1/(rp**2+a*a)+1/(rp**2+b*b))/(2*pi)-1/(2*pi*rp); return E,J1,J2,S,T,a*(1+rp**2)/(rp**2+a*a),b*(1+rp**2)/(rp**2+b*b)
for i in (3,105):
    RP=mp.mpf(rp[i]); a=sa[i]*(1-mp.mpf(ea[i])); b=sb[i]*(1-mp.mpf(eb[i])); x=RP**2*(1+mp.mpf(y[i])); f=lambda R,x: mp.mpf(eps[i])*min(min(R/mp.sqrt(1+R*R),1),(mp.sqrt(x)-RP)/mp.sqrt(1+x))
    E,J1,J2,S,T,O1,O2=hole(RP,a,b); 
    for O,M,J,J2r,Sr,Tr,N,r0 in ring(RP,a,b,x,mp.mpf(chi[i]),f,int(s2[i])):
        dt=E+M-abs(J1+J)-abs(J2+J2r)
        print(i,'eps',eps[i],'chi',chi[i],'O_ring-1',mp.nstr(O-1,8),'O_c',mp.nstr(O1,8),'N',mp.nstr(N,5),'Mr',mp.nstr(M,5),'Jr',mp.nstr(J,5),'Mr-|Jr|',mp.nstr(M-abs(J),5),'delta_c',mp.nstr(E-abs(J1)-abs(J2),5),'delta_tot',mp.nstr(dt,5),'Sc',mp.nstr(S,5),'Sr',mp.nstr(Sr,5))
        if dt>0: print('     S*=',sstar_d(float(dt),float(J1+J),float(J2+J2r)))
