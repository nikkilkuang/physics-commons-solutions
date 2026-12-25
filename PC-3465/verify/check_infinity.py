"""Behaviour of a general solution at the AdS5 end nu=0 (solution.md, Sec. 8.3), a!=b allowed.
 The first-order system of check_fuchs.py is solved as a series in y=sqrt(nu), L=log(nu) and delta=eta-eta0 with arbitrary (random rational) data
   W, h, P, Y at nu=0 and the regular parts of W_nu, h_nu, P_nu, Y_nu (8 free functions of eta).
 Then curvature, Lambda, omega_i and the metric on the torus are computed exactly:
   R -> -6 h0, lambda1 -> -6 h0^2, f^{-1} -> h0/4, omega_i = (h0^2/8)(1,eta)/nu+O(log nu),
   g_ij = g(m_i,m_j) = (1/nu) gamma_ij(eta)+o(1/nu):  the terms nu^-2, nu^-1 log(nu)^m cancel;  A_i=O(1);
   gamma(e,e)=h0 G_new/4 for e=-eta m_1+m_2, 1/G_new=1/G+W_{eta eta}(0,eta);   f^{-1} h_{nu nu}=1/(4 nu^2)(1+o(1)), f^{-1}h_{eta eta}=h0/(4 G_new nu)."""
import sys, random
from fractions import Fraction as Fr
from check_fuchs import rsys
class F:
    """dict (n,m,k)->coef of y^n L^m delta^k; exact up to y^N and delta^K"""
    __slots__=('c','K','N')
    def __init__(s,c,K,N): s.c={k:v for k,v in c.items() if v!=0 and k[2]<=K and k[0]<=N}; s.K=K; s.N=N
    def __add__(s,o):
        if not isinstance(o,F): o=F({(0,0,0):Fr(o)},s.K,s.N)
        c=dict(s.c)
        for k,v in o.c.items(): c[k]=c.get(k,0)+v
        return F(c,min(s.K,o.K),min(s.N,o.N))
    __radd__=__add__
    def __neg__(s): return F({k:-v for k,v in s.c.items()},s.K,s.N)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,F): return F({k:v*o for k,v in s.c.items()},s.K,s.N)
        K=min(s.K,o.K); vs=min([k[0] for k in s.c],default=0); vo=min([k[0] for k in o.c],default=0); N=min(s.N+vo,o.N+vs); c={}
        for (a,b,d),x in s.c.items():
            for (p,q,r),z in o.c.items():
                if d+r<=K and a+p<=N: k=(a+p,b+q,d+r); c[k]=c.get(k,0)+x*z
        return F(c,K,N)
    __rmul__=__mul__
    def de(s): return F({(n,m,k-1):v*k for (n,m,k),v in s.c.items() if k>0},s.K-1,s.N)
    def D(s):                                                     # nu d_nu
        c={}
        for (n,m,k),v in s.c.items():
            if n: c[n,m,k]=c.get((n,m,k),0)+Fr(n,2)*v
            if m: c[n,m-1,k]=c.get((n,m-1,k),0)+m*v
        return F(c,s.K,s.N)
    def sh(s,j): return F({(n+j,m,k):v for (n,m,k),v in s.c.items()},s.K,s.N+j)
    def inv(s):
        s0=F({k:v for k,v in s.c.items() if k[0]==0 and k[1]==0},s.K,s.N); rest=s-s0; a0=s0.c[0,0,0]; r=[1/a0]
        assert all(k[0]>0 for k in rest.c)
        for d in range(1,s.K+1): r.append(-sum(s0.c.get((0,0,i),0)*r[d-i] for i in range(1,d+1))/a0)
        i0=F({(0,0,d):r[d] for d in range(s.K+1)},s.K,s.N); u=-(rest*i0); t=F({(0,0,0):Fr(1)},s.K,s.N); acc=t
        for _ in range(int(s.N)+1):
            t=t*u; acc=acc+t
            if not t.c: break
        return acc*i0
    def orders(s): return sorted({(n,m) for (n,m,k) in s.c})
    def at(s,n,m=0): return F({(0,0,k):v for (a,b,k),v in s.c.items() if a==n and b==m},s.K,99)
