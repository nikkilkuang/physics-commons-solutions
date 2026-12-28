#!/usr/bin/env python3
"""Algebraic facts used in Appendix B (Cauchy stability), checked for the reduced system of the conformal field equations:
 the evolution system for the electric/magnetic parts (E,H) of the rescaled Weyl tensor, in the form (4.42a-d) of arXiv:2507.20661.
 (a) n_mu A^mu = n(e_0) I + n(e_j) A_j is positive definite iff n is timelike: smallest eigenvalue n0 - |n|.
 (b) A_3 has rank 4, eigenvalues -1,-1,0,...,0,1,1; the flux <A_3 v,v> vanishes on the subspace H_AB trace-free = 0 (prescribed conformal class).
 (c) the symbol of (curl H, curl E, div E, div H) is injective on symmetric trace-free (E,H) for every real covector x_j=n(e_j) != 0; so, as dy^3(e_0)=0,
     the complete Bianchi system can be solved for the d_3 derivatives of all ten components of (E,H).
 (d) the evolution system is the (AB),(3A) part of e_0 E - curl H = 0, e_0 H + curl E = 0 for symmetric trace-free E, H (so (4.42) and (B.2) agree)."""
import sympy as sp, itertools
# order of the components: E11,E22,H12,H21,H11,H22,E12,E21,E31,E32,H31,H32
names='E11 E22 H12 H21 H11 H22 E12 E21 E31 E32 H31 H32'.split(); idx={n:i for i,n in enumerate(names)}
eps2={(1,2):1,(2,1):-1}
def e2(a,b): return eps2.get((a,b),0)
xi=sp.symbols('x1 x2 x3',real=True)          # symbol of e_1,e_2,e_3
def comp(X,i,j):                              # component X_ij as a vector in R^12 (E_12 and E_21 independent, trace-free: X33=-X11-X22)
    v=sp.zeros(1,12)
    if i==3 and j==3: v[idx[X+'11']]=-1; v[idx[X+'22']]=-1
    elif i==3: v[idx[X+'3%d'%j]]=1
    elif j==3: v[idx[X+'3%d'%i]]=1
    else: v[idx[X+'%d%d'%(i,j)]]=1
    return v
A=sp.zeros(12,12); h=sp.Rational(1,2); R=(1,2)
# (4.42a): d0 E_AB + eps_(A|^C e_C H_3|B) - 1/2 eps_(A|^C e_3 (H_|B)C + H_C|B)) = 0 ; (4.42c): d0 H_AB - eps e_C E_3B + 1/2 eps e_3(E_BC+E_CB) = 0
for X,Y,s in (('E','H',1),('H','E',-1)):
    for a,b in itertools.product(R,R):
        row=sp.zeros(1,12)
        for (p,q) in ((a,b),(b,a)):
            for c in R:
                row+=h*e2(p,c)*(xi[c-1]*comp(Y,3,q)-h*xi[2]*(comp(Y,q,c)+comp(Y,c,q)))
        A[idx[X+'%d%d'%(a,b)],:]=s*row
    for a in R:                               # (4.42b): d0 E_3A + 1/2 eps^{BC} e_B (H_CA + H_AC) = 0
        row=sp.zeros(1,12)
        for b,c in itertools.product(R,R): row+=h*e2(b,c)*xi[b-1]*(comp(Y,c,a)+comp(Y,a,c))
        A[idx[X+'3%d'%a],:]=s*row
