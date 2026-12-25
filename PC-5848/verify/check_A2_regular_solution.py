#!/usr/bin/env python3
"""Check A2: explicit l=2 linearised vacuum solutions on Minkowski space, regular at r=0, with curvature
homogeneous of degree -2-z  (TT gauge, C = constant symmetric trace-free tensor, L = Laplacian = d_t^2 on chi):
   h_ij = C_ij L^2 chi - (C_il d_l d_j + C_jl d_l d_i) L chi + 1/2 d_i d_j (C_kl d_k d_l) chi + 1/2 delta_ij L (C_kl d_k d_l) chi
   chi = [f(t+r)-f(t-r)]/r ,  f(y) = y^(5-z)   (f = y^(5-z) log y for z = 1,2).
With D = r^-1 d_r :  h_ij = a C_ij + b (C_xi x_j + C_xj x_i) + c C_xx delta_ij + d C_xx x_i x_j ,
   a = chi_tttt - 2 D chi_tt + D^2 chi,  b = -D^2 chi_tt + D^3 chi,  c = (D^3 chi + D^2 chi_tt)/2,  d = D^4 chi/2.
E_ij = R_titj = -h_ij,tt/2 ,  R_tijk = d_t(d_k h_ij - d_j h_ik)/2 ,  R_ijkl = lin. Riemann of h.
We verify (exact rational/algebraic arithmetic replaced by 160-digit arithmetic at generic points):
  tr h = 0, div h = 0, box h = 0, tr-free Ricci identities R_ijkl = -eps_ijm eps_kln E_mn ;
and compute  E_ij(t,0)  and the coefficient of the Psi0-type component  Psi := [R(l,X,l,X)-R(l,Y,l,Y)] , l = d_t+d_r,
at the light cone.  Prediction (spin-2 radial ODE, flat_spin2.py):  Psi(t,0) / lim r^{2+z} Psi = (32/5)(3-z) 2^(z-3) .
"""
import mpmath as mp, itertools, sys
mp.mp.dps=160   # individual terms blow up like u^(-3-z) near the light cone, so carry many digits
def taylor_f(z):
    """returns function (y,k)-> k-th derivative of f at y"""
    n=5-mp.mpf(z)
    if abs(n-mp.nint(n))<mp.mpf(10)**-30:
        n=int(mp.nint(n))
        def fd(y,k):
            # derivative of y^n log y : y^(n-k)[ (n)_k log y + d/dn (n)_k ]
            ff=mp.mpf(1); dff=mp.mpf(0)
            for j in range(k): dff=dff*(n-j)+ff; ff=ff*(n-j)
            return mp.mpf(y)**(n-k)*(ff*mp.log(y)+dff)
    else:
        def fd(y,k): return mp.ff(n,k)*mp.mpf(y)**(n-k)
    return fd
# represent chi derivatives:  D^m [ F(t,r)/r ] with F = f(t+r)-f(t-r):  sum of coefficient * F^(j)(t,r) r^-q,  F^(j) = d_r^j F
def Dpow(m):
    terms={(0,1):mp.mpf(1)}          # (j,q): coeff  -> F^(j) r^-q
    for _ in range(m):
        new={}
        for (j,q),c in terms.items():
            new[(j+1,q+1)]=new.get((j+1,q+1),0)+c
            new[(j,q+2)]=new.get((j,q+2),0)-q*c
        terms=new
    return terms
DP=[Dpow(m) for m in range(9)]
def chi_d(fd,t,r,nt,m):
    """d_t^nt D^m chi"""
    s=mp.mpf(0)
    for (j,q),c in DP[m].items():
        if c==0: continue
        k=j+nt
        s+=c*(fd(t+r,k)-(-1)**j*fd(t-r,k))/mp.mpf(r)**q
    return s
def h_and_derivs(z,C):
    fd=taylor_f(z)
    def rad(t,r,nt,m):   # D^m d_t^nt of (a,b,c,d)
        X=lambda a,b: chi_d(fd,t,r,nt+a,m+b)
        return (X(4,0)-2*X(2,1)+X(0,2), -X(2,2)+X(0,3), (X(0,3)+X(2,2))/2, X(0,4)/2)
    return rad
