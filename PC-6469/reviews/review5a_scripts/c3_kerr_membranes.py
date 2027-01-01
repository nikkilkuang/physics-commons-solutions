"""Sec. 1.1, 1.2, 3 and 6.6: everything re-derived from the Kerr-AdS5 formulas (own code, sympy)."""
import sympy as sp, numpy as np
r,a,b=sp.symbols('r a b',positive=True); pi=sp.pi
Xa,Xb=1-a**2,1-b**2; m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2)
E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r**2+a**2)*(r**2+b**2)/(2*r*Xa*Xb)
T=r*(1+r**2)/(2*pi)*(1/(r**2+a**2)+1/(r**2+b**2))-1/(2*pi*r); O1=a*(1+r**2)/(r**2+a**2); O2=b*(1+r**2)/(r**2+b**2)
print('first law:',[sp.simplify(sp.diff(E,v)-T*sp.diff(S,v)-O1*sp.diff(J1,v)-O2*sp.diff(J2,v)) for v in (r,a,b)])
print('Omega1-1 identity:',sp.simplify(O1-1-(a-r**2)*(1-a)/(r**2+a**2)))
# rank 2 b=0 and rank 4 seeds
s={r:sp.sqrt(a)}; B0=lambda q:sp.simplify(q.subs(b,0).subs(s))
print('(1.1):',sp.simplify(B0(J1)-pi*a**2/(4*(1-a)**2)),sp.simplify(B0(E-J1)-pi*a*(3+a)/(8*(1-a))),sp.simplify(B0(S)-pi**2*a**sp.Rational(3,2)/(2*(1-a))),sp.simplify(B0(T)-(1+a)/(2*pi*sp.sqrt(a))))
R4=lambda q:sp.simplify(q.subs(b,a).subs(s))
print('(1.2):',sp.simplify(R4(J1)-pi*a**2/(4*(1-a)**3)),sp.simplify(R4(E-J1-J2)-pi*a*(3-a)/(8*(1-a)**2)),sp.simplify(R4(S)-pi**2*a**sp.Rational(3,2)/(2*(1-a)**2)),sp.simplify(R4(T)-1/(2*pi*sp.sqrt(a))))
# membrane limit a->1 at fixed r,b with e=Omega1-1
e=O1-1; lim=lambda q:sp.factor(sp.limit(sp.cancel(sp.together(q)),a,1))
K=lim(2*pi*T); f=lim(e**2*J1); Se=lim(e*S); Je=lim(e*J2); D=lim(e*(E-J1)); Ph=lim(e*(E-T*S-O1*J1-O2*J2))
chk=dict(kappa=K-(r+r*(1+r**2)/(r**2+b**2)-1/r), fK=f-pi*(r**2+b**2)*(1-r**2)**2/(16*r**2*Xb), SeK=Se-pi**2*(r**2+b**2)*(1-r**2)/(4*r*Xb), JeK=Je-pi*b*(1+r**2)*(r**2+b**2)*(1-r**2)/(8*r**2*Xb**2), Phi_eq_f=Ph-f, D=D-(2*f+K*Se/(2*pi)+O2*Je), ratio=Se*D/(pi*(D**2-Je**2))-2*r/(1+r**2))
print('membranes:',{k:sp.simplify(v)==0 for k,v in chk.items()})
print('   D_K =',sp.factor(D),'  Je/D =',sp.factor(sp.simplify(Je/D)))
# S*_K asymptotics from seeds with Omega1=1, a->1 (r^2=a)
l=lambda q:sp.simplify(sp.limit(sp.simplify(q.subs(s)*(1-a)),a,1)); d,ss,j=l(E-J1),l(S),l(J2); jj=sp.simplify(sp.limit(sp.simplify(J1.subs(s)*(1-a)**2),a,1))
print('seed limit: S-pi(D^2-J2^2)/D =',sp.simplify(ss-pi*(d**2-j**2)/d),' J2/D =',sp.simplify(j/d),'  J1/[(1-b^2)^3 D^2/(pi(1+b^2))] =',sp.simplify(jj/((1-b**2)**3*d**2/(pi*(1+b**2)))))
# merger line end, kappa=0
print('kappa=0 <=> 2r^4=b^2(1-r^2):',sp.factor(sp.together((r+r*(1+r**2)/(r**2+b**2)-1/r)*r*(r**2+b**2))-(2*r**4-b**2*(1-r**2))))
# numbers: for given Omega2 all membranes: kappa(r), ratio; maximum of ratio over membranes with kappa>=0
def mem(O,n=400000):
    rr=np.linspace(1e-4,1-1e-7,n); out=[]
    for sg in (1,-1):
        disc=(1+rr*rr)**2-4*O*O*rr*rr; ok=disc>=0; x=rr[ok]
        bb=2*O*x*x/((1+x*x)+sg*np.sqrt(disc[ok])) if O>0 else 0*x
        if O==0 and sg<0: continue
        ok2=(bb<1); x=x[ok2]; bb=bb[ok2]; k=x+x*(1+x*x)/(x*x+bb*bb)-1/x; out.append((sg,x,bb,k))
    return out
for O in (0,.5,1,1.1,1.2,1.2247,1.25,1.3,1.5):
    s_='Omega2=%.4f: '%O
    for sg,x,bb,k in mem(O):
        p=k>=0
        if p.any(): i=np.argmax(np.where(p,2*x/(1+x*x),-1)); s_+=' branch%+d: r %.4f..%.4f, kappa max %.3f, ratio max %.4f at r=%.4f b=%.4f kappa=%.4f;'%(sg,x[p].min(),x[p].max(),k.max(),2*x[i]/(1+x[i]**2),x[i],bb[i],k[i])
        else: s_+=' branch%+d: none with kappa>=0 ;'%sg
    print(s_)
