"""Lemma 9.2 (vacuum collar without KIDs for the static slice).
Metric gamma_a = u^2 dr^2 + r^2 sigma_AB (dth^A + a q d^A Y dr)(dth^B + a q d^B Y dr), Y = x1 x2 on S^2, q = exp(-1/(2(r-r1))) for r > r1.
Curvature is computed numerically (double precision) from exact first and second derivatives of the components."""
import sympy as sp, numpy as np, random, sys
from scipy.integrate import solve_ivp
r,th,ph,a,M=sp.symbols('r theta phi a M',positive=True); X=[r,th,ph]
idx=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def jets(g,args,rep=()):
    """lambdified (g, dg, ddg) of a symbolic metric"""
    L=[]
    for (i,j) in idx:
        e=g[i,j]; L.append(e.subs(rep) if rep else e)
    for (i,j) in idx:
        for k in range(3): d=sp.diff(g[i,j],X[k]); L.append(d.subs(rep) if rep else d)
    for (i,j) in idx:
        for k in range(3):
            for l in range(k,3): d=sp.diff(g[i,j],X[k],X[l]); L.append(d.subs(rep) if rep else d)
    f=sp.lambdify(args,L,'numpy',cse=True)
    def F(*v):
        w=np.array([float(x) for x in f(*v)]); g_=np.zeros((3,3)); dg=np.zeros((3,3,3)); dd=np.zeros((3,3,3,3))
        for c,(i,j) in enumerate(idx):
            g_[i,j]=g_[j,i]=w[c]
            dg[i,j,:]=dg[j,i,:]=w[6+3*c:9+3*c]
            t=0
            for k in range(3):
                for l in range(k,3): v_=w[24+6*c+t]; dd[i,j,k,l]=dd[j,i,k,l]=dd[i,j,l,k]=dd[j,i,l,k]=v_; t+=1
        return g_,dg,dd
    return F
def curv(g,dg,dd):
    gi=np.linalg.inv(g)
    Gl=0.5*(np.einsum('ljk->ljk',np.einsum('ljk->ljk',dg))+np.einsum('lkj->ljk',dg)-np.einsum('jkl->ljk',dg))      # Gamma_{l,jk}
    G=np.einsum('il,ljk->ijk',gi,Gl)
    dGl=0.5*(np.einsum('ljkm->ljkm',dd)+np.einsum('lkjm->ljkm',dd)-np.einsum('jklm->ljkm',dd))                       # d_m Gamma_{l,jk}
    dgi=-np.einsum('ia,abm,bl->ilm',gi,dg,gi)
    dG=np.einsum('ilm,ljk->ijkm',dgi,Gl)+np.einsum('il,ljkm->ijkm',gi,dGl)
    Ric=np.einsum('ijki->jk',dG)-np.einsum('ijik->jk',dG)+np.einsum('iil,ljk->jk',G,G)-np.einsum('ikl,lji->jk',G,G)
    return gi,G,Ric
sig=sp.diag(1,sp.sin(th)**2)
def qs(u,b):
    low=[r**2*b[0], r**2*sp.sin(th)**2*b[1]]
    return sp.Matrix([[u**2+low[0]*b[0]+low[1]*b[1],low[0],low[1]],[low[0],r**2,0],[low[1],0,r**2*sp.sin(th)**2]])
