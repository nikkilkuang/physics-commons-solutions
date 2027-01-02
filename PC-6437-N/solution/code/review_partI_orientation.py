# written by reviewer R20; copied unchanged except for this line (Part I, Section I.6)
# Sigma-integrand of I.(4.4)/(4.5) for BOTH orientations s=+1,-1 of the ambient space.
# beta = alpha - u (kappa^M - kappa^B), everything built from orientation-dependent cross product cr_s = s*cross
# except kappa^M-kappa^B, which is computed from the orientation-free jump  J_t X = X^n S(t) - S(t,X^T) nu.
import numpy as np
rng=np.random.default_rng(1)
err={1:0.,-1:0.}; flip=0.; alpha_dep=0.; lin=0.
for _ in range(3000):
    Q,_r=np.linalg.qr(rng.normal(size=(3,3))); nu,t1,t2=Q[:,0],Q[:,1],Q[:,2]
    a,b=rng.normal(size=2); S=a*(np.outer(t1,t1)-np.outer(t2,t2))+b*(np.outer(t1,t2)+np.outer(t2,t1))
    u=rng.uniform(.1,2); gu=rng.normal(size=3); om=gu@nu; guT=gu-om*nu
    Xa,Xb,gr=rng.normal(size=(3,3)); grT=gr-(gr@nu)*nu
    J=lambda t,X:(X@nu)*(S@t)-((S@t)@X)*nu
    dk=lambda t:.5*(J(t,Xa)@Xb-J(t,Xb)@Xa)
    vals={}; al={}
    for s in (1,-1):
        cr=lambda x,y:s*np.cross(x,y)
        Z=cr(Xa,Xb); al[s]=cr(gu,Z)
        beta=lambda t:al[s]@t-u*dk(t)
        # orientation of Sigma: (-nu,e1,e2) positive for orientation s
        e1,e2=t1,t2
        if s*np.linalg.det(np.column_stack([-nu,e1,e2]))<0: e1,e2=e2,e1
        lhs=beta(e1)*(gr@e2)-beta(e2)*(gr@e1)
        Zn=Z@nu; ZT=Z-Zn*nu
        X=u*S@ZT-om*ZT+Zn*guT
        err[s]=max(err[s],abs(lhs+X@grT)); vals[s]=lhs
    flip=max(flip,abs(vals[1]+vals[-1])); alpha_dep=max(alpha_dep,np.abs(al[1]-al[-1]).max())
print("max |beta^drho + <X(Z_s),grad rho>| for s=+1,-1:",err)
print("integrand changes sign with orientation, defect:",flip)
print("alpha independent of orientation, defect:",alpha_dep)
