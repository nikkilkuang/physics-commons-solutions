#!/usr/bin/env python3
"""End-to-end test of Theorems 1, 1' and 2 on complete space-time metrics with several finite axis rods and two spins.

No closed-form vacuum metrics with a connected rotating horizon and more than one finite axis rod are in the literature we know.  Here they are constructed
from the axis data: the matrix F_0(k) of (2.10) is continued off the axis by Riemann-Hilbert factorisation, and everything that enters the theorems is then
MEASURED on the metric.  Nothing from sections 3-8 of supplement.md is used.

Factorisation.  Let k=z+(rho/2)(lam-1/lam); the involution lam -> -1/lam does not change k.  We look for a symmetric Phi(rho,z) and a matrix X(lam) with
     Phi = X(-1/lam)^T F_0(k(lam)) X(lam)  for all lam,    X(0)=1,   X regular inside a contour through +-i that has all lam_i outside,
where lam_i=[z_i-z+sqrt((z_i-z)^2+rho^2)]/rho.  F_0 has simple poles of rank one at the z_i and F_0=diag(1,2k,0)+..., hence
     X(lam) = 1 + sum_l t_l y_l^T [1/lam_l+1/(lam-lam_l)] + lam m_2 x^T ,        y_l=(2/rho) lam_l^2 u_l ,
     sum_l T_il (1+lam_i lam_l) u_l^T + lam_i s_i(m_2) x^T = -s_i^T   (i=1..n) ,     sum_l lam_l (2/rho) t_l^(m_1) u_l^T = -m_1^T ,
with T_il=s_i(t_l)/(z_i-z_l), T_ii=sigma_i kappa_i: a linear system of size n+1 at every point.  Phi solves the sigma model equation and equals F_0 on the
leftmost axis rod; it is the matrix of the Gram matrix h of (d_t,m_1), its determinant and its twist potentials.  The remaining components of the metric are
     g(m_2,e_a)=-h_ab w^b,  g(m_2,m_2)=h_ab w^a w^b+rho^2 Phi_22 ,   w^a = -2 sum_l t_l^a u_l(m_2) + const ,  w=0 on the leftmost rod.
All this is only the construction; that the result is a vacuum metric is tested directly.

Tests for every solution: (1) Phi does not depend on lam; (2) det g=-rho^2 and d_rho(rho g_rho g^-1)+d_z(rho g_z g^-1)=0 at random points off the axis;
(3) lam_ij=g(m_i,m_j)>0 on a grid of the half plane (no closed time-like curves in the torus orbits); (4) on every rod the kernel of g is the prescribed
rod vector; (5) mass from the fall-off of g_tt; (6) e^{2 nu} by numerical integration of (2.2) along half circles from the leftmost rod; cone angle on every
rod at two points; c_n=1 on the rightmost rod; (7) radii at the poles, red shift at the outermost corners; then (a), (b), (c), (b'), (c'); (8) for p=0: red shift at
all corners of two axis rods, and the two sides of (d) at the corner that Theorem 2 selects.
(The c_j are also compared with the values that the solver gets from the corner relation (2.6).)
usage: check_full_metric.py [case numbers]      (default: all; about 15 s per case)"""
import sys, random
import mpmath as mp
import numpy as np
from axis_solver import solve
import verify_highprec as vh
from verify_highprec import Sol, rank1, laurent, adjinv, dot, mul
DP=50
mpf=mp.mpf
class Metric:
    def __init__(s,sol):
        s.sol=sol; s.n=n=sol.n; s.z=sol.z; F0=sol.F0; G0=lambda k: adjinv(F0(k)); z=s.z; s.S=[]; s.T=[]; al=[]; sg=[]
        for i in range(n):
            rad=min(abs(z[m]-z[i]) for m in range(n) if m!=i)/20
            lf=laurent(F0,z[i],rad,(-1,0)); lg=laurent(G0,z[i],rad,(-1,)); a,S,_=rank1(lf[-1]); b,T,_=rank1(lg[-1]); w=mul(lf[0],T); m=max(range(3),key=lambda c:abs(S[c]))
            s.S.append(S); s.T.append(T); sg.append(a); al.append(w[m]/S[m])
        s.Tm=[[sg[i]*al[i] if i==j else dot(s.S[i],s.T[j])/(z[i]-z[j]) for j in range(n)] for i in range(n)]
        s.w0=[mpf(0),mpf(0)]; a=z[0]-(z[-1]-z[0]); s.w0=s.data(mpf(10)**(-22),a)[2]
    def lam(s,rho,z):
        out=[]
        for zi in s.z:
            d=zi-z; q=mp.sqrt(d*d+rho*rho); out.append((d+q)/rho if d>0 else rho/(q-d))
        return out
    def X(s,lm,L,rho,u,x):
        M=mp.eye(3)
        for l in range(s.n):
            c=(2/rho)*L[l]**2*(1/L[l]+1/(lm-L[l]))
            for a in range(3):
                for b in range(3): M[a,b]+=c*s.T[l][a]*u[l,b]
        for b in range(3): M[2,b]+=lm*x[b]
        return M
    def data(s,rho,z,lm=None):
        """Phi, sol of the linear system, w^a (up to the constant w0)"""
        n=s.n; L=s.lam(rho,z); A=mp.matrix(n+1,n+1); B=mp.matrix(n+1,3)
        for i in range(n):
            for l in range(n): A[i,l]=s.Tm[i][l]*(1+L[i]*L[l])
            A[i,n]=L[i]*s.S[i][2]; A[n,i]=L[i]*s.T[i][1]*2/rho
            for b in range(3): B[i,b]=-s.S[i][b]
        B[n,1]=mpf(-1); Y=mp.inverse(A)*B; u=Y[:n,:]; x=[Y[n,b] for b in range(3)]
        if lm is None: X=s.X(mp.mpc(0,1),L,rho,u,x); P=X.T*s.sol.F0(mp.mpc(z,rho))*X
        else: k=z+(rho/2)*(lm-1/lm); P=s.X(-1/lm,L,rho,u,x).T*s.sol.F0(k)*s.X(lm,L,rho,u,x)
        w=[-2*mp.fsum(s.T[l][a]*u[l,2] for l in range(n))-s.w0[a] for a in (0,1)]
        return P,(L,u,x),w
    def g(s,rho,z):
        P,_,w=s.data(rho,z); P=P.apply(mp.re); h=[[-P[a,b]+P[a,2]*P[b,2]/P[2,2] for b in (0,1)] for a in (0,1)]; G=mp.matrix(3,3)
        for a in (0,1):
            for b in (0,1): G[a,b]=h[a][b]
            G[a,2]=G[2,a]=-(h[a][0]*w[0]+h[a][1]*w[1])
        G[2,2]=mp.fsum(h[a][b]*w[a]*w[b] for a in (0,1) for b in (0,1))+rho*rho*P[2,2]; return G
    def UV(s,rho,z):
        h=mpf(10)**(-14)*(rho if rho<1 else 1); gi=mp.inverse(s.g(rho,z))
        return rho*(s.g(rho+h,z)-s.g(rho-h,z))/(2*h)*gi, rho*(s.g(rho,z+h)-s.g(rho,z-h))/(2*h)*gi
    def dnu(s,rho,z):
        U,V=s.UV(rho,z); UU=U*U; VV=V*V; W=U*V; tr=lambda M:M[0,0]+M[1,1]+M[2,2]
        return -1/(2*rho)+(tr(UU)-tr(VV))/(8*rho), tr(W)/(4*rho)
