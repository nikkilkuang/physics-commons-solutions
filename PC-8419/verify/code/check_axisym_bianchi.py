#!/usr/bin/env python3
"""Hierarchy (Bondi lemma) for the axisymmetric ansatz
   g = z^-2[ -e^chi F dv^2 - 2 e^chi dv dz + e^{2B}(dx-U dv)^2 + e^{-2B} c(x)^2 dy^2 ].
Let E = Ric + 3 g and suppose the main equations E_zz=E_zx=E_xx=E_yy=0 hold.  From the contracted Bianchi identity
   div(E - (1/2) g tr E) = 0  we derive ODEs in z for the remaining components P=E_vz, Q=E_vx, S=E_vv."""
import sympy as sp
v,z,x,y=sp.symbols('v z x y',real=True); X=[v,z,x,y]
chi,F,U,B,P,Q,Sg=[sp.Function(n)(v,z,x) for n in ('chi','F','U','B','P','Q','S')]; c=sp.Function('c')(x)
gh=sp.zeros(4)
gh[0,0]=-sp.exp(chi)*F+sp.exp(2*B)*U**2; gh[0,1]=gh[1,0]=-sp.exp(chi); gh[0,2]=gh[2,0]=-sp.exp(2*B)*U
gh[2,2]=sp.exp(2*B); gh[3,3]=sp.exp(-2*B)*c**2
g=gh/z**2; gi=sp.simplify(g.inv())
print('g^{vv}, g^{vx} =',gi[0,0],gi[0,2])
G=[[[sp.expand(sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],X[e])+sp.diff(g[d,e],X[b])-sp.diff(g[b,e],X[d])) for d in range(4))/2)) for e in range(4)] for b in range(4)] for a in range(4)]
E=sp.zeros(4); E[0,1]=E[1,0]=P; E[0,2]=E[2,0]=Q; E[0,0]=Sg
tr=sum(gi[a,b]*E[a,b] for a in range(4) for b in range(4)); T=E-g*tr/2
def cov(k,a,b): return sp.diff(T[a,b],X[k])-sum(G[l][k][a]*T[l,b]+G[l][k][b]*T[a,l] for l in range(4))
def div(b): return sp.simplify(sum(gi[k,a]*cov(k,a,b) for k in range(4) for a in range(4)))
print('nu=z :',div(1))
dx=div(2).subs(P,0).doit(); print('nu=x with P=0:',sp.simplify(dx), '   [= -e^{-chi} z^4 d_z(Q/z^2) ? diff:',sp.simplify(dx+sp.exp(-chi)*z**4*sp.diff(Q/z**2,z)),']')
dv=div(0).subs(P,0).subs(Q,0).doit(); print('nu=v with P=Q=0:',sp.simplify(dv),'   [diff from -e^{-chi} z^4 d_z(S/z^2):',sp.simplify(dv+sp.exp(-chi)*z**4*sp.diff(Sg/z**2,z)),']')