print('Part 1: scalar curvature of u^2 dr^2 + r^2 sigma(dth + b dr, dth + b dr), random u and b'); random.seed(5)
for trial in range(4):
    c=[random.uniform(-.45,.45) for _ in range(12)]
    u=2+c[0]*r+c[1]*r*sp.cos(th)+c[2]*sp.sin(th)*sp.cos(ph)*r**2
    b=[c[3]*r*sp.sin(th)+c[4]*r**2*sp.cos(ph)+c[5], c[6]*r+c[7]*sp.cos(th)*r**2+c[8]*sp.sin(ph)]
    pt=(1.3,1.1,0.7); g_,dg,dd=jets(qs(u,b),(r,th,ph))(*pt); gi,G,Rc=curv(g_,dg,dd); R=np.sum(gi*Rc)
    s=sp.sin(th); Y3=[th,ph]; div=(sp.diff(s*b[0],th)+sp.diff(s*b[1],ph))/s; H=2/r-div
    Lb=sp.Matrix(2,2,lambda A,B: sum(b[C]*sp.diff(sig[A,B],Y3[C])+sig[C,B]*sp.diff(b[C],Y3[A])+sig[A,C]*sp.diff(b[C],Y3[B]) for C in range(2)))
    kap=r*sig-r**2/2*Lb; si=sig.inv()
    k2=sum(si[A,A]*si[B,B]*kap[A,B]**2 for A in range(2) for B in range(2))/r**4
    Dr=lambda F: sp.diff(F,r)-b[0]*sp.diff(F,th)-b[1]*sp.diff(F,ph)
    lap=sp.diff(s*sp.diff(u,th),th)/s+sp.diff(u,ph,2)/s**2
    Rf=2/r**2-(H**2+k2)/u**2-2*Dr(H)/u**2+2*H*Dr(u)/u**3-2*lap/(u*r**2)
    print('   R = %.10f   formula - R = %.1e'%(R,float(Rf.subs(dict(zip((r,th,ph),pt))))-R),flush=True)
f=1+r**2-2*M/r; Y=sp.sin(th)**2*sp.sin(ph)*sp.cos(ph); lam=6
q=sp.Function('q')(r); ups=sp.Function('ups')(r); u0=1/sp.sqrt(f); g0=sp.diag(1/f,r**2,r**2*sp.sin(th)**2)
def upsprime(U_,Q_,Qp_): return (r/2)*(U_*(-lam/(f*r**2)+1/r**2-(3/r**2+9)/f)+lam*(u0*Qp_+3*Q_*u0/r-Q_*sp.diff(u0,r)))
h=sp.zeros(3,3); h[0,0]=2*u0*ups*Y; h[0,1]=h[1,0]=r**2*q*sp.diff(Y,th); h[0,2]=h[2,0]=r**2*q*sp.diff(Y,ph)
U,Up,U2,Q,Qp,Q2=sp.symbols('U Up U2 Q Qp Q2')
rep=[(sp.diff(ups,r,2),U2),(sp.diff(q,r,2),Q2),(sp.diff(ups,r),Up),(sp.diff(q,r),Qp),(ups,U),(q,Q)]
Fh=jets(g0+a*h,(r,th,ph,a,M,U,Up,U2,Q,Qp,Q2),rep)
Mv=1.0; r1=1.6
def qd(x):
    if x<=r1: return 0.,0.,0.
    y=x-r1; e=np.exp(-0.5/y); d1=0.5/y**2; return e,e*d1,e*(d1**2-1.0/y**3)
upsp=sp.lambdify((r,M,U,Q,Qp),upsprime(U,Q,Qp),'numpy'); ups2=sp.lambdify((r,M,U,Up,Q,Qp,Q2),sp.diff(upsprime(ups,q,sp.diff(q,r)),r).subs(rep),'numpy')
sol=solve_ivp(lambda x,y:[float(upsp(x,Mv,y[0],*qd(x)[:2]))],(r1,2.6),[0.0],rtol=1e-12,atol=1e-15,dense_output=True,method='DOP853')
def upsd(x):
    if x<=r1: return 0.,0.,0.
    U_=sol.sol(x)[0]; q_=qd(x); U1=float(upsp(x,Mv,U_,q_[0],q_[1])); return U_,U1,float(ups2(x,Mv,U_,U1,*q_))
print('Part 2: R + 6 for gamma_0 + a h with the ODE for upsilon (must be O(a^2)); M = 1, r1 = 1.6')
for av in (1e-2,1e-3,1e-4):
    v=[]
    for x in ((1.9,.8,.4),(2.3,1.4,2.0)):
        gi,G,Rc=curv(*Fh(*x,av,Mv,*upsd(x[0]),*qd(x[0]))); v.append((np.sum(gi*Rc)+6)/av)
    print('   a = %.0e: (R+6)/a ='%av,' '.join('%.3e'%w for w in v))
