"""Proof of Prop. 6 (thin ring, with S^2 spin chi, around a Kerr-AdS5 hole).  (a) pure AdS, sympy: F_r=M-TS-O1J1-O2J2=pi mu D=T S+O2 J2, M=2F_r+O1 J1, S/F_r=4 pi mu (1+s)/|K|, J2/F_r=2 mu chi/|K|, J1=F_r(K.d_phi)/|K|^2 with s=sqrt(1-chi^2).
(b) random holes with |Omega_ci|<=1 and rings in equilibrium at a random radius, mu=1e-4 min(R/sqrt(1+R^2),1,distance), both signs of J_2r: |Omega_r|>1, M_r-|J_r|>=2F_r, S_c+S_r < S*_K(q_c+q_r).
For half of the holes 1-|a|, 1-|b| are log-uniform (mostly large holes, since |Omega_ci|<=1 needs |a|,|b|<=r^2), for the other half |a|,|b| are uniform in [0,min(1,r^2)] (also small holes).
(S*-S_c)T_c/delta_r shows that the gain of the hole tends to delta_r/T_c; it may lie below 1, because T' (largest temperature of the holes (E,J_c), E_c<=E<=E_c+delta_r) can exceed T_c; T' itself is not computed.
Not tested here: holes with |Omega_ci|>1 and R -> infinity at fixed J_r (own code of review 9c, reviews/review9c_scripts)."""
import numpy as np, sympy as sp
from gg_entropy import kerr,sstar
R,mu,ch=sp.symbols('R mu chi',positive=True); pi=sp.pi; s=sp.sqrt(1-ch**2); u=R**2
K=sp.sqrt((1+u)/(2+3*u)); D=R*sp.sqrt(1+u); T=K*s/(4*pi*mu*(1+s)); O2=K*ch/(2*mu*(1+s)); S=4*pi**2*mu**2*R*sp.sqrt(2+3*u)*(1+s); J2=2*pi*R*mu**2*ch*sp.sqrt(2+3*u)
M=3*pi*mu*R*(1+u)**sp.Rational(3,2); J1=pi*mu*u*sp.sqrt((1+3*u)*(2+3*u)); O1=sp.sqrt((1+u)*(1+3*u)/(u*(2+3*u))); F=pi*mu*D
z=dict(Gibbs=M-T*S-O1*J1-O2*J2-F,homog=T*S+O2*J2-F,M=M-2*F-O1*J1,S=S/F-4*pi*mu*(1+s)/K,J2=J2/F-2*mu*ch/K,J1=J1-F*O1*u/K**2,gen=F-pi*D*K/(2*(2*pi*T+sp.sqrt((2*pi*T)**2+O2**2))),K=K**2-1-(1-O1**2)*u)
print('(a) pure AdS, should vanish:',{k:str(sp.simplify(v)) if sp.simplify(v)==0 else '%.1e'%abs(sp.N(v.subs({R:sp.Rational(13,10),mu:sp.Rational(1,50),ch:sp.Rational(3,5)}),30)) for k,v in z.items()})
g=np.random.default_rng(6); n=400000; r=10**g.uniform(-2,1.5,n); ea,eb=10**g.uniform(-4,0,n),10**g.uniform(-4,0,n); h=n//2; f=np.minimum(1,r[:h]**2); ea[:h],eb[:h]=1-f*g.uniform(0,1,h),1-f*g.uniform(0,1,h); a,b=(1-ea)*g.choice([-1,1],n),(1-eb)*g.choice([-1,1],n)
E,Ja,Jb,Sc,Tc,Oa,Ob=kerr(r,abs(a),abs(b),ea,eb); Ja,Oa,Jb,Ob=Ja*np.sign(a),Oa*np.sign(a),Jb*np.sign(b),Ob*np.sign(b)
xp=r*r; x=xp*(1+10**g.uniform(-2,5,n)); m=(xp+a*a)*(xp+b*b)*(1+xp)/(2*xp); Xa=ea*(2-ea); q=lambda y:y+1+a*a+xp-b*b*(xp+a*a)*(1+xp)/(xp*(y+b*b)); H=lambda y:(y-xp)*q(y)/Xa**2
k2=lambda y,w:1+(1-w*w)*(y+a*a)/Xa-2*m*(1-a*w)**2/(Xa**2*(y+b*b)); L=1/(x-xp)+(1+b*b*(xp+a*a)*(1+xp)/(xp*(x+b*b)**2))/q(x)                                  # d ln(-det h)/dx
dk=lambda w:(1-w*w)/Xa+2*m*(1-a*w)**2/(Xa**2*(x+b*b)**2); G=lambda w:L*k2(x,w)+dk(w); c=G(0.); p,t=(G(1.)-G(-1.))/2,(G(1.)+G(-1.))/2-c; d=p*p-4*t*c; ok=(d>0)&(Tc>0)&(abs(Oa)<=1)&(abs(Ob)<=1)
np.seterr(all='ignore'); I=np.inf; tot=0; small=0; w1=I; lo=[I]*5
for sg in (1,-1):
    w=np.where(ok,(-p+sg*np.sqrt(np.where(ok,d,1)))/(2*t),np.nan); k=k2(x,w); o=ok&(k>1e-9); w,k=w[o],k[o]; y=x[o]; ss=g.choice([0.,.5,.99],o.sum()); ss2=np.sqrt(1-ss**2)
    rad=np.sqrt((y+a[o]**2)/Xa[o]-0*y); eps=1e-4*np.minimum(np.minimum(rad/np.sqrt(1+rad**2),1),(np.sqrt(y)-r[o])/np.sqrt(1+y)); Fr=np.pi*eps*np.sqrt(H(x)[o]); Sr=Fr*4*np.pi*eps*(1+ss2)/np.sqrt(k); J2r=Fr*2*eps*ss/np.sqrt(k)
    Kphi=w*(y+a[o]**2)/Xa[o]-2*m[o]*a[o]*(1-a[o]*w)/(Xa[o]**2*(y+b[o]**2)); Jr=Fr*Kphi/k; Mr=2*Fr+w*Jr; dr=Mr-abs(Jr)-J2r; sb=g.choice([-1,1],o.sum())
    St=sstar(E[o]+Mr,Ja[o]+Jr,Jb[o]+sb*J2r); tot+=o.sum(); small+=(r[o]<.7).sum(); w1=min(w1,abs(w).min()); lo[0]=min(lo[0],((Mr-abs(Jr))/(2*Fr)).min()); lo[1]=min(lo[1],((St-Sc[o]-Sr)/Sr)[dr>1e-9*E[o]].min()); z=(St-Sc[o])*Tc[o]/dr; print('sign',sg,'n',o.sum(),'tested dr>1e-9E:',(dr>1e-9*E[o]).sum(),'dr<=0:',(dr<=0).sum(),'viol all:',(St-Sc[o]-Sr<=0).sum(),'viol in tested:',((St-Sc[o]-Sr<=0)&(dr>1e-9*E[o])).sum(),'small & tested',((r[o]<.7)&(dr>1e-9*E[o])).sum())
    for i,v in enumerate((1e-3,1e-4,1e-5)): lo[2+i]=min(lo[2+i],z[(dr<v*E[o])&(dr>1e-7*E[o])].min())
print('(b) %d equilibria around holes with |Omega_ci|<=1 (%d with horizon radius < .7): smallest |Omega_r|-1 %.1e; smallest (M_r-|J_r|)/2F_r %.6f; smallest (S*-S_c-S_r)/S_r %.3g; smallest (S*-S_c) T_c/delta_r %.4f, %.4f, %.4f for delta_r/E_c < 1e-3, 1e-4, 1e-5'%(tot,small,w1-1,*lo))
