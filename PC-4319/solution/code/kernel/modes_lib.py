"""Linearised Einstein tensor on g = f dtau^2 + dr^2/f + r^2 dOmega^2, tau-independent perturbations, by brute force."""
import sympy as sp
t,r,th,ph=sp.symbols('tau r theta phi',real=True); X=(t,r,th,ph)
M,Lam=sp.symbols('M Lambda',real=True)
f=1-2*M/r-Lam*r**2/3
g=sp.diag(f,1/f,r**2,r**2*sp.sin(th)**2); gi=sp.diag(1/f,f,1/r**2,1/(r**2*sp.sin(th)**2))
R4=range(4)
Gam=[[[sum(gi[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in R4)/2 for j in R4] for i in R4] for k in R4]
def cov1(w):  # nabla_i w_j
    return [[sp.diff(w[j],X[i])-sum(Gam[k][i][j]*w[k] for k in R4) for j in R4] for i in R4]
def cov2(h):  # D[i][j][k] = nabla_i h_jk
    return [[[sp.diff(h[j,k],X[i])-sum(Gam[l][i][j]*h[l,k]+Gam[l][i][k]*h[j,l] for l in R4) for k in R4] for j in R4] for i in R4]
def lie(w):
    c=cov1(w); return sp.Matrix(4,4,lambda i,j:c[i][j]+c[j][i])
def dRic(h):
    D=cov2(h)
    C=[[[gi[k,k]*(D[i][j][k]+D[j][i][k]-D[k][i][j])/2 for j in R4] for i in R4] for k in R4]   # delta Gamma^k_ij
    tr=[sum(C[k][i][k] for k in R4) for i in R4]
    ctr=cov1(tr)
    out=sp.zeros(4,4)
    for i in R4:
        for j in range(i,4):
            e=-ctr[j][i]
            for k in R4:
                e+=sp.diff(C[k][i][j],X[k])+sum(Gam[k][k][l]*C[l][i][j]-Gam[l][k][i]*C[k][l][j]-Gam[l][k][j]*C[k][i][l] for l in R4)
            out[i,j]=out[j,i]=e
    return out
def dEin_plus(h):
    """D Ein(h) + Lam h at the Einstein metric g (Ric = Lam g, R = 4 Lam)"""
    dR=dRic(h); DR=sum(gi[i,i]*dR[i,i] for i in R4)-Lam*sum(gi[i,i]*h[i,i] for i in R4)
    return (dR-g*DR/2-2*Lam*h+Lam*h)
