# own helper: linearised Einstein tensor by brute-force expansion in eps (first order), no formula from the file used
import sympy as sp
def lin_einstein(g, k, X, simp=sp.simplify, lam=None):
    """g: background (sympy Matrix), k: perturbation (Matrix), X coords.
    returns (Ric0, R0, dRic, dR, dEin) with dEin = first order part of Ric - R g/2"""
    n = len(X)
    gi = g.inv().applyfunc(sp.simplify)
    dgi = -(gi*k*gi)
    def Gam(gi_, g_):
        return [[[sum(gi_[i,l]*(sp.diff(g_[l,j],X[m])+sp.diff(g_[l,m],X[j])-sp.diff(g_[j,m],X[l])) for l in range(n))/2
                  for m in range(n)] for j in range(n)] for i in range(n)]
    G0 = Gam(gi, g)
    G0 = [[[sp.simplify(G0[i][j][m]) for m in range(n)] for j in range(n)] for i in range(n)]
    Ga = Gam(gi, k); Gb = Gam(dgi, g)
    G1 = [[[Ga[i][j][m]+Gb[i][j][m] for m in range(n)] for j in range(n)] for i in range(n)]
    def Ric0f():
        R = sp.zeros(n,n)
        for j in range(n):
            for m in range(j,n):
                e = 0
                for i in range(n):
                    e += sp.diff(G0[i][j][m],X[i]) - sp.diff(G0[i][j][i],X[m])
                    for l in range(n):
                        e += G0[i][i][l]*G0[l][j][m] - G0[i][m][l]*G0[l][j][i]
                R[j,m]=R[m,j]=sp.simplify(e)
        return R
    def Ric1f():
        R = sp.zeros(n,n)
        for j in range(n):
            for m in range(j,n):
                e = 0
                for i in range(n):
                    e += sp.diff(G1[i][j][m],X[i]) - sp.diff(G1[i][j][i],X[m])
                    for l in range(n):
                        e += G1[i][i][l]*G0[l][j][m] + G0[i][i][l]*G1[l][j][m] - G1[i][m][l]*G0[l][j][i] - G0[i][m][l]*G1[l][j][i]
                R[j,m]=R[m,j]=e
        return R
    Ric0 = Ric0f(); Ric1 = Ric1f()
    R0 = sp.simplify(sum(gi[i,j]*Ric0[i,j] for i in range(n) for j in range(n)))
    R1 = sum(gi[i,j]*Ric1[i,j] + dgi[i,j]*Ric0[i,j] for i in range(n) for j in range(n))
    dE = sp.zeros(n,n)
    for i in range(n):
        for j in range(n):
            dE[i,j] = Ric1[i,j] - R0*k[i,j]/2 - R1*g[i,j]/2
    return Ric0, R0, Ric1, R1, dE
