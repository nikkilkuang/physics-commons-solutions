#!/usr/bin/env python3
"""Algebra of Section 12.6 (Theorem P).   usage: prove_algspecial.py closed | data | local | accel

closed: the closed form (12.19) of an Einstein metric along a repeated principal null direction l is compared with explicit metrics:
  the metrics g_c of (12.1) for all z, c (Kerr-(A)dS, near-horizon geometry); the Kerr-NUT-(A)dS metrics with all parameters (l twisting, complex mass);
  the Robinson-Trautman metrics with an arbitrary function P(u,X,Y) (l without twist, type II in general); two negative controls.
data:   which orders in r of a metric in Gaussian null coordinates enter the Weyl tensor on the horizon; the formulas (12.20) for g_c;
  the relative sign of the imaginary parts of Psi_2 and of the complex expansion; the weighted mean (12.2) of g_c; the reflection (12.21).
local:  the accelerating type D metrics of Remark 4: Ric=Lambda g, the data (0.1) near a point of the horizon, the complex expansion.
accel:  the closed form (12.19) for the accelerating metrics with all parameters, starting from an arbitrary surface q=q1, and e^3/Psi_2=-(1+ip^2)^3/(m+in) (Remark 4).
All statements are identities of rational functions (or of polynomials in jets); they are proved symbolically."""
import sympy as sp, sys, time
t0=time.time(); ok=True; I=sp.I
def check(name,cond):
    global ok; ok&=bool(cond); print(('TRUE   ' if cond else 'FALSE  ')+name,flush=True)
def Z(e):
    """zero test in the field of rational functions (complex constants are split first)"""
    e=sp.together(e); n=sp.expand(sp.numer(e))
    return n==0 or sp.simplify(n)==0
R=sp.cancel

# ---------------------------------------------------------------- the metrics g_c of (12.1), coordinates (v,rho,x,phi)
v,r,x,ph=X=sp.symbols('v rho x phi',real=True); w=sp.symbols('w',positive=True); c=sp.symbols('c',real=True); z=w**2
lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; j=(3+z)/(3-z); B=1+z*x**2; p0=(1-x**2)*(1+q*x**2); M=(1+z)**2/(3+z)
rh=1+c*r; S=rh**2+z*x**2; D=r**2*(E-lam/3*(4*c*r+c**2*r**2))
om=sp.Matrix([B,0,0,c*w*j/(1+z)*(1-x**2)]); ch=sp.Matrix([-w*r*(2+c*r),0,0,j*(rh**2+z)/(1+z)]); dr=sp.Matrix([0,1,0,0]); dx=sp.Matrix([0,0,1,0])
gc=(-D/S*om*om.T+om*dr.T+dr*om.T+S/p0*dx*dx.T+p0/S*ch*ch.T).applyfunc(R)

def reconstruct(g,X,l0,ps2,zz,Lam,tau):
    """right-hand side of (12.19). g: metric with l=d/dX[l0]; the initial surface is X[l0]=0; ps2, zz: Psi_2 and the complex expansion of l there"""
    idx=[i for i in range(4) if i!=l0]; at0=lambda e: e.subs(X[l0],0)
    al=[R(at0(g[l0,i])) for i in idx]; g0=sp.Matrix(3,3,lambda i,j_: R(at0(g[idx[i],idx[j_]])))
    b=sp.Matrix(3,3,lambda i,j_: R(at0((sp.diff(g[l0,idx[j_]],X[idx[i]])+sp.diff(g[idx[i],idx[j_]],X[l0])-sp.diff(g[l0,idx[i]],X[idx[j_]]))/2)))   # b_ij=g(nabla_i l,d_j)
    G=sp.zeros(4); G[1:,1:]=g0
    for i in range(3): G[0,i+1]=G[i+1,0]=al[i]
    Gi=G.inv().applyfunc(R); cc=(b*Gi[1:,1:]*b.T).applyfunc(R)          # g(nabla_i l,nabla_j l)
    # Lambda/3 - 2 Re(Psi_2/(1+tau z)) as a rational function: numerator and denominator are multiplied by the complex conjugate
    cj=lambda e: sp.expand(e).subs(I,-I) if sp.expand(e).is_polynomial() else R(sp.numer(e)).subs(I,-I)/R(sp.denom(e)).subs(I,-I)
    u=ps2/(1+tau*zz); num,den=sp.fraction(sp.together(u)); numc,denc=num.subs(I,-I),den.subs(I,-I)
    two_re=R(sp.expand(sp.expand(num*denc)+sp.expand(numc*den))/sp.expand(den*denc))
    phi=Lam/3-two_re
    rec=sp.Matrix(3,3,lambda i,j_: g0[i,j_]+tau*(b[i,j_]+b[j_,i])+tau**2*(cc[i,j_]+al[i]*al[j_]*phi))
    return rec,al,g0,b,idx
