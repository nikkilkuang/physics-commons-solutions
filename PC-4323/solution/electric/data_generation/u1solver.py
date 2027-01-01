"""Spectral solver for static AdS2 horizons (h exact, e!=0) on S^3 with ONE rotational symmetry K=p d1+q d2.
S^3 in C^2: z1=sqrt(y)e^{i phi1}, z2=sqrt(x)e^{i phi2}, y=1-x.  Left-invariant frame E3=d1+d2, W=E1-iE2=e^{-i(phi1+phi2)}[2i s d_x-(x/s)d1+(y/s)d2], s=sqrt(xy);
[E_a,E_b]=-2 eps_abc E_c.  Unknowns: frame components of gamma (6), Gam, A (3): smooth functions on S^3, expanded in z-monomial x Jacobi harmonics of level<=K, so regularity at the
axes is automatic.  Imposed: K-invariance and the reflection phi->-phi, A->-A  (all Fourier coefficients real).
Equations (C=1): Einstein-DeTurck  R_ab - D_(a xi_b) = rhs(1.9), (1.8), (1.7) with coupling xi.  Reference metric: any metric given by its coefficients."""
import numpy as np
from math import gcd
from scipy.special import roots_legendre, eval_jacobi, gammaln
eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
cs=-2*eps                                   # [E_a,E_b]=cs[a,b,c]E_c
FIELDS=['Gam','g33','gp','A3','g3W','gWW','AW']; CH={'Gam':0,'g33':0,'gp':0,'A3':0,'g3W':1,'gWW':2,'AW':1}
def jac(l,al,be,t,d):
    """d-th derivative (d/dt) of the normalised Jacobi polynomial P_l^{(al,be)}"""
    if d>l: return np.zeros_like(t)
    # norm: int (1-t)^al(1+t)^be P^2 dt = 2^{al+be+1}/(2l+al+be+1) G(l+al+1)G(l+be+1)/(G(l+al+be+1) l!)
    ln=(al+be+1)*np.log(2)-np.log(2*l+al+be+1)+gammaln(l+al+1)+gammaln(l+be+1)-gammaln(l+al+be+1)-gammaln(l+1)
    fac=np.exp(-ln/2+gammaln(l+al+be+1+d)-gammaln(l+al+be+1)-d*np.log(2)) if d else np.exp(-ln/2)
    return fac*eval_jacobi(l-d,al+d,be+d,t)
