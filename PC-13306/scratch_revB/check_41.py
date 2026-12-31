"""Section 4.1: explicit test. Omega_2^0 = non-convex smooth region resting on Omega_1^0; contact set of (z1,z2) contains 0.
Gamma: polar-type curve; V built exactly as in the text (extension of nu, mollification, cut-off to e2 on Q_{r0}); Psi_delta; check
 (i) simple curve, containment Psi_delta(Gamma) in Omega_2^0 and dist/delta; (ii) H^2 distance of constant-speed parametrisations; (iii) (H2),(H3) data."""
import numpy as np
from matplotlib.path import Path
def bump(t):
    o=np.zeros_like(t); i=np.abs(t)<1; o[i]=np.exp(1-1/(1-t[i]**2)); return o
def smoothstep(t):                       # 1 for t<=1, 0 for t>=2, C^inf
    a=np.where(t<2,np.exp(-1/np.maximum(2-t,1e-300)),0); b=np.where(t>1,np.exp(-1/np.maximum(t-1,1e-300)),0); return a/(a+b)
N=2**17; xi=np.arange(N)/N; k=np.fft.fftfreq(N,1/N)*2*np.pi
D=lambda f,n: np.fft.ifft((1j*k[:,None])**n*np.fft.fft(f,axis=0),axis=0).real
# nonconvex region: polar curve r = 1+0.35 cos(3 phi)+..., rotated so that a boundary point with horizontal tangent is at 0
ph=2*np.pi*xi; r=1+0.30*np.cos(3*ph)+0.1*np.sin(2*ph); P=np.stack([r*np.cos(ph),r*np.sin(ph)],1)
T=D(P,1); j=np.argmin(P[:,1]); P=P-P[j]                      # lowest point -> 0, Omega_2 above, tangent horizontal
def constspeed(Q):
    sp=np.linalg.norm(D(Q,1),axis=1); L=sp.mean(); 
    s=np.real(np.fft.ifft(np.where(k!=0,np.fft.fft(sp-L)/np.where(k!=0,1j*k,1),0))); s=(s-s[0])/L+xi       # s(xi) in [0,1)
    # invert by Newton on the trigonometric interpolant -> use dense linear interp of high-order: iterate
    x=xi.copy()
    from scipy.interpolate import CubicSpline
    sx=CubicSpline(np.concatenate([xi,[1.]]),np.concatenate([s,[1.]])); 
    for _ in range(6): x=x-(sx(x)-xi)/sx(x,1)
    q=CubicSpline(np.concatenate([xi,[1.]]),np.concatenate([Q,Q[:1]]),bc_type='periodic'); return q(x),L
P,L0=constspeed(P); j=np.argmin((P**2).sum(1)); P=P-P[j]
T=D(P,1); nu=np.stack([-T[:,1],T[:,0]],1)/np.linalg.norm(T,axis=1)[:,None]      # inner normal for counterclockwise orientation
area=0.5*np.sum(P[:,0]*T[:,1]-P[:,1]*T[:,0])/N; print("area",area,"(>0: positive)  normal at contact",nu[j])
near=np.where((np.abs(P[:,0])<0.5)&(np.abs(P[:,1])<0.3))[0]; fp=T[near,1]/T[near,0]
r0=0.5
while True:
    I=np.where((np.abs(P[:,0])<=2*r0)&(np.abs(P[:,1])<=2*r0))[0]
    if np.abs(T[I,1]/T[I,0]).max()<=1/16 and (T[I,0]>0).all(): break
    r0/=1.1
print("r0 =",r0)
sub=slice(None,None,64); Y=P[sub]; NU=nu[sub]
def V(X,eps=0.05):
    out=np.zeros_like(X)
    for a in range(0,len(X),4096):
        x=X[a:a+4096]; d2=((x[:,None,:]-Y[None])**2).sum(2)/eps**2; w=np.where(d2<1,np.exp(-1/np.maximum(1-d2,1e-12)),0); s=w.sum(1,keepdims=True); out[a:a+4096]=(w@NU)/np.maximum(s,1e-300)
    m=np.maximum(np.abs(X[:,0]),np.abs(X[:,1]))/r0; c=smoothstep(m)[:,None]; return c*np.array([0.,1.])+(1-c)*out
VP=V(P); VPn=(VP*nu).sum(1); print("min V.nu on Gamma =",VPn.min(),"  V=e2 on Q_r0:",np.abs(VP[(np.abs(P)<=r0).all(1)]-[0,1]).max())
phi=lambda t: bump(t); t=np.linspace(-1,1,200001)[1:-1]; ph2=np.gradient(np.gradient(phi(t),t),t); nphi2=np.sqrt(np.trapezoid(ph2**2,t)); print("||phi''||_2 =",nphi2)
poly=Path(P[::8]); H2=lambda A: np.sqrt(((A**2).sum(1)).mean()+((D(A,1)**2).sum(1)).mean()+((D(A,2)**2).sum(1)).mean())
from scipy.spatial import cKDTree
tree=cKDTree(P)
print("columns: delta b | min signed dist(Psi(Gamma),Gamma)/delta, inside? | H2(T)-dist of Psi∘z2 | H2(T)-dist constant-speed | same / (b L0^1.5 ||phi''||)")
for b in (0.5,0.1,0.02):
    for d in (1e-2,1e-3,3e-4):
        chi=smoothstep(np.maximum(np.abs(P[:,0]),np.abs(P[:,1]))/(r0/2)); Q=P+d*VP+np.stack([0*xi,b*d**1.5*phi(P[:,0]/d)*chi],1)
        dist,idx=tree.query(Q); sg=((Q-P[idx])*nu[idx]).sum(1); ins=poly.contains_points(Q[::16]).all()
        QC,L=constspeed(Q); best=min(H2(np.roll(QC,m,0)-P) for m in range(-40,41,2))
        print(f" {d:.0e} {b:<5}| {sg.min()/d:.3f} {ins} | {H2(Q-P):.4f} | {best:.4f} | {best/(b*L0**1.5*nphi2):.3f}")
