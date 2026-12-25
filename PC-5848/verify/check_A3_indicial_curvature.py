#!/usr/bin/env python3
"""Check A3 (exact rational arithmetic): the rho^{-2} indicial solutions of Hintz's gauge-fixed operator on Minkowski space,
  L h = D Ric(h) + delta^*_{E^C} delta_{E^Ups} G h ,   (arXiv:2606.28253, Def. 4.1 (gauge), Def. 4.2 (constraint damping))
of scalar type l=2 (s2) and vector type l=2 (v2), stationary and homogeneous of degree 2 in x (these are the leading terms of
h_{b,s2}^{(-2)}, h_{b,v2}^{(-2)}).  We verify that the solution space is 1-dimensional (for each fixed l=2 harmonic), that it satisfies
D Ric = 0 and the gauge condition, and that its linearised curvature is the CONSTANT tidal tensor (E or B), nonzero.
Conventions:  c^Ups = dt/r,  E^Ups h = -g^U( 2 i_{c#} h - (1-e^U) c tr h );  c^C=(dt - v dr)/r, E^C w = g^C( 2 c^C (x)_s w - (1-e^C) gbar i_{c#} w ),
(delta h)_mu = -d^nu h_{mu nu},  delta^* w = sym grad."""
import sympy as sp, itertools
x,y,w=sp.symbols('x y w'); X=[None,x,y,w]
R=sp.sqrt(x**2+y**2+w**2)
Q=sp.Rational
gU,eU,gC,eC,vC=Q(1,10),Q(1,7),Q(3,2),Q(1,5),Q(1,3)
C=sp.Matrix([[Q(3,10),Q(1,7),Q(-2,9)],[Q(1,7),Q(-9,10),Q(4,11)],[Q(-2,9),Q(4,11),Q(6,10)]])
xv=sp.Matrix([x,y,w]); eta=sp.diag(-1,1,1,1)
d=lambda mu,F: sp.Integer(0) if mu==0 else sp.diff(F,X[mu])
Cx=C*xv; Phi=(xv.T*Cx)[0]
def basis_s():
    B=[]
    def mk(tt=0,ti=None,ij=None):
        h=sp.zeros(4); h[0,0]=tt
        for i in range(3):
            if ti is not None: h[0,i+1]=h[i+1,0]=ti[i]
            for j in range(3):
                if ij is not None: h[i+1,j+1]=ij[i,j]
        return h
    B.append(mk(tt=Phi)); B.append(mk(ti=[Phi*xv[i]/R for i in range(3)])); B.append(mk(ti=[R*Cx[i] for i in range(3)]))
    B.append(mk(ij=Phi*sp.eye(3))); B.append(mk(ij=Phi*xv*xv.T/R**2)); B.append(mk(ij=Cx*xv.T+xv*Cx.T)); B.append(mk(ij=R**2*C))
    return B
def basis_v():
    V=xv.cross(Cx)
    J=sp.Matrix(3,3,lambda i,j: sp.diff(V[j],xv[i]))
    B=[]
    h=sp.zeros(4)
    for i in range(3): h[0,i+1]=h[i+1,0]=V[i]
    B.append(h)
    for M in [(V*xv.T+xv*V.T)/R, R*(J+J.T)]:
        h=sp.zeros(4)
        for i in range(3):
            for j in range(3): h[i+1,j+1]=M[i,j]
        B.append(h)
    return B
def tr(h): return -h[0,0]+h[1,1]+h[2,2]+h[3,3]
def DRic(h):
    T=tr(h); dv=[sum(eta[l,l]*d(l,h[l,n]) for l in range(4)) for n in range(4)]
    return sp.Matrix(4,4,lambda m,n: Q(1,2)*(-sum(d(k,d(k,h[m,n])) for k in range(1,4))-d(m,d(n,T))+d(m,dv[n])+d(n,dv[m])))
cU=[1/R,0,0,0]; cUs=[-1/R,0,0,0]
cC=[1/R]+[-vC*xv[i]/R**2 for i in range(3)]; cCs=[-1/R]+[-vC*xv[i]/R**2 for i in range(3)]
def gauge(h):    # delta_{E^Ups} G h
    G=h-Q(1,2)*eta*tr(h); trG=tr(G)
    return [-sum(eta[l,l]*d(l,G[l,m]) for l in range(4)) - gU*(2*sum(cUs[l]*G[l,m] for l in range(4))-(1-eU)*cU[m]*trG) for m in range(4)]
def dstar(om):
    ic=sum(cCs[l]*om[l] for l in range(4))
    return sp.Matrix(4,4,lambda m,n: Q(1,2)*(d(m,om[n])+d(n,om[m]))+gC*(cC[m]*om[n]+cC[n]*om[m]-(1-eC)*eta[m,n]*ic))
pts=[{x:Q(1),y:Q(2),w:Q(2)},{x:Q(2),y:Q(-3),w:Q(6)},{x:Q(-1),y:Q(4),w:Q(8)},{x:Q(4),y:Q(4),w:Q(-7)}]   # |x| rational
def ex(e):
    """exact rational value (all radicals are perfect squares at the chosen points)"""
    e=sp.sympify(e)
    if not e.is_Rational: e=sp.radsimp(sp.simplify(e))
    assert e.is_Rational, e
    return e
def riem(h,m,n,k,l): return Q(1,2)*(d(n,d(k,h[m,l]))+d(m,d(l,h[n,k]))-d(m,d(k,h[n,l]))-d(n,d(l,h[m,k])))
def analyse(name,B,expE,expB):
    ops=[DRic(b)+dstar(gauge(b)) for b in B]
    rows=[]
    for p in pts:
        for m in range(4):
            for n in range(m,4): rows.append([ex(o[m,n].subs(p)) for o in ops])
    M=sp.Matrix(rows); ns=M.nullspace()
    print(name,": #unknowns",len(B),", dim ker =",len(ns))
    assert len(ns)==1
    v=ns[0]; h=sp.zeros(4)
    for c,b in zip(v,B): h+=c*b
    print("   coefficients:",[str(c) for c in v])
    p=pts[1]
    assert all(sp.simplify(e.subs(q_))==0 for q_ in pts for e in list(DRic(h))+list(gauge(h)))
    print("   D Ric = 0:",all(sp.simplify(e.subs(p))==0 for e in DRic(h)),"  gauge condition:",all(sp.simplify(e.subs(p))==0 for e in gauge(h)))
    for p in pts[:2]:
        E=sp.Matrix(3,3,lambda i,j: ex(riem(h,0,i+1,0,j+1).subs(p)))
        lc=sp.LeviCivita
        Bm=sp.Matrix(3,3,lambda i,j: ex(sum(Q(1,2)*lc(j,k,l)*riem(h,0,i+1,k+1,l+1) for k in range(3) for l in range(3)).subs(p)))
        rE=[ex(E[i,j]/C[i,j]) for i in range(3) for j in range(3)]; rB=[ex(Bm[i,j]/C[i,j]) for i in range(3) for j in range(3)]
        print("   at",tuple(p.values()),": E_ij/C_ij =",set(rE)," B_ij/C_ij =",set(rB)); assert set(rE)=={expE} and set(rB)=={expB}
import sys
which=sys.argv[1] if len(sys.argv)>1 else 'both'
if which in('s','both'): analyse("s2",basis_s(),Q(-21,32),Q(0))
if which in('v','both'): analyse("v2",basis_v(),Q(0),Q(-45))
print("ALL OK")
