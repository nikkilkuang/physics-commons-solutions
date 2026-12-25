#!/usr/bin/env python3
"""Check A1 (computer algebra).
Linearised Riemann tensor of an arbitrary symmetric 2-tensor h on Minkowski space in
coordinates (u=t_*=t-r, r, th, ph), metric  -du^2 - 2 du dr + r^2 (dth^2 + sin^2 th dph^2).
Null frame  e0 = (1/2) d_r|_u = (d_t+d_r)/2 ,  e1 = d_u - (1/2) d_r = (d_t-d_r)/2,
            e2 = r^-1 d_th, e3 = (r sin th)^-1 d_ph.
Verify:  the trace-free part of R(e0,ea,e0,eb) depends ONLY on h00, h0a, h_ab and
   R(e0,ea,e0,eb)|_{h00=h0a=0} = -1/2 [ e0 e0 h_ab + e0( h_ab / r ) + h_ab/(2 r^2) ]
(frame components h_ab), which vanishes identically for h_ab = c_ab(u,th,ph)/r.
"""
import sympy as sp
u,r,th,ph=sp.symbols('u r theta phi',positive=True)
X=[u,r,th,ph]
g=sp.zeros(4); g[0,0]=-1; g[0,1]=g[1,0]=-1; g[2,2]=r**2; g[3,3]=r**2*sp.sin(th)**2
ginv=g.inv()
Gam=[[[sum(ginv[l,s]*(sp.diff(g[s,m],X[n])+sp.diff(g[s,n],X[m])-sp.diff(g[m,n],X[s])) for s in range(4))/2
       for n in range(4)] for m in range(4)] for l in range(4)]
Gam=[[[sp.simplify(Gam[l][m][n]) for n in range(4)] for m in range(4)] for l in range(4)]
# frame vectors (components w.r.t. coordinate basis) and dual coframe
half=sp.Rational(1,2)
E=[[0,half,0,0],[1,-half,0,0],[0,0,1/r,0],[0,0,0,1/(r*sp.sin(th))]]
Emat=sp.Matrix(E)            # rows = frame vectors
co=Emat.inv()                # columns = coframe : theta^A_mu = co[mu,A]
f={}
names=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
for (a,b) in names: f[(a,b)]=f[(b,a)]=sp.Function('h%d%d'%(a,b))(u,r,th,ph)
def coord_h(F):
    H=sp.zeros(4)
    for m in range(4):
        for n in range(4):
            H[m,n]=sum(F[(A,B)]*co[m,A]*co[n,B] for A in range(4) for B in range(4))
    return H
def cov1(H):   # nabla_l H_mn
    return [[[sp.diff(H[m,n],X[l])-sum(Gam[s][l][m]*H[s,n]+Gam[s][l][n]*H[m,s] for s in range(4)) for n in range(4)] for m in range(4)] for l in range(4)]
def riem_frame(H,A,B,C,D):
    """R(eA,eB,eC,eD), flat background: 1/2( D_n D_k h_ml + D_m D_l h_nk - D_m D_k h_nl - D_n D_l h_mk )"""
    D1=cov1(H)
    def cov2(p,q,m,n):   # nabla_p nabla_q H_mn
        T=sp.diff(D1[q][m][n],X[p])
        for s in range(4):
            T-=Gam[s][p][q]*D1[s][m][n]+Gam[s][p][m]*D1[q][s][n]+Gam[s][p][n]*D1[q][m][s]
        return T
    tot=0
    import itertools
    for m,n,k,l in itertools.product(range(4),repeat=4):
        c=E[A][m]*E[B][n]*E[C][k]*E[D][l]
        if c==0: continue
        tot+=c*half*(cov2(n,k,m,l)+cov2(m,l,n,k)-cov2(m,k,n,l)-cov2(n,l,m,k))
    return sp.simplify(tot)
H=coord_h(f)
R22=riem_frame(H,0,2,0,2); R33=riem_frame(H,0,3,0,3); R23=riem_frame(H,0,2,0,3)
TF=sp.simplify(R22-R33)
def involves(expr,names_):
    return [n for n in names_ if expr.has(sp.Function('h%d%d'%n))]
print("components entering R(e0,e2,e0,e3)            :",involves(R23,names))
print("components entering R(e0,e2,e0,e2)-R(e0,e3,..):",involves(TF,names))
zero={sp.Function('h00'):sp.Lambda((u,r,th,ph),0),sp.Function('h02'):sp.Lambda((u,r,th,ph),0),sp.Function('h03'):sp.Lambda((u,r,th,ph),0)}
def kill(e):
    for k,v in zero.items(): e=e.replace(k,lambda *a: sp.Integer(0))
    return sp.simplify(e.doit())
def e0(x): return sp.diff(x,r)/2
def formula(x): return -half*(e0(e0(x))+e0(x/r)+x/(2*r**2))
a1=sp.simplify(kill(R23)-formula(f[(2,3)])); print("off-diagonal identity residual:",a1)
a2=sp.simplify(kill(TF)-formula(f[(2,2)]-f[(3,3)])); print("diagonal TF identity residual :",a2)
c=sp.Function('c')(u,th,ph)
a3=sp.simplify(formula(c/r)); print("formula on c(u,th,ph)/r       :",a3)
# general power: c r^-p -> coefficient -p(p-1)/8 r^-p-2
p=sp.symbols('p'); print("formula on c r^-p             :",sp.factor(sp.simplify(formula(c*r**(-p))/(c*r**(-p-2)))),"* c r^(-p-2)")
# dependence on h00,h0a: orders
for nm in ['h00','h02','h03']:
    F=sp.Function(nm)
    e=R23
    for other in ['h00','h02','h03','h22','h23','h33','h01','h11','h12','h13']:
        if other!=nm: e=e.replace(sp.Function(other),lambda *a: sp.Integer(0))
    print(" R(e0,e2,e0,e3) from",nm,":",sp.simplify(e.doit()))
a4=sp.simplify(formula(c*r**(-p))/(c*r**(-p-2))+p*(p-1)/8)
# the text writes the first term as -(1/2) r^-1 e0^2 (r h_ab): same thing
h=sp.Function('h')(u,r,th,ph); a5=sp.simplify(formula(h)+half*e0(e0(r*h))/r)
allowed={(0,0),(0,2),(0,3),(2,2),(2,3),(3,3)}
assert a1==0 and a2==0 and a3==0 and a4==0 and a5==0
assert set(involves(R23,names))|set(involves(TF,names))<=allowed
print("ALL OK")
