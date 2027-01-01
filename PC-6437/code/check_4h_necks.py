"""Section 4 of solution.md in a complete axisymmetric model: unit ball, flat metric g' (H' = -2, H = 2), thin layer, bumps at both
poles AND two mouths a_1, a_2 on the axis.  v = 1 + u + (m/2)(G_1+G_2) + delta psi Theta(z/delta), where G_i is the Dirichlet Green function
of the ball with pole a_i (so v is superharmonic and v = 1 on the sphere), psi = (2-H_1)/4, H_1 = -2 + 4 * (inner normal derivative of the first terms).
Near a_i the metric v^4 delta is a neck with a waist at |x-a_i| ~ m/2.
Every axisymmetric immersed minimal sphere has a profile curve that starts and ends orthogonally on the axis.  So all of them are found by
following the profile curves from all starting points on the axis.  The theorem says: for small m, delta << beta^2, only the two waists close up;
all other curves leave the ball or go through a waist to the other side.
Generic curves that come close to the axis turn away from it, upwards or downwards; a closed sphere lies between an upward and a downward turn.
So the script lists all turns near the axis and all changes of their direction between neighbouring starting points."""
import numpy as np, os, sys
from numba import njit
from multiprocessing import Pool
KAP=0.75
@njit(cache=True)
def grad_terms(rho,ze,beta,m,a1,a2):
    """value and gradient of u + (m/2)(G_1+G_2)"""
    U=Ur=Uz=0.0
    if beta>0:
        for sg in (1.0,-1.0):
            h=1-2*beta; a=ze-sg*h; r=np.sqrt(rho*rho+a*a)+1e-300; k=KAP*beta; t=r/beta
            if t>=1: N=2/t; D=-2/t**2
            else: N=2*(15-10*t**2+3*t**4)/8; D=2*(-20*t+12*t**3)/8
            U+=k*N; d=k*D/beta; Ur+=d*rho/r; Uz+=d*a/r
            b=ze-sg/h; q=np.sqrt(rho*rho+b*b); c=k*2*beta/h
            U-=c/q; Ur+=c*rho/q**3; Uz+=c*b/q**3
    for ai in (a1,a2):
        a=ze-ai; r=np.sqrt(rho*rho+a*a)+1e-300; U+=0.5*m/r; Ur-=0.5*m*rho/r**3; Uz-=0.5*m*a/r**3
        b=ze-1/ai; q=np.sqrt(rho*rho+b*b); c=0.5*m/abs(ai)
        U-=c/q; Ur+=c*rho/q**3; Uz+=c*b/q**3
    return U,Ur,Uz
@njit(cache=True)
def a_bd(thp,beta,m,a1,a2):
    x=np.sin(thp); y=np.cos(thp); _,p,q=grad_terms(x,y,beta,m,a1,a2); return -(p*x+q*y)
@njit(cache=True)
def gradlogv(rho,ze,beta,delta,m,a1,a2):
    R=np.sqrt(rho*rho+ze*ze); z=1-R; thp=np.arctan2(rho,ze)
    U,Ur,Uz=grad_terms(rho,ze,beta,m,a1,a2)
    if R<0.5: return Ur/(1+U),Uz/(1+U)           # the layer term is cut off inside (chi = 0); its gradient is O(delta) there
    ps=1-a_bd(thp,beta,m,a1,a2); e=1e-5; dps=-(a_bd(thp+e,beta,m,a1,a2)-a_bd(thp-e,beta,m,a1,a2))/(2*e)
    s=max(z,0.0)/delta
    th=1.0 if s<=0 else (0.0 if s>=1 else 1-3*s**2+2*s**3)
    w=min(s,1.0); Th=w-w**3+w**4/2
    chi=min(1.0,max(0.0,(R-0.5)/0.3)); chi=chi*chi*(3-2*chi); dchi=0.0
    if 0.5<R<0.8: q=(R-0.5)/0.3; dchi=6*q*(1-q)/0.3
    v=1+U+delta*ps*Th*chi; dr=-ps*th*chi+delta*ps*Th*dchi
    nx=rho/R; ny=ze/R; tx=ny; ty=-nx; tt=delta*Th*chi*dps/R
    return (Ur+dr*nx+tt*tx)/v,(Uz+dr*ny+tt*ty)/v
@njit(cache=True)
def rhs(y,p,o):
    rho=y[0]; c=np.cos(y[2]); sn=np.sin(y[2])
    g=gradlogv(max(rho,1e-12),y[1],p[0],p[1],p[2],p[3],p[4]); dn=g[0]*sn-g[1]*c
    o[0]=c; o[1]=sn; o[2]=-2*dn if rho<1e-10 else -sn/rho-4*dn
