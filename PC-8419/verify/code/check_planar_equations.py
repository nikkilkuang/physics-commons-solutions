#!/usr/bin/env python3
"""CAS check of the planar-symmetric vacuum equations (Lambda=-3), ingoing Bondi/EF gauge
   g = -e^{2chi} f dv^2 + 2 e^{chi} dv dr + r^2 (e^{2B} dx^2 + e^{-2B} dy^2),  f = r^2 - 2 m/r,
   chi, m, B functions of (v,r).  Claim: Ric = -3 g  <=>
     (1) chi_r = r B_r^2
     (2) m_r   = (r^2/2) f B_r^2
     (3) m_v   = r^2 ( e^{-chi} B_v^2 + f B_r B_v )
     (4) d_v(r^2 B_r) + d_r(r^2 B_v) + d_r(e^{chi} r^2 f B_r) = 0
   and (2)+(1) => d_r(r e^{chi} f) = 3 r^2 e^{chi}.
"""
import sympy as sp
v,r,x,y=sp.symbols('v r x y',real=True)
chi=sp.Function('chi')(v,r); m=sp.Function('m')(v,r); B=sp.Function('B')(v,r)
f=r**2-2*m/r
X=[v,r,x,y]
g=sp.zeros(4)
g[0,0]=-sp.exp(2*chi)*f; g[0,1]=g[1,0]=sp.exp(chi); g[2,2]=r**2*sp.exp(2*B); g[3,3]=r**2*sp.exp(-2*B)
gi=sp.simplify(g.inv())
def Gam(a,b,c): return sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2
G=[[[sp.simplify(Gam(a,b,c)) for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c):
    e=0
    for a in range(4):
        e+=sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])
        for d in range(4): e+=G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a]
    return e
E=sp.Matrix(4,4,lambda b,c: sp.simplify(Ric(b,c)+3*g[b,c]))
# impose the claimed system
Br,Bv=sp.diff(B,r),sp.diff(B,v)
chir=r*Br**2; mr=sp.Rational(1,2)*r**2*f*Br**2; mv=r**2*(sp.exp(-chi)*Bv**2+f*Br*Bv)
# (4) solved for B_vr
Bvr_sym=sp.Symbol('Bvr')
wave=sp.diff(r**2*Br,v)+sp.diff(r**2*Bv,r)+sp.diff(sp.exp(chi)*r**2*f*Br,r)
wave=wave.subs(sp.diff(B,v,r),Bvr_sym)
def red(e):
    e=sp.expand(e)
    # second derivatives of chi and m replaced through first-order system
    subs2=[(sp.diff(chi,r,2),sp.diff(chir,r)),(sp.diff(chi,v,r),sp.diff(chir,v)),
           (sp.diff(m,r,2),sp.diff(mr,r)),(sp.diff(m,v,r),sp.diff(mr,v)),(sp.diff(m,v,2),sp.diff(mv,v))]
    e=e.subs(subs2)
    for _ in range(2):
        e=e.subs([(sp.diff(chi,r),chir),(sp.diff(m,r),mr),(sp.diff(m,v),mv)])
    e=e.subs(sp.diff(B,v,r),Bvr_sym)
    w=wave.subs([(sp.diff(chi,r),chir),(sp.diff(m,r),mr)])
    sol=sp.solve(w,Bvr_sym)[0]
    return sp.simplify(e.subs(Bvr_sym,sol))
print('Ric+3g components modulo system (1)-(4):')
ok=True
for b in range(4):
    for c in range(b,4):
        val=red(E[b,c]); ok&=(val==0); print((b,c),val)
print('ALL ZERO:',ok)
# derived identity
F=sp.exp(chi)*f
d=sp.simplify((sp.diff(r*F,r)-3*r**2*sp.exp(chi)).subs(sp.diff(m,r),mr).subs(sp.diff(chi,r),chir))
print('d_r(r e^chi f)-3 r^2 e^chi =',d)
# exact linear solution on AdS (chi=0,m=0): B = b(v)+ b'(v)/r
b=sp.Function('b')(v)
Bl=b+sp.diff(b,v)/r
w=sp.diff(r**2*sp.diff(Bl,r),v)+sp.diff(r**2*sp.diff(Bl,v),r)+sp.diff(r**4*sp.diff(Bl,r),r)
print('linear AdS solution residual:',sp.simplify(w))