def riem(g,Rc):
    S=np.sum(np.linalg.inv(g)*Rc); P=Rc-S/4*g
    return np.einsum('ik,jl->ijkl',g,P)+np.einsum('jl,ik->ijkl',g,P)-np.einsum('il,jk->ijkl',g,P)-np.einsum('jk,il->ijkl',g,P)
def geom(x,av):
    g,dg,dd=Fh(x[0],x[1],x[2],av,Mv,*upsd(x[0]),*qd(x[0])); gi,G,Rc=curv(g,dg,dd); return g,gi,G,Rc
def transport(path,av,V0,geom=geom):
    V=V0.copy(); m=V.shape[1]
    for A_,B_ in zip(path[:-1],path[1:]):
        A_=np.array(A_,float); d=np.array(B_,float)-A_
        def rhs(l,y):
            W_=y.reshape(16,m); g,gi_,G,Rc=geom(A_+l*d,av); Rm=riem(g,Rc); N=W_[0]; P=W_[1:4]; Xc=W_[4:7]; F=W_[7:16].reshape(3,3,m)
            Gd=np.einsum('kji,j->ki',G,d)
            dP=np.einsum('ki,kn->in',Gd,P)+((Rc+3*g)@d)[:,None]*N
            dX=np.einsum('ki,kn->in',Gd,Xc)+np.einsum('j,jin->in',d,F)
            dF=np.einsum('li,ljn->ijn',Gd,F)+np.einsum('lj,iln->ijn',Gd,F)+np.einsum('lkij,ln,k->ijn',Rm,gi_@Xc,d)
            return np.concatenate([(d@P)[None],dP,dX,dF.reshape(9,m)]).ravel()
        s=solve_ivp(rhs,(0,1),V.ravel(),rtol=1e-8,atol=1e-11,method='DOP853'); V=s.y[:,-1].reshape(16,m)
    return V
fv=lambda x:1+x*x-2*Mv/x; fpv=lambda x:2*x+2*Mv/x**2
rot=[lambda t,p:(-np.sin(p),-np.cos(t)/np.sin(t)*np.cos(p)),lambda t,p:(np.cos(p),-np.cos(t)/np.sin(t)*np.sin(p)),lambda t,p:(0.,1.)]
def kids0(x):
    rr,t,p=x; F=fv(rr); V=np.zeros((16,4)); V[0,0]=F**.5; V[1,0]=.5*F**-.5*fpv(rr); G=geom(x,0.0)[2]
    for k in range(3):
        XL=lambda y: np.array([0,y[0]**2*rot[k](y[1],y[2])[0],y[0]**2*np.sin(y[1])**2*rot[k](y[1],y[2])[1]])
        V[4:7,k+1]=XL(x); D=np.zeros((3,3)); e=1e-5
        for i in range(3):
            y1=np.array(x,float);y2=y1.copy();y1[i]+=e;y2[i]-=e; D[i]=(XL(y1)-XL(y2))/(2*e)
        D-=np.einsum('kij,k->ij',G,XL(x)); V[7:16,k+1]=D.ravel()
    return V
angles=[(0.8,0.3),(1.3,1.0),(1.9,2.1),(1.1,2.9)]; ra,rb=1.45,2.4
def loops(av,geom=geom):
    out=[]
    for i in range(1,len(angles)):
        A0=(ra,)+angles[0]; B0=(ra,)+angles[i]; V0=kids0(A0)
        out.append(transport([A0,(rb,)+angles[0],(rb,)+angles[i],B0],av,V0,geom)-transport([A0,B0],0.0,V0,geom))
    return np.vstack(out)
print('Part 3: transport of the KIDs of gamma_0 (sqrt f, three rotations) round loops through the collar')
print('   a = 0: |difference| = %.1e (they are KIDs of gamma_0)'%np.abs(loops(0.0)).max(),flush=True)
for av in (0.1,0.03,0.01):
    D=loops(av)/av; print('   a = %4.2f: four singular values of (holonomy - 1)/a: %s'%(av,np.array2string(np.linalg.svd(D)[1],precision=4)),flush=True)
