# High-precision finite-difference check of (3.3), the sign and size of (3.4), and (3.6), from the exact constraints.
import mpmath as mp
mp.mp.dps=70; h=mp.mpf(10)**-14; I3=range(3)
def E(i): return [h if k==i else mp.mpf(0) for k in I3]
def add(x,d,s=1): return [a+s*b for a,b in zip(x,d)]
def d1(f,x,i): return (f(add(x,E(i)))-f(add(x,E(i),-1)))/(2*h)
def mat_d1(F,x,i):
    A=F(add(x,E(i)));B=F(add(x,E(i),-1)); return (A-B)/(2*h)
def constraints(gf,Kf,x):
    g=gf(x);gi=g**-1;K=Kf(x)
    def Gam(z):
        gg=gf(z)**-1;dg=[mat_d1(gf,z,k) for k in I3]
        return [[[sum(gg[a,d]*(dg[b][d,c]+dg[c][d,b]-dg[d][b,c]) for d in I3)/2 for c in I3] for b in I3] for a in I3]
    G=Gam(x);Gp=[Gam(add(x,E(k))) for k in I3];Gm=[Gam(add(x,E(k),-1)) for k in I3]
    dG=lambda k,a,b,c:(Gp[k][a][b][c]-Gm[k][a][b][c])/(2*h)
    Ric=mp.matrix(3,3)
    for b in I3:
        for c in I3:
            Ric[b,c]=sum(dG(a,a,b,c)-dG(c,a,b,a)+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in I3) for a in I3)
    S=sum(gi[i,j]*Ric[i,j] for i in I3 for j in I3)
    tr=sum(gi[i,j]*K[i,j] for i in I3 for j in I3)
    KK=sum(gi[i,k]*gi[j,l]*K[i,j]*K[k,l] for i in I3 for j in I3 for k in I3 for l in I3)
    dK=[mat_d1(Kf,x,k) for k in I3]
    nab=lambda k,i,j:dK[k][i,j]-sum(G[a][k][i]*K[a,j]+G[a][k][j]*K[i,a] for a in I3)
    J=[sum(gi[j,k]*(nab(k,i,j)-nab(i,j,k)) for j in I3 for k in I3)/(8*mp.pi) for i in I3]
    mu=(S+tr**2-KK)/(16*mp.pi)
    return mu,J,mp.sqrt(sum(gi[i,j]*J[i]*J[j] for i in I3 for j in I3))
r2=lambda x:sum(v*v for v in x)
# U=a/sqrt(1+R^2): -Lap U = 3a(1+R^2)^(-5/2)=4 pi rho
U=lambda x:mp.mpf('1.3')/mp.sqrt(1+r2(x)); rho=lambda x:3*mp.mpf('1.3')*(1+r2(x))**(-mp.mpf(5)/2)/(4*mp.pi)
def slice_data(tau,e):
    def g4(z): # z=(T,x)
        u=U(z); return 1-2*e*u,(1+e*u/2)**4
    def gf(x):
        N2,p=g4(x);t=[d1(tau,x,i) for i in I3]
        return mp.matrix(3,3)+mp.matrix([[(p if i==j else 0)-N2*t[i]*t[j] for j in I3] for i in I3])
    def Kf(x):
        N2,p=g4(x);t=[d1(tau,x,i) for i in I3]
        dN2=[d1(lambda z:g4(z)[0],x,i) for i in I3];dp=[d1(lambda z:g4(z)[1],x,i) for i in I3]
        W=mp.sqrt(1/N2-sum(v*v for v in t)/p)
        nT=-1/W;n=[v/W for v in t]
        K=mp.matrix(3,3)
        for i in I3:
            for j in I3:
                tij=(tau(add(add(x,E(i)),E(j)))-tau(add(add(x,E(i)),E(j),-1))-tau(add(add(x,E(i),-1),E(j)))+tau(add(add(x,E(i),-1),E(j),-1)))/(4*h*h)
                # Gamma^T_{Ti}=dN2_i/(2N2); Gamma^k_TT=dN2_k/(2p); Gamma^k_ij=(d_i p d_kj+d_j p d_ki-d_k p d_ij)/(2p)
                aT=tij+(dN2[i]*t[j]+dN2[j]*t[i])/(2*N2)
                ak=[dN2[k]*t[i]*t[j]/(2*p)+((dp[i] if k==j else 0)+(dp[j] if k==i else 0)-(dp[k] if i==j else 0))/(2*p) for k in I3]
                K[i,j]=-(nT*aT+sum(n[k]*ak[k] for k in I3))
        return K
    return gf,Kf
