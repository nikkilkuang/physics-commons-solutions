# (written by an AI reviewer of Part II)
# Test of Lemma 11.2 with two boundary spheres: M = R^3 minus two balls (centres (0,c_i), radii a_i on the axis), g = psi^4 delta,
# psi NOT harmonic. rhobar = parallel-slit map of the exterior of the two (doubled) circles.
import numpy as np
C=[1.7,-1.2]; A=[1.0,0.7]; K=40
def basis(Z):   # Z=rho+i z ; returns list of holomorphic functions whose real part is odd in rho
    out=[];d=[]
    for ci,ai in zip(C,A):
        zz=(Z-1j*ci)/ai
        for k in range(1,K+1):
            fac=1.0 if k%2==1 else 1j
            out.append(fac*zz**(-k)); d.append(fac*(-k)*zz**(-k-1)/ai)
    return np.array(out),np.array(d)
# Neumann for Re Zbar on circles: d/dn Re(Zbar)=Re(Zbar' * n)
th=(np.arange(400)+0.5)/400*2*np.pi
rows=[];rhs=[]
for ci,ai in zip(C,A):
    n=np.exp(1j*th); Z=1j*ci+ai*n
    b,db=basis(Z); rows.append((db*n).real.T); rhs.append(-(n).real)
sol,res,rk,sv=np.linalg.lstsq(np.vstack(rows),np.concatenate(rhs),rcond=1e-15)
print("Neumann residual",np.abs(np.vstack(rows)@sol-np.concatenate(rhs)).max())
def Zb(Z):
    sh=Z.shape; b,db=basis(Z.ravel()); return (Z.ravel()+sol@b).reshape(sh),(1+sol@db).reshape(sh)
# psi: Brill-Lindquist part + smooth non harmonic bump
m1,m2=0.6,1.1; w=1.3
def psi_all(rho,z):
    r1=np.hypot(rho,z-C[0]); r2=np.hypot(rho,z-C[1])
    h=1+m1/(2*r1)+m2/(2*r2)
    hr=-m1*rho/(2*r1**3)-m2*rho/(2*r2**3); hz=-m1*(z-C[0])/(2*r1**3)-m2*(z-C[1])/(2*r2**3)
    q=rho**2+(z-0.4)**2; B=0.35*np.exp(-q/w**2)
    Br=B*(-2*rho/w**2); Bz=B*(-2*(z-0.4)/w**2); lapB=B*(4*q/w**4-6/w**2)
    return h+B,hr+Br,hz+Bz,lapB
def integrand(rho,z):
    Z=rho+1j*z; zb,dz=Zb(Z); rb=zb.real; rbr=dz.real; rbz=-dz.imag   # d rhobar/dz = Re(i Z')=-Im Z'
    p,pr,pz,lap=psi_all(rho,z)
    bulk=-8*(rb/rho)*lap/p*2*np.pi*rho
    Ur=rbr/rb-1/rho-2*pr/p; Uz=rbz/rb-2*pz/p
    return bulk, 2*2*np.pi*rb*(Ur**2+Uz**2)
def gl(a,b,n): x,w_=np.polynomial.legendre.leggauss(n); return a+(b-a)*(x+1)/2, w_*(b-a)/2
zm=0.5*((C[0]-A[0])+(C[1]+A[1])); print("mid line",zm, "gap",(C[0]-A[0])-(C[1]+A[1]))
tot=np.zeros(2)
for ci,ai,sgn in ((C[0],A[0],+1),(C[1],A[1],-1)):
    D=abs(ci-zm)
    # angle phi from the rho-axis; direction away from mid line: phi in(0,pi/2): infinite; towards: r_max=D/sin|phi|
    for part in ("inf","fin"):
        # near the axis phi->pi/2; use several angular panels
        edges=np.linspace(0,np.pi/2,9)
        if part=="fin": edges=np.concatenate([[0],np.pi/2*2.0**(-np.arange(14,0,-1)),np.linspace(np.pi/4,np.pi/2,5)[1:]])
        for e0,e1 in zip(edges[:-1],edges[1:]):
            ph,wp=gl(e0,e1,14)
            for pi_,wi in zip(ph,wp):
                if part=="inf":
                    x,wx=[],[]
                    for u0,u1 in zip(np.linspace(0,1,9)[:-1],np.linspace(0,1,9)[1:]):
                        a_,b_=gl(u0,u1,14); x.append(a_);wx.append(b_)
                    x=np.concatenate(x);wx=np.concatenate(wx); r=ai/(1-x*(1-1e-13)); jac=ai/(1-x)**2; s=sgn
                else:
                    rm=D/np.sin(pi_); L=np.log(rm/ai); x,wx=gl(0,1,60); r=ai*np.exp(L*x); jac=r*L; s=-sgn
                rho=r*np.cos(pi_); z=ci+s*r*np.sin(pi_)
                b1,b2=integrand(rho,z)
                tot+=wi*np.array([np.sum(wx*jac*r*b1),np.sum(wx*jac*r*b2)])
bd=0; crit=[]
for ci,ai in zip(C,A):
    ph=[];wp=[]
    for e0,e1 in zip(np.linspace(-np.pi/2,np.pi/2,9)[:-1],np.linspace(-np.pi/2,np.pi/2,9)[1:]):
        a_,b_=gl(e0,e1,20); ph.append(a_);wp.append(b_)
    ph=np.concatenate(ph);wp=np.concatenate(wp)
    rho=ai*np.cos(ph);z=ci+ai*np.sin(ph); zb,_=Zb(rho+1j*z); p,pr,pz,_l=psi_all(rho,z)
    dn=pr*np.cos(ph)+pz*np.sin(ph)
    bd+=-2*np.sum(wp*(zb.real/rho)*(2/ai+4*dn/p)*2*np.pi*rho*ai)
    fine=np.linspace(-np.pi/2,np.pi/2,200001); zz,_=Zb(ai*np.exp(1j*fine)+1j*ci); crit.append(zz.real.max())
m=m1+m2
twoP=4*np.pi**2*sum(crit)
lhs=16*np.pi*m; rhs=tot.sum()+bd+twoP
print("bulk R term, 2|dU|^2 term, boundary, 2P:",tot,bd,twoP,"  rhobar(y_j)",crit)
print("16 pi m =",lhs," RHS =",rhs," rel.diff",(rhs-lhs)/lhs,"   without 2P rel.diff",(rhs-twoP-lhs)/lhs)
