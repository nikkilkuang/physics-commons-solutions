#!/usr/bin/env python3
"""Third, independent derivation of the limit system of Prop. 11 / (5.10) from the LINEARISED static vacuum equations
in conformal form (g = (1-2 eps v) delta, v harmonic in the slab), first sheet = plane, second sheet = graph of h*alpha(x).
First sheet moves by (xi+, q), second by (eta, zeta) in the flat conformal metric.
  sheet 1: L_xi delta = 2 v0 delta,  Lap q = -2p ,  T+ = -(Hess q - 1/2 Lap q delta), p = d_s v|_0.
  sheet 2: sym grad eta + h sym(grad alpha (x) grad zeta) = v^- delta,  v^- = v0 + h alpha p,  Lap zeta = 2 p^- = -2p.
  T+ + T- = Hess(zeta-q) (=0 up to affine functions).
With eta = xi + h kappa: sym grad kappa = -sym(grad alpha (x) grad q) + alpha p delta =: E.
Claim: Saint-Venant compatibility of E (Lap tr E - div div E = 0)  <=>  div div(alpha T+) = 0."""
import sympy as sp
x,y=sp.symbols('x y'); c=(x,y)
q=sp.Function('q')(x,y); al=sp.Function('alpha')(x,y)
D=lambda f,i:sp.diff(f,c[i])
lapq=D(D(q,0),0)+D(D(q,1),1); p=-lapq/2
T=[[-(sp.diff(q,c[i],c[j])-(lapq/2 if i==j else 0)) for j in range(2)] for i in range(2)]
print("trace T:",sp.simplify(T[0][0]+T[1][1])," div T - dp:",[sp.simplify(sum(D(T[i][j],i) for i in range(2))-D(p,j)) for j in range(2)])
E=[[-(D(al,i)*D(q,j)+D(al,j)*D(q,i))/2+(al*p if i==j else 0) for j in range(2)] for i in range(2)]
comp=sum(sp.diff(E[0][0]+E[1][1],c[k],2) for k in range(2))-sum(sp.diff(E[i][j],c[i],c[j]) for i in range(2) for j in range(2))
dd=sum(sp.diff(al*T[i][j],c[i],c[j]) for i in range(2) for j in range(2))
print("compatibility(E) - div div(alpha T) =",sp.simplify(sp.expand(comp-dd)))
# (4.17): alpha T+ must be a symmetrised gradient.  alpha T+ = -E - sym grad(alpha grad q) identically, and E = sym grad kappa.
print("alpha T+ + E + sym grad(alpha grad q) =",[sp.simplify(sp.expand(al*T[i][j]+E[i][j]+(sp.diff(al*D(q,j),c[i])+sp.diff(al*D(q,i),c[j]))/2)) for (i,j) in [(0,0),(0,1),(1,1)]])
# cancellation of all terms linear in the static perturbation in the gap equation (note after (3.11)), order eps*h:
# a = h alpha + eps(zeta-q) - eps h alpha v0 ; Lap zeta = 2 p^- + h v0 Lap alpha ; Lap q = -2p ; p^- = -p + h <grad alpha, grad v0>
v0=sp.Function('v0')(x,y); h=sp.symbols('h')
lap=lambda f: sp.diff(f,x,2)+sp.diff(f,y,2)
dot=lambda f,g: D(f,0)*D(g,0)+D(f,1)*D(g,1)
pm=sp.Function('pp')(x,y)   # p on sheet 1
lapz=2*(-pm+h*dot(al,v0))+h*v0*lap(al); lapqq=-2*pm
expr=lapz-lapqq-h*lap(al*v0)
print("order eps of Lap a - (H+H o sigma):",sp.simplify(sp.expand(expr).subs({sp.diff(v0,x,2):-sp.diff(v0,y,2)}).doit()))
