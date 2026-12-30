"""Own derivation (reviewer R6) of L k = DEin(k) + 3k - 1/2 Lie_{div k} g on exact Schwarzschild-de Sitter, f = 1-2m/r-r^2,
for k of type l=1 even:  k_tt = 2A f Y, k_rr = B Y/f, k_r. = I dY, k_S2 = r^2 J Y Omega,  Y = cos(theta).
Method: first-order expansion of the Christoffel symbols and of Ric in eps for g + eps k (no second covariant derivatives).
Output: pickle with coefficient functions c[i][j][k](r,m) of d^k/dr^k of (A,C,I,J)[j] in component i of L k,
components = (Lk_tt/(fY), Lk_rr f/Y, Lk_r./dY, Lk_S2/(r^2 Y)), with B = 2A + f C."""
import sympy as sp, pickle, sys, os
r, m, th, eps = sp.symbols('r m theta epsilon', positive=True)
t, ph = sp.symbols('tau varphi')
X = [t, r, th, ph]
f = 1 - 2*m/r - r**2
Y = sp.cos(th)
A, C, I, J = [sp.Function(n)(r) for n in 'ACIJ']
B = 2*A + f*C
g = sp.diag(f, 1/f, r**2, r**2*sp.sin(th)**2)
k = sp.zeros(4)
k[0,0] = 2*A*f*Y; k[1,1] = B*Y/f; k[1,2] = k[2,1] = I*sp.diff(Y, th); k[2,2] = r**2*J*Y; k[3,3] = r**2*J*Y*sp.sin(th)**2
gi = g.inv()
def d(e, i): return sp.diff(e, X[i])
# zeroth and first order Christoffel symbols  Gam^a_bc = G0 + eps*G1
G0 = [[[sum(gi[a,e]*(d(g[e,b],c)+d(g[e,c],b)-d(g[b,c],e)) for e in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
G0 = [[[sp.simplify(z) for z in q] for q in p] for p in G0]
# first order: G1^a_bc = 1/2 g^{ae}(d_b k_ec + d_c k_eb - d_e k_bc) - k^a_e G0^e_bc
kup = (gi*k)
G1 = [[[sum(gi[a,e]*(d(k[e,b],c)+d(k[e,c],b)-d(k[b,c],e)) for e in range(4))/2 - sum(kup[a,e]*G0[e][b][c] for e in range(4)) for c in range(4)] for b in range(4)] for a in range(4)]
G1 = [[[sp.expand(sp.simplify(z)) for z in q] for q in p] for p in G1]
# Ric_bc = d_a Gam^a_bc - d_c Gam^a_ab + Gam^a_ae Gam^e_bc - Gam^a_ce Gam^e_ab
def ric0(b,c): return sp.simplify(sum(d(G0[a][b][c],a)-d(G0[a][a][b],c) for a in range(4))+sum(G0[a][a][e]*G0[e][b][c]-G0[a][c][e]*G0[e][a][b] for a in range(4) for e in range(4)))
def ric1(b,c): return sp.expand(sum(d(G1[a][b][c],a)-d(G1[a][a][b],c) for a in range(4))+sum(G1[a][a][e]*G0[e][b][c]+G0[a][a][e]*G1[e][b][c]-G1[a][c][e]*G0[e][a][b]-G0[a][c][e]*G1[e][a][b] for a in range(4) for e in range(4)))
R0 = sp.Matrix(4,4,lambda b,c: ric0(b,c))
assert sp.simplify(R0 - 3*g) == sp.zeros(4), R0
R1 = sp.Matrix(4,4,lambda b,c: ric1(b,c))
# scalar curvature: R = g^{ij}Ric_ij ;  DR = g^{ij}DRic_ij - k^{ij}Ric_ij
trk = sum(gi[i,i]*k[i,i] for i in range(4))
DR = sum(gi[i,i]*R1[i,i] for i in range(4)) - 3*trk
DEin = (R1 - DR*g/2 - 12*k/2)
# divergence of k: (div k)_j = g^{ii} (d_i k_ij - Gam^e_ii k_ej - Gam^e_ij k_ie)
div = [sp.expand(sum(gi[i,i]*(d(k[i,j],i)-sum(G0[e][i][i]*k[e,j]+G0[e][i][j]*k[i,e] for e in range(4))) for i in range(4))) for j in range(4)]
Lie = sp.Matrix(4,4,lambda i,j: d(div[j],i)+d(div[i],j)-2*sum(G0[e][i][j]*div[e] for e in range(4)))
L = DEin + 3*k - Lie/2
offd = [(0,1),(0,2),(0,3),(1,3),(2,3)]
assert all(sp.simplify(L[i,j])==0 for i,j in offd)
assert sp.simplify(L[3,3]/sp.sin(th)**2-L[2,2])==0
comp = [sp.expand(sp.simplify(z)) for z in (L[0,0]/(f*Y), L[1,1]*f/Y, L[1,2]/sp.diff(Y,th), L[2,2]/(r**2*Y))]
assert all(not e.has(th) for e in comp)
co = []
for e in comp:
    row = []
    for u in (A,C,I,J):
        c2 = e.coeff(sp.diff(u,r,2)); c1 = e.coeff(sp.diff(u,r)); 
        rest = e.subs(sp.Derivative(u,(r,2)),0).subs(sp.Derivative(u,r),0)
        c0 = rest.coeff(u)
        row.append([sp.simplify(c0),sp.simplify(c1),sp.simplify(c2)])
    co.append(row)
# consistency: reassemble
chk = [sp.simplify(comp[i]-sum(co[i][j][q]*(sp.diff(u,r,q) if q else u) for j,u in enumerate((A,C,I,J)) for q in range(3))) for i in range(4)]
assert chk==[0]*4, chk
pickle.dump([[[sp.srepr(z) for z in c] for c in row] for row in co], open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_operator.pkl'),'wb'))
for i,n in enumerate(('tt','rr','r.','S2')):
    for j,u in enumerate('ACIJ'): print(n,u,co[i][j])
# exact checks: gauge change with xi = a Y dr + b dY has DEin+3 = 0, so L(Lie_xi g) = -1/2 Lie_{div Lie_xi g} g
a_, b_ = sp.Function('a')(r), sp.Function('b')(r)
fp = sp.diff(f,r)
sub = {'A': fp*a_/2, 'B': 2*f*sp.diff(a_,r)+fp*a_, 'I': a_+sp.diff(b_,r)-2*b_/r, 'J': 2*f*a_/r-2*b_/r**2}
Cg = sp.simplify((sub['B']-2*sub['A'])/f)
DE = [sp.expand(sp.simplify(z)) for z in ((DEin+3*k)[0,0]/(f*Y), (DEin+3*k)[1,1]*f/Y, (DEin+3*k)[1,2]/sp.diff(Y,th), (DEin+3*k)[2,2]/(r**2*Y))]
vals = [e.subs({A:sub['A'],C:Cg,I:sub['I'],J:sub['J']}).doit() for e in DE]
print('DEin+3 on gauge tensors (must be 0):',[sp.simplify(v) for v in vals])