def tensors(z,C,t,x):
    """returns h (3x3), d_k h_ij, d_k d_l h_ij, with nt time derivatives available through closures, via structure formula"""
    rad=h_and_derivs(z,C)
    r=mp.sqrt(sum(xi**2 for xi in x))
    d=lambda i,j: mp.mpf(1) if i==j else mp.mpf(0)
    Cx=[sum(C[i][l]*x[l] for l in range(3)) for i in range(3)]
    Cxx=sum(Cx[i]*x[i] for i in range(3))
    # polynomial tensors P_n(i,j) and their x-derivatives
    P=[lambda i,j:C[i][j], lambda i,j:Cx[i]*x[j]+Cx[j]*x[i], lambda i,j:Cxx*d(i,j), lambda i,j:Cxx*x[i]*x[j]]
    dP=[lambda k,i,j:mp.mpf(0),
        lambda k,i,j:C[i][k]*x[j]+Cx[i]*d(j,k)+C[j][k]*x[i]+Cx[j]*d(i,k),
        lambda k,i,j:2*Cx[k]*d(i,j),
        lambda k,i,j:2*Cx[k]*x[i]*x[j]+Cxx*(d(i,k)*x[j]+x[i]*d(j,k))]
    ddP=[lambda k,l,i,j:mp.mpf(0),
        lambda k,l,i,j:C[i][k]*d(j,l)+C[i][l]*d(j,k)+C[j][k]*d(i,l)+C[j][l]*d(i,k),
        lambda k,l,i,j:2*C[k][l]*d(i,j),
        lambda k,l,i,j:2*C[k][l]*x[i]*x[j]+2*Cx[k]*(d(i,l)*x[j]+x[i]*d(j,l))+2*Cx[l]*(d(i,k)*x[j]+x[i]*d(j,k))+Cxx*(d(i,k)*d(j,l)+d(i,l)*d(j,k))]
    cache={}
    def F(nt,m):
        if (nt,m) not in cache: cache[(nt,m)]=rad(t,r,nt,m)
        return cache[(nt,m)]
    def h(i,j,nt=0): f=F(nt,0); return sum(f[n]*P[n](i,j) for n in range(4))
    def dh(k,i,j,nt=0):
        f=F(nt,0); g=F(nt,1); return sum(f[n]*dP[n](k,i,j)+g[n]*x[k]*P[n](i,j) for n in range(4))
    def ddh(k,l,i,j,nt=0):
        f=F(nt,0); g=F(nt,1); e=F(nt,2)
        return sum(f[n]*ddP[n](k,l,i,j)+g[n]*(x[k]*dP[n](l,i,j)+x[l]*dP[n](k,i,j)+d(k,l)*P[n](i,j))+e[n]*x[k]*x[l]*P[n](i,j) for n in range(4))
    return h,dh,ddh
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def curvature(z,C,t,x):
    h,dh,ddh=tensors(z,C,t,x)
    E=[[-h(i,j,2)/2 for j in range(3)] for i in range(3)]
    T=lambda i,j,k: (dh(k,i,j,1)-dh(j,i,k,1))/2
    Rs=lambda i,j,k,l: (ddh(j,k,i,l)+ddh(i,l,j,k)-ddh(i,k,j,l)-ddh(j,l,i,k))/2
    return E,T,Rs,h,dh,ddh
def Psi(z,C,t,x,Xv,Yv):
    E,T,Rs,*_=curvature(z,C,t,x)
    r=mp.sqrt(sum(xi**2 for xi in x)); n=[xi/r for xi in x]
    def q(V):
        s=mp.mpf(0)
        for i,j in itertools.product(range(3),repeat=2):
            s+=E[i][j]*V[i]*V[j]
            for k in range(3): s+=2*T(i,j,k)*V[i]*n[j]*V[k]
        for i,j,k,l in itertools.product(range(3),repeat=4):
            if i!=j and k!=l: s+=Rs(i,j,k,l)*n[i]*V[j]*n[k]*V[l]
        return s
    return q(Xv)-q(Yv)
if __name__=="__main__":
    m=mp.mpf
    C=[[m(3)/10,m(1)/7,m(-2)/9],[m(1)/7,m(-9)/10,m(4)/11],[m(-2)/9,m(4)/11,m(6)/10]]   # generic STF
    ok=True
    for z in ['1','1.25','1.5','1.75','2','2.5']:
        zf=m(z)
        x=[m(3)/7,m(-2)/3,m(5)/4]; t=m(17)/5
        E,T,Rs,h,dh,ddh=curvature(zf,C,t,x)
        tr=abs(sum(h(i,i) for i in range(3))); dv=max(abs(sum(dh(i,i,j) for i in range(3))) for j in range(3))
        bx=max(abs(sum(ddh(k,k,i,j) for k in range(3))-h(i,j,2)) for i in range(3) for j in range(3))
        eps=lambda i,j,k: (i-j)*(j-k)*(k-i)/2
        rv=max(abs(Rs(i,j,k,l)+sum(eps(i,j,a)*eps(k,l,b)*E[a][b] for a in range(3) for b in range(3))) for i,j,k,l in itertools.product(range(3),repeat=4))
        sc=max(abs(h(i,j)) for i in range(3) for j in range(3))
        # direction and orthonormal frame
        nn=[m(2)/7,m(3)/7,m(6)/7]; a=[m(3)/7,m(-6)/7,m(2)/7]; b=cross(nn,a)
        CTF=sum(C[i][j]*(a[i]*a[j]-b[i]*b[j]) for i in range(3) for j in range(3))
        rs=m(10)**(-5)
        E0,*_=curvature(zf,C,m(1),[rs*ni for ni in nn])
        ratios=[E0[i][j]/C[i][j] for i in range(3) for j in range(3)]
        p0=Psi(zf,C,m(1),[rs*ni for ni in nn],a,b)/CTF
        q1=Psi(zf,C,1+m(10)**(-14),nn,a,b)/CTF
        kap=m(32)/5*(3-zf)*m(2)**(zf-3)
        good = max(tr,dv,bx,rv)/sc<m(10)**-30 and max(ratios)-min(ratios)<abs(ratios[0])*m(10)**-7 and abs(p0/q1/kap-1)<m(10)**-3
        ok&=good
        print("z=%-5s residuals tr %.0e div %.0e box %.0e vac %.0e | E_ij(1,0)/C_ij = %s | Psi(1,0) = %s, light-cone coeff = %s, ratio = %s, predicted %s  %s"%(
            z,tr/sc,dv/sc,bx/sc,rv/sc,mp.nstr(ratios[0],8),mp.nstr(p0,8),mp.nstr(q1,8),mp.nstr(p0/q1,8),mp.nstr(kap,8),"OK" if good else "FAIL"))
    print("ALL OK" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
