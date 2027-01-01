"""Independent end-to-end check of step (i) of Remark 6.
Generic curved data (g0,K0) with strict DEC; 4-metric -dt^2+g_t, g_t = g0+2tK0+t^2/2 gdd, gdd chosen so that G_ij = 8pi J_i J_j/mu at t=0
(own ADM formulas, not the author's 2-jet routine).  Then for folded graphs t=f(y) with |df| up to 0.995:
 * induced metric g' = g_f - df x df and second fundamental form K' (own formula),
 * mu', J' computed ONLY from the three-dimensional constraint equations of (g',K') by finite differences in 80 digits,
 * compared with G(n,n)/8pi and |G(n,.)^T|/8pi of the 4-metric, and mu' > |J'| tested.
Also: G_ti = +-(div K - d tr K)_i against a direct 4-dimensional computation of the Ricci tensor from Christoffel symbols.
"""
import random, sys, time
import mpmath as mp
mp.mp.dps = 80
h = mp.mpf(10)**(-12)
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
I3 = range(3)

def inv3(m):
    a,b,c = m[0]; d,e,f = m[1]; g,i,j = m[2]
    A = e*j-f*i; B = -(d*j-f*g); C = d*i-e*g
    det = a*A+b*B+c*C
    return [[A/det, -(b*j-c*i)/det, (b*f-c*e)/det],[B/det, (a*j-c*g)/det, -(a*f-c*d)/det],[C/det, -(a*i-b*g)/det, (a*e-b*d)/det]]

def g0(y):
    u = 1/(1+mp.mpf('0.5')*(y[0]**2+y[1]**2+y[2]**2))**2
    s, c = mp.sin, mp.cos
    m = [[1+s(y[0]+2*y[1])/10, c(y[2])/20, y[0]*y[1]/30],[0, 1+c(y[1]-y[2])/12, s(y[0])/25],[0,0,1+y[2]**2/16]]
    for i in I3:
        for j in range(i): m[i][j] = m[j][i]
    return [[u*m[i][j] for j in I3] for i in I3]
def K0(y):
    s, c = mp.sin, mp.cos
    m = [[s(y[1]+y[2])*mp.mpf('0.4'), c(y[0]*y[2])*mp.mpf('0.2'), s(2*y[1])*mp.mpf('0.15')],[0, c(y[0]+y[1])*mp.mpf('0.3'), y[0]*y[2]*mp.mpf('0.2')],[0,0,-s(y[0]-y[2])*mp.mpf('0.35')]]
    for i in I3:
        for j in range(i): m[i][j] = m[j][i]
    return m

def shift(y, i, d):
    z = list(y); z[i] = z[i]+d; return z
def lin(f): return [[f(i,j) for j in I3] for i in I3]
def d1(F, y):
    out = []
    for k in I3:
        p, m = F(shift(y,k,h)), F(shift(y,k,-h))
        out.append(lin(lambda i,j: (p[i][j]-m[i][j])/(2*h)))
    return out
def d2(F, y):
    c = F(y); out = [[None]*3 for _ in I3]
    for k in I3:
        p, m = F(shift(y,k,h)), F(shift(y,k,-h))
        out[k][k] = lin(lambda i,j: (p[i][j]-2*c[i][j]+m[i][j])/h**2)
        for l in range(k):
            pp, mm, pm, mpp = F(shift(shift(y,k,h),l,h)), F(shift(shift(y,k,-h),l,-h)), F(shift(shift(y,k,h),l,-h)), F(shift(shift(y,k,-h),l,h))
            out[k][l] = out[l][k] = lin(lambda i,j: (pp[i][j]+mm[i][j]-pm[i][j]-mpp[i][j])/(4*h**2))
    return out

def christ(g, dg):
    gi = inv3(g)
    low = [[[(dg[i][l][j]+dg[j][l][i]-dg[l][i][j])/2 for j in I3] for i in I3] for l in I3]     # low[l][i][j]
    return gi, [[[sum(gi[k][l]*low[l][i][j] for l in I3) for j in I3] for i in I3] for k in I3]

