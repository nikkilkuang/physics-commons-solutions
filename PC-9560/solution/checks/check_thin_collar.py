"""Checks for Section 4.5 (thin collars, Proposition 4.6).
Part 1: the identity behind (4.15) and the inequalities (4.16)-(4.18), numerically, for surfaces of revolution T (a graph and surfaces with an overhang)
        in warped collars g = dd^2 + h(d)^2 (drho^2 + rho^2 dtheta^2), and for a graph without symmetry in g = dd^2 + gamma_d with a general gamma_d.
        These surfaces do not touch S and are not minimizers: in (4.16) the test replaces (4.14) by the exact expression |T n V| - (right side of (4.15)).
Part 1c: (4.14)-(4.17) for true outward minimizers over the unit sphere S in flat space that touch S (the tangent plane at q, and a spherical cap continued by a catenoid;
        their dilations foliate the outside with H >= 0), for random functions phi(theta), some of them equal to T on an interval.
Part 2: the constants of the iteration in part (b) of the proof as functions of Lam (C_5, delta_1, C_*), in interval arithmetic, for Lam = 1, 3, 10.
Part 3: the extremal iteration beta_{j+1} = C_5 8^(3j/2) beta_j^(3/2) with beta_0 = delta_1 stays <= 8^(-3j) delta_1 (120 digits, because it amplifies errors by (3/2)^j).
"""
import numpy as np, sys, math
ok=True
def rep(name,a,rel,b,tol=0.0):
    global ok
    good={'=':abs(a-b)<=tol*max(1,abs(b)),'<=':a<=b+tol*max(1,abs(b))}[rel]; ok&=bool(good)
    print(f'{name:88s} {a:13.7g} {rel:2s} {b:13.7g}  {"ok" if good else "FAIL"}')
# ---------- Part 1a: surfaces of revolution.  Profile curve c(s) = (rho(s), d(s)), s in [0,1], starts on the axis; N = its left normal (up where the curve runs outwards), U = the side of N.
GX,GW=np.polynomial.legendre.leggauss(12)
def test_rev(label,curve,phi,h,rmax,n=60001,m=3000):
    s=np.linspace(0,1,n); r,d=curve(s); dr=np.gradient(r,s,edge_order=2); dd=np.gradient(d,s,edge_order=2)
    H=lambda x:(np.log(h(x+1e-5))-np.log(h(x-1e-5)))/1e-5            # mean curvature of the leaves: 2 h'/h
    spd=np.sqrt(h(d)**2*dr**2+dd**2); Nd=h(d)*dr/spd; ar=2*np.pi*r*h(d)*spd    # length element, <N,d_d>, area element of T
    inV=(d<phi(r))&(phi(r)>0); tr=lambda f:float(np.sum((f[1:]+f[:-1])/2*np.diff(s)))
    L=tr(ar*Nd*inV); A=tr(ar*inV); Exc=tr(ar*(1-Nd)*inV); sl=tr(ar*np.sqrt(np.maximum(0,1-Nd**2))*inV)
    R=(np.arange(m)+.5)/m*rmax; dR=rmax/m; P=phi(R); dP=(phi(R+1e-6)-phi(R-1e-6))/2e-6
    # crossings of the curve with the vertical lines rho = R, sorted by height
    lo=np.minimum(r[1:],r[:-1]); hi=np.maximum(r[1:],r[:-1]); i0=np.ceil(lo/dR-.5).astype(int); i1=np.floor(hi/dR-.5).astype(int)
    cr=[[] for _ in range(m)]
    for i in np.nonzero(i1>=i0)[0]:
        for l in range(max(i0[i],0),min(i1[i],m-1)+1): cr[l].append(d[i]+(R[l]-r[i])*(d[i+1]-d[i])/(r[i+1]-r[i]))
    I1=I2=I3=Z=0.
    for l in range(m):
        if P[l]<=0: continue
        lev=[0.]+sorted(c for c in cr[l] if c<P[l])+[P[l]]; w=2*np.pi*R[l]*dR             # E_0 below the first crossing, then alternately U and E_0
        for t in range(1,len(lev)-1,2):
            a,b=lev[t],lev[t+1]; q=(a+b)/2+(b-a)/2*GX; J=h(q)**2; I2+=w*np.sum(GW*H(q)*J)*(b-a)/2; I3+=w*np.sum(GW*J)*(b-a)/2
        if len(lev)%2==1: I1+=w*h(P[l])**2                                                # (x,phi(x)) in U
        if len(lev)>2: Z+=w
    rep(label+': (4.15), as an identity',L,'=',I1-I2,2e-3)
    Lam=max(float(H(np.linspace(1e-4,.5,200)).max()),0.)
    rep(label+': (4.16)',Exc,'<=',A-I1+Lam*I3,2e-3)
    rep(label+': (4.17)',sl,'<=',np.sqrt(2*A*Exc),1e-9)
    rep(label+': (4.18)',Z,'<=',A/min(float(h(np.linspace(0,.5,50)).min())**2,1),2e-3)
