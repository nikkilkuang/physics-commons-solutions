"""Exact statements behind the limit Omega1 -> 1 (Sec. 6.6 of solution.md), with e=Omega1-1:
 1. the background of nullgeom.py solves R_ab=-4g_ab and is the limit a -> 1 of AdS5 in ring coordinates (sympy);
 2. Kerr-AdS5 for a -> 1 at fixed r,b (membrane): limits of kappa, Omega2, e S, e^2 J1, e J2, e Phi, and S/S*_K = 2r/(1+r^2) (sympy);
    for Omega2>1: (1+r^2)/(2r)-Omega2 = (1+r^2)(r-b)^2/(2r(r^2+b^2)) >= 0, so S/S*_K <= 1/Omega2;  kappa >= 0 means b^2 <= 2r^4/(1-r^2), and on the boundary kappa=0 Omega2^2=2(1-r^2), so Omega2 < sqrt 2;
    largest kappa for given Omega2 (numerically): below it there are two membranes for each kappa;  all membranes with kappa >= 0 satisfy the condition on J1 under which (6.3) holds;
 3. S*_K -> pi (D^2-J2^2)/D for D=E-J1 -> infinity, J1 ~ D^2, J2 ~ D (sympy for the seed holes; numerically against gg_entropy.py)."""
import sympy as sp, numpy as np
t,z,p,x,Y,w,O2=sp.symbols('t z phi x Y w O2'); X=[t,z,p,x,Y]; W=x+Y; G0=1+2*x*Y+Y**2-2*w*Y**2; Z=sp.simplify
g=sp.zeros(5); g[0,0]=-G0+(1-x**2)*O2**2; g[0,1]=g[1,0]=Y**2; g[0,2]=g[2,0]=(1-x**2)*O2; g[2,2]=1-x**2; g[3,3]=1/(1-x**2); g[4,4]=1/Y**2; g=g/W**2          # co-rotating: z_inf=z+w t, phi_inf=phi+O2 t
gi=g.inv().applyfunc(Z); G=[[[Z(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]
ric=lambda b,c: Z(sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(5)) for a in range(5)))
z0=all(Z(ric(b,c)+4*g[b,c])==0 for b in range(5) for c in range(b,5)); print('1. R_ab+4g_ab=0:',z0); assert z0
a,r,b=sp.symbols('a r b',positive=True); y=-Y*(1+a**2)/(1-a**2); Wf=x*(1+a**2)-y*(1-a**2); R1=4*a**2*(y**2-1)/Wf**2; R2=4*a**2*(1-x**2)/Wf**2; R=2*a/(1-a**2); lim=lambda q:Z(sp.limit(Z(q),a,1))
q=[lim((-(1+R1+R2)+R1)*W**2)+(1+2*x*Y+Y**2),lim(R1/R**2*W**2)-Y**2,lim(R1/R**4*W**2),lim(4*a**2/Wf**2/(y**2-1)*((1+a**2)/(1-a**2))**2*W**2)-1/Y**2,lim(4*a**2/Wf**2*W**2)-1]          # tt, tz, zz, YY, (x,phi) with psi=t+z/R^2
print('   a -> 1 of the ring coordinates: g_tt,g_tz,g_zz,g_YY,g_xx agree:',[Z(v)==0 for v in q]); assert all(Z(v)==0 for v in q)
Xa,Xb=1-a**2,1-b**2; m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2); E=sp.pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=sp.pi*a*m/(2*Xa**2*Xb); J2=sp.pi*b*m/(2*Xa*Xb**2); S=sp.pi**2*(r**2+a**2)*(r**2+b**2)/(2*r*Xa*Xb)
k=r*(1+r**2)*(1/(r**2+a**2)+1/(r**2+b**2))-1/r; e=(a-r**2)*(1-a)/(r**2+a**2); o2=b*(1+r**2)/(r**2+b**2); Phi=E-k*S/(2*sp.pi)-(1+e)*J1-o2*J2; L=lambda q:sp.factor(sp.limit(sp.cancel(sp.together(q)),a,1))
K,f,s,j,F=L(k),L(e**2*J1),L(e*S),L(e*J2),L(e*Phi); D=2*f+K*s/(2*sp.pi)+o2*j
c=dict(kappa=K-(r+r*(1+r**2)/(r**2+b**2)-1/r),f=f-sp.pi*(r**2+b**2)*(1-r**2)**2/(16*r**2*Xb),Se=s-sp.pi**2*(r**2+b**2)*(1-r**2)/(4*r*Xb),Je=j-sp.pi*b*(1+r**2)*(r**2+b**2)*(1-r**2)/(8*r**2*Xb**2),Phi=F-f,D=D-L(e*(E-J1)),ratio=s*D/(sp.pi*(D**2-j**2))-2*r/(1+r**2))
print('2. Kerr membrane formulas:',{n:Z(v)==0 for n,v in c.items()}); assert all(Z(v)==0 for v in c.values())
i1=Z((1+r**2)/(2*r)-o2-(1+r**2)*(r-b)**2/(2*r*(r**2+b**2))); i2=Z(K*r*(r**2+b**2)-(2*r**4-b**2*(1-r**2))); bx=sp.sqrt(2*r**4/(1-r**2)); i3=Z(o2.subs(b,bx)**2-2*(1-r**2)); print('   Omega2>1: S/S*_K <= 1/Omega2:',i1==0,'; kappa >= 0 <=> b^2 <= 2r^4/(1-r^2):',i2==0,'; kappa=0: Omega2^2=2(1-r^2):',i3==0); assert i1==i2==i3==0
u=Z(j/D); B=sp.symbols('B'); x2=r**2; i4=Z(f*sp.pi*(1+u**2)/((1-u**2)**3*D**2)-4*x2*(1+b**2)/((1+x2)**2*(x2+b**2))); Fc=4*x2*(1+B)-(1+x2)**2*(x2+B)      # Fc>=0 (linear in B=b^2): condition J1 >= (1-u^2)^3 D^2/(pi(1+u^2)) of (6.3)
i5=[Z(Fc.subs(B,0)-x2*(1-x2)*(3+x2)),Z(Fc.subs(B,2*x2**2/(1-x2))-x2*(1-x2)*(3-x2)),Z(Fc.subs(B,1)-(1-x2)*(x2**2+4*x2-1))]; print('   condition on J1 in (6.3) for membranes: J1/bound=4r^2(1+b^2)/((1+r^2)^2(r^2+b^2)):',i4==0,'; >= 1 at b=0, at kappa=0 and (r^2 >= 1/2) at b=1, so for all kappa >= 0:',[v==0 for v in i5]); assert i4==0 and all(v==0 for v in i5)
def curve(o,n=400001):          # the membranes with Omega2=o>1: r from 0 to the double root b=r and, on the second root, back
    r0=o-np.sqrt(o*o-1); t=np.linspace(1e-4,1,n); rr=r0*np.sin(t*np.pi/2); d=np.sqrt(np.maximum((1+rr**2)**2-4*o*o*rr**2,0)); out=[]
    for bb in (2*o*rr**2/(1+rr**2+d),((1+rr**2+d)/(2*o))[::-1]): x=rr if not out else rr[::-1]; out.append(np.array([x,bb,x+x*(1+x*x)/(x*x+bb*bb)-1/x]))
    q=np.hstack(out); return q[:,(q[1]<1)&(q[2]>=0)]
