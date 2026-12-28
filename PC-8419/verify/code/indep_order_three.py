#!/usr/bin/env python3
"""Appendix C, independent check.  Both parts were written by an independent reader of the text (an AI agent), from the text alone; only the PASS criteria were added
by the author, and the sample in A (4) was made smaller.
A. Lemma C.2: symbol of P = (curl H, curl E, div E, div H); boundary layers of the half-space problem: the conditions (h) exclude both of them, the two conditions M do not;
   parity of the extension for a frame whose e_3 is not normal in the coordinates; samples of the ratio ||dX||_p / ||P'X||_p with rough coefficients.
B. Lemma C.3: powers of z in the first variation of Theta*Lhat, of the connection and of the quantities without derivatives, for GENERAL slices (nu_* != 0, Lambda != 1).
"""
OK=True
def check(cond,name):
    global OK
    OK=OK and bool(cond)
    if name or not cond: print('  [%s] %s'%('ok' if cond else 'FAIL',name))

print('A. elliptic estimate')
import numpy as np, itertools
rng=np.random.default_rng(5)
eps=np.zeros((3,3,3))
for i,j,k in itertools.permutations(range(3)): eps[i,j,k]=np.linalg.det(np.eye(3)[[i,j,k]])
# basis of symmetric trace-free matrices
B=[]
for (i,j) in ((0,1),(0,2),(1,2)):
    m=np.zeros((3,3)); m[i,j]=m[j,i]=1/np.sqrt(2); B.append(m)
B.append(np.diag([1,-1,0])/np.sqrt(2)); B.append(np.diag([1,1,-2])/np.sqrt(6)); B=np.array(B)
def symb(xi):
    """matrix of p(xi) acting on (E,H) in the basis B (10 unknowns) -> (curl H, curl E, div E, div H) (9+9+3+3)"""
    cols=[]
    for a in range(10):
        E=B[a] if a<5 else np.zeros((3,3)); H=B[a-5] if a>=5 else np.zeros((3,3))
        def curl(T):
            c=np.einsum('ikl,k,lj->ij',eps,xi,T); return (c+c.T)/2
        cols.append(np.concatenate([curl(H).ravel(),curl(E).ravel(),xi@E,xi@H]))
    return np.array(cols).T
s=[]
for _ in range(200):
    xi=rng.normal(size=3); s.append(np.linalg.svd(symb(xi),compute_uv=False)[-1]/np.linalg.norm(xi))
check(min(s)>0.8 and max(s)<0.8166,'')
print('(1) smallest singular value of p(xi)/|xi| over real xi: min %.6f max %.6f  (rotation invariant, so injective)'%(min(s),max(s)))
# (2)
k=rng.normal(size=2); xi=np.array([1j*k[0],1j*k[1],-np.linalg.norm(k)])
u,sv,vh=np.linalg.svd(symb(xi)); null=vh[-2:].conj()
print('(2) complex null covector: singular values', np.round(sv,6))
def comps(v): 
    E=np.einsum('a,aij->ij',v[:5],B); H=np.einsum('a,aij->ij',v[5:],B); return E,H
xx=np.outer(xi,xi); vE=np.concatenate([np.einsum('aij,ij->a',B,xx),np.zeros(5)]); vH=np.concatenate([np.zeros(5),np.einsum('aij,ij->a',B,xx)])
print('    p(xi)(xi@xi,0), p(xi)(0,xi@xi): %.1e %.1e -> boundary layers xi@xi exp(xi.y) solve P X=0 in the half space'%(np.abs(symb(xi)@vE).max(),np.abs(symb(xi)@vH).max()))
conds={'(h): E3A,H33,HAB':[('E',2,0),('E',2,1),('H',2,2),('H',0,0),('H',0,1),('H',1,1)],'only M: tracefree H_AB':[('H',0,1),('H','d')],'without H (only E3A)':[('E',2,0),('E',2,1)]}
RK={}
for name,c in conds.items():
    rows=[]
    for q in c:
        r=[]
        for v in (vE,vH):
            E,H=comps(v); T=E if q[0]=='E' else H
            r.append(T[0,0]-T[1,1] if q[1]=='d' else T[q[1],q[2]])
        rows.append(r)
    RK[name]=np.linalg.matrix_rank(np.array(rows),tol=1e-9)
    print('    boundary conditions %-28s rank on the two decaying modes: %d (need 2)'%(name,np.linalg.matrix_rank(np.array(rows),tol=1e-9)))