eta=lambda r0,r1:(lambda r:np.clip((r1-r)/(r1-r0),0,1))
h1=lambda x:1+0.3*x; h2=lambda x:1-0.4*x+0.5*x**2
graph=lambda s:(2*s,0.05+0.25*(2*s)**2)
over=lambda s:(2*s+0.28*np.sin(4*np.pi*s),0.08+0.44*s+0.03*np.sin(6*s))   # rho is not monotone: overhang
for nm,h in (('h=1+0.3d',h1),('h=1-0.4d+0.5d^2',h2)):
    test_rev(f'graph, {nm}',graph,lambda r:0.45*eta(0.9,1.6)(r),h,1.7)
    test_rev(f'overhang, {nm}',over,lambda r:0.36*eta(0.8,1.5)(r),h,1.7)
    test_rev(f'overhang, lower phi, {nm}',over,lambda r:0.22*eta(0.5,1.6)(r),h,1.7)
# ---------- Part 1b: graph without symmetry, general gamma_d
def gam(x,y,d): return 1+0.2*np.sin(2*x+y)*d+0.1*x, 0.15*np.cos(x-y)*d, 1-0.2*np.cos(3*y)*d+0.05*y*x
def det(x,y,d): a,b,c=gam(x,y,d); return a*c-b*b
n=700; g1=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(g1,g1,indexing='ij'); da=(2/n)**2
u=lambda x,y:0.03+0.2*(x-0.1)**2+0.15*y**2+0.04*np.sin(4*x)*np.sin(3*y); P0=0.17*np.clip((1-np.hypot(X,Y))/0.5,0,1)
e=1e-5; ux=(u(X+e,Y)-u(X-e,Y))/(2*e); uy=(u(X,Y+e)-u(X,Y-e))/(2*e); U0=u(X,Y); m=U0<P0
a,b,c=gam(X,Y,U0); D=a*c-b*b; gr2=(c*ux**2-2*b*ux*uy+a*uy**2)/D; Nd=1/np.sqrt(1+gr2)
A=np.sum(np.sqrt(D*(1+gr2))[m])*da; L=np.sum(np.sqrt(D)[m])*da; I1=np.sum(np.sqrt(det(X,Y,P0))[m])*da; I2=I3=0.; Hm=0.
for t,w in zip(GX,GW):
    q=U0+(t+1)/2*(P0-U0); J=np.sqrt(det(X,Y,q)); H=(np.log(det(X,Y,q+e))-np.log(det(X,Y,q-e)))/(4*e)
    I2+=np.sum((H*J*(P0-U0))[m])*da*w/2; I3+=np.sum((J*(P0-U0))[m])*da*w/2; Hm=max(Hm,float(H[m].max()))
Exc=np.sum((np.sqrt(D*(1+gr2))*(1-Nd))[m])*da
rep('graph without symmetry: (4.15), as an identity',L,'=',I1-I2,1e-6); rep('graph without symmetry: (4.16)',Exc,'<=',A-I1+Hm*I3)
rep('graph without symmetry: (4.17)',np.sum((np.sqrt(D*(1+gr2))*np.sqrt(1-Nd**2))[m])*da,'<=',np.sqrt(2*A*Exc))
# ---------- Part 1c: minimizers that touch S = unit sphere, collar metric dd^2+(1+d)^2 sigma, H_d = 2/(1+d) <= 3; everything depends on theta only
rng=np.random.default_rng(11); th=np.linspace(0,0.5,40001); trz=lambda f:float(np.sum((f[1:]+f[:-1])/2)*(th[1]-th[0])); good=[True]*3; best=9.; cnt=0
for t0 in (0.,0.05,0.2):
    if t0==0: u=1/np.cos(th)-1                                                # tangent plane
    else:                                                                     # contact set theta <= t0, then the catenoid r = c cosh((z-z_0)/c), c = sin(t0)^2, tangent to S
        c=np.sin(t0)**2; r=np.sin(t0)+np.linspace(0,1,200001)**2; z=np.cos(t0)-c*(np.arccosh(r/c)-np.arccosh(np.sin(t0)/c)); u=np.where(th<=t0,0,np.interp(th,np.arctan2(r,z),np.hypot(r,z)-1))
    du=np.gradient(u,th)
    for trial in range(40):
        s0=rng.uniform(.15,.49); kn=np.sort(rng.uniform(0,s0,6)); P=np.interp(th,np.concatenate([[0],kn,[s0]]),np.concatenate([rng.uniform(0,.12,7),[0]]))*(th<s0)
        if trial%3==0: P=np.where(P>u,np.maximum(u,P-.03),P)                   # phi = u on an interval
        dP=np.gradient(P,th); V=P>u+1e-14; J=lambda d:(1+d)**2*np.sin(th)*2*np.pi
        if not V.any(): continue
        TV=trz(J(u)*np.sqrt(1+(du/(1+u))**2)*V); GR=trz(J(P)*np.sqrt(1+(dP/(1+P))**2)*V); fl=trz(J(P)*V); nd=trz(J(u)*V); vH=trz(((1+P)**2-(1+u)**2)*np.sin(th)*2*np.pi*V); vol=trz(((1+P)**3-(1+u)**3)/3*np.sin(th)*2*np.pi*V)
        E=TV-nd; cnt+=1; best=min(best,GR/TV); tol=2e-3*TV
        good[0]&=TV<=GR+tol; good[1]&=abs(nd-(fl-vH))<1e-9 and E<=.5*trz(J(P)*(dP/(1+P))**2*V)+3*vol+tol; good[2]&=trz(J(u)*np.abs(du)/(1+u)*V)<=math.sqrt(2*TV*E)*(1+1e-3)+1e-9