def agrees(rec,g,idx): return all(Z(rec[i,k]-g[idx[i],idx[k]]) for i in range(3) for k in range(i,3))
def screen(al,g0,b):
    """Re z, (Im z)^2 and the shear of nabla l on the vectors tangent to the initial surface and orthogonal to l"""
    k=next(i for i in range(3) if not Z(al[i])); o=[i for i in range(3) if i!=k]
    e=[[(1 if n==i else 0)-(al[i]/al[k] if n==k else 0) for n in range(3)] for i in o]
    qf=lambda M_,u,v_: R(sum(M_[i,n]*u[i]*v_[n] for i in range(3) for n in range(3)))
    h=sp.Matrix(2,2,lambda i,n:qf(g0,e[i],e[n])); m=sp.Matrix(2,2,lambda i,n:qf(b,e[i],e[n])); s=(m+m.T)/2; th=R((h.inv()*s).trace())
    return th/2,R(((m[0,1]-m[1,0])/2)**2/h.det()),(s-th/2*h).applyfunc(R)

class Riemann:
    """R_{iklm} at Y[1]=0 (R_{ikik}>0 on a sphere); derivatives and Christoffel symbols are stored in reduced form"""
    def __init__(self,G,Y):
        self.G,self.Y=G,Y; self.at=lambda e: R(e.subs(Y[1],0)); self.Gi=G.subs(Y[1],0).inv().applyfunc(R); self.d={}; self.s={}; self.c={}
    def d1(self,a,b,p):
        k=(min(a,b),max(a,b),p)
        if k not in self.d: self.d[k]=self.at(sp.diff(self.G[a,b],self.Y[p]))
        return self.d[k]
    def d2(self,a,b,p,q_):
        k=(min(a,b),max(a,b),min(p,q_),max(p,q_))
        if k not in self.s: self.s[k]=self.at(sp.diff(self.G[a,b],self.Y[p],self.Y[q_]))
        return self.s[k]
    def lo(self,e,a,b):
        k=(e,min(a,b),max(a,b))
        if k not in self.c: self.c[k]=R((self.d1(e,a,b)+self.d1(e,b,a)-self.d1(a,b,e))/2)
        return self.c[k]
    def __call__(self,i,k,l_,m_):
        e=(self.d2(i,m_,k,l_)+self.d2(k,l_,i,m_)-self.d2(i,l_,k,m_)-self.d2(k,m_,i,l_))/2
        for p in range(4):
            for q_ in range(4):
                if self.Gi[p,q_]!=0: e+=self.Gi[p,q_]*(self.lo(p,k,l_)*self.lo(q_,i,m_)-self.lo(p,k,m_)*self.lo(q_,i,l_))
        return R(sp.together(e))