def invD(u):
    """x with nu d_nu x=u, without homogeneous part"""
    by={}; c={}
    for (p,m,k),v in u.c.items(): by.setdefault((p,k),{})[m]=v
    for (p,k),dd in by.items():
        if p==0:
            for m,v in dd.items(): c[0,m+1,k]=v/(m+1)
        else:
            x={}
            for m in range(max(dd),-1,-1): x[m]=(dd.get(m,Fr(0))-(m+1)*x.get(m+1,Fr(0)))/Fr(p,2)
            for m,v in x.items(): c[p,m,k]=v
    return F(c,u.K,u.N)
def potential(ue,uD):
    x=invD(uD); rest=ue-x.de(); assert all(k[0]==0 and k[1]==0 for k in rest.c),('not closed',rest.orders())
    return x+F({(n,m,k+1):v/(k+1) for (n,m,k),v in rest.c.items()},rest.K+1,rest.N)
def solve(seed,NN,KK,a,b,s):
    rnd=random.Random(seed); eta0=Fr(rnd.randint(-40,40),97)
    P=lambda: F({(0,0,k):Fr(rnd.randint(-9,9),40+10*k) for k in range(KK+1)},KK,NN)
    eta=F({(0,0,0):eta0,(0,0,1):Fr(1)},KK,NN); y=F({(1,0,0):Fr(1)},KK,NN); e=lambda f:f.de()
    G=(1-eta*eta)*((1+eta)*a+(1-eta)*b)*Fr(1,2); T=1+a+b+3*(a-b)*eta
    ev0=[P(),P()*Fr(1,4)+s,P(),P()]; od0=[P(),P()+1,P(),P()]; ev,od=ev0,od0     # od = d_nu(ev), untilded
    for n in range(NN//2+1):
        R,_=rsys(y,s,G,T,e(e(ev[0])),(e(od[0])).sh(1),ev[1],od[1].sh(1),ev[2],od[2].sh(1),ev[3],od[3].sh(1),e)
        od=[od0[i]+invD(R[i]) for i in range(4)]; ev=[ev0[i]+invD(od[i].sh(2)) for i in range(4)]
    return ev,od,G,T,eta,y
def run(seed,a,b,s,NN=4,KK=24):
    ev,od,G,T,eta,y=solve(seed,NN,KK,a,b,s); W,h,Ps,Y=ev; e=lambda f:f.de(); nu=y*y; G2=1-T
    # residual of the system at the final iterate
    R,_=rsys(y,s,G,T,e(e(W)),e(od[0]).sh(1),h,od[1].sh(1),Ps,od[2].sh(1),Y,od[3].sh(1),e)
    assert all(all(k[0]>NN-2 for k in (od[i].D()-R[i]).c) for i in range(4)),'residual'
    vp=G*(1+G*e(e(W))).inv(); q=e(od[0]); h12=-(vp*q*h); H22=vp+nu*vp*vp*q*q*h
    g11=h.sh(-4); g12=(eta*h).sh(-4)-h12.sh(-2); g22=(eta*eta*h).sh(-4)-2*(eta*h12).sh(-2)+H22.sh(-2); Gm=[[g11,g12],[g12,g22]]
    d1=lambda u:-(u.D().sh(2))-(eta*u.de()).sh(2); d2=lambda u:u.de().sh(2)            # d/dX_1, d/dX_2
    P=[(d1(Gm[i][0])+d2(Gm[i][1]))*Fr(-1,2) for i in (0,1)]; R=2*(d1(P[0])+d2(P[1])); M=[[d1(P[0]),d1(P[1])],[d2(P[0]),d2(P[1])]]; dR=[d1(R),d2(R)]
    fl=[Gm[i][0]*dR[0]+Gm[i][1]*dR[1] for i in (0,1)]; lam=Fr(1,2)*(d1(fl[0])+d2(fl[1]))-Fr(8,3)*(M[0][0]*M[1][1]-M[0][1]*M[1][0]); tr=R*R*Fr(1,4)+lam
    h0=h.at(0); zero=lambda u: len(u.c)==0
    assert zero(R.at(0)+6*h0) and zero(lam.at(0)+6*h0*h0) and R.orders()[0]==(0,0) and lam.orders()[0]==(0,0) and (0,1) not in lam.orders()
    A1=dR[1]*M[0][0]-dR[0]*M[1][0]-d2(tr); A2=dR[1]*M[0][1]-dR[0]*M[1][1]+d1(tr); L1=Gm[1][1]*A1-Gm[0][1]*A2; L2=Gm[0][0]*A2-Gm[0][1]*A1
    Lam=potential(L2.sh(-2),-(L1.sh(-2)+(eta*L2).sh(-2)))
    dn=(h*H22-nu*h12*h12).inv(); GU=[[(g22*dn).sh(6),-((g12*dn).sh(6))],[-((g12*dn).sh(6)),(g11*dn).sh(6)]]; c=Fr(1,48)
    Wm=[[(R*M[0][0]-tr+Lam*GU[0][1])*c,(R*M[0][1]-Lam*GU[0][0])*c],[(R*M[1][0]+Lam*GU[1][1])*c,(R*M[1][1]-tr-Lam*GU[0][1])*c]]
    om=[potential(Wm[1][i].sh(-2),-(Wm[0][i].sh(-2)+(eta*Wm[1][i]).sh(-2))) for i in (0,1)]      # closed iff E=0
    assert zero(om[0].at(-2)-h0*h0*Fr(1,8)) and zero(om[1].at(-2)-eta*h0*h0*Fr(1,8)) and all(k[0]>=0 or k==(-2,0) for o in om for k in o.orders())
    f=(R*Fr(-1,24)).inv(); fi=R*Fr(-1,24); g=[[fi*Gm[i][j]-f*f*om[i]*om[j] for j in (0,1)] for i in (0,1)]
    assert g[0][0].N>=-2 and all(k==(-2,0) for r in g for u in r for k in u.orders() if k[0]<=-2),[u.orders() for r in g for u in r]
    A=[f*om[i]*Fr(1,2)+P[i]*Fr(1,6) for i in (0,1)]; assert all(k[0]>=0 for u in A for k in u.orders()) and A[0].N>=0
    logA=[u.at(0,1) for u in A]
    gam=[[u.at(-2) for u in r] for r in g]; Gn=(G.at(0).inv()+e(e(W)).at(0)).inv(); assert zero(eta*eta*gam[0][0]-2*eta*gam[0][1]+gam[1][1]-h0*Gn*Fr(1,4))
    # radial part: f^{-1}G^{ij}dX_i dX_j=(f^{-1}/nu) D^2 ghat ; ghat_{nu nu}=(1/(nu+s)+nu W_{nu nu})/nu
    gnn=fi*((nu+s).inv()+od[0].D()); assert zero(gnn.at(0)-Fr(1,4))
    return [zero(u) for u in logA]
if __name__=='__main__':
    for seed,a,b,s in ((1,Fr(1,6),Fr(1,6),Fr(4)),(2,Fr(3,10),Fr(1,5),Fr(4)),(3,Fr(2,5),Fr(1,2),Fr(7,3))):
        r=run(seed,a,b,s); print('seed',seed,'a,b,s=',a,b,s,': all identities exact; log(nu) absent in A_i at order nu^0:',r,flush=True)
    print('every solution that reaches nu=0 is asymptotically locally AdS5 (radius 1), g_ij=O(1/nu) without nu^-2 and nu^-1 log terms: PASS')
