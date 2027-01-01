# Lemma 4.5 on random rotationally symmetric collars (independent check; eps->0 limit, p=4 radial solution, h arbitrary positive)
# J = int (phi_z^2 h + 2 h' phi phi_z) dz  (Gauss-Bonnet boundary terms cancel),  v_z = c h^{-1/3}, phi=cos(pi v/(2 rho0))
import numpy as np
rng=np.random.default_rng(7); worst=-9; n=2001
z=np.linspace(0,1,n)
def tr(f): return np.trapezoid(f,z)
for trial in range(400):
    amp=rng.choice([0.3,1,3,6,10]); k=rng.integers(1,9)
    L=sum(rng.normal()*amp/(j**rng.uniform(0,1.5))*np.cos(np.pi*j*z+rng.uniform(0,2*np.pi)) for j in range(1,k+1))
    h=np.exp(L); hp=np.gradient(h,z)
    vz=h**(-1/3.); c=1/tr(vz); vz*=c; v=np.concatenate([[0],np.cumsum((vz[1:]+vz[:-1])/2*np.diff(z))])
    p=np.cos(np.pi*v/2); pz=-np.pi/2*np.sin(np.pi*v/2)*vz
    J=tr(pz**2*h+2*hp*p*pz); worst=max(worst,J/(8*tr(h)))
print("max J/(8|V|/rho0^2) over 400 random collars: %.4f (lemma: <=1; sharp form 3pi^2/32=%.4f)"%(worst,3*np.pi**2/32))
# the distance function itself (v=z) for comparison: is the 4-harmonic choice needed?
w2=-9
for trial in range(400):
    amp=rng.choice([0.3,1,3,6]); k=rng.integers(1,9)
    L=sum(rng.normal()*amp/(j**rng.uniform(0,1.5))*np.cos(np.pi*j*z+rng.uniform(0,2*np.pi)) for j in range(1,k+1))
    h=np.exp(L); hp=np.gradient(h,z); p=np.cos(np.pi*z/2); pz=-np.pi/2*np.sin(np.pi*z/2)
    w2=max(w2,tr(pz**2*h+2*hp*p*pz)/(8*tr(h)))
print("same with v=z (distance): %.4f"%w2)
