"""Exact (KKR / multiple scattering) resonances of four hard spheres, one irrep of T_d at a time.
psi = sum_i sum_lm b^i_lm h_l(k r_i) Y_lm ;  Dirichlet:  b^i = - t sum_{j!=i} G^{ij} b^j ,  t_l=j_l(k)/h_l(k).
Directed-pair form: beta^{(i->i')} = b^i expressed in the frame with z along c_i'-c_i.  With frames R_{g(01)}=O_g R_01 an
equivariant state is beta^{g(01)} = D(g) beta^{01}, and  beta = T beta  with
   T = -[ D(g1) (-1)^{l+m}  +  2 P D(g2) U(Q2) ] j_l'(k) E^m_{l'l}(kd) / h_l(k)      (scaled by surface values h_l b_l)
g1=(0 1), g2: 0->2,1->0 (3-cycle), Q2=R^-1 O_g2 R, P: projection on D(sigma) x (y->-y) = 1, sigma=(2 3).
E^m: coaxial translation h_l(kr)Y_lm(r) = sum_l' E^m_{l'l} j_l'(kr')Y_l'm(r'), r=r'+d z; j_l'(k)E^m_{l'l} is computed by projection on the target
sphere (Gauss-Legendre), see class Exact. (Recursions in l and m, used at first, are unstable above k~150 and were removed.)"""
import numpy as np, scipy.linalg as sla
from numba import njit, prange
import tetra
from zeros import solve_reduced

def sph_h_all(L,z):
    """h_l^(1)(z), l=0..L, upward recurrence (stable)"""
    h=np.empty(L+1,complex); h[0]=-1j*np.exp(1j*z)/z
    if L>0: h[1]=-np.exp(1j*z)*(z+1j)/z**2
    for l in range(1,L): h[l+1]=(2*l+1)/z*h[l]-h[l-1]
    return h
def sph_j_all(L,z):
    """j_l(z), l=0..L, downward (Miller) recurrence"""
    N=int(max(L,abs(z)))+60+int(3*abs(z)**(1/3.)*4); j=np.zeros(N+2,complex); j[N]=1e-280; 
    f1=0j; f0=1e-280+0j; out=np.zeros(L+1,complex)
    for l in range(N,-1,-1):
        fm=(2*l+3)/z*f0-f1 if l<N else f0
        if l<N: f1,f0=f0,fm
        if abs(f0)>1e250: f0*=1e-250; f1*=1e-250; out*=1e-250
        if l<=L: out[l]=f0
    s0=np.sin(z)/z; s1=np.sin(z)/z**2-np.cos(z)/z
    return out*(s0/out[0] if abs(s0)>=abs(s1) else s1/out[1])

@njit(cache=True)
def wigner_d(beta,L,M):
    """d^l_{m'm}(beta), l=0..L, |m'|,|m|<=M  -> array (L+1,2M+1,2M+1) (stable upward recursion in l)"""
    d=np.zeros((L+1,2*M+1,2*M+1)); cb=np.cos(beta); c2=np.log(np.cos(beta/2)); s2=np.log(np.sin(beta/2))
    lf=np.zeros(4*M+4)
    for i in range(1,len(lf)): lf[i]=lf[i-1]+np.log(i)
    for mp in range(-M,M+1):
        for m in range(-M,M+1):
            l0=max(abs(mp),abs(m))
            if l0>L: continue
            # closed form at l=l0
            if abs(mp)>=abs(m):
                if mp>=0: e=(l0+m,l0-m); sg=1.0 if (l0-m)%2==0 else -1.0      # d^l_{l,m}= sqrt(C) cos^{l+m} (-sin)^{l-m}
                else: e=(l0-m,l0+m); sg=1.0                                    # d^l_{-l,m}= sqrt(C) cos^{l-m} sin^{l+m}
                q=m
            else:
                if m>=0: e=(l0+mp,l0-mp); sg=1.0                               # d^l_{m',l}= sqrt(C) cos^{l+m'} sin^{l-m'}
                else: e=(l0-mp,l0+mp); sg=1.0 if (l0+mp)%2==0 else -1.0        # d^l_{m',-l}= sqrt(C) cos^{l-m'} (-sin)^{l+m'}
                q=mp
            v=sg*np.exp(0.5*(lf[2*l0]-lf[l0+q]-lf[l0-q])+e[0]*c2+e[1]*s2)
            d[l0,mp+M,m+M]=v; pm=0.0; cu=v
            for l in range(l0,L):
                if l==0: nx=cb*cu
                else:
                    nx=((2*l+1)*(l*(l+1.0)*cb-mp*m)*cu-(l+1.0)*np.sqrt((l*l-mp*mp)*1.0*(l*l-m*m))*pm)/(l*np.sqrt(((l+1.0)**2-mp*mp)*((l+1.0)**2-m*m)))
                pm=cu; cu=nx; d[l+1,mp+M,m+M]=nx
    return d