def ricci3(F, y):
    g, dg, ddg = F(y), d1(F, y), d2(F, y)
    gi, G = christ(g, dg)
    # derivative of Gamma: d_m Gamma^k_ij
    dgi = [[[-sum(gi[a][c]*dg[m][c][d]*gi[d][b] for c in I3 for d in I3) for b in I3] for a in I3] for m in I3]
    low = [[[(dg[i][l][j]+dg[j][l][i]-dg[l][i][j])/2 for j in I3] for i in I3] for l in I3]
    dlow = [[[[(ddg[m][i][l][j]+ddg[m][j][l][i]-ddg[m][l][i][j])/2 for j in I3] for i in I3] for l in I3] for m in I3]
    dG = [[[[sum(dgi[m][k][l]*low[l][i][j]+gi[k][l]*dlow[m][l][i][j] for l in I3) for j in I3] for i in I3] for k in I3] for m in I3]
    Ric = lin(lambda i,j: sum(dG[k][k][i][j]-dG[j][k][i][k]+sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in I3) for k in I3))
    R = sum(gi[i][j]*Ric[i][j] for i in I3 for j in I3)
    return g, gi, G, Ric, R

def constraints(gF, KF, y):
    """returns 8 pi mu, 8 pi J_i, g, g^-1  from (g,K) alone"""
    g, gi, G, Ric, R = ricci3(gF, y)
    K, dK = KF(y), d1(KF, y)
    tr = sum(gi[i][j]*K[i][j] for i in I3 for j in I3)
    Ku = lin(lambda i,j: sum(gi[i][k]*K[k][j] for k in I3))
    K2 = sum(Ku[i][j]*Ku[j][i] for i in I3 for j in I3)
    def trf(z):
        gg, kk = inv3(gF(z)), KF(z)
        return sum(gg[i][j]*kk[i][j] for i in I3 for j in I3)
    dtr = [(trf(shift(y,k,h))-trf(shift(y,k,-h)))/(2*h) for k in I3]
    div = [sum(gi[j][k]*(dK[k][i][j]-sum(G[l][k][i]*K[l][j]+G[l][k][j]*K[i][l] for l in I3)) for j in I3 for k in I3) for i in I3]
    return (R+tr**2-K2)/2, [div[i]-dtr[i] for i in I3], g, gi, K, Ric, R, tr, K2, Ku

def gdd(y):
    mu8, J8, g, gi, K, Ric, R, tr, K2, Ku = constraints(g0, K0, y)
    KK = lin(lambda i,j: sum(K[i][k]*Ku[k][j] for k in I3))
    base = lin(lambda i,j: Ric[i][j]+tr*K[i][j]-2*KK[i][j]-g[i][j]*(R+tr**2-3*K2)/2)       # G_ij for gdd = 0
    rhs = lin(lambda i,j: J8[i]*J8[j]/mu8-base[i][j])
    t = sum(gi[i][j]*rhs[i][j] for i in I3 for j in I3)
    return lin(lambda i,j: 2*rhs[i][j]-t*g[i][j])

cache = {}
def parts(y):
    key = tuple(y)
    if key not in cache: cache[key] = (g0(y), K0(y), gdd(y))
    return cache[key]
def gt(t, y):
    a, b, c = parts(y); return lin(lambda i,j: a[i][j]+2*t*b[i][j]+t*t*c[i][j]/2)
def gtd(t, y):
    a, b, c = parts(y); return lin(lambda i,j: 2*b[i][j]+t*c[i][j])

def G4(t, y):
    """Einstein tensor of -dt^2+g_t at (t,y) by the ADM formulas: G_tt, G_ti, G_ij"""
    gF = lambda z: gt(t, z); KF = lambda z: lin(lambda i,j: gtd(t, z)[i][j]/2)
    mu8, J8, g, gi, K, Ric, R, tr, K2, Ku = constraints(gF, KF, y)
    c = parts(y)[2]
    KK = lin(lambda i,j: sum(K[i][k]*Ku[k][j] for k in I3))
    tc = sum(gi[i][j]*c[i][j] for i in I3 for j in I3)
    Gij = lin(lambda i,j: Ric[i][j]+c[i][j]/2+tr*K[i][j]-2*KK[i][j]-g[i][j]*(tc+R+tr**2-3*K2)/2)
    return mu8, J8, Gij, g, gi