def closed():
    for s in (1,-1):
        a=1-s*I*w*x; rec,al,g0,b,idx=reconstruct(gc,X,1,-M/a**3,c/a,lam,r)
        check(f'(12.19) reproduces g_c for all z, c from the data at rho=0 (orientation {s:+d})',agrees(rec,gc,idx))
    re_,im2,sh=screen(al,g0,b)       # l=d_rho has g(l,K)=B; c/(1 -+ iwx) = c(1 +- iwx)/B
    check('for g_c the complex expansion of l is c/(1 -+ i w x), and l is free of shear',Z(re_-c/B) and Z(im2-(c*w*x/B)**2) and all(Z(e) for e in sh))
    a=1-I*w*x
    rec,al,g0,b,idx=reconstruct(gc,X,1,-2*M/a**3,c/a,lam,r); check('control: a wrong Psi_2 is detected',not agrees(rec,gc,idx))
    rec,al,g0,b,idx=reconstruct(gc,X,1,-M/a**3,c/a,2*lam,r); check('control: a wrong Lambda is detected',not agrees(rec,gc,idx))
    print(f'       {time.time()-t0:.1f}s')
    # Kerr-NUT-(A)dS in Plebanski's form: g=-(Q/s)w^2+2w dq+s dp^2/P+(P/s)ch^2, w=dt-p^2 ds, ch=dt+q^2 ds, s=p^2+q^2, l=d_q, q=q0+tau
    T=tt,qq,pp,ss=sp.symbols('t tau p s',real=True); m,n,ep,b0,L,q0=sp.symbols('m n epsilon b Lambda q0',real=True)
    yq=q0+qq; Q=b0-2*m*yq+ep*yq**2-L*yq**4/3; P=b0+2*n*pp-ep*pp**2-L*pp**4/3; s_=pp**2+yq**2
    w_=sp.Matrix([1,0,0,-pp**2]); c_=sp.Matrix([1,0,0,yq**2]); g=-Q/s_*w_*w_.T+w_*dr.T+dr*w_.T+s_/P*dx*dx.T+P/s_*c_*c_.T
    good={}
    for s in (1,-1):
        for s2 in (1,-1):
            a=q0+s*I*pp; rec,al,g0,b,idx=reconstruct(g,T,1,-(m+s2*I*n)/a**3,1/a,L,qq); good[s,s2]=agrees(rec,g,idx)
    check('(12.19) for the Kerr-NUT-(A)dS metrics (all m, n, epsilon, b, Lambda), with exactly one relative sign of the two imaginary parts',good[1,1]==good[-1,-1] and good[1,-1]==good[-1,1] and good[1,1]!=good[1,-1])
    # Robinson-Trautman: g=2du dr-(K-2r(log P)_u-2m/r-L r^2/3)du^2+r^2(dX^2+dY^2)/P^2, l=d_r. (12.19) uses only Psi_0=Psi_1=0 and Ric=Lambda g along l, so P is arbitrary
    U=u,r1,X1,Y1=sp.symbols('u tau X Y',real=True); r0=sp.symbols('r0',real=True); P=sp.Function('P',real=True)(*[u,X1,Y1]); rr=r0+r1
    Kg=P*(sp.diff(P,X1,2)+sp.diff(P,Y1,2))-sp.diff(P,X1)**2-sp.diff(P,Y1)**2; g=sp.zeros(4); g[0,1]=g[1,0]=1
    g[0,0]=-(Kg-2*rr*sp.diff(P,u)/P-2*m/rr-L*rr**2/3); g[2,2]=g[3,3]=rr**2/P**2
    rec,al,g0,b,idx=reconstruct(g,U,1,-m/r0**3,1/r0,L,r1)
    check('(12.19) for the Robinson-Trautman metrics with arbitrary P(u,X,Y) (type II in general)',agrees(rec,g,idx))

