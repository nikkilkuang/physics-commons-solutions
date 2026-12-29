# Own example (reviewer L, round 6): half plane {x>0} with ONE HANDLE, no Sigma, no circle of the axis.
# Glue Z in dD(a1,rho1) with Z' = a2 + c rho0^2/(Z-a1) in dD(a2,rho0^2/rho1).  q = |dZ|^2 (conformal class), O-hat = torus minus a disc.
# rho_bar = Re W, W = sum_m alpha_m E_m(Z) + G(Z) - conj(G(-conj Z)); G = multipoles at a1,a2 and kappa*(log(Z-a2)-log(Z-a1)).
import numpy as np
class Handle:
    def __init__(s,a1,a2,rho0,rho1,c,Md=22):
        s.a=[a1,a2]; s.rho=[rho1,rho0**2/rho1]; s.r02=rho0**2; s.c=c/abs(c); s.Md=Md
        s.rc=max(abs(a1)+s.rho[0],abs(a2)+s.rho[1])
        assert a1.real>s.rho[0] and a2.real>s.rho[1] and abs(a1-a2)>sum(s.rho)
    def glue(s,Z,j):      # from disc j to the other one
        return s.a[1-j]+s.c*s.r02/(Z-s.a[j])
    # real basis: list of functions returning (W, W')
    def basis(s,Z,Mc,R0):
        W=[];D=[]
        for m in range(1,Mc+1):
            g=1.0 if m%2 else -1j          # Re(-i Z^m)=Im Z^m
            W.append(g*(Z/R0)**m); D.append(g*m*(Z/R0)**(m-1)/R0)
        for j in range(2):
            a=s.a[j];r=s.rho[j]
            for k in range(1,s.Md+1):
                for co in (1.0,1j):
                    t=(r/(Z-a))**k; ti=(-r/(Z+np.conj(a)))**k
                    W.append(co*t-np.conj(co)*ti); D.append(-k*co*t/(Z-a)+k*np.conj(co)*ti/(Z+np.conj(a)))
        a1,a2=s.a
        W.append(np.log(Z-a2)-np.log(Z-a1)-np.log(Z+np.conj(a2))+np.log(Z+np.conj(a1)))
        D.append(1/(Z-a2)-1/(Z-a1)-1/(Z+np.conj(a2))+1/(Z+np.conj(a1)))
        return np.array(W),np.array(D)
    def solve(s,Mc=1,R0=None,ring=None,source=None):
        """ring: array T[m-1] (2x2) maps (u,v)(R0)->(u,v)(R); source R. ring None: f=0, alpha_1=1 exactly"""
        R0=R0 or 1.0
        nc=4*s.Md
        ph=2*np.pi*(np.arange(nc)+.5)/nc
        Z1=s.a[0]+s.rho[0]*np.exp(1j*ph); Z2=s.glue(Z1,0)
        W1,D1=s.basis(Z1,Mc,R0); W2,D2=s.basis(Z2,Mc,R0)
        v1=W1.real; v2=W2.real
        f1=(D1*(Z1-s.a[0])).real; f2=(D2*(Z2-s.a[1])).real     # rho d_r h
        A=[(v1-v2).T,(f1+f2).T]; b=[np.zeros(nc),np.zeros(nc)]
        n=W1.shape[0]
        if ring is None:
            row=np.zeros((Mc,n)); row[np.arange(Mc),np.arange(Mc)]=1; rb=np.zeros(Mc); rb[0]=R0
            A.append(row); b.append(rb)
        else:
            N=8*Mc; p=2*np.pi*np.arange(N)/N; Zc=R0*np.exp(1j*p)
            Wc,Dc=s.basis(Zc,Mc,R0); hv=Wc.real; hf=(Dc*Zc).real
            row=np.zeros((Mc,n)); rb=np.zeros(Mc)
            s.U=np.zeros((Mc,n)); s.V=np.zeros((Mc,n))
            for m in range(1,Mc+1):
                tau=np.cos(m*p) if m%2 else np.sin(m*p)
                um=hv@tau*2/N; vm=hf@tau*2/N
                s.U[m-1]=um; s.V[m-1]=vm
                T=ring[m-1]
                row[m-1]=(vm-T[0]*um)/m; rb[m-1]=(2*source*T[1] if m==1 else 0)/m
            A.append(row); b.append(rb)
        A=np.vstack(A); b=np.concatenate(b)
        # single valued Re: kappa real is automatic
        x,res,rk,sv=np.linalg.lstsq(A,b,rcond=1e-15)
        s.res=np.abs(A@x-b).max(); s.x=x; s.Mc=Mc; s.R0=R0
        return x
    def W(s,Z):
        W,D=s.basis(np.asarray(Z,complex),s.Mc,s.R0)
        return np.tensordot(s.x,W,1),np.tensordot(s.x,D,1)
def newton(F,Z,h=1e-6,it=40):
    for _ in range(it):
        f=F(Z); d=(F(Z+h)-F(Z-h))/(2*h); Z=Z-f/d
    return Z,abs(F(Z))
def roots(H,rmax=1.7,n=3000,seed=1,F=None):
    F=F or (lambda Z:H.W(Z)[1])
    rng=np.random.default_rng(seed)
    Z=rng.uniform(0,rmax,n)+1j*rng.uniform(-rmax,rmax,n)
    with np.errstate(all="ignore"):
        for _ in range(25):
            f=F(Z); d=(F(Z+1e-6)-F(Z-1e-6))/2e-6; Z=Z-f/d; Z=np.where(np.isfinite(Z)&(abs(Z)<50),Z,1e3)
        e=abs(F(Z))
    out=[]
    for z,q in zip(Z,e):
        if q>1e-8 or z.real<-1e-9: continue
        if abs(z-H.a[0])<H.rho[0]-1e-9 or abs(z-H.a[1])<H.rho[1]-1e-9: continue
        if all(abs(z-t)>1e-6 for t in out): out.append(z)
    return out
if __name__=="__main__":
    for al,a2,rho0,rho1 in [(0.45,0.52-0.12j,0.21,0.105),(0.3,0.5-0.2j,0.2,0.1),(0.6,0.55+0.0j,0.22,0.11),(0.9,0.5-0.05j,0.2,0.09)]:
        H=Handle(1.0*np.exp(1j*al),a2,rho0,rho1,np.exp(2j*al))
        x=H.solve(); print("alpha",al,"residual %.1e"%H.res,"kappa %.5f"%x[-1],"enclosing radius %.4f"%H.rc,"radii",H.rho)
        for z in roots(H,n=1500): print("   critical point %.6f%+.6fi  |Z| %.5f  ratio %.4f  rho_bar %.5f"%(z.real,z.imag,abs(z),abs(z)/H.rc,H.W(z)[0].real))
