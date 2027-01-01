import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'scratch/review9c/solution/code')
import numpy as np
from gg_entropy import kerr,sstar
np.seterr(all='ignore')
g=np.random.default_rng(11)
def ring(r,a,b,x,sg):
    m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); Xa=1-a*a; xp=r*r
    q=lambda y:y+1+a*a+xp-b*b*(xp+a*a)*(1+xp)/(xp*(y+b*b)); H=(x-xp)*q(x)/Xa**2
    L=1/(x-xp)+(1+b*b*(xp+a*a)*(1+xp)/(xp*(x+b*b)**2))/q(x)
    g3=-2*m/(Xa**2*(x+b*b)); A=(x+a*a)/Xa
    # |K|^2 = 1+(1-w^2)A + g3 (1-a w)^2 ; derivative
    dA=1/Xa; dg=2*m/(Xa**2*(x+b*b)**2)
    c0=L*(1+A+g3)+dA+dg; c1=L*(-2*a*g3)+dg*(-2*a); c2=L*(-A+a*a*g3)-dA+dg*a*a
    d=c1*c1-4*c2*c0; w=(-c1+sg*np.sqrt(d))/(2*c2); k=1+(1-w*w)*A+g3*(1-a*w)**2
    Kphi=w*A+g3*a*(1-a*w)
    return w,k,np.sqrt(H),Kphi,(d>0)&(k>0)
def charges(D,k,w,Kphi,mu,ch):
    s=np.sqrt(1-ch*ch); F=np.pi*mu*D; S=F*4*np.pi*mu*(1+s)/np.sqrt(k); J2=F*2*mu*ch/np.sqrt(k); J=F*Kphi/k; return F,S,J,J2,2*F+w*J
def run(n,rlo,rhi,inside,eps0,lab):
    r=10**g.uniform(rlo,rhi,n)
    if inside: a=np.minimum(r*r,1-1e-6)*g.choice([1,1e-3,.5,.9,.999],n)*g.choice([-1,1],n); b=np.minimum(r*r,1-1e-6)*g.choice([0,1e-3,.5,.9,.999],n)*g.choice([-1,1],n)
    else: a=g.uniform(-1,1,n); b=g.uniform(-1,1,n)
    E,Ja,Jb,Sc,Tc,Oa,Ob=kerr(r,a,b); x=r*r*(1+10**g.uniform(-2,6,n)); sg=g.choice([-1,1],n)
    w,k,D,Kp,ok=ring(r,a,b,x,sg); ins=(abs(Oa)<=1)&(abs(Ob)<=1)
    ok&=(Tc>1e-3)&(ins if inside else ~ins)
    R=np.sqrt((x+a*a)/(1-a*a)); mu=eps0*np.minimum(R/np.sqrt(1+R*R),(np.sqrt(x)-r)/np.sqrt(1+x)); ch=g.choice([0,.5,.99],n); s2=g.choice([-1,1],n)
    F,S,J,J2,M=charges(D,k,w,Kp,mu,ch)
    St=sstar(E+M,Ja+J,Jb+s2*J2); d=M-abs(J)-J2; o=ok&np.isfinite(St)
    res=(St-Sc-S)/S
    print(lab,'n=%d'%o.sum(),'nan S*: %d'%(ok&~np.isfinite(St)).sum(),'min|w|-1 %.2e'%(abs(w[o]).min()-1),'sign J=sign w: %s'%np.all(np.sign(J[o])==np.sign(w[o])),'min (M-|J|)/2F %.4f'%((M-abs(J))/(2*F))[o].min(),'r range %.3g-%.3g'%(r[o].min(),r[o].max()))
    big=o&(d>1e-8*E)
    print('    min (S*-Sc-Sr)/Sr %.4g over %d with delta>1e-8E; fraction negative %.2g'%(res[big].min(),big.sum(),np.mean(res[big]<0)),'; dtype M/E max %.2g'%(M/E)[big].max())
run(200000,-3,1.5,True,1e-4,'inside eps 1e-4')
run(200000,-3,1.5,True,1e-2,'inside eps 1e-2')
run(200000,-2,0,False,1e-5,'outside eps 1e-5')
run(200000,-2,0,False,1e-3,'outside eps 1e-3')
# R->infinity at fixed J_r
for (r,a,b) in ((.5,.25,.1),(1.,.999999,.2),(.3,.09,.09),(2.,.3,-.7)):
    E,Ja,Jb,Sc,Tc,Oa,Ob=[float(v) for v in kerr(np.array(r),np.array(a),np.array(b))]
    for JR in (.1,1.,10.):
        out=[]
        for X in (3e1,1e2,1e3,1e4):
            w,k,D,Kp,ok=ring(r,a,b,X,1); mu=JR/(np.pi*D*Kp/k); F,S,J,J2,M=charges(D,k,w,Kp,mu,.5); St=float(np.squeeze(sstar(np.array(E+M),np.array(Ja+J),np.array(Jb+J2)))); d=M-J-J2
            out.append('R2=%.0e mu=%.1e delta=%.1e Sr=%.1e (S*-Sc-Sr)/S*=%.2e ratio=%.6f'%(X,mu,d,S,(St-Sc-S)/St,(Sc+S)/St))
        print('hole',(r,a,b),'O=%.4f %.4f T=%.3f'%(Oa,Ob,Tc),'J_r=%g'%JR,'|',' | '.join(out))