Zc=[q*Y,0,0]; Q3=sp.symbols('Q3')
hg=sp.Matrix(3,3,lambda i,j: sum(Zc[k]*sp.diff(g0[i,j],X[k])+g0[k,j]*sp.diff(Zc[k],X[i])+g0[i,k]*sp.diff(Zc[k],X[j]) for k in range(3)))
Fg=jets(g0+a*hg,(r,th,ph,a,M,Q,Qp,Q2,Q3),[(sp.diff(q,r,3),Q3),(sp.diff(q,r,2),Q2),(sp.diff(q,r),Qp),(q,Q)])
def geomg(x,av):
    e=1e-5; q3=(qd(x[0]+e)[2]-qd(x[0]-e)[2])/(2*e) if x[0]-e>r1 else 0.0
    g,dg,dd=Fg(x[0],x[1],x[2],av,Mv,*qd(x[0]),q3); gi,G,Rc=curv(g,dg,dd); return g,gi,G,Rc
print('   control: pure gauge perturbation L_Z gamma_0, Z = q Y d_r (must tend to 0 with a)')
for av in (0.03,0.01,0.003):
    D=loops(av,geomg)/av; print('   a = %5.3f: four singular values: %s'%(av,np.array2string(np.linalg.svd(D)[1],precision=5)),flush=True)
print('Part 4: Gaussian gauge (9.4): h + L_Z gamma_0 with Z = zeta Y d_r + xi grad Y, zeta = -sqrt(f) int upsilon, xi\' = -q - zeta/(r^2 f)')
Is,xis=sp.Function('Is')(r),sp.Function('xis')(r); ze=-sp.sqrt(f)*Is
Zv=[ze*Y,xis*sp.diff(Y,th),xis*sp.diff(Y,ph)/sp.sin(th)**2]
LZ=sp.Matrix(3,3,lambda i,j: sum(Zv[k]*sp.diff(g0[i,j],X[k])+g0[k,j]*sp.diff(Zv[k],X[i])+g0[i,k]*sp.diff(Zv[k],X[j]) for k in range(3)))
hG=(h+LZ).subs(sp.diff(Is,r),ups).subs(sp.diff(xis,r),-q-ze/(r**2*f)).applyfunc(sp.simplify)
Yt=[th,ph]; Gs=lambda C,A,B: (-sp.sin(th)*sp.cos(th) if (C,A,B)==(0,1,1) else (sp.cos(th)/sp.sin(th) if C==1 and A!=B else 0))
hess=sp.Matrix(2,2,lambda A,B: sp.diff(Y,Yt[A],Yt[B])-sum(Gs(C,A,B)*sp.diff(Y,Yt[C]) for C in range(2)))
print('   rr, r theta, r phi components:',hG[0,0],hG[0,1],hG[0,2],';  angular part minus (9.4):',list((hG[1:,1:]-((2*r*ze-6*r**2*xis)*Y*sig+2*r**2*xis*(hess+3*Y*sig))).applyfunc(sp.simplify)))
w=sp.symbols('w1:4'); A=sp.Matrix([[0,1,0],[1,0,0],[0,0,0]])/2; W=sp.Matrix([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]])
print('   infinitesimal rotations that preserve x1 x2:',sp.solve(list(A*W-W*A),w,dict=True))
s_=sp.Function('N')(r); Ric0=sp.diag(-(2+2*M/r**3)/f,(M/r-2*r**2),(M/r-2*r**2)*sp.sin(th)**2)
gi0=g0.inv(); G0=[[[sum(gi0[i,l]*(sp.diff(g0[l,j],X[k])+sp.diff(g0[l,k],X[j])-sp.diff(g0[j,k],X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
N0=sp.sqrt(f); print('   Hess N - N (Ric + 3 gamma) for N = sqrt f:',list(sp.Matrix(3,3,lambda i,j: sp.simplify(sp.diff(N0,X[i],X[j])-sum(G0[k][i][j]*sp.diff(N0,X[k]) for k in range(3))-N0*(Ric0+3*g0)[i,j]))))
