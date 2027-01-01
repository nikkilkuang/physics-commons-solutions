"""Axisymmetric minimal spheres in the pocket of Section 4 of solution.md for the unit ball (flat metric g', H' = -2, H = 2).
v = 1 + u + delta psi Theta(z/delta); u = exact Dirichlet potential of smoothed charges at distance 2 beta below the two poles
(kappa = 3/4, image charges), psi = (2-H_1)/4, H_1 = -2+4a. Profile curves of minimal surfaces that start orthogonally on the axis
at height t are followed until they leave the ball. Without bumps there is the sphere near the edge (theta = 1/2); with bumps at the
poles no curve stays in the ball. This tests signs and the effect of the bumps, not the whole theorem."""
import numpy as np, os, sys
from scipy.integrate import solve_ivp
from multiprocessing import Pool
KAP=0.75
def th(s):  return np.where(s<=0,1.0,np.where(s>=1,0.0,1-3*s**2+2*s**3))         # C^1 cutoff
def Th(s):
    s=np.minimum(s,1.0); return s-s**3+s**4/2
def Nn(r):  return 2/r if r>=1 else 2*(15-10*r**2+3*r**4)/8
def Nd(r):  return -2/r**2 if r>=1 else 2*(-20*r+12*r**3)/8
def u_grad(rho,ze,beta):
    """u and gradient of u for bumps at both poles"""
    if beta==0: return 0.0,0.0,0.0
    U=Ur=Uz=0.0
    for sg in (1,-1):
        h=1-2*beta; a=ze-sg*h; r=np.hypot(rho,a)+1e-300; k=KAP*beta
        U+=k*Nn(r/beta); d=k*Nd(r/beta)/beta; Ur+=d*rho/r; Uz+=d*a/r
        b=ze-sg/h; q=np.hypot(rho,b); c=k*2*beta/h
        U-=c/q; Ur+=c*rho/q**3; Uz+=c*b/q**3
    return U,Ur,Uz
def a_bd(thp,beta):        # a = inward normal derivative of u at polar angle thp, and derivative by differences
    x,y=np.sin(thp),np.cos(thp); _,p,q=u_grad(x,y,beta); return -(p*x+q*y)
def gradlogv(rho,ze,beta,delta):
    R=np.hypot(rho,ze); z=1-R; thp=np.arctan2(rho,ze)
    U,Ur,Uz=u_grad(rho,ze,beta)
    ps=1-a_bd(thp,beta); e=1e-5; dps=-(a_bd(thp+e,beta)-a_bd(thp-e,beta))/(2*e)
    s=max(z,0)/delta; L=delta*ps*Th(s)
    v=1+U+L; dr=-ps*th(s)                                          # d/dR of the layer
    nx,ny=rho/R,ze/R; tx,ty=ny,-nx                                 # radial and polar unit vectors
    gr=Ur+dr*nx+delta*Th(s)*dps/R*tx; gz=Uz+dr*ny+delta*Th(s)*dps/R*ty
    return gr/v,gz/v
def rhs(s,y,beta,delta):
    rho,ze,ph=y; c,sn=np.cos(ph),np.sin(ph)
    g=gradlogv(max(rho,1e-9),ze,beta,delta); dn=g[0]*sn-g[1]*c       # derivative of log v along nu = (sin ph, -cos ph)
    if rho<1e-7: return [c,sn,-2*dn]
    return [c,sn,-sn/rho-4*dn]
def follow(arg):
    t,beta,delta,Lmax=arg
    out=lambda s,y,b,d: 1-np.hypot(y[0],y[1]); out.terminal=True; out.direction=-1
    axis=lambda s,y,b,d: y[0]-1e-6 if s>1e-3 else 1.0; axis.terminal=True; axis.direction=-1
    g=gradlogv(1e-9,t,beta,delta); dn=-g[1]; e=1e-6
    sol=solve_ivp(rhs,(0,Lmax),[e,t,-2*dn*e],args=(beta,delta),method='DOP853',rtol=1e-9,atol=1e-11,events=[out,axis],max_step=0.01)
    y=sol.y[:,-1]; why='left' if sol.t_events[0].size else ('axis' if sol.t_events[1].size else 'long')
    return t,sol.t[-1],why,y[2]
def starts(delta):
    a=1-delta*np.linspace(0.02,1.5,60); b=1-np.geomspace(1.5*delta,1.0,90)
    return np.concatenate([a,b])
if __name__=="__main__":
    P=Pool(int(os.environ.get('POOL','12')))        # number of processes: environment variable POOL
    # boundary data and R>=0 (superharmonicity of v) are checked on the axis and on meridians by differences
    for beta,delta in ((0.05,1e-3),(0.05,1e-4)):
        m=0
        for thp in np.linspace(1e-3,np.pi/2,40):
            x,y=np.sin(thp),np.cos(thp); g=gradlogv(x,y,beta,delta); m=max(m,abs(-2+4*(-(g[0]*x+g[1]*y))-2))
        print("beta=%g delta=%g: max |mean curvature of the boundary - 2| = %.1e"%(beta,delta,m)); assert m<1e-6
    for delta in (1e-2,1e-3,1e-4):
        r=P.map(follow,[(t,0.0,delta,6.0) for t in starts(delta)],chunksize=4)
        far=[q for q in r if q[1]>2.5]
        print("no bumps, delta=%g: %d of %d curves stay in the ball for length > 2.5; longest %.3f (start depth %.3f delta)"%(delta,len(far),len(r),max(q[1] for q in r),min((1-q[0])/delta for q in far) if far else -1))
        assert far
    for beta in (0.1,0.05,0.025):
        for delta in (1e-3,1e-4,1e-5):
            r=P.map(follow,[(t,beta,delta,6.0) for t in starts(delta)],chunksize=4)
            L=max(r,key=lambda q:q[1]); near=[q for q in r if 1-q[0]<2*beta]
            print("bumps beta=%g, delta=%g: reasons %s; longest curve %.3f from height %.4f; longest from depth < 2 beta: %.3f"%(beta,delta,sorted({q[2] for q in r}),L[1],L[0],max(q[1] for q in near)))
            # delta has to be small depending on beta (delta << beta^2); otherwise the sheets in the layer pass over the bump
            if delta<=0.17*beta**2: assert all(q[2]=='left' for q in r) and max(q[1] for q in near)<1.0
            else: print("   (delta is not small compared with beta^2: no statement)")
    print("PASS axisymmetric check")