@njit(cache=True)
def legendre(m,L,x,sx):
    """normalised associated Legendre functions (int P^2 dx = 1, without (-1)^m), l=0..L (0 for l<m); rows l, columns x"""
    P=np.zeros((L+1,len(x))); ls=0.5*np.log((2*m+1)/2.0)
    for i in range(1,m+1): ls+=0.5*np.log((2*i-1.0)/(2.0*i))
    for q in range(len(x)):
        e=ls+(m*np.log(sx[q]) if m>0 else 0.0)
        if e<-450.0: continue                       # below 1e-195: negligible, avoids subnormal numbers
        p0=np.exp(e); P[m,q]=p0
        if L>m:
            p1=np.sqrt(2*m+3.0)*x[q]*p0; P[m+1,q]=p1
            for l in range(m+2,L+1):
                p2=np.sqrt((4.0*l*l-1)/(l*l-m*m))*(x[q]*p1-np.sqrt(((l-1.0)**2-m*m)/(4*(l-1.0)**2-1))*p0); P[l,q]=p2; p0=p1; p1=p2
    return P

class Exact:
    """The translation is applied as  j_l'(k) E^m_{l'l} = sum_q w_q P_l'm(x_q) P_lm(c_q) h_l(k r_q)  (projection of the wave of the source
    sphere on the surface of the target sphere, Gauss-Legendre in cos(theta')); no recursion in l,m of the coefficients is needed."""
    def __init__(self,d,irr,L,M,single=False):
        self.d,self.irr,self.L,self.M=d,irr,L,M
        C=tetra.centers(d); z=(C[1]-C[0])/d; y=(C[2]-C[3])/np.linalg.norm(C[2]-C[3]); x=np.cross(y,z); R=self.R=np.stack([x,y,z],1)
        D=tetra.IRREPS[irr]; sg=D[tetra.PIDX[(0,1,3,2)]]; w,V=np.linalg.eigh(sg); self.eta=np.round(w).astype(int); self.V=V
        g1=(1,0,2,3); g2=[p for p in tetra.PERMS if p[0]==2 and p[1]==0 and tetra.sgn(p)==1][0]
        self.D1=V.T@D[tetra.PIDX[g1]]@V; self.D2=V.T@D[tetra.PIDX[g2]]@V
        Q1=R.T@tetra.OMAT[tetra.PIDX[g1]]@R; assert np.allclose(Q1,np.diag([1,1,-1]))
        Q=R.T@tetra.OMAT[tetra.PIDX[g2]]@R; assert abs(np.linalg.det(Q)-1)<1e-12
        be=np.arccos(Q[2,2]); a=np.arctan2(Q[1,2],Q[0,2]); b=np.arctan2(Q[2,1],-Q[2,0]); self.abg=(a,be,b)
        dm=wigner_d(be,L,M); m=np.arange(M+1); s=(-1.0)**m
        dpp=dm[:,M:,M:]; dpm=dm[:,M:,M::-1]                        # d_{m'm}, d_{m',-m}
        cp=np.cos(m[:,None]*a+m[None]*b); cm=np.cos(m[:,None]*a-m[None]*b); sp=np.sin(m[:,None]*a+m[None]*b); sm=np.sin(m[:,None]*a-m[None]*b)
        ss=s[:,None]*s[None]; sl=s[:,None]*np.ones((1,M+1))
        # real harmonics  C_m=(Y_{-m}+(-1)^m Y_m)/sqrt2 ~ cos(m phi), S_m=i(Y_{-m}-(-1)^m Y_m)/sqrt2 ~ sin(m phi), C_0=Y_0
        CC=ss*cp*dpp+sl*cm*dpm; SS=ss*cp*dpp-sl*cm*dpm; SC=ss*sp*dpp+sl*sm*dpm; CS=-ss*sp*dpp+sl*sm*dpm
        CC[:,0,:]/=np.sqrt(2); CC[:,:,0]/=np.sqrt(2); CS[:,0,:]/=np.sqrt(2); SC[:,:,0]/=np.sqrt(2)
        SS[:,0,:]=0; SS[:,:,0]=0; SC[:,0,:]=0; CS[:,:,0]=0
        self.rot={(1,1):CC,(-1,-1):SS,(-1,1):SC,(1,-1):CS}
        self.dim=len(self.eta)
        l=np.arange(L+1); self.par=(-1.0)**(l[None]+m[:,None])      # (m,l)
        self.mask=np.stack([(l[None]>=m[:,None])&((m[:,None]>0)|(e>0)) for e in self.eta])      # admissible (v,m,l); sin-type has no m=0
        self.free=[(v,mm,ll) for v in range(self.dim) for mm in range(0 if self.eta[v]>0 else 1,M+1) for ll in range(mm,L+1)]
        self.n=len(self.free)
        x,w=np.polynomial.legendre.leggauss(L+16); r=np.sqrt(1+d*d+2*d*x); c=(x+d)/r; self.rq=r; self.wq=w; ty=np.float32 if single else np.float64
        self.PA=np.empty((M+1,L+1,len(x)),ty); self.PB=np.empty((M+1,len(x),L+1),ty)
        for mm in range(M+1): self.PA[mm]=legendre(mm,L,x,np.sqrt(1-x*x))*w; self.PB[mm]=legendre(mm,L,c,np.sqrt(1-x*x)/r).T
    def setk(self,k):
        L=self.L; self.k=k; self.hl=sph_h_all(L,k); z=k*self.rq; H=np.empty((len(z),L+1),complex)
        H[:,0]=-1j*np.exp(1j*z)/z; H[:,1]=-np.exp(1j*z)*(z+1j)/z**2
        for l in range(1,L): H[:,l+1]=(2*l+1)/z*H[:,l]-H[:,l-1]
        self.H=H/self.hl[None]                      # h_l(k r_q)/h_l(k)
    def apply(self,X,adj=False):
        """X: (dim,M+1,L+1,r) -> T X  (or T^H X)"""
        L,M=self.L,self.M; r=X.shape[-1]; X=X*self.mask[...,None]; rl=lambda A,Z:(A@Z.view(float)).view(complex)
        Y=self.rotate(X,True) if adj else X; out=np.empty_like(X)
        for m in range(M+1):
            Z=np.ascontiguousarray(np.moveaxis(Y[:,m],0,1).reshape(L+1,-1)); B=self.PB[m]*self.H
            W=rl(self.PA[m],B@Z) if not adj else B.conj().T@rl(self.PA[m].T,Z)
            out[:,m]=np.moveaxis(W.reshape(L+1,self.dim,r),1,0)
        return out*self.mask[...,None] if adj else self.rotate(out)
    def rotate(self,Y,adj=False):
        """-( D1 (-1)^{l+m} + 2 D2 rot ) Y"""
        D1=self.D1.T if adj else self.D1; D2=self.D2.T if adj else self.D2; out=-np.einsum('uv,vmlr->umlr',D1,Y)*self.par[None,:,:,None]
        Yl=np.ascontiguousarray(np.moveaxis(Y,2,1))                                        # (v,l,m,r)
        sh=Yl.shape
        for u in range(self.dim):
            acc=0
            for v in range(self.dim):
                if abs(D2[u,v])<1e-14: continue
                R=self.rot[(self.eta[v],self.eta[u])].transpose(0,2,1) if adj else self.rot[(self.eta[u],self.eta[v])]
                Rv=np.matmul(R,Yl[v].view(float).reshape(sh[1],sh[2],2*sh[3])).view(complex)
                acc=acc+D2[u,v]*Rv
            out[u]-=2*np.moveaxis(acc,1,0)
        return out*self.mask[...,None]          # enforces the sector constraint: QR of a rank-deficient block re-creates forbidden components from rounding noise
    def random(self,r,rng):
        X=rng.normal(size=(self.dim,self.M+1,self.L+1,r))+1j*rng.normal(size=(self.dim,self.M+1,self.L+1,r))
        return X*self.mask[...,None]
    # ---- resonances near k0
    def basis(self,k0,mumin,r=40,s=6,stall=0):
        """dominant invariant subspace of T(k0) (all |mu|>mumin) by two-sided block iteration: eigenvalues mu, right basis Vr, dual left basis Ul.
        At large k rounding keeps the residual above 1e-6, and the loop then runs to its end; with stall>0 it also stops when no eigenvalue |mu|>mumin changes by more than stall*|mu| from one sweep to the next"""
        old=None; rng=np.random.default_rng(0); sh=lambda X:X.reshape(-1,X.shape[-1]); un=lambda X:X.reshape(self.dim,self.M+1,self.L+1,-1)
        self.setk(k0); V=self.random(r,rng); U=self.random(r,rng); qr=lambda X: un(sla.qr(sh(X),mode='economic',check_finite=False)[0])
        for tr in range(12):
            for i in range(s):
                V=self.apply(V); U=self.apply(U,True)
                if i%2==1: V=qr(V); U=qr(U)
            TV=self.apply(V); UH=sh(U).conj().T; W,sg,Zh=sla.svd(UH@sh(V)); kp=sg>1e-10*sg[0]
            UL=(W[:,kp].conj().T@UH)/sg[kp][:,None]; VZ=Zh[kp].conj().T; VR=sh(V)@VZ; TVR=sh(TV)@VZ
            mu,Q=np.linalg.eig(UL@TVR); a=np.abs(mu); big=np.where(a>mumin)[0]; X=VR@Q[:,big]
            res=(np.linalg.norm(TVR@Q[:,big]-X*mu[big],axis=0)/np.linalg.norm(X,axis=0)/a[big]).max() if len(big) else 0
            nt=int((a>0.35*mumin).sum())
            srt=mu[big][np.argsort(-a[big])]; still=old is not None and len(old)==len(srt) and len(srt)>0 and max(np.abs(old-x).min()/abs(x) for x in srt)<stall; old=srt
            if ((res<1e-6 or still) and nt<0.85*V.shape[-1]): break
            if nt>=0.85*V.shape[-1]:
                e=max(10,V.shape[-1]//2); V=np.concatenate([V,self.random(e,rng)],-1); U=np.concatenate([U,self.random(e,rng)],-1)
        Qi=np.linalg.inv(Q); kp=np.argsort(-a)[:max(int((a>0.5*mumin).sum()),1)]
        return mu[kp],un(VR@Q[:,kp]),Qi[kp]@UL,dict(res=res,r=V.shape[-1],nt=nt,sweeps=tr+1)
    def taylor(self,k0,Vr,Ul,lb,R,tol=1e-7):
        """Taylor matrices of exp(-i delta lb) Ul T(k0+delta) Vr from its values on the circle |delta|=R (Cauchy integral). The degree is raised until the last
        terms are below tol on the circle; at small k the evanescent partial waves depend on k in another way than exp(i k lb) and need a high degree."""
        K=Vr.shape[-1]
        for deg,nn in ((4,7),(8,12),(12,18),(18,26)):
            ph=2j*np.pi*(np.arange(nn)+0.5)/nn; F=[]
            for dl in R*np.exp(ph): self.setk(k0+dl); F.append(np.exp(-1j*dl*lb)*(Ul@self.apply(Vr).reshape(-1,K)))
            F=np.array(F); co=[(F*np.exp(-p*ph)[:,None,None]).mean(0) for p in range(deg+1)]; last=max(np.abs(co[deg]).max(),np.abs(co[deg-1]).max())       # co[p]=c_p R^p
            if last<tol: break
        f=1.0; A=[]
        for p in range(deg+1): f*=max(p,1); A.append(co[p]*f/R**p)
        return A,last,deg
    def window(self,k0,half,C,lb,r=40,s=6,store=True,info=None,mumin=None,stall=0):
        """all resonances with |Re(k-k0)|<=half, -C<=Im k<0; their number is checked with the argument principle"""
        if mumin is None: mumin=0.25*np.exp(-lb*1.05*max(C+k0.imag,0.0))   # generous: the kept eigenvectors span the first-order change of the resonant ones
        mu,Vr,Ul,inf=self.basis(k0,mumin,r,s,stall); A,last,deg=self.taylor(k0,Vr,Ul,lb,np.hypot(half,max(-k0.imag,C+k0.imag)))
        if info is not None: info.update(inf); info.update(fit=last,deg=deg)
        return solve_reduced(mu,A,k0,half,C,lb,info=info)
    def polish(self,z,lb,h=0.02,r=24,tol=3e-9,s=6,stall=0):
        """zero of det(1-T) next to z from the invariant subspace AT z (repeated until the step is < h/20): free of the errors of the wide expansion"""
        z0=z
        for rep in range(5):
            mu,Vr,Ul,inf=self.basis(z,0.25,r,s,stall); A,last,deg=self.taylor(z,Vr,Ul,lb,h,1e-9); x=0j
            for it in range(12):
                f=1.0; F=A[0].astype(complex); G=A[1].astype(complex)
                for p in range(1,len(A)): f=f*x/p; F=F+f*A[p]; G=G+(f*A[p+1] if p+1<len(A) else 0)
                e=np.exp(1j*x*lb); w,Q=np.linalg.eig(e*F); i=int(np.argmin(np.abs(w-1))); d=(np.linalg.inv(Q)[i]@(e*(G+1j*lb*F))@Q[:,i]); st=(1-w[i])/d; x+=st
                if abs(st)<1e-13: break
            z=z+x
            if abs(x)<h/20: return z,abs(z-z0),inf['res']
        raise RuntimeError("polish: no convergence from %s"%z0)
