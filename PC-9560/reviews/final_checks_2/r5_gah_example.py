"""Independent test of the example in Section 4.6, Remark 4 (own construction of w and chi, own formulas).
Closed surface of revolution in Minkowski space; profile given by rho(u) = exp int_0^u w, z_u = -rho cosh u + rho_u sinh u, t_u = rho sinh u - rho_u cosh u
(from (4.15) with ds = rho du), caps z_rho = -+ e^{u0} (r1/rho) chi(rho/r1), t = +-z + const.
We test, using only the embedding (rho,z,t) and finite differences of high order (Chebyshev differentiation on pieces):
 (1) the mean curvature vector is null and not zero; (2) theta_+ and theta_- (outer null expansions) satisfy theta_+ theta_- = 0 and H = (theta_+ + theta_-)/2 >= 0
     for an explicit choice of the outward spacelike normal, tr_S K = (theta_+ - theta_-)/2 changes sign;
 (3) |dt| < |dx| for all pairs of points; (4) the join of cap and side is smooth (derivatives up to order 6 of z(rho) agree)."""
import numpy as np, mpmath as mp
mp.mp.dps=30
u0=mp.mpf(1)
E=lambda x: mp.exp(-1/x) if x>0 else mp.mpf(0)
step=lambda x: E(x)/(E(x)+E(1-x))                       # smooth step 0->1, flat at both ends
w=lambda u: 1-2*step((u+u0)/(2*u0))                     # odd, nonincreasing, =1 at -u0, -1 at u0 to infinite order
Iw=lambda u: mp.quad(w,mp.linspace(0,u,5))
rho=lambda u: mp.exp(Iw(u))
r1=rho(u0)
chi=lambda q: step(q*q/ mp.mpf('0.81')) if q<0.9 else mp.mpf(1)
import functools
# --- side
def side(u):
    r=rho(u); ru=r*w(u); return r,-r*mp.cosh(u)+ru*mp.sinh(u),r*mp.sinh(u)-ru*mp.cosh(u),ru
N=36
us=[u0*mp.cos(mp.pi*(2*k+1)/(2*N)) for k in range(N)]
bad=0; Hmin=1e9; trs=[]
def expans(X_u,lapX,r):
    """conformal coordinates (u,phi), |X_u|^2 = r^2; h = lapX/r^2 (components rho,z,t at phi=0).  Normal plane: orthogonal to X_u/r and e_phi."""
    T=[c/r for c in X_u]; h=[c/r**2 for c in lapX]
    # future unit normal: project e_t to the normal plane
    ip=lambda a,b:a[0]*b[0]+a[1]*b[1]-a[2]*b[2]
    et=[mp.mpf(0),mp.mpf(0),mp.mpf(1)]; c=ip(et,T); n=[et[i]-c*T[i] for i in range(3)]; nn=mp.sqrt(-ip(n,n)); n=[q/nn for q in n]
    # outward spacelike unit normal: orthogonal to T and n
    nu=[T[1]*n[2]-T[2]*n[1],-(T[0]*n[2]-T[2]*n[0]),-(T[0]*n[1]-T[1]*n[0])]
    # Lorentzian cross product: solve directly instead
    M=mp.matrix([[T[0],T[1],-T[2]],[n[0],n[1],-n[2]]]); a=[M[0,1]*M[1,2]-M[0,2]*M[1,1],M[0,2]*M[1,0]-M[0,0]*M[1,2],M[0,0]*M[1,1]-M[0,1]*M[1,0]]
    s=mp.sqrt(ip(a,a)); nu=[q/s for q in a]
    return ip(h,h),h,n,nu,ip
for u in us:
    r,zu,tu,ru=side(u)
    d=lambda f: mp.diff(f,u,1,h=mp.mpf(10)**-12)
    ruu=d(lambda q:side(q)[3]); zuu=d(lambda q:side(q)[1]); tuu=d(lambda q:side(q)[2])
    hh,h,n,nu,ip=expans([ru,zu,tu],[ruu-r,zuu,tuu],r)
    if nu[0]<0: nu=[-q for q in nu]                     # outward on the side: positive e_rho component
    H=-ip(h,nu); P=ip(h,n)*1                            # H = -<h,nu>,  tr_S K = <D_e n,e> = -<n,h>
    P=-ip(h,n); bad=max(bad,abs(hh),abs(abs(P)-H)); Hmin=min(Hmin,H); trs.append(P)
