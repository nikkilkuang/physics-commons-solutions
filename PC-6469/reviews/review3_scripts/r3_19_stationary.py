"""Independent re-check of r3_18 with 40-digit arithmetic and finite (not infinitesimal) conservation: S_tot(x,r0) at fixed (E_tot,J_tot), hole (r+,a) solved from E_tot=E_c+M_r, J_tot=J_c+J_r (leading-order formulas).
Finds the stationary point near the fold, its eps, and the Hessian signs (local max / min / saddle inside the Saturn family)."""
import mpmath as mp
mp.mp.dps=40; pi=mp.pi; q=mp.sqrt
def hole(r,a):
    X=1-a*a; m=(r*r+a*a)*(1+r*r)/2; return pi*m*(3-a*a)/(4*X*X),pi*a*m/(2*X*X),pi**2*(r*r+a*a)*r/(2*X)
def ring(r,a,x,sg):
    """M1,J1,S1,lim; from K=d_t+O d_phi, equilibrium d/dx[P N]=0 solved as a quadratic, b=0"""
    y0=r*r; X=1-a*a; m=(y0+a*a)*(1+y0)/2; A=(x+a*a)/X; C=2*m/(X*X*x); P=((1+x)*(x+a*a)-2*m)/X**2; Px=(1+2*x+a*a)/X**2; l=Px/P
    # N=1+(1-O^2)A-C(1-aO)^2, N'=(1-O^2)/X+(C/x)(1-aO)^2
    c2=-l*A-l*C*a*a-1/X+C*a*a/x; c1=2*a*C*(l-1/x); c0=l*(1+A-C)+1/X+C/x; d=q(c1*c1-4*c2*c0); O=(-c1-sg*d)/(2*c2); N=1+(1-O*O)*A-C*(1-a*O)**2; Kp=O*A-a*C*(1-a*O); s=q(P); F=pi*s/2; J=F*Kp/N; R=q(A+a*a*C)
    return 2*F+O*J,J,2*pi**2*s/q(N),min(R/q(1+R*R),1,(q(x)-r)/q(1+x)),O,N
def Stot(lx,lr,E,J,sg,g):
    x,r0=mp.e**lx,mp.e**lr
    def f(r,a): h=hole(r,a); R=ring(r,a,x,sg); return [h[0]+r0*R[0]-E,h[1]+r0*R[1]-J]
    r,a=mp.findroot(f,g,tol=1e-60,maxsteps=60); h=hole(r,a); R=ring(r,a,x,sg); return h[2]+r0*r0*R[2],r,a,r0/R[3],R[4]
def fold(r,a,sg,x0):
    f=lambda L:(lambda v:mp.log(v[0]/abs(v[1])))(ring(r,a,mp.e**L,sg)); return mp.e**mp.findroot(lambda L:mp.diff(f,L),mp.log(x0),tol=1e-40)
if __name__=='__main__':
    for r,a,sg,e0,x0 in ((.03,0,1,.117,4),(.1,0,1,.110,4),(.2,0,1,.0949,4),(.3,0,1,.0805,4),(.5,0,1,.0601,4),(1,0,1,.0407,6),(2,0,1,.0378,15),(.2,.02,1,.1037,3.5),(.2,.02,-1,.0877,4.3)):
        r,a=mp.mpf(r),mp.mpf(a); x=fold(r,a,sg,x0*r*r); R=ring(r,a,x,sg); lim=R[3]
        # consistent neutral thickness at the fold, by direct finite difference of S_tot under r0->(1-e)r0 at fixed x
        def dS(ep):
            r0=ep*lim; h=hole(r,a); E,J=h[0]+r0*R[0],h[1]+r0*R[1]; L=mp.log(r0); d=mp.mpf(10)**-12; S=[Stot(mp.log(x),L+s*d,E,J,sg,(r,a+mp.mpf(10)**-20))[0] for s in (1,-1)]; return -(S[0]-S[1])/(2*d)
        eA=mp.findroot(dS,(mp.mpf(e0)*.98,mp.mpf(e0)*1.02),solver='secant',tol=1e-20); r0=eA*lim; h=hole(r,a); E,J=h[0]+r0*R[0],h[1]+r0*R[1]
        G=lambda u,v:Stot(u,v,E,J,sg,(r,a+mp.mpf(10)**-20))[0]
        d=mp.mpf(10)**-8; u,v=mp.log(x),mp.log(r0); gu=(G(u+d,v)-G(u-d,v))/(2*d); gv=(G(u,v+d)-G(u,v-d))/(2*d); S0=G(u,v); huu=(G(u+d,v)+G(u-d,v)-2*S0)/d**2; hvv=(G(u,v+d)+G(u,v-d)-2*S0)/d**2; huv=(G(u+d,v+d)+G(u-d,v-d)-G(u+d,v-d)-G(u-d,v+d))/(4*d*d); tr,de=huu+hvv,huu*hvv-huv**2; ev=sorted([float((tr+s*q(tr*tr/4*4-4*de))/2) for s in (1,-1)])
        T=(r*(1+r*r)*(1/(r*r+a*a)+1/(r*r))-1/r)/(2*pi); print('r+=%.2f a=%.3f Omega_r=%.2f x/r+^2=%.3f eps*=%.4f  M_r/E_c=%.3f  T_r/T_c=%.2f | dS/dlnx=%.1e dS/dlnr0=%.1e (S=%.4g) Hessian eigenvalues %.3g %.3g'%(r,a,R[4],x/r/r,eA,r0*R[0]/h[0],q(R[5])/(4*pi*r0)/T,gu,gv,S0,*ev),flush=True)