check(RK['(h): E3A,H33,HAB']==2,'the conditions (h) exclude both boundary layers')
check(RK['only M: tracefree H_AB']==1 and RK['without H (only E3A)']==1,'control: fewer conditions do not')
# (3) parity with non-normal e_3
import sympy as sp
y=sp.symbols('y1 y2 y3')
def rp(par): return sum(int(rng.integers(-5,6))*y[0]**i*y[1]**j*y[2]**kk for i in range(3) for j in range(3) for kk in range(4) if i+j<=2 and (-1)**kk==par)
def tens(par):
    T=sp.zeros(3,3)
    for (i,j) in ((0,0),(0,1),(0,2),(1,2)): T[i,j]=T[j,i]=rp(par(i,j))
    T[2,2]=rp(par(2,2)); T[1,1]=-T[0,0]-T[2,2]; return T
pe=lambda i,j: 1 if (i==2)==(j==2) else -1
E=tens(pe); H=tens(lambda i,j:-pe(i,j))
e=sp.Matrix([[2,1,0],[-1,3,0],[0,0,-sp.Rational(5,3)]])   # after the shear: e_1,e_2 tangential, e_3 multiple of d_3 (negative, as e_3^3<0)
D=lambda j,f: sum(e[j,kk]*sp.diff(f,y[kk]) for kk in range(3))
LC=lambda i,j,k: int(round(eps[i,j,k]))
curl=lambda T: sp.Matrix(3,3,lambda i,j: sp.expand(sum(LC(i,kk,l)*D(kk,T[l,j])+LC(j,kk,l)*D(kk,T[l,i]) for kk in range(3) for l in range(3))/2))
div=lambda T: [sp.expand(sum(D(kk,T[kk,j]) for kk in range(3))) for j in range(3)]
def par(f): 
    g=sp.expand(f.subs(y[2],-y[2])); return 1 if sp.expand(f-g)==0 else (-1 if sp.expand(f+g)==0 else None)
okp=all(par(curl(H)[i,j])==pe(i,j) and par(curl(E)[i,j])==-pe(i,j) for i in range(3) for j in range(3)) and [par(v) for v in div(E)]==[1,1,-1] and [par(v) for v in div(H)]==[-1,-1,1]
print('(3) all components of P of the extension have a parity (sheared frame):',okp); check(okp,'')
# shear: coordinates ytilde^A=y^A-(e_3^A/e_3^3) y^3 make e_3 a multiple of d_3 and preserve {y^3>0}
ebar=np.array([[1.1,.3,0],[-.2,.9,0],[.4,-.7,-1.3]]); S=np.eye(3); S[0,2]=-ebar[2,0]/ebar[2,2]; S[1,2]=-ebar[2,1]/ebar[2,2]
print('    frame after the shear:\n',np.round(ebar@S.T,12))
# (4) numerical test on the torus with reflection symmetry (walls y3=0,pi), rough coefficients
n=32
k1=np.fft.fftfreq(n,1/n); K=np.array(np.meshgrid(k1,k1,k1,indexing='ij'))
def field(kmax):
    amp=np.where((np.sqrt((K**2).sum(0))<=kmax)&((K**2).sum(0)>0),1.0,0)
    F=np.array([np.fft.ifftn((rng.normal(size=(n,)*3)+1j*rng.normal(size=(n,)*3))*amp*n**1.5).real for _ in range(10)])
    E=np.einsum('axyz,aij->ijxyz',F[:5],B); H=np.einsum('axyz,aij->ijxyz',F[5:],B)
    ix=(-np.arange(n))%n
    def refl(T): R=T[...,ix].copy(); R[2,:2]*=-1; R[:2,2]*=-1; return R
    return (E+refl(E))/2,(H-refl(H))/2
def d(T): return np.array([np.fft.ifftn(1j*K[m]*np.fft.fftn(T,axes=(2,3,4)),axes=(2,3,4)).real for m in range(3)])
def P(E,H,e):
    dE=np.einsum('jkxyz,kabxyz->jabxyz',e,d(E)); dH=np.einsum('jkxyz,kabxyz->jabxyz',e,d(H))
    cu=lambda dT:(lambda c:(c+np.swapaxes(c,0,1))/2)(np.einsum('ikl,klj...->ij...',eps,dT))
    return [cu(dH),cu(dE),np.einsum('kkj...->j...',dE),np.einsum('kkj...->j...',dH)]