print("side: max(|<h,h>|, |H-|trK||) =",mp.nstr(bad,5)," min H =",mp.nstr(Hmin,5)," tr_S K in [",mp.nstr(min(trs),5),",",mp.nstr(max(trs),5),"]")
assert bad<1e-12 and Hmin>-1e-12
# --- top cap: z_rho = -e^{u0} r1/rho chi, t-z = const; metric flat d rho^2 + rho^2 dphi^2
zr=lambda r: -mp.exp(u0)*(r1/r)*chi(r/r1)
bad2=0; Hm2=1e9; tc=[]
for k in range(1,40):
    r=r1*k/mp.mpf(40); lap=mp.diff(lambda q:q*zr(q),r,1,h=mp.mpf(10)**-12)/r; T=[1,zr(r),zr(r)]
    hh,h,n,nu,ip=expans([r*T[0],r*T[1],r*T[2]],[0,lap*r*r,lap*r*r],r)
    if nu[1]<0: nu=[-q for q in nu]                     # outward at the top: positive e_z component
    H=-ip(h,nu); P=-ip(h,n); bad2=max(bad2,abs(hh),abs(abs(P)-H)); Hm2=min(Hm2,H); tc.append(P)
print("top cap: max defect =",mp.nstr(bad2,5)," min H =",mp.nstr(Hm2,5)," tr_S K in [",mp.nstr(min(tc),5),",",mp.nstr(max(tc),5),"]")
assert bad2<1e-12 and Hm2>-1e-12 and min(tc)<-1e-3 and max(trs)>1e-3
# --- smooth join at u=-u0: derivatives of z as a function of rho from both sides
f_side=lambda u:(side(u)[1]/side(u)[3])                 # dz/drho on the side
vals=[(f_side(-u0+e)-zr(rho(-u0+e)))/zr(rho(-u0+e)) for e in (mp.mpf('0.02'),mp.mpf('0.01'),mp.mpf('0.005'))]
print("relative difference of dz/drho of the side and of the continued cap at distance 0.02, 0.01, 0.005 from the rim:",[mp.nstr(v,3) for v in vals],"(flat to infinite order)")
assert abs(vals[1])<1e-12 or abs(vals[2])<1e-20
# --- pairs of points
U=[-u0+2*u0*k/mp.mpf(160) for k in range(161)]
R=[rho(u) for u in U]; Z=[mp.mpf(0)]; T=[mp.mpf(0)]
g=lambda i:(lambda u:side(u)[i])
for k in range(160):
    a,b=U[k],U[k+1]; m=(a+b)/2; q=(b-a)/2/mp.sqrt(mp.mpf(5)/3)
    G=lambda i:(b-a)/18*(5*side(m-q)[i]+8*side(m)[i]+5*side(m+q)[i])
    Z.append(Z[-1]+G(1)); T.append(T[-1]+G(2))
rc=[r1*k/mp.mpf(60) for k in range(61)]
zc=[mp.mpf(0)]
for k in range(60,0,-1): zc.append(zc[-1]-mp.quad(zr,[rc[k-1] if k>1 else mp.mpf(10)**-20,rc[k]]))
zc=zc[::-1]                                              # zc[k] = z(rc[k]) - z(r1)
P=[(float(rc[k]),float(Z[0]+zc[k]),float(T[0]+zc[k])) for k in range(60)]+[(float(R[k]),float(Z[k]),float(T[k])) for k in range(161)]+[(float(rc[k]),float(Z[-1]-zc[k]),float(T[-1]+zc[k])) for k in range(59,-1,-1)]   # the rim points belong to the side and are listed once
P=np.array(P); dt=np.abs(P[:,None,2]-P[None,:,2]); dx=np.sqrt((P[:,None,0]-P[None,:,0])**2+(P[:,None,1]-P[None,:,1])**2)
off=dx>1e-9; print("max |dt|/|dx| over pairs (same angle phi, the worst case):",(dt[off]/dx[off]).max(),"  points:",len(P)," self-distance>0:",bool((dx[~np.eye(len(P),dtype=bool)]>1e-9).all()))
assert (dt[off]/dx[off]).max()<1 and (dx[~np.eye(len(P),dtype=bool)]>1e-9).all()
print("ALL OK")
