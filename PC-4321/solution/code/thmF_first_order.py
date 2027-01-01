#!/usr/bin/env python3
"""First-order data at a smooth horizon with near-horizon geometry BTZxS2 (Corollary F9, part 2) and the extremal strings of arXiv:2611.26287.
 (1) exact: the linearised field equations at order n=1, l=0 contain (3H-4)X7=0, X7 = first-order change of the radius of S2, for every H and mu (rows of deform_lin.py; units B=1)
 (1b) exact: the direct derivation of the same equation from the S2 components of the Einstein equations for g3+e^{2D}dOmega^2
 (2) exact: both extremal strings (minimal ungauged supergravity) solve the field equations with Lambda=0, |lambda|=1; F^2 and dF^2/dr at the horizon r=0; r is regular there"""
import sympy as sp, pickle, os, sys, itertools
R=sp.Rational; here=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(here,'deform_rows.pkl')
if not os.path.exists(P): import subprocess; subprocess.check_call([sys.executable,os.path.join(here,'deform_lin.py')],stdout=subprocess.DEVNULL)
OK=[]
def rep(t,ok): OK.append(bool(ok)); print('  %-6s%s'%('ok' if ok else 'FAIL',t),flush=True)
# ---- (1)
n,L,h,F0,E,B,k2,lc,mu=sp.symbols('n L h F0 E B k2 Lambda mu'); H=sp.symbols('H'); X=sp.symbols('X0:14'); keep=[0,1,4,7,10,11]
rows=pickle.load(open(P,'rb'))['rows']; bg={n:1,L:0,F0:0,E:0,B:1,k2:2-h**2/2,lc:-(h**2-R(4,3))/2}; M=[]
for name,key,row in rows:
    if key[1]: continue                                   # terms with Y' are absent for l=0
    r=[sp.factor(sp.sympify(row[i]).subs(bg)) for i in keep]
    if any(r): M.append(r)
M=sp.Matrix(M); rep('n=1, l=0: %d rows for (X0,X1,X4,X7,X10,X11)'%M.rows,M.rows>=6)
# X7 decouples: (3h^2-4)X7 is a combination of the rows with coefficients that are polynomials in h, mu and 1/h
c=sp.symbols('c0:%d'%M.rows); sol=sp.solve(list((sp.Matrix([c])*M)-sp.Matrix([[0,0,0,3*h**2-4,0,0]])),c,dict=True); ok=bool(sol)
if ok: v=[sp.factor(sol[0].get(ci,ci).subs({cj:0 for cj in c})) for ci in c]; dn=sp.lcm([sp.denom(sp.together(z)) for z in v]); ok=sp.simplify(sp.Matrix([v])*M-sp.Matrix([[0,0,0,3*h**2-4,0,0]]))==sp.zeros(1,6); print('     common denominator of the coefficients:',sp.factor(dn))
rep('(3H-4)X7=0 follows from the rows for every h != 0 with h^2 != 4 and every mu',ok)
g=sp.Matrix([[M[i,3].subs(h**2,R(4,3)).subs(h,2/sp.sqrt(3))] for i in range(M.rows)]); N=M.subs(h,2/sp.sqrt(3)); rep('at H=4/3 (Lambda=0) X7 is free (rank without/with the column X7 equal)',N.rank()==N[:, [0,1,2,4,5]].rank())
# ---- (1b)
def direct():
    v,r,z,th,ph=Z=sp.symbols('v r z theta phi'); D,a,b,c=[sp.Function(k)(r) for k in 'Dabc']; g=sp.zeros(5); g[0,0]=a; g[0,1]=g[1,0]=1; g[0,2]=g[2,0]=b; g[2,2]=c; g[3,3]=sp.exp(2*D); g[4,4]=sp.exp(2*D)*sp.sin(th)**2; gi=sp.simplify(g.inv())
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],Z[k])+sp.diff(g[l,k],Z[j])-sp.diff(g[j,k],Z[l])) for l in range(5))/2 for k in range(5)] for j in range(5)] for i in range(5)]
    R33=sum(sp.diff(G[i][3][3],Z[i])-sp.diff(G[i][3][i],Z[3])+sum(G[i][i][l]*G[l][3][3]-G[i][3][l]*G[l][3][i] for l in range(5)) for i in range(5)); g3=g[:3,:3]; w=sp.sqrt(-sp.simplify(g3.det())); g3i=g3.inv(); box=lambda f: sum(sp.diff(w*g3i[i,j]*sp.diff(f,Z[j]),Z[i]) for i in range(3) for j in range(3))/w
    rep('S2 part of the Ricci tensor of g3+e^{2D}dOmega^2: e^{-2D}-box D-2|grad D|^2',sp.simplify(R33*sp.exp(-2*D)-(sp.exp(-2*D)-box(D)-2*g3i[1,1]*sp.diff(D,r)**2))==0)
    m,l,p,D0=sp.symbols('m l p D0'); rep('box r^m=h^2 m(m+1) r^m in 2dvdr+2hr dvdz+dz^2',sp.simplify(box(r**m).subs({a:0,b:h*r,c:1}).doit()-h**2*m*(m+1)*r**m)==0)
    f=sp.exp(-2*D0)+l-R(4,3)*p**2*sp.exp(-4*D0); a2=1/(R(4,3)-l); at=lambda z: sp.simplify(z.subs(D0,sp.log(a2)/2).subs(p,a2)); rep('background a^-2=4/3-l and linearisation H+4/3, 2l=H-4/3 (units B=1); so H m(m+1)=H+4/3, and (3H-4)X7=0 for m=1',at(f)==0 and sp.simplify(at(sp.diff(f,D0)).subs(l,(H-R(4,3))/2)-H-R(4,3))==0)
