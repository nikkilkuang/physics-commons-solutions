# Part I, proof of Lemma I3: numerical check of the identities for general metrics, functions and fields.
# (1) <R(Y,Y')A,A'> = (Ric - R g/2)(Y x Y', A x A')  for a random metric
# (2) d rho ^ d kappa  and  d rho ^ d alpha, with the exact quadratic terms
# (3) jump of the connection and the algebra on Sigma
# (the orientation in Stokes' theorem is tested in check_partI_stokes.py)
import sympy as sp, numpy as np, random
rng = random.Random(3)
x = sp.symbols('x1:4'); X0 = {x[0]: sp.Rational(3,10), x[1]: -sp.Rational(1,5), x[2]: sp.Rational(7,10)}
def poly(scale=1,n=2):
    return scale*sum(sp.Rational(rng.randint(-9,9),20)*m for m in
        rng.sample([x[0],x[1],x[2],x[0]*x[1],x[1]*x[2],x[0]*x[2],x[0]**2,x[1]**2,x[2]**2],n)+[1])
g = sp.eye(3)
for i in range(3):
    for j in range(i,3):
        p = poly(sp.Rational(1,8),1); g[i,j] += p
        if i != j: g[j,i] += p
gi = g.inv(); N = range(3)
Gam = [[[sum(gi[k,l]*(sp.diff(g[l,i],x[j])+sp.diff(g[l,j],x[i])-sp.diff(g[i,j],x[l])) for l in N)/2 for j in N] for i in N] for k in N]
num = lambda e: float(sp.N(e.subs(X0), 30))
Gn = np.array([[[num(Gam[k][i][j]) for j in N] for i in N] for k in N])
dG = np.array([[[[num(sp.diff(Gam[k][i][j],x[l])) for l in N] for j in N] for i in N] for k in N])
gn = np.array([[num(g[i,j]) for j in N] for i in N]); gin = np.linalg.inv(gn); sq = np.sqrt(np.linalg.det(gn))
eps = np.zeros((3,3,3))
for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]: eps[a,b,c] = 1; eps[b,a,c] = -1
cross = lambda A,B: gin@(sq*np.einsum('kij,i,j->k',eps,A,B))      # (A x B)^k = g^{kl} sqrt(g) eps_{lij}A^iB^j
dot = lambda A,B: A@gn@B
# R(d_i,d_j)d_k = R^l_{kij} d_l
Rm = np.einsum('ljki->lkij',dG) - np.einsum('likj->lkij',dG) + np.einsum('lim,mjk->lkij',Gn,Gn) - np.einsum('ljm,mik->lkij',Gn,Gn)
Ric = np.einsum('iikj->kj', np.einsum('lkij->likj',Rm))            # Ric_{kj} = R^i_{kij}
Rs = np.einsum('kj,kj',gin,Ric); Ein = Ric - Rs*gn/2
r = np.random.default_rng(1); err = 0
for _ in range(20):
    Y,Z,A,B = r.normal(size=(4,3))
    lhs = dot(np.einsum('lkij,k,i,j->l',Rm,A,Y,Z),B)
    err = max(err, abs(lhs - cross(Y,Z)@Ein@cross(A,B)))
print('(1) curvature identity, max error', err); assert err < 1e-10
# (2) fields
V = [[poly() for _ in N] for _ in range(2)]; u = 1+poly(); rho = poly()
def cov(W): return [[sp.diff(W[k],x[i]) + sum(Gam[k][i][l]*W[l] for l in N) for i in N] for k in N]   # (nabla_i W)^k
DV = [cov(V[0]),cov(V[1])]
low = lambda W: [sum(g[i,k]*W[k] for k in N) for i in N]
VL = [low(V[0]),low(V[1])]
kap = [sp.Rational(1,2)*sum(DV[0][k][i]*VL[1][k]-DV[1][k][i]*VL[0][k] for k in N) for i in N]
sdet = sp.sqrt(g.det()); E3 = lambda i,j,k: int(eps[i,j,k])
def crossS(A,B):
    l = [sdet*sum(E3(l,i,j)*A[i]*B[j] for i in N for j in N if E3(l,i,j)) for l in N]
    return [sum(gi[k,l_]*l[l_] for l_ in N) for k in N]
Zs = crossS(V[0],V[1]); gu = [sum(gi[i,j]*sp.diff(u,x[j]) for j in N) for i in N]
al = low(crossS(gu,Zs))
def wedge_d(form):   # coefficient of d rho ^ d form with respect to dvol
    tot = 0
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        tot += num(sp.diff(rho,x[i]))*(num(sp.diff(form[k],x[j]))-num(sp.diff(form[j],x[k])))
    return tot/sq
Vn = np.array([[num(c) for c in V[a]] for a in range(2)]); Dn = np.array([[[num(DV[a][k][i]) for i in N] for k in N] for a in range(2)])
drho = np.array([num(sp.diff(rho,x[i])) for i in N]); grho = gin@drho; Zn = cross(Vn[0],Vn[1])
q = np.array([[Dn[0][:,j]@gn@Dn[1][:,i] - Dn[0][:,i]@gn@Dn[1][:,j] for j in N] for i in N])   # <D_jXa,D_iXb>-<D_iXa,D_jXb>
qv = sum(drho[i]*q[j,k] for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])/sq
e2 = abs(wedge_d(kap) - (Zn@Ein@grho + qv)); print('(2a) d rho ^ d kappa = G(Z,grad rho) + quadratic term, error', e2); assert e2 < 1e-10
Hu = np.array([[num(sp.diff(u,x[i],x[j]) - sum(Gam[k][i][j]*sp.diff(u,x[k]) for k in N)) for j in N] for i in N])
DZ = np.array([[num(c) for c in row] for row in cov(Zs)]); gun = np.array([num(c) for c in gu])
rhs = Zn@Hu@grho + (gun@drho)*np.trace(DZ) - (Zn@drho)*np.trace(gin@Hu) - drho@(DZ@gun)
e3 = abs(wedge_d(al) - rhs); print('(2b) d rho ^ d alpha = Hess u(Z,grad rho) + terms with nabla Z and Laplace u, error', e3); assert e3 < 1e-9
# (3) algebra on Sigma: nu = e3
err = 0
for _ in range(50):
    s = r.normal(size=2); S = np.array([[s[0],s[1],0],[s[1],-s[0],0],[0,0,0]]); nu = np.array([0,0,1.])
    Xa,Xb = r.normal(size=(2,3)); t = np.append(r.normal(size=2),0); gr = np.append(r.normal(size=2),0); gw = np.append(r.normal(size=2),0); om = r.normal(); uu = abs(r.normal())
    J = lambda X: X[2]*(S@t) - (t@S@X)*nu
    Z = np.cross(Xa,Xb); err = max(err, np.abs(J(Xa)-np.cross(np.cross(nu,S@t),Xa)).max())
    err = max(err, abs(.5*(J(Xa)@Xb - J(Xb)@Xa) - np.cross(nu,S@t)@Z))
    tt = np.cross(nu,gr); kj = uu*np.cross(nu,S@tt)@Z; a = np.cross(gw+om*nu,Z)@tt
    XZ = uu*S@Z - om*(Z-Z[2]*nu) + Z[2]*gw
    err = max(err, abs(a - kj + XZ@gr))
print('(3) jump of the connection and integrand -<X(Z),grad rho>, max error', err); assert err < 1e-12
print('all checks passed')