norm=lambda sq,p:(np.mean(sq**(p/2)))**(1/p)
for eta in (0,0.1,0.2):
    worst={2:0,6:0}
    for kmax in (2,5,10):
        for _ in range(2):
            E,H=field(kmax); half=slice(0,n//2+1)
            e=np.eye(3)[:,:,None,None,None]*np.array([1,1,-1.])[:,None,None,None,None]+eta*rng.choice([-1,1],size=(3,3,n,n,n))
            PX=P(E,H,e); sq=sum((T**2).reshape(-1,n,n,n).sum(0) for T in PX)[...,half]; dX=((d(E)**2).sum((0,1,2))+(d(H)**2).sum((0,1,2)))[...,half]
            for p in worst: worst[p]=max(worst[p],norm(dX,p)/norm(sq,p))
    check(max(worst.values())<2,'')
    print('(4) eta=%.1f: largest ||dX||_p/||P\'X||_p on the half space: p=2: %.3f, p=6: %.3f'%(eta,worst[2],worst[6]))

print('B. initial values on general slices')
import mpmath as mp, random
mp.mp.dps=70
rnd=random.Random(11); q=lambda: mp.mpf(rnd.randint(-90,90))/100
mon=[(i,j,k) for i in range(3) for j in range(3) for k in range(3) if i+j+k<=3]
def poly():
    c={m:q()/3 for m in mon}
    return lambda x,y,z: sum(v*x**m[0]*y**m[1]*z**m[2] for m,v in c.items())
pG={(0,0):poly(),(0,1):poly(),(1,1):poly(),(0,2):poly(),(1,2):poly(),(2,2):poly()}
pk={(i,j):poly() for i in range(3) for j in range(i,3)}
pL=[poly() for _ in range(6)]
x0,y0=mp.mpf('0.31'),mp.mpf('-0.17')
def G0(x,y,z):
    M=mp.matrix(3)
    M[0,0]=3+pG[0,0](x,y,z); M[1,1]=3+pG[1,1](x,y,z); M[0,1]=M[1,0]=pG[0,1](x,y,z)
    for A in (0,1): M[A,2]=M[2,A]=z*pG[A,2](x,y,z)                      # O(z): the slice h with d_z h=O(z)
    M[2,2]=1+z*z*pG[2,2](x,y,z); return M
def k0(x,y,z): return mp.matrix(3,3) + mp.matrix([[pk[min(i,j),max(i,j)](x,y,z) for j in range(3)] for i in range(3)])  # smooth second fundamental form of the conformal metric
def Lam(x,y,z):
    """row Lambda_0^a (a=0..3) : e_0 = L0 f_0 + L_i f_i, with L_3=O(z)"""
    v=[pL[0](x,y,z)/2,pL[1](x,y,z)/2,z*pL[2](x,y,z)/2]; g=1/mp.sqrt(1-sum(t*t for t in v)); return [g]+[g*t for t in v]
def frame(G):
    Gi=G**-1; f3=mp.matrix([Gi[0,2],Gi[1,2],Gi[2,2]])/mp.sqrt(Gi[2,2])
    ip=lambda a,b:(a.T*G*b)[0]; fr=[f3]
    for e in (mp.matrix([1,0,0]),mp.matrix([0,1,0])):
        v=e.copy()
        for f in fr: v=v-ip(f,v)*f
        fr.append(v/mp.sqrt(ip(v,v)))
    return [fr[1],fr[2],fr[0]]
def quantities(x,y,z,pert,t):
    """fields at a point: G', zeta_c, zeta(f0'), kappa_c, kappa(f0'), k'"""
    A,DA,Bb=pert; X=(x-x0,y-y0,z-Z)
    a=mp.matrix(3)
    for i in range(3):
        for j in range(3): a[i,j]=A[min(i,j)][max(i,j)]+sum(DA[m][min(i,j)][max(i,j)]*X[m] for m in range(3))
    G=G0(x,y,z); G1=G+t*z*a; Gi=G**-1; G1i=G1**-1
    Aa=G1i[2,2]-Gi[2,2]; u3=-Aa/(2*z)                                      # upsilon' = u3 dz
    f=frame(G); L=Lam(x,y,z); f1=[fi-(t*z/2)*(Gi*(a*fi)) for fi in f]        # (G^-1 G')^(-1/2) f_i to first order in t
    nu=-sum(L[i+1]*f[i][2] for i in range(3))/L[0]                           # zeta_0=0 for the background
    kap0=-sum(L[i+1]*u3*f1[i][2] for i in range(3))/L[0]
    ze=[mp.mpf(0),mp.mpf(0),1+z*u3]; z0=nu+z*kap0
    kk=k0(x,y,z)+t*z*mp.matrix([[Bb[min(i,j)][max(i,j)] for j in range(3)] for i in range(3)])+t*(nu/z)*z*a
    return G1,ze,z0,[mp.mpf(0),mp.mpf(0),u3],kap0,kk,nu,L,f1
h=mp.mpf(10)**(-25)
def ThetaL(pert,t):
    p=(x0,y0,Z); Q0=quantities(*p,pert,t); d=[]
    for m in range(3):
        pp=list(p);pm=list(p);pp[m]+=h;pm[m]-=h; Qp=quantities(*pp,pert,t);Qm=quantities(*pm,pert,t)
        d.append(((Qp[0]-Qm[0])/(2*h),[(a-b)/(2*h) for a,b in zip(Qp[1],Qm[1])],(Qp[2]-Qm[2])/(2*h)))
    G,ze,z0,ka,k_0,kk,nu,L,f1=Q0; Gi=G**-1; R=range(3)
    Gam=[[[sum(Gi[p_,c]*(d[n][0][c,m]+d[m][0][c,n]-d[c][0][m,n]) for c in R)/2 for n in R] for m in R] for p_ in R]
    s=(sum(Gi[i,j]*ze[i]*ze[j] for i in R for j in R)-z0**2-1)/(2*Z)
    zk=sum(Gi[i,j]*ka[i]*ze[j] for i in R for j in R)-k_0*z0                 # zeta(kappa^sharp)
    out=[]
    for i in R:
        for c in R:
            nz=d[i][1][c]-sum(Gam[p_][i][c]*ze[p_] for p_ in R)-kk[i,c]*z0-ka[i]*ze[c]-ka[c]*ze[i]+G[i,c]*zk
            out.append(s*G[i,c]-nz-ka[i]*ze[c])
        nz0=d[i][2]-sum(kk[i,m]*Gi[m,p_]*ze[p_] for m in R for p_ in R)-ka[i]*z0-k_0*ze[i]
        out.append(-nz0-ka[i]*z0)
    # connection of the Weyl connection (tangential derivatives of tangential fields) and algebraic quantities
    conn=[Gam[p_][m][n] for p_ in R for m in R for n in R]+[kk[i,j] for i in R for j in R]
    alg=[k_0,(L[0]*z0+sum(L[i+1]*sum(f1[i][m]*ze[m] for m in R) for i in R))/Z,s/Z]
    return out,conn,alg
sym=lambda on:[[q() if on else mp.mpf(0) for _ in range(3)] for _ in range(3)]
def slopes(kind):
    global Z
    pert=(sym(kind=='a'),[sym(kind=='da') for _ in range(3)],sym(kind=='b')); t=mp.mpf(10)**(-20); vals=[]
    for Zv in ('1e-3','1e-4','1e-5'):
        Z=mp.mpf(Zv); P=ThetaL(pert,t);M=ThetaL(pert,-t)
        vals.append([max(abs(a-b) for a,b in zip(x_,y_))/(2*t) for x_,y_ in zip(P,M)])
    out=[]
    for n in range(3):
        a,b=vals[1][n],vals[2][n]; out.append('0' if b<mp.mpf(10)**(-15) and a<mp.mpf(10)**(-15) else mp.nstr(mp.log10(a/b),4))
    return out,[mp.nstr(v,4) for v in vals[2]]
Z=mp.mpf('1e-3')
print('power of z in the first variation (general slice, nu_*!=0, Lambda!=1)')
print('            Theta*Lhat    connection   (kappa0, zeta0/z, (s\'-s)/z)')
NEED={'a':(0,0,0),'da':(1,1,None),'b':(1,1,None)}
for kind in ('a','da','b'):
    s_,v=slopes(kind)
    check(all((s_[n]=='0' and mp.mpf(v[n])==0) if NEED[kind][n] is None else abs(float(s_[n])-NEED[kind][n])<1e-2 for n in range(3)),'')
    print(f'  {kind:3s}      {s_[0]:>10s} {s_[1]:>13s} {s_[2]:>13s}     values at z=1e-5: {v}')
print('needed: a: >=0,>=0,>=0;  da: >=1,>=1, absent (0 = identically zero);  b: >=1,>=1, absent')
print('PASS' if OK else 'FAIL'); raise SystemExit(0 if OK else 1)