def data():
    # orders in r that enter the Riemann tensor on a degenerate horizon, for an arbitrary metric in Gaussian null coordinates
    Y=y0,s,y1,y2=sp.symbols('y0 s y1 y2',real=True); order={}
    def fam(nm):
        fs=[sp.Function(f'{nm}{k}')(y1,y2) for k in range(3)]; order.update({f.func:k for k,f in enumerate(fs)}); return fs[0]+s*fs[1]+s**2*fs[2]/2
    a11,a12,a22,h1,h2,F=[fam(n) for n in ('mA','mB','mC','hA','hB','F')]
    G=sp.Matrix([[s**2*F,1,s*h1,s*h2],[1,0,0,0],[s*h1,0,a11,a12],[s*h2,0,a12,a22]]); rie=Riemann(G,Y)
    top=lambda e: max([order[f.func] for f in sp.preorder_traversal(sp.expand(e)) if isinstance(f,sp.Function) and f.func in order] or [0])
    check('on r=0 the components R_{rabc} (they give Psi_3) contain only the orders 0 and 1 in r',max(top(rie(1,2,2,3)),top(rie(1,3,2,3)))==1)
    check('on r=0 the components R_{abcd} and R_{vrab} (they give Psi_2) contain only the order 0',max(top(rie(2,3,2,3)),top(rie(0,1,2,3)))==0)
    check('control: R_{rarb} (Psi_4) contains the order 2',top(rie(1,2,1,2))==2)
    m0=sp.Matrix([[a11,a12],[a12,a22]]).subs(s,0); mi=m0.inv(); yy=(y1,y2); G1=lambda e,i,k: (sp.diff(m0[e,i],yy[k])+sp.diff(m0[e,k],yy[i])-sp.diff(m0[i,k],yy[e]))/2
    R2=sp.diff(m0[0,1],y1,y2)-(sp.diff(m0[0,0],y2,2)+sp.diff(m0[1,1],y1,2))/2+sum(mi[p,q_]*(G1(p,1,0)*G1(q_,0,1)-G1(p,1,1)*G1(q_,0,0)) for p in (0,1) for q_ in (0,1))
    dh=sp.diff(h2.subs(s,0),y1)-sp.diff(h1.subs(s,0),y2)
    check('on r=0 R_{abcd} is the curvature tensor of gamma, and R_{vrab} is (dh)_{ab}/2 up to sign; so Psi_2=0 iff K_gamma=Lambda/3 and dh=0',Z(rie(2,3,2,3)-R2) and (Z(rie(0,1,2,3)-dh/2) or Z(rie(0,1,2,3)+dh/2)))
    check('K is a repeated principal null direction on r=0: R_{vavb}=R_{vabc}=R_{vrva}=0',all(Z(rie(*t)) for t in ((0,2,0,2),(0,2,0,3),(0,3,0,3),(0,2,2,3),(0,3,2,3),(0,1,0,2),(0,1,0,3))))
    print(f'       {time.time()-t0:.1f}s')
    # g_c: the data on H and (12.20)
    at=lambda e: R(e.subs(r,0)); g00=gc.applyfunc(at); dg=[gc.diff(X[k]).applyfunc(at) for k in range(4)]
    Gl=lambda e,i,k: (dg[k][e,i]+dg[i][e,k]-dg[e][i,k])/2; ga=g00[2:4,2:4]; gai=ga.inv().applyfunc(R)
    nab=lambda V,i,k: R(sum(g00[k,e]*sp.diff(V[e],X[i])+Gl(k,i,e)*V[e] for e in range(4)))       # g(nabla_i V,d_k), V a field along H
    l=sp.Matrix([0,1/B,0,0]); K=sp.Matrix([1,0,0,0]); al=(g00*l).applyfunc(R); bl=al[2:4,0]; bu=(gai*bl).applyfunc(R); b2=R((bu.T*bl)[0])
    N=(l-sp.Matrix([0,0,bu[0],bu[1]])+b2/2*K).applyfunc(R)
    check('l=N+b^a d_a-|b|^2 K/2 with N null, g(N,K)=1, g(N,d_a)=0, b_a=g(l,d_a)',Z((N.T*g00*N)[0]) and Z((N.T*g00)[0]-1) and Z((N.T*g00)[2]) and Z((N.T*g00)[3]))
    m1=sp.Matrix(2,2,lambda i,k: R(2*nab(N,2+i,2+k))); hh=[R(-2*sum(N[e]*nab(K,2+i,e) for e in range(4))) for i in range(2)]
    check('h_a=-2g(nabla_a K,N) is the one-form of (0.1)',Z(hh[0]+sp.diff(B,x)/B) and Z(hh[1]+j**2*p0*(2*w/j)/B**2) and all(Z(nab(K,2+i,2+k)) for i in range(2) for k in range(2)))
    Db=lambda i,k: sp.diff(bl[k],X[2+i])-sum(gai[e,f]*(sp.diff(ga[f,i],X[2+k])+sp.diff(ga[f,k],X[2+i])-sp.diff(ga[i,k],X[2+f]))/2*bl[e] for e in range(2) for f in range(2))
    check('(12.20): beta_vv=0, beta_va=beta_av=h_a/2, beta_ab=mu1_ab/2+D_a b_b',Z(nab(l,0,0)) and all(Z(nab(l,0,2+i)-hh[i]/2) and Z(nab(l,2+i,0)-hh[i]/2) and all(Z(nab(l,2+i,2+k)-m1[i,k]/2-Db(i,k)) for k in range(2)) for i in range(2)))
    tr=R((gai*m1).trace()); F1=sp.integrate(sp.apart(R(B*tr),x),x); mean=R(sp.simplify(F1.subs(x,1)-F1.subs(x,-1))/sp.integrate(B,(x,-1,1)))
    check('the weighted mean (12.2) of g_c is 12c/((1+z)(3+z))',Z(mean-12*c/((1+z)*(3+z))))
    g1=sp.zeros(4); g1[0,1]=g1[1,0]=1        # a metric that contains only gamma, h, mu1
    for i in range(2):
        g1[0,2+i]=g1[2+i,0]=r*hh[i]
        for k in range(2): g1[2+i,2+k]=ga[i,k]+r*m1[i,k]
    Rc,R1=Riemann(gc,X),Riemann(g1,X)
    check('R(N,d_a,d_b,d_c) of g_c on H is obtained from (gamma,h,mu1)',all(Z(sum(N[i]*Rc(i,k_,2,3) for i in range(4) if N[i]!=0)-R1(1,k_,2,3)) for k_ in (2,3)))
    Kg=R(Rc(2,3,2,3)/ga.det()); p2=-M*sp.expand((1+I*w*x)**3)/B**3
    check('for g_c: Re(-M/(1-iwx)^3) = -(K_gamma-Lambda/3)/2',Z(sp.re(sp.expand(sp.expand((1+I*w*x)**3)))*(-M)/B**3+(Kg-lam/3)/2))
    # sign convention: Psi_2=C(l,m,n,mbar) with R_{ikik}>0 on spheres and e=g(nabla_{mbar} l,m); on H n=K, m=(e1+i s e2)/sqrt2-g(l,.)K
    ep=sp.sqrt(p0/B); em=1/ep; cv=lambda V,W_: sum(V[i]*W_[k]*(Rc(1,2+i,0,2+k)/B) for i in range(2) for k in range(2))   # R(l,V,K,W)
    good=[]
    for sg in (1,-1):
        m_=[ep/sp.sqrt(2),sg*I*em/j/sp.sqrt(2)]; mb=[ep/sp.sqrt(2),-sg*I*em/j/sp.sqrt(2)]
        psi=sp.simplify(cv(m_,mb)-lam/3)        # the terms with K in m do not contribute: R(l,K,K,.)=0 on tangent vectors, checked next
        beta=lambda V,W_: sum(V[i]*W_[k]*nab(l,2+i,2+k) for i in range(2) for k in range(2))-sum(V[i]*bl[i] for i in range(2))*sum(W_[k]*hh[k]/2 for k in range(2))-sum(W_[k]*bl[k] for k in range(2))*sum(V[i]*hh[i]/2 for i in range(2))
        e_=sp.simplify(beta(mb,m_)); good.append([Z(psi+M/(1-t_*I*w*x)**3) and Z(e_-c/(B*(1-t_*I*w*x))) for t_ in (1,-1)])
    check('for g_c Psi_2=C(l,m,n,mbar) and e=g(nabla_{mbar} l,m) are -M/(1-s i w x)^3 and c/(B(1-s i w x)) with the same sign s, for both orientations',sorted(good)==[[False,True],[True,False]])
    print(f'       {time.time()-t0:.1f}s')
    # the reflection (v,rho,x,phi)->(-v+2T,rho,x,-phi+2F)
    T1=(rh**2+z)/((1+z)*D); F1=w*r*(2+c*r)/(j*D); J=sp.Matrix([[-1,2*T1,0,0],[0,1,0,0],[0,0,1,0],[0,2*F1,0,-1]])
    check('(12.21) is an isometry of g_c and an involution',all(Z(e) for e in J.T*gc*J-gc) and all(Z(e) for e in J*J-sp.eye(4)))
    lc=sp.Matrix([(rh**2+z)/(1+z),0,0,w*r*(2+c*r)/j])/S+D/(2*S)*sp.Matrix([0,1,0,0])
    check('it maps d_rho to (2 rho_c^2/D) l^c, where l^c is null and tends to K/B',all(Z(e) for e in J*sp.Matrix([0,1,0,0])-2*S/D*lc) and Z((lc.T*gc*lc)[0]) and all(Z(at(e)) for e in B*lc-K))

