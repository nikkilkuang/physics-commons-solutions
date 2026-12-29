# Verify the "point charge" (marginal 1/r defect) solution of Einstein-Maxwell-AdS4, eq. (II.10)-(II.11) of 1412.1830,
# R_ab + 3 g_ab = 2(F_ac F_b^c - g_ab F^2/4), and get chi = A_t/sqrt(-g_tt).
import sympy as sp
t,eta,xi,ph=sp.symbols('t eta xi phi',positive=True); lam=sp.symbols('lambda',positive=True)
X=[t,eta,xi,ph]
f=2-xi**2+(lam-1)*(1-xi**2)**2*(2-(lam+3)*xi**2)
w=1/(lam**2*(1-xi**2)**2)
g=sp.diag(-w*eta**2, w/eta**2, w*4*lam**2/f, w*xi**2*f)
a2=(lam-1)*(lam+3)/lam**4
gi=g.inv()
def Gam(a,b,c): return sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2
G=[[[sp.simplify(Gam(a,b,c)) for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c):
    return sp.simplify(sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4)))
# F_{eta t} = a_lambda (A = a_lambda eta dt), only F^2-type combinations enter
F=sp.zeros(4); s=sp.symbols('s'); F[1,0]=s; F[0,1]=-s
Fu=gi*F*gi
F2=sum(F[i,j]*Fu[i,j] for i in range(4) for j in range(4))
res=[]
for b in range(4):
    for c in range(b,4):
        T=2*(sum(F[b,i]*gi[i,i]*F[c,i] for i in range(4))-g[b,c]*F2/4)
        e=sp.simplify((Ric(b,c)+3*g[b,c]-T).subs(s**2,a2).subs(s,sp.sqrt(a2)))
        res.append(e)
print("Einstein residuals:",res)
sq=sp.sqrt(-g.det()); print("Maxwell residual:", sp.simplify(sp.diff(sp.simplify(sq*Fu[1,0]),eta)))
chi2=sp.simplify(a2*eta**2/(w*eta**2)); print("chi^2 =",sp.factor(chi2),"; at axis:",sp.factor(chi2.subs(xi,0)))
ls=(sp.sqrt(33)-3)/2
print("a_max: lam*=",sp.N(ls)," a=",sp.N(sp.sqrt(a2.subs(lam,ls)))," d(a^2)/dlam=",sp.simplify(sp.diff(a2,lam).subs(lam,ls))," chi_axis(lam*)=",sp.N(sp.sqrt(chi2.subs(xi,0).subs(lam,ls)),12)," 1/chi=",sp.N(1/sp.sqrt(chi2.subs(xi,0).subs(lam,ls)),12))