direct()
# ---- (2)
t,r,z,x,ph,q,Q,la=sp.symbols('t r z x phi q Q lambda',positive=True); Y=[t,r,z,x,ph]
def check(name,g,A,num,lam_ok=(1,-1)):
    gi=g.inv().applyfunc(sp.simplify); F=sp.Matrix(5,5,lambda i,j:(sp.diff(A[j],Y[i])-sp.diff(A[i],Y[j]))/2)          # F here = F(paper)/2
    Fu=(gi*F*gi.T).applyfunc(sp.simplify); F2=sp.factor(sp.simplify(sum(Fu[i,j]*F[i,j] for i in range(5) for j in range(5))))
    Ga=[[[sum(gi[i,d]*(sp.diff(g[d,b],Y[c])+sp.diff(g[d,c],Y[b])-sp.diff(g[b,c],Y[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for i in range(5)]
    FF=F*gi*F.T; bad=0
    for b in range(5):
        for c in range(b,5):
            Rc=sum(sp.diff(Ga[i][b][c],Y[i])-sp.diff(Ga[i][b][i],Y[c])+sum(Ga[i][i][d]*Ga[d][b][c]-Ga[i][c][d]*Ga[d][b][i] for d in range(5)) for i in range(5)); e=Rc-2*(FF[b,c]-g[b,c]*F2/6)
            for nu in num: bad=max(bad,abs(sp.N(e.subs(nu),40)))
    rep(name+': Einstein equations (Lambda=0) at %d rational points'%len(num),bad<1e-30)
    det=sp.factor(sp.simplify(-g.det())); res={}
    for lam in (1,-1):
        m=0
        for nn in range(5):
            lhs=sum(sp.diff(sp.sqrt(det)*Fu[a,nn],Y[a]) for a in range(5)); rhs=R(lam)/(2*sp.sqrt(3))*sum(sp.LeviCivita(nn,*p)*F[p[0],p[1]]*F[p[2],p[3]] for p in itertools.permutations([i for i in range(5) if i!=nn]))
            for nu in num: m=max(m,abs(sp.N((lhs-rhs).subs(nu),40)))
        res[lam]=m<1e-30
    rep(name+': Maxwell-Chern-Simons equation holds for one orientation with |lambda|=1',res[1]!=res[-1])
    d=sp.simplify(sp.limit(sp.diff(F2,r),r,0)); print('     F^2(0)=%s ; dF^2/dr(0)=%s ; S2 radius^2 at r=0: %s ; (dr/ds)^2 at r=0 for null geodesics with p_z=0, p_t=-1: %s'%(sp.limit(F2,r,0),d,sp.limit(sp.simplify(g[4,4]/(1-x**2)),r,0),sp.factor(sp.simplify(sp.limit(-gi[0,0]*gi[1,1],r,0))))); return d
num=[{q:R(3,5),Q:R(7,5),la:2,r:R(2,3),x:R(1,3)},{q:R(5,4),Q:R(9,4),la:R(1,3),r:R(1,7),x:-R(2,5)}]
fi=1+Q/r+q**2/(4*r**2); f=1/fi; om=3*q/(2*r)+3*q*Q/(4*r**2)+q**3/(8*r**3); g=sp.zeros(5)
g[0,0]=-f**2; g[0,2]=g[2,0]=-f**2*om; g[2,2]=fi-f**2*om**2; g[1,1]=fi; g[3,3]=fi*r**2/(1-x**2); g[4,4]=fi*r**2*(1-x**2)
d1=check('supersymmetric string',g.applyfunc(sp.together),[sp.sqrt(3)*(1-f),0,-sp.sqrt(3)*(f*om-q/(2*r)),0,-sp.sqrt(3)*q/2*x],num)
V=1+q/(2*r); W=la/(2*r*V)+3*Q**2/(2*q*r*V**4)*(1+q/(2*r)+q**2/(12*r**2)); b=sp.sqrt(3)*Q/(r*V**2)*(1+q/(4*r)); g=sp.zeros(5)
g[1,1]=V**2; g[3,3]=V**2*r**2/(1-x**2); g[4,4]=V**2*r**2*(1-x**2); g[0,0]=-1/V+W; g[2,2]=1/V+W; g[0,2]=g[2,0]=-W
d2=check('null-wave string',g.applyfunc(sp.together),[b,0,-b,0,-sp.sqrt(3)*q/2*x],num)
rep('dF^2/dr != 0 at the horizon in both cases (Q>q>0, lambda>0)',sp.simplify(d1+48*Q/q**4)==0 and sp.simplify(d2+48/q**3)==0)
print('ALL OK' if all(OK) else 'SOME CHECKS FAILED')