class Sector:
    def __init__(S,p,q,K,Nx=None,Nt=None):
        assert gcd(p,q)==1; S.p,S.q,S.K=p,q,K; lev=abs(p)+abs(q); J=K//lev
        S.Nx=Nx or int(1.5*K/2)+8; S.Nt=Nt or max(1,2*J+4)
        t,w=roots_legendre(S.Nx); x=(1+t)/2; th=np.pi*(np.arange(S.Nt)+.5)/S.Nt
        # slice phi1=u th, phi2=v th with q u-p v=1
        u,v=[(u,v) for u in range(-20,21) for v in range(-20,21) if q*u-p*v==1][0]
        S.x=np.repeat(x,S.Nt); S.th=np.tile(th,S.Nx); S.w=np.repeat(w/2,S.Nt)/S.Nt; S.N=len(S.x)
        S.ph1,S.ph2=u*S.th,v*S.th; S.modes={}; S.jets={}; S.val={}
        for f in FIELDS:
            c=CH[f]; L=[]
            for j in range(-2*K-3,2*K+4):
                m,n=-c+j*q,-c-j*p
                if c==0 and j<0: continue
                for l in range(0,(K-abs(m)-abs(n))//2+1): L.append((m,n,l))
            S.modes[f]=L
        # derivative tables per charge class
        S.tab={c:S.build([f for f in FIELDS if CH[f]==c][0]) for c in (0,1,2)}
        S.off={}; k=0
        for f in FIELDS: S.off[f]=(k,k+len(S.modes[f])); k+=len(S.modes[f])
        S.n=k
    def build(S,f):
        """complex arrays D[jet][point,coef], jets: value, E_a (3), E_aE_b (9), real frame a=1,2,3"""
        L=S.modes[f]; x=S.x; y=1-x; s=np.sqrt(x*y); sp=(y-x)/(2*s); t=2*x-1; N=len(L); D=np.zeros((13,S.N,N),complex)
        for i,(m,n,l) in enumerate(L):
            M,Nn=abs(m),abs(n); nrm=np.sqrt(2.0**(M+Nn+1)); pre=y**(M/2)*x**(Nn/2)*nrm
            P0,P1,P2=jac(l,M,Nn,t,0),2*jac(l,M,Nn,t,1),4*jac(l,M,Nn,t,2)
            # pre'/pre = -M/(2y)+Nn/(2x)
            r=-M/(2*y)+Nn/(2*x); rp=-M/(2*y*y)-Nn/(2*x*x)
            g=pre*P0; g1=pre*(P1+r*P0); g2=pre*(P2+2*r*P1+(r*r+rp)*P0)
            def W(m,n,g,g1,g2):   # returns charges,h,h'
                h=1j*(2*s*g1+(n*y-m*x)/s*g); 
                h1=1j*(2*s*g2+2*sp*g1+(n*y-m*x)/s*g1+(-(n+m)/s-(n*y-m*x)*sp/s**2)*g) if g2 is not None else None
                return m-1,n-1,h,h1
            def Wb(m,n,g,g1,g2):
                h=1j*(-2*s*g1+(n*y-m*x)/s*g)
                h1=1j*(-2*s*g2-2*sp*g1+(n*y-m*x)/s*g1+(-(n+m)/s-(n*y-m*x)*sp/s**2)*g) if g2 is not None else None
                return m+1,n+1,h,h1
            E=lambda m,n:np.exp(1j*(m*S.ph1+n*S.ph2))
            f0=g*E(m,n); e3=1j*(m+n)
            mw,nw,hw,hw1=W(m,n,g,g1,g2); mb,nb,hb,hb1=Wb(m,n,g,g1,g2)
            dW=hw*E(mw,nw); dB=hb*E(mb,nb)
            WW=W(mw,nw,hw,hw1,None); BW=Wb(mw,nw,hw,hw1,None); WB=W(mb,nb,hb,hb1,None); BB=Wb(mb,nb,hb,hb1,None)
            vWW=WW[2]*E(WW[0],WW[1]); vBW=BW[2]*E(BW[0],BW[1]); vWB=WB[2]*E(WB[0],WB[1]); vBB=BB[2]*E(BB[0],BB[1])   # vXY = X(Y f)
            d3W=1j*(mw+nw)*dW; d3B=1j*(mb+nb)*dB; dW3=e3*dW; dB3=e3*dB
            # E1=(W+B)/2, E2=i(W-B)/2
            h=0.5; ih=0.5j
            D[0,:,i]=f0; D[1,:,i]=h*(dW+dB); D[2,:,i]=ih*(dW-dB); D[3,:,i]=e3*f0
            X={('W','W'):vWW,('B','W'):vBW,('W','B'):vWB,('B','B'):vBB}
            D[4,:,i]=h*h*(vWW+vWB+vBW+vBB); D[5,:,i]=h*ih*(vWW-vWB+vBW-vBB)      # E1E1, E1E2
            D[6,:,i]=h*(dW3+dB3)                                                 # E1E3
            D[7,:,i]=ih*h*(vWW+vWB-vBW-vBB); D[8,:,i]=ih*ih*(vWW-vWB-vBW+vBB)    # E2E1, E2E2
            D[9,:,i]=ih*(dW3-dB3)                                                # E2E3
            D[10,:,i]=h*(d3W+d3B); D[11,:,i]=ih*(d3W-d3B); D[12,:,i]=e3*e3*f0     # E3E1,E3E2,E3E3
        return D
    # ---- real jets: order of the 10 real fields
    REAL=['Gam','g11','g12','g13','g22','g23','g33','A1','A2','A3']
    def maps(S):
        """for every real field: list of (block, real array [13,Npt,ncoef])"""
        if hasattr(S,'_m'): return S._m
        T=S.tab; re=lambda c:np.real(T[c]); im=lambda c:np.imag(T[c]); R0,R1,I1,R2,I2=re(0),re(1),im(1),re(2),im(2)
        S._m={'Gam':[('Gam',R0)],'g33':[('g33',R0)],'A3':[('A3',R0)],'g11':[('gp',R0),('gWW',.5*R2)],'g22':[('gp',R0),('gWW',-.5*R2)],'g12':[('gWW',-.5*I2)],
              'g13':[('g3W',R1)],'g23':[('g3W',-I1)],'A1':[('AW',R1)],'A2':[('AW',-I1)]}
        return S._m
    def jet(S,u):
        m=S.maps(); out=np.zeros((10,13,S.N))
        for i,f in enumerate(S.REAL):
            for b,B in m[f]: a,z=S.off[b]; out[i]+=B@u[a:z]
        return out
    def project_fields(S,vals):
        """vals: dict of real-frame component values at the nodes -> coefficients (weighted least squares = projection)"""
        T=S.tab; u=np.zeros(S.n); w=S.w
        cx={'Gam':vals['Gam'],'g33':vals['g33'],'gp':(vals['g11']+vals['g22'])/2,'A3':vals['A3'],'g3W':vals['g13']-1j*vals['g23'],'gWW':vals['g11']-vals['g22']-2j*vals['g12'],'AW':vals['A1']-1j*vals['A2']}
        for f in FIELDS:
            B=T[CH[f]][0]; A=np.vstack([(B.real.T*np.sqrt(w)).T,(B.imag.T*np.sqrt(w)).T]); 
            if CH[f]==0: A=(B.real.T*np.sqrt(w)).T; rhs=np.real(cx[f])*np.sqrt(w)
            else: rhs=np.r_[np.real(cx[f])*np.sqrt(w),np.imag(cx[f])*np.sqrt(w)]
            a,z=S.off[f]; u[a:z]=np.linalg.lstsq(A,rhs,rcond=None)[0]
        return u
def sym(j):   # jets -> gamma[a][b] arrays with 13 jets
    G=np.empty((3,3)+j.shape[1:],j.dtype); idx={(0,0):1,(0,1):2,(0,2):3,(1,1):4,(1,2):5,(2,2):6}
    for (a,b),i in idx.items(): G[a,b]=G[b,a]=j[i]
    return G
def inv3(g):
    c=np.empty_like(g)
    for i in range(3):
        for k in range(3):
            i1,i2=(i+1)%3,(i+2)%3; k1,k2=(k+1)%3,(k+2)%3; c[k,i]=g[i1,k1]*g[i2,k2]-g[i1,k2]*g[i2,k1]
    det=g[0,0]*c[0,0]+g[0,1]*c[1,0]+g[0,2]*c[2,0]; return c/det,det
def conn(j):
    G=sym(j); g=G[:,:,0]; dg=np.moveaxis(G[:,:,1:4],2,0); dd=np.moveaxis(G[:,:,4:13].reshape(3,3,3,3,-1),(2,3),(0,1))  # dg[c,a,b], dd[c,d,a,b]=E_cE_d g_ab
    gi,det=inv3(g); es=np.einsum
    cg=es('abd,dc...->abc...',cs,g)                      # c_ab^d g_dc
    low=.5*(es('abc...->cab...',dg)+es('bac...->cab...',dg)-dg+es('abc...->cab...',cg)-es('acb...->cab...',cg)-es('bca...->cab...',cg))
    up=es('cd...,dab...->cab...',gi,low)
    dcg=es('abd,edc...->eabc...',cs,dg)
    dlow=.5*(es('eabc...->ecab...',dd)+es('ebac...->ecab...',dd)-dd+es('eabc...->ecab...',dcg)-es('eacb...->ecab...',dcg)-es('ebca...->ecab...',dcg))
    dup=es('cd...,edab...->ecab...',gi,dlow)-es('cf...,efh...,hab...->ecab...',gi,dg,up)
    return g,dg,gi,det,up,dup
def residual(j,ref,xi,e=1.0,orient=-1,parts=False):
    """j: jets (10,13,N); ref=(Gbar^c_ab, E_e Gbar^c_ab). returns (10,N): E_ab(6: 11,12,13,22,23,33), E_Gam, E_A(3)"""
    es=np.einsum; g,dg,gi,det,U,dU=conn(j); F=j[0]; f=F[0]; df=F[1:4]; ddf=F[4:13].reshape(3,3,-1); A=j[7:10]; a=A[:,0]; da=np.moveaxis(A[:,1:4],1,0)  # da[a,b]=E_a A_b
    Ric=es('aabc...->bc...',dU)-es('baac...->bc...',dU)+es('aad...,dbc...->bc...',U,U)-es('abd...,dac...->bc...',U,U)-es('abd,adc...->bc...',cs,U)
    H=ddf-es('cab...,c...->ab...',U,df); lap=es('ab...,ab...->...',gi,H)
    au=es('ab...,b...->a...',gi,a); uu=es('a...,a...->...',au,a)
    B,dB=ref; X=es('ab...,cab...->c...',gi,U-B)
    dgi=-es('ac...,ecd...,db...->eab...',gi,dg,gi); dX=es('eab...,cab...->ec...',dgi,U-B)+es('ab...,ecab...->ec...',gi,dU-dB)
    nX=dX+es('cad...,d...->ac...',U,X); nXl=es('ac...,cb...->ab...',nX,g)
    rhs=H/f-es('a...,b...->ab...',df,df)/(2*f*f)+(e*e/(2*f*f))*(1+8*xi*xi*uu)*g-6*xi*xi*e*e/(f*f)*es('a...,b...->ab...',a,a)
    E=Ric-.5*(nXl+np.swapaxes(nXl,0,1))-rhs
    EG=lap+2-2*e*e/f*(1+2*xi*xi*uu)
    dA=da-np.swapaxes(da,0,1)-es('abc,c...->ab...',cs,a); cur=.5*es('cab,ab...->c...',eps,dA)
    EA=cur-orient*2*xi*e/f*np.sqrt(det)*au
    out=np.stack([E[0,0],E[0,1],E[0,2],E[1,1],E[1,2],E[2,2],EG,EA[0],EA[1],EA[2]])
    if parts: return out,X,g,uu
    return out
def refconn(S,uref):
    j=S.jet(uref); g,dg,gi,det,U,dU=conn(j); return U,dU
def project_res(S,E):
    """Galerkin projection of the residual on the same basis (tensor components as for the unknowns)"""
    m=S.maps(); r=np.zeros(S.n); T=S.tab; w=S.w
    cx={'Gam':E[6],'g33':E[5],'gp':(E[0]+E[3])/2,'A3':E[9],'g3W':E[2]-1j*E[4],'gWW':E[0]-E[3]-2j*E[1],'AW':E[7]-1j*E[8]}
    for f in FIELDS:
        a,z=S.off[f]; r[a:z]=np.real(np.conj(T[CH[f]][0]).T@(w*cx[f]))
    return r
def system(S,u,ref,xi,e=1.0,orient=-1,jac=True):
    j=S.jet(u); R=residual(j,ref,xi,e,orient); r=project_res(S,R)
    if not jac: return r,R
    h=1e-30; m=S.maps(); J=np.zeros((S.n,S.n)); T=S.tab; w=S.w
    test={f:np.conj(T[CH[f]][0]).T*w for f in FIELDS}
    jc=j.astype(complex)
    acc={}      # d(residual cx component)/d coefficient, at nodes
    dcols={f:np.zeros((10,S.N,S.off[f][1]-S.off[f][0])) for f in FIELDS}
    for i,rf in enumerate(S.REAL):
        for k in range(13):
            if 7<=i<=9 and k>3: continue
            jc[i,k]+=1j*h; dE=residual(jc,ref,xi,e,orient).imag/h; jc[i,k]=j[i,k]
            for b,B in m[rf]: dcols[b]+=dE[:,:,None]*B[k][None]
    for b in FIELDS:
        a0,z0=S.off[b]; E=dcols[b]
        cx={'Gam':E[6],'g33':E[5],'gp':(E[0]+E[3])/2,'A3':E[9],'g3W':E[2]-1j*E[4],'gWW':E[0]-E[3]-2j*E[1],'AW':E[7]-1j*E[8]}
        for f in FIELDS:
            a,z=S.off[f]; J[a:z,a0:z0]=np.real(test[f]@cx[f])
    return r,R,J
# ---- known family D(Gp,Gm,E) as node values in the real frame
def family_vals(S,Gp,Gm,e=1.0,Aamp=1.0):
    E=e*e; x=S.x; y=1-x; g2=Gp*Gm; s=np.sqrt(x*y)
    G=Gp*x**2+Gm*y**2+(4*g2/E-2*E)*x*y
    P1=Gp**3*x**3+3*E*Gp**2*x**2*y+3*Gp*(3*g2-2*E**2)*x*y**2+E**3*y**3
    P2=Gm**3*y**3+3*E*Gm**2*y**2*x+3*Gm*(3*g2-2*E**2)*y*x**2+E**3*x**3
    l11=4*y*P1/G**2; l22=4*x*P2/G**2; l12=12*x*y*(g2-E**2)*(Gp*x**2+Gm*y**2-E*x*y)/G**2; gx=G/(x*y)
    amp=Aamp*2*np.sqrt(max(g2-E**2,0))/(e*G); a1=amp*y*(2*Gp*x-E*y); a2=amp*x*(2*Gm*y-E*x)
    # frame: W=e^{-i chi}[2i s dx -(x/s)d1+(y/s)d2], chi=phi1+phi2 ; W=E1-iE2 ; E3=d1+d2
    chi=S.ph1+S.ph2; c,sn=np.cos(chi),np.sin(chi)
    # W = (c - i sn)(2 i s dx + V), V=-(x/s)d1+(y/s)d2 real -> E1=Re W = c V+2 s sn dx ; E2=-Im W = sn V - 2 s c dx
    Vx=[(2*s*sn,-c*x/s,c*y/s),(-2*s*c,-sn*x/s,sn*y/s),(0*x,1+0*x,1+0*x)]
    met=lambda a,b: gx*a[0]*b[0]+l11*a[1]*b[1]+l22*a[2]*b[2]+l12*(a[1]*b[2]+a[2]*b[1])
    return {'Gam':G,'g11':met(Vx[0],Vx[0]),'g12':met(Vx[0],Vx[1]),'g13':met(Vx[0],Vx[2]),'g22':met(Vx[1],Vx[1]),'g23':met(Vx[1],Vx[2]),'g33':met(Vx[2],Vx[2]),
            'A1':a1*Vx[0][1]+a2*Vx[0][2],'A2':a1*Vx[1][1]+a2*Vx[1][2],'A3':a1+a2}
if __name__=='__main__':
    import time
    for (p,q,K) in ((1,1,16),(3,1,20),(3,1,28)):
        t=time.time(); S=Sector(p,q,K); t1=time.time()
        for (Gp,Gm) in ((1.0,1.0),(0.8,1.25),(1.3,1.1)):
            v=family_vals(S,Gp,Gm); u=S.project_fields(v); ref=refconn(S,u)
            o=[]
            for s in (1,-1):
                r,R=system(S,u,ref,1.0,1.0,s,jac=False); o.append('%.1e'%abs(R).max())
            print('(p,q,K)',(p,q,K),'n',S.n,'N',S.N,'family',(Gp,Gm),'max pointwise residual for orientation +/-:',o)
        t2=time.time(); r,R,J=system(S,u,ref,1.0); t3=time.time(); sv=np.linalg.svd(J,compute_uv=False)
        print('   build %.1fs  jacobian %.2fs  smallest singular values'%(t1-t,t3-t2),np.array2string(sv[-6:],precision=2))
