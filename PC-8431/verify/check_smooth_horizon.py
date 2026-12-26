#!/usr/bin/env python3
"""Lemma 10: a smooth degenerate horizon satisfies hypothesis (E).
1. (sympy) Gaussian null metric g=2dv(dR+R h_a dx^a+R^2F dv/2)+gamma: rho^2=R^2 Q, orbit-space inverse metric (R^2 Phi, R Theta, Sigma), Q=V^2(Phi Sigma-Theta^2), formula (8.9) for dz
2. (sympy) R=0 with the near-horizon data of a vacuum degenerate horizon: Q=C^2 det(lambda)/Gamma, zhat=-Qt'/(2 Gamma), closedness of dz <=> Qt''=-2C^2, Q+zhat^2=(C^2 Qt+Qt'^2/4)/Gamma^2 = const/Gamma^2
3. (numerics) the exact extremal Pomeransky-Sen'kov ring: lambda_ij, omega^i/r and rho^2/(r^2 sin^2 det(lambda)/sin^2) as functions of (r,cos theta), up to the poles and up to r=0: Chebyshev coefficients decay geometrically (smoothness), as Lemma 10 says"""
import sympy as sp, numpy as np
bad=0
def ok(name,c):
    global bad
    print(('  ok   ' if c else '  FAIL ')+name); bad+=not c
print('1. Gaussian null coordinates')
R,F=sp.symbols('R F'); G=sp.Matrix(3,3,lambda i,j:sp.Symbol('g%d%d'%(min(i,j),max(i,j)))); h=sp.Matrix(sp.symbols('h0:3'))      # order (sigma,phi1,phi2)
M=sp.zeros(5,5); M[0,0]=R**2*F; M[0,1]=M[1,0]=1
for i in range(3):
    M[0,2+i]=M[2+i,0]=R*h[i]
    for j in range(3): M[2+i,2+j]=G[i,j]
Gi=G.adjugate()/G.det(); hu=Gi*h; h2=(h.T*hu)[0]
Inv=sp.zeros(5,5); Inv[0,1]=Inv[1,0]=1; Inv[1,1]=R**2*(h2-F)
for i in range(3):
    Inv[1,2+i]=Inv[2+i,1]=-R*hu[i]
    for j in range(3): Inv[2+i,2+j]=Gi[i,j]
ok('inverse metric',sp.simplify(M*Inv-sp.eye(5))==sp.zeros(5,5)); ok('det g=-det gamma',sp.expand(M.det()+G.det())==0)
idx=[0,3,4]; K=M.extract(idx,idx); lam=G.extract([1,2],[1,2]); hh=sp.Matrix([h[1],h[2]]); Q=(hh.T*lam.adjugate()*hh)[0]-F*lam.det()
ok('rho^2=-det g_AB=R^2 Q',sp.expand(-K.det()-R**2*Q)==0)
Phi=h2-F; Th=-hu[0]; Sg=Gi[0,0]; ok('Q=V^2(Phi Sigma-Theta^2), V^2=det gamma',sp.simplify(Q-G.det()*(Phi*Sg-Th**2))==0)
r,s=sp.symbols('r s',positive=True); q=sp.Function('q')(r,s); ph,th,sg,V=sp.symbols('ph th sg V',positive=True)              # q=Q; V^2(ph sg-th^2)=q
rho=r*sp.sqrt(q); D=q/V**2; sh=1/(r*sp.sqrt(D))
zs=sh*(r**2*ph*rho.diff(r)+r*th*rho.diff(s)); zr=-sh*(r*th*rho.diff(r)+sg*rho.diff(s))
ok('(8.9): d_sigma z=R V(2 Phi Q+R Phi Q_R+Theta Q_sigma)/(2Q),  d_R z=-V(2 Theta Q+R Theta Q_R+Sigma Q_sigma)/(2Q)',
   sp.simplify(zs-r*V*(2*ph*q+r*ph*q.diff(r)+th*q.diff(s))/(2*q))==0 and sp.simplify(zr+V*(2*th*q+r*th*q.diff(r)+sg*q.diff(s))/(2*q))==0)
