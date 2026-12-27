"""Independent boundary curvature using derivatives of Christoffel symbols.

The metric perturbation is normalized to unit angular coefficient at the test
point. The derivative in epsilon is computed for arbitrary integer mode n.
"""
import sympy as sp

Q = sp.Rational
t,u,p,q = coords = sp.symbols("t u p q", real=True)
n = sp.symbols("n", positive=True, integer=True)
a,b = Q(5,17),Q(8,17)
u0 = Q(3,4)
point = {t:0, u:u0, p:0, q:0}
I = range(4)
dt,du,dp,dq = [sp.eye(4)[:,i] for i in I]
eta = (b*(1-u)-a*u)/(b*(1-u)+a*u)
d1 = sp.factor((a*(1+eta)+b*(1-eta))/2)
d2 = sp.factor(1-((1+3*eta)*a+(1-3*eta)*b)/2)
G = sp.factor((1-eta**2)*d1)
sigma = ((1-eta)*dp/a+(1+eta)*dq/b).applyfunc(sp.factor)
az = -dp/a+dq/b
wt = dt+(1-d1)*sigma/2+(a-b)*(1-eta**2)*az/4
model = ((1+d2)*sigma*sigma.T+G*az*az.T+eta.diff(u)**2/G*du*du.T
         -2*(sigma*wt.T+wt*sigma.T)).applyfunc(sp.factor)
angle = n*(12*p+q)
log_form = -sp.cos(angle)*du/(2*(1-u))-sp.sin(angle)*dq
shape = (u/u0)**(6*n)*((1-u)/(1-u0))**(n/2)
linear = -2*shape*(sigma*log_form.T+log_form*sigma.T)

def at(metric):
    return metric.subs(point).applyfunc(sp.factor)

def metric_jets(metric):
    dg = [metric.diff(x) for x in coords]
    return at(metric), [at(row) for row in dg], [[at(row.diff(x)) for x in coords] for row in dg]

def boundary_curvature():
    g0, g1, g2 = metric_jets(model)
    h0, h1, h2 = metric_jets(linear)
    # Evaluate through first order using g^{-1}'=-g^{-1} h g^{-1}.
    ginv = g0.inv()
    hinv = -ginv*h0*ginv
    def first_kind(first, j, k):
        return sp.Matrix([(first[j][l,k]+first[k][l,j]-first[l][j,k])/2 for l in I])
    def christoffels(inv, first):
        return [[inv*first_kind(first,j,k) for k in I] for j in I]
    Gamma = christoffels(ginv,g1)
    def gamma_change(dinv, first, inv, dfirst):
        return [[dinv*first_kind(first,j,k)+inv*first_kind(dfirst,j,k)
                 for k in I] for j in I]
    change = gamma_change(hinv,g1,ginv,h1)
    inv_d = [-ginv*g1[i]*ginv for i in I]
    hinv_d = [-inv_d[i]*h0*ginv-ginv*h1[i]*ginv-ginv*h0*inv_d[i] for i in I]
    dGamma = [gamma_change(inv_d[i],g1,ginv,g2[i]) for i in I]
    dchange = []
    for i in I:
        part1 = gamma_change(hinv_d[i],g1,hinv,g2[i])
        part2 = gamma_change(inv_d[i],h1,ginv,h2[i])
        dchange.append([[part1[j][k]+part2[j][k] for k in I] for j in I])
    def R_up(i,j,k,l):
        return (dGamma[k][j][l][i]-dGamma[l][j][k][i]
                +sum(Gamma[k][v][i]*Gamma[j][l][v]-Gamma[l][v][i]*Gamma[j][k][v] for v in I))
    def R_change(i,j,k,l):
        return (dchange[k][j][l][i]-dchange[l][j][k][i]
                +sum(change[k][v][i]*Gamma[j][l][v]+Gamma[k][v][i]*change[j][l][v]
                     -change[l][v][i]*Gamma[j][k][v]-Gamma[l][v][i]*change[j][k][v] for v in I))
    ric = sp.Matrix(4,4,lambda j,l:sum(R_up(i,j,i,l) for i in I))
    dric = sp.Matrix(4,4,lambda j,l:sum(R_change(i,j,i,l) for i in I))
    sc = (ginv*ric).trace()
    dsc = (ginv*dric+hinv*ric).trace()
    i,j,k,l = 0,2,1,2
    change_r = sum(h0[i,v]*R_up(v,j,k,l)+g0[i,v]*R_change(v,j,k,l) for v in I)
    def wedge_ric(g,r):
        return g[i,k]*r[j,l]+g[j,l]*r[i,k]-g[i,l]*r[j,k]-g[j,k]*r[i,l]
    change_c = (change_r-(wedge_ric(h0,ric)+wedge_ric(g0,dric))/2
                +(dsc*wedge_ric(g0,g0)/2+sc*wedge_ric(h0,g0))/6)
    return sp.factor(change_c)

if __name__ == "__main__":
    normalized = boundary_curvature()
    assert sp.factor(normalized+7344*n/23) == 0
    print("Linearized C[t,phi1,u,phi1] divided by the mode amplitude at u=3/4:", normalized)
    amp = u0**6*sp.sqrt(1-u0)/12
    assert amp*normalized.subs(n,1) == -Q(111537,47104)
    print("First mode unnormalized derivative:", sp.factor(amp*normalized.subs(n,1)))
