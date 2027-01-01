# Lemma 2.8(iv) and Lemma 2.9 on the explicit sealed cavity; ellipsoid variant
import numpy as np
from scipy.optimize import linprog
def surf(R,PH):
    U,V=R*np.cos(PH),R*np.sin(PH)
    S=np.array([U-U**3/3+U*V**2,-V+V**3/3-V*U**2,U**2-V**2]); N=np.array([2*U,2*V,U**2+V**2-1])/(1+U**2+V**2)
    c=(1-R**2)/(1+R**2); w=(c+1/3)**2*(6-4*c+c**2)
    return S,N,w
ph=np.linspace(0,2*np.pi,2001)[:-1]
G=surf(np.sqrt(2)*np.ones_like(ph),ph)[0]            # contact curve
rng=np.random.default_rng(1)
E=rng.normal(size=(4000,3)); E/=np.linalg.norm(E,axis=1)[:,None]
rr=np.sqrt(np.linspace(0,2,301)); R,PH=np.meshgrid(rr,ph[::5],indexing='ij')
S,N,w=surf(R,PH)
hG=(E@G).max(1)
for s in (0.002,0.004,0.02,0.05,0.1):
    ex=-9
    for sg in (1,-1):
        X=(S+sg*s*w*N).reshape(3,-1)
        hX=np.array([ (E[i:i+200]@X).max(1) for i in range(0,len(E),200)]).ravel()
        ex=max(ex,(hX-hG).max())
    print('s=%g: max over directions e of (max l_e on the walls r<=sqrt2) - (max l_e on Gamma) = %.3e'%(s,ex))
# weights: positive measure on Gamma with the moments of a point mass at x, x in the cavity (r<sqrt2)
ds=np.linalg.norm(np.roll(G,-1,1)-np.roll(G,1,1),axis=0)/2
def tmax(x):   # maximise t with lambda_i>=t ds_i , sum lambda_i=1, sum lambda_i G_i = x
    n=G.shape[1]; c=np.zeros(n+1); c[-1]=-1
    A=np.vstack([np.hstack([np.ones(n),0]),np.hstack([G,np.zeros((3,1))])]); b=np.hstack([1,x])
    Aub=np.hstack([-np.eye(n),ds[:,None]]); r=linprog(c,A_ub=Aub,b_ub=np.zeros(n),A_eq=A,b_eq=b,bounds=[(0,None)]*n+[(None,None)],method='highs')
    return r.x[-1] if r.status==0 else None
G=G[:,::10]; ds=ds[::10]*10
for r0,p0,k in ((0,0,1),(0.5,.3,-1),(1.0,1.1,1),(1.2,2.0,-1),(1.38,0.7,1),(1.40,0.0,-1)):
    S1,N1,w1=surf(np.array(r0),np.array(p0)); x=S1+k*0.9*0.004*w1*N1
    print('source at r=%.2f phi=%.1f : largest uniform lower bound of the density lambda/total =%s'%(r0,p0,tmax(x)))
# ellipsoid
ph2=np.linspace(0,2*np.pi,721); q=7/3
Sb,Nb,wb=surf(np.sqrt(q)*np.ones_like(ph2),ph2)
R2=q*(1+q/3)**2
print('ellipsoid R^2 =',R2,' check',abs(Sb[0]**2+Sb[1]**2+4/3*Sb[2]**2-R2).max())
nE=np.array([Sb[0],Sb[1],4/3*Sb[2]]); nE/=np.linalg.norm(nE,axis=0)
ang=np.degrees(np.arccos((nE*Nb).sum(0)))
print('angle between the normals of the disc and of the ellipsoid along the rim: %.1f .. %.1f degrees'%(ang.min(),ang.max()))
