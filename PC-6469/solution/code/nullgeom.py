"""Limit Omega1 -> 1 of the AdS5 black ring problem: an infinitely long black string along a null direction of AdS5.

With R -> infinity, psi=z/R^2 (z co-rotating), y=-Y(1+a^2)/(1-a^2), R=2a/(1-a^2), (Omega1-1)R^2=w fixed, global AdS5 in ring coordinates becomes
   ds^2 = W^-2 [ -(1+2xY+Y^2-2wY^2) dt^2 + 2Y^2 dt dz + dY^2/Y^2 + dx^2/(1-x^2) + (1-x^2)(dphi+Omega2 dt)^2 ],   W=x+Y    (again AdS5: check_limit_background.py)
   infinity: W=0;  phi-axis: x=+1 (inner), x=-1 (outer);  string horizon: Y=Yh>1;  Y=0 (x>0): region far inside the ring, metric invariant under Y->lY, z->z/l^2.
The rescaling Y->lY, z->z/l^2 of AdS5 changes w, so w is a gauge parameter; physical parameters: kappa, Omega2.
Ansatz, q=(T,P,A,B,P2,F,U,W2,Q), H=1-b, y=-Y:
   W^2 ds^2 = -H T(1+Y^2) dt^2 + 2HU Y^2 dt dz + P Y^4/(1+Y^2) dz^2 + A dY^2/(Y^2 H) + B dx^2/(1-x^2) + 2F dx dy/Y + (1-x^2)P2 (dphi-H W2 dt+Y^2 Q dz)^2.
Charges per ring (e=Omega1-1 -> 0):  S e -> 2 pi w s,  J1 e^2 -> 2 pi w^2 j,  J2 e -> 2 pi w j2,  Phi e -> f = 2 pi w^2 j  (s,j,j2 per unit length in z).
Coordinates (t,z,phi,x,y); par=(w,yh,kappa,0,Omega2,c), yh=-Yh."""
from ringgeom import curv,ricci,qloc,tensors as _tensors,jax,jnp,IDX,LOGV

def dec(q): return jnp.concatenate([q[:2],jnp.exp(q[2:5]),q[5:]]) if LOGV else q      # LOGV=1: the unknowns are log A, log B, log P2 (T and P change sign or vanish)

def aux(x,y,par):
    w,yh,kap,_,O2,c=par; Y=-y; Yh=-yh; W=x+Y; Wh=x+Yh; z=W/(W+c)*(Wh+c)/Wh; b=Y/Yh*z**4; return Y,W,Wh,z,b

def refq(x,y,par):
    """reference: AdS5 plus b K K/|K|^2 (the black string at rest with respect to K), smoothed where K is spacelike; surface gravity exactly kappa; AdS5 at infinity and at Y=0"""
    w,yh,kap,_,O2,c=par; Y,W,Wh,z,b=aux(x,y,par); Yh=-yh; G=lambda Y:1+2*x*Y+Y*Y*(1-2*w); Gp=lambda Y:0.5*(G(Y)+jnp.sqrt(G(Y)**2+1.0))
    be=z**4*(2-z**4)*Y/Yh*(2-Y/Yh); n=1+Y*Y; o=jnp.ones_like(x); Ah=Gp(Yh)*(1+4*c*Yh/(Wh*(Wh+c)))**2/(4*kap**2)
    return jnp.stack([(G(Y)+be*(Gp(Y)-G(Y)))/n,b*n/Gp(Y),1+be*(Ah-1),o,o,0*o,o,-O2*o,0*o])

def metric(q,x,y,par):
    Y,W,Wh,z,b=aux(x,y,par); H=1-b; T,P,A,B,P2,F,U,W2,Q=q; n=1+Y*Y; Y2=Y*Y; X2=1-x*x
    et=jnp.array([1.,0,0,0,0]); ez=jnp.array([0,1.,0,0,0]); e2=jnp.array([-H*W2,Y2*Q,1.,0,0]); dx=jnp.array([0,0,0,1.,0]); dy=jnp.array([0,0,0,0,1.])
    return (-H*T*n*jnp.outer(et,et)+H*U*Y2*(jnp.outer(et,ez)+jnp.outer(ez,et))+P*Y2*Y2/n*jnp.outer(ez,ez)+X2*P2*jnp.outer(e2,e2)
            +A/(Y2*H)*jnp.outer(dy,dy)+B/X2*jnp.outer(dx,dx)+F/Y*(jnp.outer(dx,dy)+jnp.outer(dy,dx)))/W**2

def tensors(j,jb,x,y,par): return _tensors(j,jb,x,y,par,met=metric,dec=dec)
def scales(x,y,par):
    Y,W,Wh,z,b=aux(x,y,par); H=1-b; n=1+Y*Y; X2=1-x*x; k=W*W
    return k/(n*H),k*n/Y**4,k*Y*Y*H,k*X2,k/X2,k*Y,k/(Y*Y*H),k/(X2*H),k/(X2*Y*Y)            # (tt),(zz),(yy),(xx),(phi phi),(xy),(tz),(t phi),(z phi)
def residual(j,jb,x,y,par):
    E=tensors(j,jb,x,y,par)[1]; s=scales(x,y,par); return jnp.stack([s[i]*E[p] for i,p in enumerate(IDX)])