def local():
    # g=(1-pq)^(-2)(-(Q/s)w^2+2 w dq+s dp^2/P+(P/s)ch^2), w=dt-p^2 ds, ch=dt+q^2 ds, s=p^2+q^2; coordinates (t,q=q0+tau,p,s).
    # P(p), Q(q) are first arbitrary functions; the polynomials are inserted at the end
    T=tt,qq,pp,ss=sp.symbols('t tau p s',real=True); q0=sp.symbols('q0',positive=True); m,n,ep,k,L,mu,y=sp.symbols('m n epsilon k Lambda mu y',real=True)
    yq=q0+qq; s_=pp**2+yq**2; P=sp.Function('P')(pp); Q=[sp.Symbol(f'Q{i}') for i in range(3)]; Qt=Q[0]+qq*Q[1]+qq**2*Q[2]/2
    Qf=lambda t_: k-2*m*t_+ep*t_**2-2*n*t_**3-(k+L/3)*t_**4; Pf=k+2*n*pp-ep*pp**2+2*m*pp**3-(k+L/3)*pp**4
    poly=lambda e: e.subs({Q[i]:sp.diff(Qf(q0),q0,i) for i in range(3)}).subs(P,Pf).doit()
    w_=sp.Matrix([1,0,0,-pp**2]); c_=sp.Matrix([1,0,0,yq**2]); O2=1/(1-pp*yq)**2
    g=(O2*(-Qt/s_*w_*w_.T+w_*dr.T+dr*w_.T+s_/P*dx*dx.T+P/s_*c_*c_.T)).applyfunc(sp.factor); rie=Riemann(g,T); g0=g.subs(qq,0).applyfunc(R)
    com={}
    def rm(a,b_,c0,d_):          # stored up to the symmetries of the curvature tensor
        if a==b_ or c0==d_: return sp.Integer(0)
        sg=(-1)**((a>b_)+(c0>d_)); u_,v_=sorted([(min(a,b_),max(a,b_)),(min(c0,d_),max(c0,d_))])
        if (u_,v_) not in com: com[u_,v_]=rie(*u_,*v_)
        return sg*com[u_,v_]
    ric=lambda a,b_: R(sp.together(sum(rie.Gi[e,f]*rm(e,a,f,b_) for e in range(4) for f in range(4) if rie.Gi[e,f]!=0)))
    check('Ric=Lambda g for all values of the parameters (q0 is arbitrary here)',all(Z(poly(ric(a,b_)-L*g0[a,b_])) for a in range(4) for b_ in range(a,4)))
    al=[g0[1,i] for i in range(4)]; a_=(q0+I*pp)/(1-pp*q0); two=R(sp.together(-(m+I*n)/a_**3-(m-I*n)/a_.subs(I,-I)**3))
    check('R(d_q,X,d_q,Y)=-(Lambda/3-2Re Psi_2)g(d_q,X)g(d_q,Y), Psi_2=-(m+in)((1-pq)/(q+ip))^3: d_q is a repeated principal null direction',all(Z(poly(rm(1,a,1,b_)+(L/3-two)*al[a]*al[b_])) for a in range(4) for b_ in range(a,4)))
    print(f'       {time.time()-t0:.1f}s')
    # Q has the double zero q0 and m+in=mu(1-i q0^2)^3
    c3=sp.expand((1-I*q0**2)**3); mn={m:mu*sp.re(c3),n:mu*sp.im(c3)}; sol=sp.solve([Qf(q0).subs(mn),sp.diff(Qf(q0),q0).subs(mn)],[k,ep],dict=True)[0]
    py=-q0*(y+q0**2)/(1-q0**2*y); f4=1+q0**4; R0=-L/3+mu*f4**3/q0**3; pol=R0-(L+R0)*y**2-L/3*y**4; PH=R(Pf.subs(mn).subs(sol).subs(pp,py))
    H={Q[0]:0,Q[1]:0}; on=lambda e: R(sp.together(e.subs(H).subs(P,sp.Symbol('PP')).subs(pp,py).subs(sp.Symbol('PP'),PH)))
    check('(q0+ip)/(1-p q0)=q0(1-i q0^2)(1-iy)/(1+q0^4) for p=-q0(y+q0^2)/(1-q0^2 y)',Z((q0+I*py)/(1-py*q0)-q0*(1-I*q0**2)/f4*(1-I*y)))
    K=[q0**2,0,0,-1]; gK=[R(sum(K[e]*g0[e,b_] for e in range(4)).subs(H)) for b_ in range(4)]
    check('on q=q0 K=q0^2 d_t-d_s is null and orthogonal to the hypersurface',all(Z(gK[b_]) for b_ in (0,2,3)))
    yp=1/sp.diff(py,y); chi=lambda a,b_: on(g0[a,b_])          # gamma on (d_t,d_s) is a multiple of dchi^2
    check('gamma=(1+y^2)dy^2/pol+q0^2/(1+q0^4)^2 pol/(1+y^2) dchi^2, chi=t+q0^2 s, pol=R0-(Lambda+R0)y^2-Lambda y^4/3, R0=-Lambda/3+mu(1+q0^4)^3/q0^3',
          Z(on(g0[2,2])/yp**2-(1+y**2)/pol) and all(Z(chi(a,b_)-u*q0**2/f4**2*pol/(1+y**2)) for a,b_,u in ((0,0,1),(0,3,q0**2),(3,3,q0**4))) and Z(on(g0[0,2])) and Z(on(g0[2,3])))
    nK=lambda i,b_: R(sum(rie.lo(b_,i,e)*K[e] for e in range(4)).subs(H)); h_=[R(-2*nK(i,1)/gK[1]) for i in range(4)]; hK=[on(e) for e in h_]
    check('nabla_X K=-h(X)K/2 for X tangent to q=q0',all(Z(nK(i,b_)+h_[i]*gK[b_]/2) for i in (0,2,3) for b_ in range(4)))
    check('h=-dlog(1+y^2)-2q0/(1+q0^4) pol/(1+y^2)^2 dchi',Z(hK[2]/yp+2*y/(1+y**2)) and Z(hK[0]+2*q0/f4*pol/(1+y**2)**2) and Z(hK[3]-q0**2*hK[0]))
    LL=sp.symbols('ell',positive=True); val={L:lam/LL**2,mu:M*q0**3/(LL**2*f4**3)}; u=LL**2*j*f4/(w*q0)                  # dchi=u dphi, y=w x
    vx=lambda e: R(sp.together(e.subs(val).subs(y,w*x)))
    check('Lambda=lambda/ell^2, mu=M q0^3/(ell^2(1+q0^4)^3), y=wx, dchi=ell^2 j(1+q0^4)/(w q0) dphi: these are the data (0.1), gamma=ell^2(B dx^2/p0+j^2 p0 dphi^2/B), h=-dlog B-2wj p0/B^2 dphi',
          Z(vx((1+y**2)/pol)*z-LL**2*B/p0) and Z(vx(q0**2/f4**2*pol/(1+y**2))*u**2-LL**2*j**2*p0/B) and Z(vx(2*q0/f4*pol/(1+y**2)**2)*u-2*w*j*p0/B**2))
    print(f'       {time.time()-t0:.1f}s')
    # complex expansion e of the multiple l of d_q with g(l,K)=1 on H
    idx=[0,2,3]; b3=sp.Matrix(3,3,lambda i,b_: R(rie.lo(idx[b_],idx[i],1).subs(H))); ga3=sp.Matrix(3,3,lambda i,b_:R(g0[idx[i],idx[b_]].subs(H))); rz,iz2,sh=screen([g0[1,i] for i in idx],ga3,b3)
    sq=R((rz**2+iz2)/gK[1]**2)
    check('d_q is free of shear, and |e|^2=(1+p^4)(1-p q0)^2/(p^2+q0^2)^3',all(Z(e) for e in sh) and Z(sq-(1+pp**4)*(1-pp*q0)**2/(pp**2+q0**2)**3))
    F_=(1+pp**4)/(1-pp*q0)**4
    check('|e|^2(1+y^2)^3=(1+q0^4)^3/q0^6 F(p), F=(1+p^4)/(1-p q0)^4, F\'=4(p^3+q0)/(1-p q0)^5: not constant (for g_c it is constant)',Z(on(sq)*(1+y**2)**3-F_.subs(pp,py)*f4**3/q0**6) and Z(sp.diff(F_,pp)-4*(pp**3+q0)/(1-pp*q0)**5))
    # the axes: at a zero p_i of P the field X_i=p_i^2 d_t+d_s vanishes; its rotation speed there is |P'(p_i)|/2
    X1=[pp**2,0,0,1]; v1=[R(sum(X1[e]*g0[e,b_] for e in range(4))) for b_ in range(4)]
    check('at a zero p1 of P the Killing field p1^2 d_t+d_s vanishes',all(Z(v1[b_].subs(P,0)) for b_ in (0,1,3)) and v1[2]==0)
    # difference of the two axis fields, normalised to period 2 pi, modulo K and exactly: X_i/(P'(p_i)/2), dchi(X_i)=p_i^2+q0^2
    p1,p2=py.subs(y,w),py.subs(y,-w); dP=lambda t_: R(sp.diff(Pf.subs(mn).subs(sol).subs(val),pp).subs(pp,t_)); X=[sp.Matrix([t_**2,1])*2/dP(t_)*sg for t_,sg in ((p1,1),(p2,-1))]; d=(X[0]-X[1]).applyfunc(R)
    check('P vanishes at y=w and y=-w; the difference of the two axis fields with period 2 pi is a multiple of K',Z(R(PH.subs(val).subs(y,w))) and Z(R(PH.subs(val).subs(y,-w))) and Z(d[0]+q0**2*d[1]))
    check('both are d/dphi modulo K: dchi=j(1+q0^4)/(w q0) up to a common sign (ell=1)',all(Z((V[0]+q0**2*V[1]).subs(LL,1)+sg*(j*f4/(w*q0))) for V in X for sg in [1 if Z((X[0][0]+q0**2*X[0][1]).subs(LL,1)+j*f4/(w*q0)) else -1]))
    check('the coefficient of K is 4(3+z)/(q0(3-z)(1+z)) for ell=1, up to the sign, so it is not zero',Z(d[1].subs(LL,1)**2-(4*(3+z)/(q0*(3-z)*(1+z)))**2))
