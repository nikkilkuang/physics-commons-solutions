"""Generic (slow, brute force) geometry in the coordinate basis (X0,phi,psi,x,j).
All fields have the dependence e^{i l theta} f(x,j), theta = 2 phi - psi, so that
d_0 -> 0, d_phi -> 2 i l, d_psi -> -i l.  Everything is a Jet in the two variables (x,j).
Used only as the reference in tests and to evaluate curvature at points."""
from tay import Ring, Jet

def zero_like(j):
    return j*0

def mat_inv_block(g):
    """inverse of a 5x5 matrix of jets that is a 3x3 block plus diagonal"""
    a = [[g[i][j] for j in range(3)] for i in range(3)]
    def cof(i, j):
        r = [k for k in range(3) if k != i]; s = [k for k in range(3) if k != j]
        m = a[r[0]][s[0]]*a[r[1]][s[1]] - a[r[0]][s[1]]*a[r[1]][s[0]]
        return m if (i+j) % 2 == 0 else -m
    det = a[0][0]*cof(0, 0)+a[0][1]*cof(0, 1)+a[0][2]*cof(0, 2)
    idet = det.inv()
    z = det*0
    gi = [[z]*5 for _ in range(5)]
    for i in range(3):
        for j in range(3):
            gi[i][j] = cof(j, i)*idet
    gi[3][3] = g[3][3].inv()
    gi[4][4] = g[4][4].inv()
    return gi, det

def d_metric(f, c):
    """derivative of an invariant function"""
    if c < 3:
        return f.trunc(f.R.d-1)*0
    return f.diff(c-3)

def christoffel(g, gi):
    """Gam[p][c][a] = Gamma^p_{ca}; degree d-1"""
    n = 5
    d1 = g[0][0].R.d-1
    dg = [[[d_metric(g[a][b], c) for c in range(n)] for b in range(n)] for a in range(n)]
    gt = [[gi[a][b].trunc(d1) for b in range(n)] for a in range(n)]
    low = [[[(dg[q][a][c]+dg[q][c][a]-dg[c][a][q])*0.5 for a in range(n)] for c in range(n)] for q in range(n)]
    G = [[[None]*n for _ in range(n)] for _ in range(n)]
    for p in range(n):
        for c in range(n):
            for a in range(n):
                s = None
                for q in range(n):
                    # block structure
                    if (p < 3) != (q < 3) or (p >= 3 and q != p):
                        continue
                    t = gt[p][q]*low[q][c][a]
                    s = t if s is None else s+t
                G[p][c][a] = s
    return G

def riemann_up(G):
    """R^a_{bcd} = d_c G^a_{db} - d_d G^a_{cb} + G^a_{cp}G^p_{db} - G^a_{dp}G^p_{cb}; degree d-2"""
    n = 5
    d2 = G[0][0][0].R.d-1
    T = [[[G[a][b][c].trunc(d2) for c in range(n)] for b in range(n)] for a in range(n)]
    def D(f, c):
        return d_metric(f, c)
    R = [[[[None]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    if d < c:
                        R[a][b][c][d] = -R[a][b][d][c]
                        continue
                    s = D(G[a][d][b], c)-D(G[a][c][b], d)
                    for p in range(n):
                        s = s+T[a][c][p]*T[p][d][b]-T[a][d][p]*T[p][c][b]
                    R[a][b][c][d] = s
    return R

def lower_first(g, R):
    n = 5
    d2 = R[0][0][0][0].R.d
    gt = [[g[a][b].trunc(d2) for b in range(n)] for a in range(n)]
    out = [[[[None]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    s = None
                    for p in range(n):
                        if (p < 3) != (a < 3) or (a >= 3 and p != a):
                            continue
                        t = gt[a][p]*R[p][b][c][d]
                        s = t if s is None else s+t
                    out[a][b][c][d] = s
    return out

def ricci(R):
    n = 5
    out = [[None]*n for _ in range(n)]
    for b in range(n):
        for d in range(n):
            s = R[0][b][0][d]
            for a in range(1, n):
                s = s+R[a][b][a][d]
            out[b][d] = s
    return out
