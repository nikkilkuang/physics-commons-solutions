"""Equality case of (0.1) (Remark 3 of Section 0): the maximal slice of extreme Reissner-Nordstrom with
   g = a^2 dr^2 + r^2 dOmega^2,  a^-2 = (1-Q/r)^2 + P^2/r^4,  K = (P/r^3)(3 nu nu - g),  E = Q/r^2 nu,  B = 0,   r >= Q,  P > 0.
Checks, from the metric components (nothing is assumed about the curvature): tr K = 0, div K = 0, div E = 0, R = |K|^2 + 2|E|^2,
m_ADM = Q, theta_+ = 0 and H = 2P/Q^3 > 0 on {r=Q}, J = 0; so m^2 = Q^2 = (Q^2+sqrt(Q^4+4J^2))/2.   Runtime: a few seconds."""
import sympy as sp
r,th,ph=sp.symbols('r theta phi',positive=True); Q,P=sp.symbols('Q P',positive=True)
x=[r,th,ph]; ai2=(1-Q/r)**2+P**2/r**4                       # a^{-2}
g=sp.diag(1/ai2,r**2,r**2*sp.sin(th)**2); gi=g.inv()
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],x[k])+sp.diff(g[l,k],x[j])-sp.diff(g[j,k],x[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
def ric(j,k): return sum(sp.diff(G[i][j][k],x[i])-sp.diff(G[i][j][i],x[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(3)) for i in range(3))
R=sp.simplify(sum(gi[j,j]*ric(j,j) for j in range(3)))
nu_=sp.Matrix([1/sp.sqrt(ai2),0,0])                          # covector nu
K=(P/r**3)*(3*nu_*nu_.T-g); Kup=gi*K*gi
trK=sp.simplify(sum(gi[i,i]*K[i,i] for i in range(3)))
def divK(j):                                                  # nabla^i K_ij
    return sp.simplify(sum(gi[i,i]*(sp.diff(K[i,j],x[i])-sum(G[l][i][i]*K[l,j]+G[l][i][j]*K[i,l] for l in range(3))) for i in range(3)))
sg=r**2*sp.sin(th)/sp.sqrt(ai2); Eup=sp.sqrt(ai2)*Q/r**2      # E^r
divE=sp.simplify(sp.diff(sg*Eup,r)/sg)
K2=sp.simplify(sum(K[i,j]*Kup[i,j] for i in range(3) for j in range(3))); E2=Q**2/r**4
print('tr K =',trK,'  div K =',[divK(j) for j in range(3)],'  div E =',divE)
print('R - |K|^2 - 2|E|^2 =',sp.simplify(R-K2-2*E2))
m=sp.limit(r*(1-ai2)/2,r,sp.oo); print('m_ADM (Misner-Sharp mass at infinity) =',m)
H=2*sp.sqrt(ai2)/r; trS=sp.simplify(gi[1,1]*K[1,1]+gi[2,2]*K[2,2]); tp=sp.simplify((H+trS).subs(r,Q))
print('H on {r=Q} =',sp.simplify(H.subs(r,Q)),'  tr_S K =',trS.subs(r,Q),'  theta_+ =',tp)
print('theta_+ for r slightly larger/smaller (Q=P=1, r=1.1, 0.9):',[sp.N((H+trS).subs({Q:1,P:1,r:v}),6) for v in (sp.Rational(11,10),sp.Rational(9,10))])
assert trK==0 and all(divK(j)==0 for j in range(3)) and divE==0 and sp.simplify(R-K2-2*E2)==0 and m==Q and tp==0
print('equality m^2 = (Q^2+sqrt(Q^4+4J^2))/2 with J=0: verified')