x0=[mp.mpf(3)/5,-mp.mpf(2)/7,mp.mpf(4)/9]
tau=lambda x:x[0]*r2(x)/(1+r2(x))/3+x[1]*mp.exp(-r2(x)/4)/5
t=[d1(tau,x0,i) for i in I3];nt=mp.sqrt(sum(v*v for v in t))
for e in ('1e-2','1e-3','1e-4'):
    e=mp.mpf(e);mu,J,nJ=constraints(*slice_data(tau,e),x0)
    print("e=%s"%mp.nstr(e,3),"(mu-e rho/(1-|dt|^2))/e^2=",mp.nstr((mu-e*rho(x0)/(1-nt**2))/e**2,8),"(|J|-|dt|mu)/e^2=",mp.nstr((nJ-nt*mu)/e**2,8),"(mu-|J|-e rho/(1+|dt|))/e^2=",mp.nstr((mu-nJ-e*rho(x0)/(1+nt))/e**2,8))
v=mp.mpf(3)/5;gam=mp.mpf(5)/4;e=mp.mpf('1e-6')
mu,J,nJ=constraints(*slice_data(lambda x:v*x[0],e),x0)
print("(3.4): mu/(e g^2 rho)=",mp.nstr(mu/(e*gam**2*rho(x0)),10)," J_y1/(e g^2 rho v)=",mp.nstr(gam*J[0]/(e*gam**2*rho(x0)*v),10)," J_2,J_3 rel:",mp.nstr(J[1]/J[0],3),mp.nstr(J[2]/J[0],3))
# (3.6)
g0=lambda x:mp.matrix([[(1 if i==j else 0)+x[i]*x[j]/(10*(1+r2(x)))+(x[2]/7 if i==j==0 else 0) for j in I3] for i in I3])
K0=lambda x:mp.matrix([[mp.mpf(i+j+1)/5*x[(i+j)%3]+(mp.mpf(1)/3 if i==j else 0) for j in I3] for i in I3])
u=lambda x:1+mp.exp(-r2(x))/4+x[0]*x[1]/20
m0,J0,_=constraints(g0,K0,x0);m1,J1,_=constraints(lambda x:u(x)**4*g0(x),lambda x:u(x)**2*K0(x),x0)
def fl(x,i):
    gi=g0(x)**-1;return mp.sqrt(mp.det(g0(x)))*sum(gi[i,j]*d1(u,x,j) for j in I3)
Lap=sum((fl(add(x0,E(i)),i)-fl(add(x0,E(i),-1),i))/(2*h) for i in I3)/mp.sqrt(mp.det(g0(x0)))
gi=g0(x0)**-1;du=[d1(u,x0,j) for j in I3];gu=[sum(gi[i,j]*du[j] for j in I3) for i in I3];uu=u(x0)
print("(3.6) mu residual:",mp.nstr(16*mp.pi*m1-(16*mp.pi*m0/uu**4-8*Lap/uu**5),5)," J residuals:",[mp.nstr(8*mp.pi*J1[i]-(8*mp.pi*J0[i]/uu**2+4*sum(K0(x0)[i,j]*gu[j] for j in I3)/uu**3),5) for i in I3])
