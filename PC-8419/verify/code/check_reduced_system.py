#!/usr/bin/env python3
"""CAS checks for the reduced planar system used in the Cauchy-Kowalevski step.
Coordinates (v,z), z=1/r.   g = z^{-2}[ -e^chi F dv^2 - 2 e^chi dv dz + e^{2B}dx^2+e^{-2B}dy^2 ],  F = e^chi*(1-2 m z^3).
(1) chi_z=-z B_z^2, (2) m_z=-(1/2) z^{-2} fr B_z^2 (fr=1-2 m z^3), (3) m_v=z^{-2}B_v(e^{-chi}B_v-fr B_z), (4) wave.
"""
import sympy as sp
v,z,x,y=sp.symbols('v z x y',positive=True)
chi=sp.Function('chi')(v,z); m=sp.Function('m')(v,z); B=sp.Function('B')(v,z)
fr=1-2*m*z**3
# --- A. wave equation in the form 2 d_v d_z(B/z) = z d_z( z^{-2} F B_z ), F=e^chi fr ; compare with sqrt(-g) g^{ab} d_b B divergence
g=sp.zeros(2); F=sp.exp(chi)*fr
g[0,0]=-sp.exp(chi)*F/z**2; g[0,1]=g[1,0]=-sp.exp(chi)/z**2
gi=g.inv(); sq=sp.exp(chi)/z**4      # sqrt(-det g_4)= e^chi z^{-2} * z^{-2}
X=[v,z]
box=sum(sp.diff(sq*gi[a,b]*sp.diff(B,X[b]),X[a]) for a in range(2) for b in range(2))
form=2*sp.diff(B/z,v,z)-z*sp.diff(z**-2*F*sp.diff(B,z),z)
print('A: wave eq forms proportional:', sp.simplify(box+form/z**1/z**0*1 - (box+form/z)) , sp.simplify(sp.simplify(box*(-z))-sp.simplify(form*1)) )
# --- B. remainder equation: B=b(v)+z b'(v)+ z^3 q ; Y=2q+z q_z
b=sp.Function('b')(v); q=sp.Function('q')(v,z); Fs=sp.Function('F')(v,z); ch=sp.Function('chi')(v,z)
Bq=b+z*sp.diff(b,v)+z**3*q
wave=2*sp.diff(sp.expand(Bq/z),v,z)-z*sp.diff(z**-2*Fs*sp.diff(Bq,z),z)
E2=3*(Fs-sp.exp(ch))/z       # F_z from d_z(z^{-3}F)=-3 z^{-4} e^chi
wave=sp.expand(wave.subs(sp.diff(Fs,z),E2))
Y=2*q+z*sp.diff(q,z)
W=(3*sp.exp(ch)-Fs-2)/z**2
rhs=z*Fs*sp.diff(q,z,2)+(7*Fs-3*sp.exp(ch))*sp.diff(q,z)+9*(Fs-sp.exp(ch))*q/z-sp.diff(b,v)*W/z
print('B: remainder equation residual:', sp.simplify(sp.expand(wave/z-(2*sp.diff(Y,v)-rhs))))
# --- C. constraint propagation: C := m_v - z^{-2}B_v(e^{-chi}B_v - fr B_z). Using (1),(2),(4): C_z = (something)*C
Bz,Bv=sp.diff(B,z),sp.diff(B,v)
chiz=-z*Bz**2; mz=-sp.Rational(1,2)*fr*Bz**2/z**2
C=sp.diff(m,v)-Bv*(sp.exp(-chi)*Bv-fr*Bz)/z**2
Cz=sp.diff(C,z)
Bvz=sp.Symbol('Bvz')
w4=form.subs(sp.diff(B,v,z),Bvz)
w4=w4.subs([(sp.diff(chi,z),chiz),(sp.diff(m,z),mz)])
solBvz=sp.solve(sp.expand(w4),Bvz)[0]
Cz=Cz.subs(sp.diff(m,v,z),sp.diff(mz,v))
Cz=Cz.subs(sp.diff(B,v,z),Bvz).subs([(sp.diff(chi,z),chiz),(sp.diff(m,z),mz)])
Cz=sp.simplify(sp.expand(Cz.subs(Bvz,solBvz)))
ratio=sp.simplify(Cz/C)
print('C: C_z/C =',ratio)
# --- D. boundary (Ward) identity: expansions
Q0,Q1,Q2=[sp.Function(n)(v) for n in ('Q0','Q1','Q2')]
b1,b2=sp.diff(b,v),sp.diff(b,v,2)
Bs=b+z*b1+z**3*(Q0+z*Q1+z**2*Q2)
chs=sp.integrate(sp.expand(-z*sp.diff(Bs,z)**2),z)
ech=sp.series(sp.exp(chs),z,0,7).removeO(); ech=sp.expand(ech)
coef=[sp.simplify(ech.coeff(z,j)) for j in range(7)]
print('D: z^3 coefficient of e^chi:',coef[3])
mu=sp.Function('mu')(v)
G=-3*sum(coef[j]*z**j/(j-3) for j in range(1,7) if j!=3)
Fser=1+G-2*mu*z**3
mser=sp.series((1-sp.exp(-chs)*Fser)/(2*z**3),z,0,2).removeO()
lhs=sp.expand(sp.diff(mser,v))
rh=sp.series(sp.diff(Bs,v)*(sp.exp(-chs)*sp.diff(Bs,v)-sp.exp(-chs)*Fser*sp.diff(Bs,z))/z**2,z,0,1).removeO()
dif=sp.expand(lhs-rh)
print('D: z^-1 term:',sp.simplify(dif.coeff(z,-1)),' z^0 term =>  mu_v =',sp.simplify(sp.solve(dif.coeff(z,0),sp.diff(mu,v))[0]))