for o in (1.05,1.1,1.15,1.2,1.25,1.3):
    q=curve(o); i=int(np.argmax(q[2])); up=(np.diff(q[2])>0); print('   Omega2=%.2f: largest kappa %.3f, there S/S*_K=%.3f; one maximum of kappa along the curve: %s; largest S/S*_K %.3f'%(o,q[2,i],2*q[0,i]/(1+q[0,i]**2),bool(up[:i].all() and not up[i:].any()),(2*q[0]/(1+q[0]**2)).max()))
h={r:sp.sqrt(a)}; l=lambda q:sp.simplify(sp.limit(sp.simplify(q.subs(h)*(1-a)),a,1)); d,s,j=l(E-J1),l(S),l(J2); v=Z(s-sp.pi*(d**2-j**2)/d); print('3. seed holes Omega1=1, a -> 1: S-pi(D^2-J2^2)/D =',v,'; J2/D =',Z(j/d)); assert v==0
from gg_entropy import sstar_d
for D in (1e2,1e3,1e4,1e5):
    m=0
    for u in (0.,.2,.5,.8):
        for q in (.35,.5,1.,3.): J=u*D; m=max(m,abs(float(sstar_d(np.array([D-J]),np.array([q*D*D]),np.array([J]))[0])/(np.pi*(D*D-J*J)/D)-1))
    print('   D=%.0e: largest relative deviation of S*_K from pi(D^2-J2^2)/D %.1e'%(D,m))
