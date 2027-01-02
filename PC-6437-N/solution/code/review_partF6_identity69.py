# Exact check of (6.9) as a pointwise divergence identity, with TWO different metrics:
#  g   : metric of M_j (div, nabla, Hessian, dvol)
#  gh  : smoothed metric (gradient in X_a = chi grad^{gh} l_a, and P_ac = <grad l_a, grad l_c>_{gh} - delta_ac)
# Claim:  chi^2 w (dd phi)(l) = phi^{ab} Hess w(X_a,X_b) + [integrand of e] + div_g( w chi (d phi)^b X_b - phi^{ab} <grad w,X_b> X_a )
# Then  int_M div(..) = - int_Sigma <..,nu>  gives the two Sigma-terms of (6.9).
import sympy as sp, random
random.seed(3)
X=sp.symbols('x0:3'); Yv=sp.symbols('y0:3')
def rp(vs,deg=2,den=4):
    import itertools
    e=0
    for a in itertools.product(range(deg+1),repeat=3):
        if sum(a)<=deg: e+=sp.Rational(random.randint(-4,4),random.randint(1,den))*vs[0]**a[0]*vs[1]**a[1]*vs[2]**a[2]
    return e
pt={X[0]:sp.Rational(1,5),X[1]:sp.Rational(-1,6),X[2]:sp.Rational(2,7)}
def metric():
    m=sp.zeros(3,3)
    for i in range(3):
        for j in range(i,3):
            m[i,j]=m[j,i]=(1 if i==j else 0)+rp(X)/40
    return m
g=metric(); gh=metric(); gi=g.inv(); ghi=gh.inv(); sq=sp.sqrt(g.det())
Gam=[[[sum(gi[k,l]*(g[l,i].diff(X[j])+g[l,j].diff(X[i])-g[i,j].diff(X[l])) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
l=[X[a]+rp(X)/10 for a in range(3)]
w=rp(X,3); chi=1+rp(X)/5
ph=[[0]*3 for _ in range(3)]
for a in range(3):
    for b in range(a,3): ph[a][b]=ph[b][a]=rp(Yv,3)
R=range(3)
sl={Yv[a]:l[a] for a in R}
P=[[sum(ghi[i,j]*l[a].diff(X[i])*l[c].diff(X[j]) for i in R for j in R)-(1 if a==c else 0) for c in R] for a in R]
XX=[[chi*sum(ghi[i,j]*l[a].diff(X[j]) for j in R) for i in R] for a in R]
def div(v): return sum((sq*v[i]).diff(X[i]) for i in R)/sq
def nab(v,z): # nabla_v z
    return [sum(v[i]*(z[k].diff(X[i])+sum(Gam[k][i][j]*z[j] for j in R)) for i in R) for k in R]
Hess=[[w.diff(X[i],X[j])-sum(Gam[k][i][j]*w.diff(X[k]) for k in R) for j in R] for i in R]
ev=lambda e: sp.N(e.subs(pt),40)
phl=[[ph[a][b].subs(sl,simultaneous=True) for b in R] for a in R]
dphl=[[[ph[a][b].diff(Yv[c]).subs(sl,simultaneous=True) for c in R] for b in R] for a in R]  # d_c ph^{ab}
dv=[sum(ph[a][b].diff(Yv[a]) for a in R) for b in R]
dvl=[dv[b].subs(sl,simultaneous=True) for b in R]
ddvl=[[dv[b].diff(Yv[c]).subs(sl,simultaneous=True) for c in R] for b in R]  # d_c (d ph)^b
dd=sum(dv[b].diff(Yv[b]) for b in R).subs(sl,simultaneous=True)
dw=lambda v: sum(w.diff(X[i])*v[i] for i in R)
divX=[div(XX[a]) for a in R]
T1=sum(phl[a][b]*Hess[i][j]*XX[a][i]*XX[b][j] for a in R for b in R for i in R for j in R)
e1=sum(chi*P[a][c]*dphl[a][b][c]*dw(XX[b]) for a in R for b in R for c in R)
e2=sum(phl[a][b]*(dw(XX[b])*divX[a]+dw(nab(XX[a],XX[b]))) for a in R for b in R)
e3=-w*(sum(dvl[b]*(sum(chi.diff(X[i])*XX[b][i] for i in R)+chi*divX[b]) for b in R)+chi**2*sum(P[b][c]*ddvl[b][c] for b in R for c in R))
field=[w*chi*sum(dvl[b]*XX[b][i] for b in R)-sum(phl[a][b]*dw(XX[b])*XX[a][i] for a in R for b in R) for i in R]
lhs=ev(chi**2*w*dd); rhs=ev(T1)+ev(e1)+ev(e2)+ev(e3)+ev(div(field))
print('lhs',sp.N(lhs,18),'rhs',sp.N(rhs,18),'diff',sp.N(lhs-rhs,5))
print('sizes: T1',sp.N(ev(T1),6),' e1',sp.N(ev(e1),6),' e2',sp.N(ev(e2),6),' e3',sp.N(ev(e3),6))
