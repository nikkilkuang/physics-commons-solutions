# Pointwise identity used in Theorem A (spacetime harmonic functions, Lap u = -(tr K)|du|):
#   div( grad|du| + K(grad u,.) ) = |Hess u + K|du||^2/(2|du|) + 8pi( mu|du| + J(grad u) ) - K_Sigma |du|
# tested with random polynomial g, u, K0 and K := K0 + (trace correction) g/3, 50-digit finite differences.
import random
from mpmath import mp, mpf, matrix, sqrt, inverse
mp.dps=60; h=mpf(10)**(-14); R3=range(3)
def poly(sc,deg=3):
    c={(i,j,l):mpf(random.uniform(-sc,sc)) for i in range(deg+1) for j in range(deg+1-i) for l in range(deg+1-i-j)}
    return lambda x: sum(v*x[0]**i*x[1]**j*x[2]**l for (i,j,l),v in c.items())
def d(f,i):
    def df(x):
        a=list(x); b=list(x); a[i]+=h; b[i]-=h
        return (f(a)-f(b))/(2*h)
    return df
for seed in range(3):
    random.seed(seed)
    gp=[[poly(0.15) for j in R3] for i in R3]; kp=[[poly(0.5) for j in R3] for i in R3]; u0=poly(0.3)
    u=lambda x: u0(x)+x[0]+x[1]/3
    G=lambda x: matrix(3,3)+matrix([[ (1 if i==j else 0)+gp[min(i,j)][max(i,j)](x) for j in R3] for i in R3])
    gij=lambda i,j: (lambda x: (1 if i==j else 0)+gp[min(i,j)][max(i,j)](x))
    def chr_(x):
        gi=inverse(G(x)); D=[[[d(gij(i,j),m)(x) for m in R3] for j in R3] for i in R3]
        return [[[sum(gi[i,l]*(D[l][j][m]+D[l][m][j]-D[j][m][l]) for l in R3)/2 for m in R3] for j in R3] for i in R3]
    du=[d(u,i) for i in R3]
    def nrm(x):
        gi=inverse(G(x)); v=[f(x) for f in du]; return sqrt(sum(gi[i,j]*v[i]*v[j] for i in R3 for j in R3))
    def hess(x):
        C=chr_(x); return matrix([[d(du[i],j)(x)-sum(C[l][i][j]*du[l](x) for l in R3) for j in R3] for i in R3])
    def Kf(x):
        g=G(x); gi=inverse(g); H=hess(x); lap=sum(gi[i,j]*H[i,j] for i in R3 for j in R3)
        K0=matrix([[kp[min(i,j)][max(i,j)](x) for j in R3] for i in R3]); t=sum(gi[i,j]*K0[i,j] for i in R3 for j in R3)
        return K0+g*((-lap/nrm(x)-t)/3)
    x0=[mpf('0.1'),mpf('-0.07'),mpf('0.05')]
    sq=lambda x: sqrt(mp.det(G(x)))
    def flux(i):
        def F(x):
            gi=inverse(G(x)); K=Kf(x); up=[sum(gi[a,b]*du[b](x) for b in R3) for a in R3]
            w=[d(nrm,j)(x)+sum(K[j,a]*up[a] for a in R3) for j in R3]
            return sq(x)*sum(gi[i,j]*w[j] for j in R3)
        return F
    lhs=sum(d(flux(i),i)(x0) for i in R3)/sq(x0)
    g=G(x0); gi=inverse(g); C=chr_(x0)
    dC=[[[[d(lambda x,i=i,j=j,m=m: chr_(x)[i][j][m],l)(x0) for l in R3] for m in R3] for j in R3] for i in R3]
    Ric=matrix([[sum(dC[i][j][m][i]-dC[i][j][i][m]+sum(C[i][i][l]*C[l][j][m]-C[i][m][l]*C[l][j][i] for l in R3) for i in R3) for m in R3] for j in R3])
    Rs=sum(gi[i,j]*Ric[i,j] for i in R3 for j in R3)
    K=Kf(x0); H=hess(x0); n=nrm(x0); up=[sum(gi[a,b]*du[b](x0) for b in R3) for a in R3]; nu=[t/n for t in up]
    ip=lambda A,B: sum(gi[i,a]*gi[j,b]*A[i,j]*B[a,b] for i in R3 for j in R3 for a in R3 for b in R3)
    tr=sum(gi[i,j]*K[i,j] for i in R3 for j in R3); mu16=Rs+tr**2-ip(K,K)
    dK=[[[d(lambda x,i=i,j=j: Kf(x)[i,j],l)(x0)-sum(C[a][i][l]*K[a,j]+C[a][j][l]*K[i,a] for a in R3) for l in R3] for j in R3] for i in R3]
    J8=[sum(gi[i,l]*dK[i][j][l] for i in R3 for l in R3)-sum(gi[a,b]*dK[a][b][j] for a in R3 for b in R3) for j in R3]
    Hnn=sum(H[i,j]*nu[i]*nu[j] for i in R3 for j in R3); trH=sum(gi[i,j]*H[i,j] for i in R3 for j in R3)
    Hn=[sum(H[i,j]*nu[j] for j in R3) for i in R3]; Hn2=sum(gi[i,j]*Hn[i]*Hn[j] for i in R3 for j in R3)
    A2=(ip(H,H)-2*Hn2+Hnn**2)/n**2; Hm=(trH-Hnn)/n; Rnn=sum(Ric[i,j]*nu[i]*nu[j] for i in R3 for j in R3)
    Ks=Rs/2-Rnn+(Hm**2-A2)/2
    B=H+K*n
    rhs=ip(B,B)/(2*n)+mu16*n/2+sum(J8[i]*up[i] for i in R3)-Ks*n
    print('seed',seed,'lhs',mp.nstr(lhs,12),'rhs',mp.nstr(rhs,12),'diff',mp.nstr(lhs-rhs,3))