Aj=[A.diff(x) for x in xi]
print('A_j symmetric:',[M==M.T for M in Aj])
lam=sp.symbols('lam'); cp=sp.factor(A.charpoly(lam).as_expr()); print('(a) characteristic polynomial of x_j A_j :',cp)
r2=xi[0]**2+xi[1]**2; ok_a=sp.expand(cp-lam**4*(lam**2-r2/2)**2*(lam**2-r2-xi[2]**2)**2)==0
print('    = lam^4 (lam^2-(x1^2+x2^2)/2)^2 (lam^2-|x|^2)^2 :',ok_a,' => n0 I + n_j A_j > 0 iff n0 > |n|')
A3=Aj[2]; ev=A3.eigenvals(); print('(b) eigenvalues of A_3:',ev,' rank',A3.rank())
v=sp.Matrix(sp.symbols('v0:12',real=True)); q=sp.expand((v.T*A3*v)[0]); print('    flux <A_3 v,v> =',sp.factor(q))
bc={v[idx['H22']]:v[idx['H11']],v[idx['H21']]:-v[idx['H12']]}; bcE={v[idx['E22']]:v[idx['E11']],v[idx['E21']]:-v[idx['E12']]}
ok_b=sp.expand(q.subs(bc))==0; print('    vanishes if the trace-free symmetric part of H_AB vanishes:',ok_b,'; the same for E_AB:',sp.expand(q.subs(bcE))==0)
print('    dimension of the subspace {H_AB trace-free = 0}: 10 = number of non-negative eigenvalues (maximal):',12-2==sum(m for e,m in ev.items() if e>=0))
# (c),(d) symmetric trace-free E,H: ten components
s=sp.symbols('E11 E22 E12 E31 E32 H11 H22 H12 H31 H32'); E=sp.Matrix([[s[0],s[2],s[3]],[s[2],s[1],s[4]],[s[3],s[4],-s[0]-s[1]]]); H=sp.Matrix([[s[5],s[7],s[8]],[s[7],s[6],s[9]],[s[8],s[9],-s[5]-s[6]]])
e3=lambda i,j,k: sp.LeviCivita(i,j,k)
curl=lambda X:sp.Matrix(3,3,lambda i,j: h*sum(e3(i,k,l)*xi[k]*X[l,j]+e3(j,k,l)*xi[k]*X[l,i] for k in range(3) for l in range(3)))
div=lambda X:[sum(xi[i]*X[i,j] for i in range(3)) for j in range(3)]
sub={n:val for n,val in zip(names,[E[0,0],E[1,1],H[0,1],H[1,0],H[0,0],H[1,1],E[0,1],E[1,0],E[2,0],E[2,1],H[2,0],H[2,1]])}
u=sp.Matrix([sub[n] for n in names]); Au=(A*u).applyfunc(sp.expand); cH,cE=curl(H),curl(E); D={}
dE=div(E); dH=div(H)
for (i,j,n) in ((0,0,'E11'),(1,1,'E22'),(0,1,'E12'),(2,0,'E31'),(2,1,'E32')):
    D[n]=(sp.expand(Au[idx[n]]),sp.expand(cH[i,j])); D[n.replace('E','H')]=(sp.expand(Au[idx[n.replace('E','H')]]),sp.expand(-cE[i,j]))
# reduced system = -+curl modulo multiples of the constraints: E_AB, E_3A equations
res=[]
con=dE+dH; mult=sp.symbols('m0:6')
for n,(a,c) in D.items():
    found=None
    for sg in (1,-1):
        eq=sp.expand(a-sg*c-sum(m*cn for m,cn in zip(mult,con)))
        co=sp.Poly(eq,*s,*xi).coeffs(); sol=sp.solve(co,mult,dict=True)
        if sol: found=(sg,{k:v_ for k,v_ in sol[0].items() if v_!=0}); break
    res.append((n,found)); 
print('(d) evolution rows as +-curl plus multiples of div E (m0..m2), div H (m3..m5):'); [print('     ',r) for r in res]
ok_d=all(r[1] for r in res)
rows=[sp.expand(X[i,j]) for X in (cH,cE) for i in range(3) for j in range(3)]+dE+dH      # all entries: Frobenius norm, rotation invariant
M=sp.Matrix([[sp.expand(r).coeff(c) for c in s] for r in rows])       # symbol of (curl H, curl E, div E, div H) for the covector x, x_j = n(e_j)
assert all(sp.expand(r-sum(M[i,j]*c for j,c in enumerate(s)))==0 for i,r in enumerate(rows))
fro=sum(X[i,j]**2 for X in (E,H) for i in range(3) for j in range(3)); G=sp.hessian(sp.expand(fro),s)/2      # Gram matrix of the ten components
n2=sum(x**2 for x in xi); det=sp.factor((M.T*M).det()/G.det()); ratio=sp.simplify(det/n2**10); ok_c=bool(ratio.is_number and ratio>0)
print('(c) det(G^-1 M^T M) for the symbol M(x) of the complete Bianchi system =',ratio,'* |x|^20  => injective for every real x != 0:',ok_c)
print('check_stability_structure:','PASS' if ok_a and ok_b and ok_c and ok_d and all(M==M.T for M in Aj) else 'FAIL')
