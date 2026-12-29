# Independent test (reviewer S). Surface: right half plane minus the disc D(c,a) with rho_bar = 0 on the circle (a circle of the axis).
# hat O = annulus, N_Sigma = 0. W = log((Z+be)/(Z-be)), be = sqrt(c^2-a^2): Gamma -> Re W = 0, circle -> Re W = t0.
from mpmath import mp, mpf, mpc, coth, sinh, cosh, log, pi, quad, findroot, sqrt, re, im, exp, inf, cos, sin, fabs
mp.dps = 20
def run(c,a,verbose=True):
    c=mpf(c); a=mpf(a); be=sqrt(c*c-a*a)
    t0 = log((c-a+be)/(be-(c-a)))   # value of Re W on the circle (point Z=c-a, left end, W = t0 + i pi)
    # F(W) = be * sum_k coth((W+2k t0)/2), summed symmetrically, + linear term to make it 2 t0 periodic
    K=int(60/float(t0))+5
    def F(W):
        s=coth(W/2)
        for k in range(1,K+1):
            s+=coth((W+2*k*t0)/2)+coth((W-2*k*t0)/2)
        # sum_k over R of coth: symmetric partial sums; jump under W->W+2t0 is 2 (from +1 to -1 ends): correct by -W/t0
        return be*(s-W/t0)
    def Fp(W):
        s=-1/(2*sinh(W/2)**2)
        for k in range(1,K+1):
            s+=-1/(2*sinh((W+2*k*t0)/2)**2)-1/(2*sinh((W-2*k*t0)/2)**2)
        return be*(s-1/t0)
    W_of=lambda Z: log((Z+be)/(Z-be))
    Wp=lambda Z: 1/(Z+be)-1/(Z-be)
    # checks of boundary values
    e1=max(fabs(re(F(mpc(t0,y)))) for y in [0.3,1.0,2.0,3.0]); e2=max(fabs(re(F(mpc(0,y)))) for y in [0.3,1.0,2.0,3.0])
    # critical point on Im W = pi
    f=lambda t: re(Fp(mpc(t,pi)))
    t1=findroot(f,(t0*mpf('0.45'),t0*mpf('0.55')))
    rho1=re(F(mpc(t1,pi)))
    # Z of the critical point
    Zc=be*coth(mpc(t1,pi)/2)
    # Green identity: int_Gamma |Z'| log|Z'| dl = 2 pi k rho(x1);  Z' = dZbar/dZ = F'(W) W'(Z)
    g=lambda Z: fabs(Fp(W_of(Z))*Wp(Z))
    def onaxis(y):
        v=g(mpc(0,y)); return v*log(v)
    I1=2*quad(onaxis,[mpf('1e-12'),c/2,c,2*c,4*c,16*c,100*c,1000*c,inf])
    def oncirc(p):
        v=g(c+a*mpc(cos(p),sin(p))); return v*log(v)*a
    I2=2*quad(oncirc,[0,pi/2,pi])
    per=2*quad(lambda p: g(c+a*mpc(cos(p),sin(p)))*a,[0,pi/2,pi])
    if verbose:
        print("c,a=",c,a," bdry err",mp.nstr(e1,3),mp.nstr(e2,3)," Zc=",mp.nstr(Zc,10)," rho1=",mp.nstr(rho1,10)," period around the circle=",mp.nstr(per,8))
        print("   lhs int_Gamma |Z'|log|Z'| =",mp.nstr(I1+I2,12)," rhs 2 pi rho(x1) =",mp.nstr(2*pi*rho1,12)," ratio-1 =",mp.nstr((I1+I2)/(2*pi*rho1)-1,3))
    # (B2.1)-(B2.3), B1a and Lemma B.4 with R = c+a (f=0, structure standard outside B_R)
    R=c+a
    Zb=lambda Z: F(W_of(Z))
    m=max(re(Zb(R*mpc(cos(p),sin(p)))) for p in [mpf(j)*pi/200 for j in range(-99,100)])
    mx=0; mxz=0
    for rr in [1.05,1.2,1.5,2.0,3.0]:
        for j in range(-99,100):
            Z=rr*R*mpc(cos(mpf(j)*pi/200),sin(mpf(j)*pi/200))
            d=fabs(Fp(W_of(Z))*Wp(Z)-1)
            mx=max(mx,d*(fabs(Z)**2-R**2)/R**2)
            dz=fabs(Zb(Z)-Z)/(R*sqrt(log(fabs(Z)**2/(fabs(Z)**2-R**2))))
            mxz=max(mxz,dz)
    z2=max(fabs(im(Zb(2*R*mpc(cos(p),sin(p))))) for p in [mpf(j)*pi/200 for j in range(-99,100)])
    if verbose:
        print("   max rho_bar on r=R over R:",mp.nstr(m/R,6)," (<=2.25, pi);  (B2.3) quotients (must be <=1):",mp.nstr(mx,5),mp.nstr(mxz,5),"; |z^e|/R on r=2R:",mp.nstr(z2/R,6)," (<=2.54)")
for c,a in [(1,0.5),(1,0.1),(1,0.9),(2,1.9)]:
    run(c,a)