print('2. R=0, near-horizon data h_i=k_i/Gamma, h=...-dGamma/Gamma, F=(A_0 Gamma+k^2)/Gamma^2, A_0=-C^2, V=1, |dsigma|^2=det lambda')
C,k2=sp.symbols('C k2',positive=True); Ga=sp.Function('Gamma')(s); Qt=sp.Function('Qt')(s)                                       # Qt=Gamma det(lambda)
dl=Qt/Ga; F0=(-C**2*Ga+k2)/Ga**2; Q0=dl*k2/Ga**2-F0*dl; ok('Q=C^2 det(lambda)/Gamma',sp.simplify(Q0-C**2*dl/Ga)==0)
Sg0=dl; hs=-Ga.diff(s)/Ga*Sg0; Th0=-hs; Ph0=k2/Ga**2+(Ga.diff(s)/Ga)**2*Sg0-F0; ok('Phi Sigma-Theta^2=Q',sp.simplify(Ph0*Sg0-Th0**2-Q0)==0)
zh=-(2*Th0*Q0+Sg0*Q0.diff(s))/(2*Q0); ok("zhat=-Qt'/(2 Gamma)",sp.simplify(zh+Qt.diff(s)/(2*Ga))==0)
cl=sp.simplify((zh.diff(s)-(2*Ph0*Q0+Th0*Q0.diff(s))/(2*Q0))*(-2*Ga)); ok("closedness of dz at R=0 <=> Qt''+2C^2=0",sp.simplify(cl-(Qt.diff(s,2)+2*C**2))==0)
S2=sp.simplify((Q0+zh**2)*Ga**2); ok("(Q+zhat^2)Gamma^2=C^2 Qt+Qt'^2/4, constant when Qt''=-2C^2",sp.simplify(S2-(C**2*Qt+Qt.diff(s)**2/4))==0 and sp.simplify(S2.diff(s).subs(Qt.diff(s,2),-2*C**2))==0)
print('3. exact extremal ring with two spins (k=1): decay of the 2d Chebyshev coefficients on 0<=r<=r0, |cos theta|<=1')
import mpmath as mp
from ps_ring import funcs
def ring(nu,N=18,frac=0.05):
    mp.mp.dps=30; nu=mp.mpf(nu); la=2*mp.sqrt(nu); Gf,g,rho2,z=funcs(la,nu,mp.mpf(1)); yh=-1/mp.sqrt(nu); zh=(2-la+yh*(la-2*nu))/((1+yh)*(1-nu)); r0=frac*(1-zh)
    kap=mp.sqrt((1+nu)**2-la**2)
    nodes=[mp.cos(mp.pi*(2*j+1)/(2*N)) for j in range(N)]; vals=[]; rej=[0]
    gx=g(mp.mpf('.3'),yh*(1-mp.mpf(10)**(-24))); L=mp.matrix([[gx[1,1],gx[1,2]],[gx[1,2],gx[2,2]]]); Om=-(L**-1)*mp.matrix([gx[0,1],gx[0,2]])
    for a in nodes:
        rr=r0*(a+1)/2; row=[]
        for ct in nodes:
            # solve rho^2=r^2(1-c^2), z-zh=r c  for (x,y): use u=(y-yh)/r, start from the leading order
            f=lambda x,u:((z(x,yh+rr*u)-zh)/rr-ct, rho2(x,yh+rr*u)/rr**2/(1-x*x)-(1-ct**2)/(1-x*x))
            x=-ct if z(mp.mpf('.5'),yh*(1-mp.mpf('1e-9')))<zh else ct
            u0=-yh*mp.mpf('.5'); sol=None
            for st in (1,.3,3,.1,10):
                try: sol=mp.findroot(f,(x*mp.mpf('.999'),u0*st),tol=1e-40,maxsteps=60)
                except (ValueError,ZeroDivisionError): continue
                if abs(sol[0])<=1 and sol[1]>0 and yh+rr*sol[1]<=-1: break           # exterior region y_h<y<=-1 (points behind the horizon, u<0, can have the same rho,z)
                rej[0]+=1; sol=None
            if sol is None: raise RuntimeError('no preimage in the exterior')
            X,Y=sol[0],yh+rr*sol[1]; m=g(X,Y); l=mp.matrix([[m[1,1],m[1,2]],[m[1,2],m[2,2]]]); t=mp.matrix([m[0,1]+Om[0]*l[0,0]+Om[1]*l[0,1],m[0,2]+Om[0]*l[1,0]+Om[1]*l[1,1]]); w=-(l**-1)*t
            dl=l[0,0]*l[1,1]-l[0,1]**2; row.append([float(t_) for t_ in (l[0,0],l[0,1]/(1-ct**2),l[1,1]/(1-ct**2),w[0]/rr,w[1]/rr,dl/(1-ct**2))])
        vals.append(row)
    A=np.array(vals); T=np.array([[np.cos(np.pi*i*(2*j+1)/(2*N)) for j in range(N)] for i in range(N)])*2/N; T[0]/=2
    co=np.einsum('ia,jb,abq->ijq',T,T,A); res=[]
    for qn in range(6): c=abs(co[:,:,qn])/abs(co[:,:,qn]).max(); res.append([max(c[max(0,n-1):n+1,:].max(),c[:,max(0,n-1):n+1].max()) for n in (4,8,12,17)])
    return np.array(res),A,rej[0]
if __name__=='__main__':
    from multiprocessing import Pool
    nus=('.04','.2','.5')
    with Pool(3) as pool: out=pool.map(ring,nus)
    for nu,(e,A,rj) in zip(nus,out):
        print('  nu=%s  rows: lam_11, lam_12/sin^2, lam_22/sin^2, omega^1/r, omega^2/r, det(lam)/sin^2;  relative size of Chebyshev coefficients of order 4,8,12,17 (max over r- and cos-direction); %d wrong-branch roots rejected'%(nu,rj))
        for row in e: print('     ',' '.join('%.1e'%t for t in row))
        rate=max(e[q,n+1]/e[q,n] for q in range(6) for n in range(3) if e[q,n+1]>1e-13)
        ok('geometric decay (each step of ~4 orders at least a factor 10; worst factor %.3f), det(lam)/sin^2>0'%rate,bool(rate<.1 and (A[:,:,5]>0).all()))
    print('failures',bad)
