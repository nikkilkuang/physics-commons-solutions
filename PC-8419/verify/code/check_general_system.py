#!/usr/bin/env python3
"""CAS checks for the general axisymmetric Bondi system (Section 6).
   g = z^-2[ -e^chi F dv^2 - 2 e^chi dv dz + e^{2B}(dx-U dv)^2 + e^{-2B} c(x)^2 dy^2 ],  c(x)>0 arbitrary, tau=c'/c, KK=-c''/c.
 1. Ric+3g=0, components zz, zx, xx, yy  <=>  (A1)-(A4)  [= (6.2a-c)].
 2. B=b0+z b1+z^3 q, b0=beta(v,x), b1=beta_v+U0 beta_x+(U0'-tau U0)/2, U=U0(x)+z^2 V, F=1+F1 z+f2 z^2-2 m z^3+z^4 G,
    chi_x=z^2(-b1 b1_x+z^2 Xi), U_z=z E(P+z N):   (A2)<=>N_z=R, (A3)<=>(zG)_z=calG, (A4)<=>2Y_v=RHS; no negative powers of z."""
import sympy as sp, time
t0=time.time(); H=sp.Rational(1,2)
v,z,x,y=sp.symbols('v z x y',positive=True); X4=[v,z,x,y]
fun=lambda n:sp.Function(n)(v,z,x)
chi,F,U,B=map(fun,('chi','F','U','B')); c=sp.Function('c',positive=True)(x); tau=sp.diff(c,x)/c; KK=-sp.diff(c,x,2)/c
d=sp.diff; ex=sp.exp
gh=sp.zeros(4)
gh[0,0]=-ex(chi)*F+ex(2*B)*U**2; gh[0,1]=gh[1,0]=-ex(chi); gh[0,2]=gh[2,0]=-ex(2*B)*U
gh[2,2]=ex(2*B); gh[3,3]=ex(-2*B)*c**2
g=gh/z**2; gi=sp.simplify(g.inv())
G4=[[[sp.expand(sp.simplify(sum(gi[a,e]*(d(g[e,b],X4[f])+d(g[e,f],X4[b])-d(g[b,f],X4[e])) for e in range(4))/2)) for f in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,f):
    e=0
    for a in range(4):
        e+=d(G4[a][b][f],X4[a])-d(G4[a][b][a],X4[f])
        for m in range(4): e+=G4[a][a][m]*G4[m][b][f]-G4[a][f][m]*G4[m][b][a]
    return e
Ezz=Ric(1,1); Ezx=Ric(1,2); Exx=Ric(2,2)+3*g[2,2]; Eyy=Ric(3,3)+3*g[3,3]
Tr=ex(-2*B)*Exx+ex(2*B)/c**2*Eyy; TF=ex(-2*B)*Exx-ex(2*B)/c**2*Eyy
A1=d(chi,z)+z*d(B,z)**2
A2=d(z**-2*ex(2*B-chi)*d(U,z),z)-(-2*z**-2*(d(B,x,z)-2*d(B,x)*d(B,z)+2*tau*d(B,z))+z**-4*d(z**2*d(chi,x),z))
A3=2*z**2*d(z**-3*F,z)-(-6*ex(chi)/z**2+4*(tau*U+d(U,x))/z-d(U,x,z)-tau*d(U,z)+ex(2*B-chi)*d(U,z)**2/2
   +ex(chi-2*B)*(4*d(B,x)**2-2*d(B,x)*d(chi,x)-6*tau*d(B,x)-2*d(B,x,2)+d(chi,x)**2/2+tau*d(chi,x)+d(chi,x,2)-2*KK))
A4=2*z*d(B/z,v,z)-(z**2*d(z**-2*F*d(B,z),z)-(-2*d(B,x)*U/z+d(B,x)*d(U,z)+2*d(B,x,z)*U+tau*d(B,z)*U+d(B,z)*d(U,x))
   +(d(U,x)-tau*U)/z-(d(U,x,z)-tau*d(U,z))/2+ex(2*B-chi)*d(U,z)**2/4+ex(chi-2*B)*(d(chi,x)**2/4-tau*d(chi,x)/2+d(chi,x,2)/2))
zero=lambda e: sp.simplify(sp.expand(sp.expand(e)))
print('1. zz:',zero(Ezz+2*A1/z),' zx:',zero(Ezx-z**2*A2/2),' trace:',zero(Tr-ex(-chi)*A3),' tracefree:',zero(TF-2*ex(-chi)*A4), f'({time.time()-t0:.0f}s)')
# --- 2. remainder form
be=sp.Function('beta')(v,x); U0=sp.Function('U0')(x); m=sp.Function('m')(v,x); q,Nn,V,Gg,Xi=map(fun,('q','N','V','G','Xi'))
b0=be; b1=d(be,v)+U0*d(be,x)+(d(U0,x)-tau*U0)*H; b0x=d(b0,x); b1x=d(b1,x)
Bq=b0+z*b1+z**3*q; qx=d(q,x); A=3*q+z*d(q,z); Y=2*q+z*d(q,z); Ax=d(A,x); Bz=b1+z**2*A; Bzx=b1x+z**2*Ax; E=ex(chi-2*Bq)
XX=-b1*b1x+z**2*Xi; P=2*(b1x-2*b0x*b1+2*tau*b1); ph=b1*Ax+b1x*A+z**2*A*Ax
Rh=-2*Ax+4*b0x*A-4*tau*A+4*z*(b1x*A+b1*qx)+4*z**3*qx*A+2*z*Xi-2*z*ph
F1=-(d(U0,x)+tau*U0); f2=-3*H*b1**2+ex(-2*b0)*(KK+d(b0,x,2)+3*tau*b0x-2*b0x**2)
Uq=U0+z**2*V; Uz=z*E*(P+z*Nn); Vz=(Uz-2*z*V)/z**2; Fq=1+F1*z+f2*z**2-2*m*z**3+z**4*Gg
def rules(e):
    e=e.subs(U,Uq).subs(F,Fq).subs(B,Bq).doit()
    for _ in range(3):
        e=e.subs([(d(V,x,z),d(Vz,x)),(d(V,z),Vz),(d(chi,x,2),d(z**2*XX,x)),(d(chi,x,z),-2*z*Bz*Bzx),(d(chi,z,x),-2*z*Bz*Bzx),(d(chi,x),z**2*XX),(d(chi,z),-z*Bz**2)]).doit()
    # Xi = -2 I_3[ph]  =>  z Xi_z = -2 ph - 4 Xi   (consistency chi_xz=chi_zx)
    return e.subs(d(Xi,z),(-2*ph-4*Xi)/z).doit()
print('   chi_xz consistency:',zero(rules(d(z**2*XX,z))+2*z*Bz*Bzx))
e=rules(A2)-(d(Nn,z)-Rh); print('2. (A2)<=>N_z=R, residual:',zero(rules(e)), f'({time.time()-t0:.0f}s)')
e2=lambda w:(ex(w)-1-w)/w**2
# calG: E Q-part. Q=Q0+z Q1+z^2 Q2, e^{2 b0}E = 1-2 z b1+z^2 E2
Q0=4*b0x**2-6*tau*b0x-2*d(b0,x,2)-2*KK; Q1=8*b0x*b1x-6*tau*b1x-2*d(b1,x,2)
Q2=4*b1x**2+8*z*qx*b0x+8*z**2*qx*b1x+4*z**4*qx**2-2*(b0x+z*b1x+z**3*qx)*XX-6*tau*z*qx-2*z*d(q,x,2)+z**2*XX**2/2+tau*XX+d(XX,x)
E0=ex(2*b0)*E; E1=(E0-1)/z; E2=(E0-1+2*z*b1)/z**2
V1=(V-P*ex(-2*b0)/2)/z; ghat=(ex(chi)-1+b1**2*z**2/2)/z**4
calG=-3*ghat+d(V1,x)+tau*V1-(d(Vz,x)+tau*Vz)/2+E*(P+z*Nn)**2/4+ex(-2*b0)/2*(E0*Q2+E1*Q1+E2*Q0)
e=rules(A3)-2*z**2*(d(z*Gg,z)-calG); print('   (A3)<=>(zG)_z=calG, residual:',zero(rules(e)), f'({time.time()-t0:.0f}s)')
GG=2*Gg+z*d(Gg,z)          # = G + calG
rhs=(Fq*d(A,z)+2*F1*A-2*U0*d(Y,x)+2*z*A*(f2-2*m*z+z**2*Gg)+Bz*(-2*m+z*GG)-b0x*Vz-(b1x+z**2*qx)*(2*V+z*Vz)-2*z**2*d(Y,x)*V-Bz*(d(V,x)+tau*V)
     -(d(Vz,x)-tau*Vz)/2+E*(P+z*Nn)**2/4+E*(z**2*XX**2/4-tau*XX/2+d(XX,x)/2))
e=rules(A4)-z**2*(2*d(Y,v)-rhs); print('   (A4)<=>2Y_v=RHS, residual:',zero(rules(e)), f'({time.time()-t0:.0f}s)')