@njit(cache=True)
def follow(t,p,Lmax,tol):
    """Dormand-Prince 5(4).  Returns (reason, length, number of turns near the axis, signed data of the turns (at most 8))
    reason: 1 left the ball, 2 went through a waist, 3 longer than Lmax, 4 step too small, 5 came back to the axis (rho < 1e-9)"""
    beta,delta,m,a1,a2=p
    k=np.zeros((7,3)); y=np.zeros(3); tr=np.zeros((8,3)); nt=0
    rhs(np.array([0.0,t,0.0]),p,k[0]); e=1e-9
    y[0]=e; y[1]=t; y[2]=k[0,2]*e; L=e; h=1e-7; up=1.0
    rhs(y,p,k[0])
    yn=np.zeros(3)
    for it in range(4000000):
        if h<1e-15: return 4,L,nt,tr
        for i in range(3): yn[i]=y[i]+h*k[0,i]/5
        rhs(yn,p,k[1])
        for i in range(3): yn[i]=y[i]+h*(3*k[0,i]/40+9*k[1,i]/40)
        rhs(yn,p,k[2])
        for i in range(3): yn[i]=y[i]+h*(44*k[0,i]/45-56*k[1,i]/15+32*k[2,i]/9)
        rhs(yn,p,k[3])
        for i in range(3): yn[i]=y[i]+h*(19372*k[0,i]/6561-25360*k[1,i]/2187+64448*k[2,i]/6561-212*k[3,i]/729)
        rhs(yn,p,k[4])
        for i in range(3): yn[i]=y[i]+h*(9017*k[0,i]/3168-355*k[1,i]/33+46732*k[2,i]/5247+49*k[3,i]/176-5103*k[4,i]/18656)
        rhs(yn,p,k[5])
        for i in range(3): yn[i]=y[i]+h*(35*k[0,i]/384+500*k[2,i]/1113+125*k[3,i]/192-2187*k[4,i]/6784+11*k[5,i]/84)
        rhs(yn,p,k[6]); er=0.0
        for i in range(3):
            d=h*(71*k[0,i]/57600-71*k[2,i]/16695+71*k[3,i]/1920-17253*k[4,i]/339200+22*k[5,i]/525-k[6,i]/40); er=max(er,abs(d))
        if yn[0]<=0: h*=0.3; continue
        if er<=tol:
            turned = k[0,0]<0 and k[6,0]>=0            # rho' changes from - to +: a turn
            if turned and nt<8:
                tr[nt,0]=yn[0]; tr[nt,1]=yn[1]; tr[nt,2]=1.0 if k[6,1]>0 else -1.0; nt+=1
            for i in range(3): y[i]=yn[i]; k[0,i]=k[6,i]
            L+=h
            if y[0]<1e-9 and k[0,0]<0:                 # numerically on the axis
                if nt<8: tr[nt,0]=y[0]; tr[nt,1]=y[1]; tr[nt,2]=2.0; nt+=1
                return 5,L,nt,tr
            if y[0]**2+y[1]**2>=1: return 1,L,nt,tr
            for ai in (a1,a2):
                if y[0]**2+(y[1]-ai)**2<(0.2*m)**2: return 2,L,nt,tr
            if L>Lmax: return 3,L,nt,tr
        h*=min(4.0,max(0.2,0.9*(tol/(er+1e-300))**0.2)); h=min(h,0.02)
def waist(ai,sgn,p):
    """height of the waist on the axis, on the side sgn of a_i: v^2|x-a_i| is smallest there in the spherical approximation (start value only)"""
    lo,hi=0.3*p[2],0.8*p[2]
    f=lambda r: 1/r+2*sgn*gradlogv(1e-12,ai+sgn*r,*p)[1]
    from scipy.optimize import brentq
    return brentq(f,lo,hi,xtol=1e-15) if f(lo)*f(hi)<0 else 0.5*p[2]
def starts(p):
    beta,delta,m,a1,a2=p; S=[]
    r1p,r1m,r2p,r2m=waist(a1,1,p),waist(a1,-1,p),waist(a2,1,p),waist(a2,-1,p)
    g=np.geomspace
    for ai,sg,r,top in ((a1,1,r1p,1-a1),(a1,-1,r1m,(a1-a2)/2),(a2,1,r2p,(a1-a2)/2),(a2,-1,r2m,1+a2)):
        S+=list(ai+sg*(r-g(5e-2*r,1e-9*r,140)))
        if top-r>2e-3: S+=list(ai+sg*(r+g(1e-9*r,top-r-1e-3,500)))
    for sg in (1,-1):
        S+=list(sg*(1-delta*np.linspace(0.02,1.5,60)))+list(sg*(1-g(1.5*delta,0.3,200)))
    S=np.unique(np.array(S)); return S[np.abs(S)<1]