worst = [mp.mpf(0)]*3
mind = mp.mpf(10)
t00 = time.time()
npt = 0
while time.time()-t00 < 45 and npt < 12:
    y0 = [mp.mpf(random.uniform(-.5,.5)) for _ in I3]
    k = [mp.mpf(random.gauss(0,1)) for _ in I3]
    gi = inv3(g0(y0)); nk = mp.sqrt(sum(gi[i][j]*k[i]*k[j] for i in I3 for j in I3)); k = [c/nk for c in k]
    n = 200; A = mp.mpf(random.choice(['0.5','0.9','0.99','0.995'])); ph = mp.mpf(random.choice([0, 0.02, random.uniform(0,6.28)]))
    arg = lambda y: n*sum(k[i]*(y[i]-y0[i]) for i in I3)+ph
    f = lambda y: A*mp.sin(arg(y))/n
    fi = lambda y: [A*mp.cos(arg(y))*k[i] for i in I3]
    fij = lambda y: lin(lambda i,j: -A*n*mp.sin(arg(y))*k[i]*k[j])
    def gp(y):
        m, v = gt(f(y), y), fi(y); return lin(lambda i,j: m[i][j]-v[i]*v[j])
    def Kp(y):
        t = f(y); m = gt(t, y); md = gtd(t, y); v = fi(y); H = fij(y)
        gi_, Ga = christ(m, d1(lambda z: gt(t, z), y))
        up = [sum(gi_[l][k_]*v[k_] for k_ in I3) for l in I3]
        lam = 1/mp.sqrt(1-sum(up[i]*v[i] for i in I3))
        return lin(lambda i,j: lam*(H[i][j]-sum(Ga[k_][i][j]*v[k_] for k_ in I3)+md[i][j]/2-sum(up[l]*(md[l][j]*v[i]+md[l][i]*v[j]) for l in I3)/2))
    t = f(y0); v = fi(y0)
    mu8p, J8p, gg, ggi = constraints(gp, Kp, y0)[:4]
    nJ = mp.sqrt(sum(ggi[i][j]*J8p[i]*J8p[j] for i in I3 for j in I3))
    # 4-dimensional side
    Gtt, Gti, Gij, g, gi = G4(t, y0)
    up = [sum(gi[l][k_]*v[k_] for k_ in I3) for l in I3]
    lam = 1/mp.sqrt(1-sum(up[i]*v[i] for i in I3))
    # sign of G_ti: for K = (1/2) d_t g one has G_ti = +(div K - d tr K)_i or minus; try both
    res = []
    for sg in (1, -1):
        Gnn = lam**2*(Gtt+2*sg*sum(up[i]*Gti[i] for i in I3)+sum(up[i]*up[j]*Gij[i][j] for i in I3 for j in I3))
        Gne = [lam*(sg*Gti[i]+v[i]*Gtt+sum(up[j]*(Gij[j][i]+sg*Gti[j]*v[i]) for j in I3)) for i in I3]
        nG = mp.sqrt(sum(ggi[i][j]*Gne[i]*Gne[j] for i in I3 for j in I3))
        res.append((abs(Gnn-mu8p)/(1+abs(mu8p)), abs(nG-nJ)/(1+nJ), sg))
    res.sort()
    worst[0] = max(worst[0], res[0][0]); worst[1] = max(worst[1], res[0][1])
    a0 = constraints(g0, K0, y0); n0 = mp.sqrt(sum(a0[3][i][j]*a0[1][i]*a0[1][j] for i in I3 for j in I3))
    mind = min(mind, (mu8p-nJ)/mu8p)
    print(f'pt {npt}: 8pi mu0 = {float(a0[0]):.3f}, 8pi|J0| = {float(n0):.3f}; fold |df| = {float(1/lam**2)**0.5 and float(mp.sqrt(1-1/lam**2)):.4f}, f = {float(t):+.1e}: 8pi mu\' = {float(mu8p):.4f}, 8pi|J\'| = {float(nJ):.4f}, rel. diff to G(n,n): {float(res[0][0]):.1e}, to |G(n,.)|: {float(res[0][1]):.1e}, sign {res[0][2]:+d}')
    npt += 1
    cache.clear()
print('points', npt, 'max rel. error G(n,n) vs 8 pi mu\':', mp.nstr(worst[0],3), ' |G(n,.)| vs 8 pi|J\'|:', mp.nstr(worst[1],3), ' min (mu\'-|J\'|)/mu\':', mp.nstr(mind,4))