for g,nm in zip(good,('(4.14)','(4.15) and (4.16)','(4.17)')): ok&=bool(g); print(f'minimizers that touch S, {cnt} functions phi: {nm:18s} {"ok" if g else "FAIL"}'+(f'   (smallest ratio right side/left side: {best:.4f})' if nm=='(4.14)' else ''))
# ---------- Part 2: constants, interval arithmetic
from mpmath import iv
import mpmath as mp
iv.dps=30; q=lambda a,b=1: iv.mpf(a)/iv.mpf(b); sq=iv.sqrt
def req(name,l,r):
    global ok
    good=l.b<=r.a; ok&=bool(good); print(f'{name:88s} {float(l.mid):13.7g} <= {float(r.mid):13.7g}  {"ok" if good else "FAIL"}')
req('unit sphere, |x| <= 1/2: 0.91 <= (2 sin(1/2))^2',q(91,100),(2*iv.sin(q(1,2)))**2)
req('1/(2 Lam) <= 0.9/Lam',q(1,2),q(9,10)); req('J <= 1.1 exp(Lam d) <= 1.1 exp(1/4) <= 2 for d <= 1/(4 Lam)',q(11,10)*iv.exp(q(1,4)),q(2))
for Lam in (1,3,10):
    M=q(2*Lam)                                                           # gamma_d >= delta/M, 1/M <= J <= M
    s2=M*64                                                              # |d phi|^2 <= s2 4^j (k/rho)^2,  |d zeta_j| <= 2^(j+3)/rho
    c_area=M*(1+s2/2)*4                                                  # |T n V| <= c_area 8^j b_j/k        (k <= rho, |U^phi| <= 2^(j+2) b_j/k)
    c_exc=M*(s2/2)*4+M*Lam/Lam                                           # Exc <= c_exc 8^j k rho^-2 b_j        (Lam |U n V|_g <= Lam M b_j = M k rho^-2 b_j)
    c_per=sq(M)*sq(2*c_area*c_exc)                                       # int Per <= c_per 8^j b_j/rho
    c_sup=M*c_area                                                       # |U_sigma| <= c_sup 8^j b_j/k
    C5=sq(c_sup)*sq(iv.pi/8)*c_per                                       # relative isoperimetric inequality in discs: |A| <= (pi/8) Per^2 <= Per^2
    d1=1/(C5**2*q(8)**6); Cs=12*q(Lam)**3/d1
    print(f'Lam = {Lam}: C_5 = {float(C5.mid):.4g}, delta_1 = {float(d1.mid):.4g}, C_*(Lam) = {float(Cs.mid):.4g}')
    req('   |U_sigma| <= c_sup delta_1 rho^2 <= half of the disc of radius rho/2',c_sup*d1,iv.pi/8)
    req('   C_*(Lam) A_0/(4 Lam^2) = 3 Lam A_0/delta_1',Cs/(4*q(Lam)**2),3*q(Lam)/d1*(1+q(1,10**20))); req('   and conversely',3*q(Lam)/d1,Cs/(4*q(Lam)**2)*(1+q(1,10**20)))
    mp.mp.dps=120; Cm=mp.mpf(float(C5.b)); l0=-2*mp.log(Cm)-6*mp.log(8); lb=l0; good=True      # Part 3, in logarithms; delta_1 = C_5^-2 8^-6
    for j in range(80): good&=bool(lb<=l0-3*j*mp.log(8)+mp.mpf(10)**(-90)); lb=mp.log(Cm)+mp.mpf(3)/2*j*mp.log(8)+mp.mpf(3)/2*lb
    ok&=good; print('   beta_j <= 8^(-3j) delta_1 along the extremal iteration, j < 80:','ok' if good else 'FAIL')
print('ALL PASS' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