def gauss(n):
    x,w=np.polynomial.legendre.leggauss(n); out=[]
    for a in x:                                     # polish the nodes to working precision
        t=mpf(float(a))
        for _ in range(4):
            p0,p1=mpf(1),t
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*t*p1-(k-1)*p0)/k
            d=n*(t*p1-p0)/(t*t-1); t-=p1/d
        out.append((t,2/((1-t*t)*d*d)))
    return out
CASES=[ # left integers, right integers (chains as in axis_solver.py), lengths (from left to right), chi
 ([2],[3],      (0.8,1.3,0.6),(1.1,-0.7)),
 ([],[2,2],     (1.0,0.7,0.9),(0.9,0.6)),
 ([],[1,0,1],   (1.5,0.5,0.8,0.7),(-0.8,1.2)),
 ([1,-2],[2],   (0.6,0.9,1.4,0.5),(1.5,0.4)),
 ([0],[0],      (0.7,1.0,0.9),(0.8,-1.1)),
 ([1,1],[],     (0.9,0.8,1.2),(1.0,0.5)),
 ([1],[-1],     (0.5,1.1,0.8),(1.3,0.6)),
 ([1],[1],      (0.6,1.0,0.9),(0.5,0.8)),
 ([2,1],[1],    (0.5,0.7,1.1,0.6),(1.2,-0.5)),
]
def run(idx,ngl=60):
    bs,as_,l,chi=CASES[idx]; mp.mp.dps=100
    r=solve(np.array(bs,float),np.array(as_,float),np.array(l,float),np.array(chi,float),None)
    if r is None or not r['ok']: print("case %d: solver failed"%idx); return 1
    s=Sol(r['x'],[mpf(str(a)) for a in l],[mpf(str(a)) for a in chi],[[round(a) for a in v] for v in r['V']],r['hor']); closure=s.refine(); mp.mp.dps=DP
    M=Metric(s); z=M.z; n=M.n; H=s.hor+1; Ltot=z[-1]-z[0]; allv=[[0,0,1]]+s.vec+[[0,1,0]]; E={}; rnd=random.Random(5+idx)
    # (1),(2) factorisation, vacuum equations
    e1=e2=e3=mpf(0)
    for _ in range(4):
        rho=mpf(rnd.uniform(.05,1.5))*Ltot; zz=z[0]+mpf(rnd.uniform(-.6,1.6))*Ltot; P=M.data(rho,zz)[0]; Q=M.data(rho,zz,mp.mpc(mpf('.7'),mpf('.4')))[0]
        e1=max(e1,mp.mnorm(P-Q,'f')/mp.mnorm(P,'f')); G=M.g(rho,zz); e2=max(e2,abs(mp.det(G)/rho**2+1)); d=mpf(10)**(-12)
        U1,_=M.UV(rho+d,zz); U0,_=M.UV(rho-d,zz); _,V1=M.UV(rho,zz+d); _,V0=M.UV(rho,zz-d); U,V=M.UV(rho,zz)
        e3=max(e3,mp.mnorm((U1-U0+V1-V0)/(2*d),'f')/(1+mp.mnorm(U,'f')+mp.mnorm(V,'f')))
    # (3) no closed time-like curves
    mn=mpf(10)**9
    for i in range(16):
        for j in range(16):
            th=mp.pi*(i+mpf(.5))/16; R=Ltot*mp.tan(mp.pi/2*(j+mpf(.5))/16)*mpf(.7); rho=R*mp.sin(th); zz=(z[0]+z[-1])/2+R*mp.cos(th); G=M.g(rho,zz)
            mn=min(mn,G[1,1]/(R+1),G[2,2]/(R+1),(G[1,1]*G[2,2]-G[1,2]**2)/(rho**2))
    # (4) rod vectors
    e4=mpf(0); eps=mpf(10)**(-10)
    pts=[]
    for j in range(n+1):
        for f in (mpf('.35'),mpf('.7')):
            b=z[0]-f*Ltot if j==0 else (z[-1]+f*Ltot if j==n else z[j-1]+f*(z[j]-z[j-1])); G=M.g(eps,b); w=mul(G,allv[j]); e4=max(e4,max(abs(a) for a in w)/mp.mnorm(G,'f')); pts.append((j,b))
    # (5) mass: r(1+g_tt)=4M/(3 pi)+O(1/r)
    def ma(R): rho=R*mp.sin(1); return R*(1+M.g(rho,R*mp.cos(1))[0,0])
    R=mpf(10)**9; m2=2*ma(2*R)-ma(R)                                      # = 4M/(3 pi)
    # (6) cone angles
    gl=gauss(ngl); a=z[0]-mpf('.6')*Ltot; nu0=mp.log(s.F0(a)[2,2])/2; c={}
    for j,b in pts:
        if j==0: continue
        C=(a+b)/2; Rr=(b-a)/2; tot=mpf(0)
        for t,w in gl:
            th=mp.pi/2*(1+t); rho=Rr*mp.sin(th); dz=Rr*mp.cos(th); nr,nz=M.dnu(rho,C+dz); tot+=w*(dz*nr-rho*nz)
        nu=nu0-tot*mp.pi/2                                               # from theta=pi (rod 0) to theta=0 (rod j)
        fj=dot(allv[j],mul(M.g(eps,b),allv[j]))/eps**2; c.setdefault(j,[]).append(mp.sqrt(mp.exp(2*nu)/abs(fj)))
    e5=max(abs(v[0]/v[1]-1) for v in c.values()); e6=abs(c[n][0]-1); cc={j:v[0] for j,v in c.items()}; cc[0]=mpf(1); e8=max(abs(v[0]/mpf(float(np.exp(.5*r['lc'][j])))-1) for j,v in c.items())
    # (7) radii at the poles, red shift at the outermost corners
    def corner(i,u):
        val=lambda d: (lambda G: dot(u,mul(G,u)))(M.g(d,z[i]))             # w_1=w_2=rho=d
        d=mpf(10)**(-13); return 2*val(d)-val(2*d)
    def dual(v): nn=v[1]**2+v[2]**2; return [mpf(0),-v[2]/nn,v[1]/nn]
    vm,vp=allv[H-1],allv[H+1]; p=abs(vm[1]*vp[2]-vm[2]*vp[1]); Rm=mp.sqrt(corner(H-1,dual(vm))); Rp=mp.sqrt(corner(H,dual(vp))); D=mpf(1); det=lambda a,b:abs(a[1]*b[2]-a[2]*b[1])
    if H>1: D*=1-det(allv[0],allv[1])*cc[1]*mp.sqrt(-corner(0,[1,0,0]))
    if H<n-1: D*=1-det(allv[n-1],allv[n])*cc[n-1]*mp.sqrt(-corner(n-1,[1,0,0]))
    cm,cp=cc[H-1],cc[H+1]; A=p*Rm*Rp/(2*m2); B=cm*cp*2*m2/(Rm*Rp); Cc=p*cm*cp; mu2=s.l[s.hor]+(s.Om[0]*s.chi[0]+s.Om[1]*s.chi[1])/2; e7=abs(m2/mu2-1)
    ringtext=''; okd=True
    if p<1e-20:                                                          # (8) Theorem 2
        NN={i:mp.sqrt(-corner(i,[1,0,0])) for i in range(n) if i not in (H-1,H)}; left=[NN[i] for i in range(H-1)]; right=[NN[i] for i in range(n-1,H,-1)]
        okd=all(a>b for q in (left,right) for a,b in zip([mpf(1)]+q,q)); cand=[]
        dl=det(allv[0],allv[1])*cc[1]*NN[0] if H>1 else mpf(0); dr=det(allv[n-1],allv[n])*cc[n-1]*NN[n-1] if H<n-1 else mpf(0)
        if H>1: cand.append((NN[H-2],det(allv[H-2],allv[H-1])*cc[H-2]*cc[H+1],(1-(dl if H>2 else 0))*(1-dr),'left'))
        if H<n-1: cand.append((NN[H+1],det(allv[H+1],allv[H+2])*cc[H+2]*cc[H-1],(1-dl)*(1-(dr if H<n-2 else 0)),'right'))
        c0=min(cand,key=lambda q:q[0]); okd=okd and c0[1]<c0[2]<1
        ringtext="   p=0: sqrt(-g_tt) at the corners %s (decreasing towards the horizon: %s); Theorem 2 at the %s corner: (d) %s <= %s"%(", ".join(mp.nstr(NN[i],8) for i in sorted(NN)),okd,c0[3],mp.nstr(c0[1],8),mp.nstr(c0[2],8))
    st=lambda x: mp.nstr(x,2); ok=okd and e1<1e-25 and e2<1e-25 and e3<1e-10 and e4<1e-12 and e5<1e-7 and e6<1e-7 and e7<1e-7 and e8<1e-6 and mn>0 and A<1 and B<1 and Cc<1 and B<=D*(1+mpf(10)**-7) and Cc<D
    print("case %d: p=%d, %d finite axis rods left and %d right of the horizon\n   rods %s  lengths %s  chi %s"%(idx,int(mp.nint(p)),len(bs),len(as_)," | ".join("H" if j==H else "(%d,%d)"%(int(mp.nint(v[1])),int(mp.nint(v[2]))) for j,v in enumerate(allv)),l,chi))
    print("   closure %s | factorisation %s  det g+rho^2 %s  vacuum eq. %s | min of lam_ij tests %s | rod vectors %s | mass %s | c_j constant on rods %s, c_n-1 %s, c_j against the corner recursion (2.6) %s"%(st(closure),st(e1),st(e2),st(e3),mp.nstr(mn,3),st(e4),st(e7),st(e5),st(e6),st(e8)))
    print("   measured: cone factors %s  R_-=%s R_+=%s 8M/3pi=%s"%(", ".join(("1/kappa=" if j==H else "")+mp.nstr(cc[j],8) for j in range(n+1)),mp.nstr(Rm,8),mp.nstr(Rp,8),mp.nstr(2*m2,8)))
    print("   (a) %s <=1   (b) %s <=1   (c) %s <=1   sharper: (b') %s, (c') %s <=1   %s"%tuple([mp.nstr(q,8) for q in (A,B,Cc,B/D,Cc/D)]+["ok" if ok else "FAILED"]),flush=True)
    if ringtext: print(ringtext,flush=True)
    return 0 if ok else 1
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]] or range(len(CASES)); bad=sum(run(i) for i in ids); print("failures",bad); sys.exit(bad)