def job(a): return (a[0],)+tuple(follow(*a))
def run(P,p,Lmax=20.0,tol=1e-11):
    S=starts(p); R=P.map(job,[(t,np.array(p),Lmax,tol) for t in S],chunksize=16)
    return S,R
def dirs(t,p,j):
    r=follow(t,np.array(p),20.0,1e-12)
    return (r[3][j,2],r[3][j,0],r[3][j,1]) if r[2]>j else (0.0,0.0,0.0)
def closed(arg):
    """bisection between two starting points with different direction of turn j; returns start, end, rho at the turn"""
    A,B,j,dA,dB,p=arg; best=None
    for it in range(60):
        C=0.5*(A+B); d=dirs(C,p,j)
        if d[0]==0: return None
        if best is None or d[1]<best[2]: best=(C,d[2],d[1])
        if d[0]==2: break
        if d[0]==dA: A=C
        else: B=C
        if abs(A-B)<1e-15: break
    return best
def search(P,p,label,verbose=True):
    beta,delta,m,a1,a2=p
    S,R=run(P,p); rs=[r[1] for r in R]
    jobs=[]
    for A,B in zip(R[:-1],R[1:]):
        if any(A[0]<a<B[0] for a in (a1,a2)): continue          # no starting points inside the waists
        for j in range(min(A[3],B[3],8)):
            if A[4][j,2]!=B[4][j,2]: jobs.append((A[0],B[0],j,A[4][j,2],B[4][j,2],p)); break
    F=[f for f in P.map(closed,jobs) if f]
    if verbose: print("    changes of direction: %d, after bisection: %s"%(len(jobs),["%.7f -> %.7f, rho %.0e"%f for f in F]))
    F=[f for f in F if f[2]<1e-4]                             # the turn reaches the axis: a closed sphere
    W=[]; other=[]
    for f in F:
        for a in (a1,a2):
            hi,lo=a+waist(a,1,p),a-waist(a,-1,p)
            if abs(max(f[0],f[1])-hi)<0.06*m and abs(min(f[0],f[1])-lo)<0.06*m: W.append((a,f)); break
        else: other.append(f)
    print("%s: beta=%g delta=%g m=%g mouths %g,%g: %d starting points, left the ball %d, through a waist %d, longer than 20: %d, failed %d"%((label,)+p+(len(S),rs.count(1),rs.count(2),rs.count(3),rs.count(4))))
    poles={(a,f[0]>a) for a,f in W}                             # each waist should be found from above and from below
    for a in (a1,a2): print("    waist at %g: found from above %s, from below %s"%(a,(a,True) in poles,(a,False) in poles))
    for f in other: print("    other closed sphere: from height %.6f to height %.6f (rho at the turn %.1e)"%f)
    return rs,poles,other
if __name__=="__main__":
    follow(0.0,np.array([0.05,1e-4,0.02,0.5,-0.3]),1.0,1e-9); ok=True
    with Pool(int(os.environ.get('POOL','12'))) as P:      # number of processes: environment variable POOL
        for p in ((0.05,1e-4,0.04,0.5,-0.3),(0.05,1e-4,0.01,0.5,-0.3),(0.05,1e-4,0.0025,0.5,-0.3),(0.025,5e-5,0.0025,0.55,0.2),(0.1,1e-3,0.01,0.6,-0.6),(0.05,2e-5,0.01,0.7,0.1)):
            rs,poles,other=search(P,p,"layer and bumps")
            good=rs.count(3)==0 and rs.count(4)==0 and len(poles)==4 and not other
            print("    "+("PASS the waists are the only closed axisymmetric minimal spheres" if good else "FAIL")); ok&=good
        # controls: the search must find further spheres where they are expected
        rs,poles,other=search(P,(0.0,1e-3,0.01,0.5,-0.3),"control 1, no bumps")
        good=len(other)>0; print("    "+("PASS spheres along the layer are found" if good else "FAIL")); ok&=good
        rs,poles,other=search(P,(0.05,1e-4,0.3,0.15,-0.15),"control 2, large mouths close to each other")
        good=any(f[0]*f[1]<0 and min(abs(f[0]),abs(f[1]))>0.15 for f in other); print("    "+("PASS a sphere around both mouths is found" if good else "FAIL")); ok&=good
    sys.exit(0 if ok else 1)