def accel():
    # the metric of local(), affine parameter tau along l=(1-pq)^2 d_q, which has g(l,d_t)=1: q=(q1+tau f)/(1+p tau f), f=1-p q1, 1-pq=f/(1+p tau f)
    T=tt,ta,pp,ss=sp.symbols('t tau p s',real=True); m,n,ep,k,L,q1=sp.symbols('m n epsilon k Lambda q1',real=True); f0=1-pp*q1; den=1+pp*ta*f0; qt=(q1+ta*f0)/den
    check('dq/dtau=(1-pq)^2',Z(sp.diff(qt,ta)-(1-pp*qt)**2) and Z(1-pp*qt-f0/den))
    P=k+2*n*pp-ep*pp**2+2*m*pp**3-(k+L/3)*pp**4; Qn=sum(co*(q1+ta*f0)**i*den**(4-i) for i,co in enumerate((k,-2*m,ep,-2*n,-(k+L/3)))); s_=pp**2*den**2+(q1+ta*f0)**2      # Q den^4, (p^2+q^2)den^2
    dq=sp.Matrix([0,sp.diff(qt,ta),sp.diff(qt,pp),0]); w_=sp.Matrix([1,0,0,-pp**2]); c_=sp.Matrix([den**2,0,0,(q1+ta*f0)**2])
    g=(den**2/f0**2*(-Qn/(s_*den**2)*w_*w_.T+w_*dq.T+dq*w_.T+s_/(P*den**2)*dx*dx.T+P/(s_*den**2)*c_*c_.T)).applyfunc(R); good={}
    for s in (1,-1):
        for s2 in (1,-1):
            a=(q1+s*I*pp)/f0; rec,al,g0,b,idx=reconstruct(g,T,1,-(m+s2*I*n)/a**3,(1+s*I*pp**2)/a,L,ta); good[s,s2]=agrees(rec,g,idx)
    check('(12.19) for the accelerating metrics (all k, epsilon, m, n, Lambda, q1) with e=(1+ip^2)/R, Psi_2=-(m+in)/R^3, R=(q+ip)/(1-pq), or both complex conjugate, and not with only one conjugate',good[1,1] and good[-1,-1] and not good[1,-1] and not good[-1,1])
    re_,im2,sh=screen(al,g0,b); ez=sp.expand((1+I*pp**2)*(q1-I*pp)); check('the metric has this complex expansion (real part, square of the imaginary part), and l is free of shear',Z(re_-sp.re(ez)*f0/(q1**2+pp**2)) and Z(im2-(sp.im(ez)*f0/(q1**2+pp**2))**2) and all(Z(x_) for x_ in sh))
    a=1-I*w*x; u=sp.symbols('u',real=True); check('so e^3/Psi_2=-(1+ip^2)^3/(m+in); its phase is not constant, since (1+iu)^3/(m+in) times the conjugate of its u-derivative is not real; for g_c e^3/Psi_2=-c^3/M is real',Z((c/a)**3/(-M/a**3)+c**3/M) and not Z(sp.im(sp.expand((1+I*u)**3*sp.conjugate(sp.diff((1+I*u)**3,u))))))
{'closed':closed,'data':data,'local':local,'accel':accel}[sys.argv[1]]()
print(('ALL TRUE' if ok else 'SOME FALSE')+f'  {time.time()-t0:.1f}s'); sys.exit(0 if ok else 1)
