"""Unequal angular momenta: closed-form second-order fields and third-order sources (Section 7.4 of solution.md).
 Notation: x_+=u^2, x_-=v^2, q=u v, s=x_++x_-, f=Delta/x^2, l=log(1-x_-/x), lp=log(1-x_-/x_+); unit S^3: dz^2/(4z(1-z))+z dphi1^2+(1-z)dphi2^2, z=sin^2(theta);
 V_+-=z dphi1 +-(1-z)dphi2, V=j_L V_+ + j_R V_-, i.e. j1=j_L+j_R, j2=j_L-j_R; S=1-2z.  (J1,J2)=alpha(j1,j2) (in units of s).
 A_mu = sqrt3 * Ab_mu everywhere."""
import sympy as sp
x,z,l,lp=sp.symbols('x z l lp'); u,v=sp.symbols('u v',positive=True); R=sp.Rational
xp,xm=u**2,v**2; q=u*v; s=xp+xm; De=(x-xp)*(x-xm); f=De/x**2; dl=xm/(x*(x-xm)); S=1-2*z
dx=lambda e: sp.diff(e,x)+sp.diff(e,l)*dl
rat=lambda e: sp.cancel(sp.together(e))
VL=(z,1-z); VR=(z,-(1-z)); gi=(1/z,1/(1-z))
Om1=-4*s/x**2+4*q**2/x**3; b1=-q/x; phi0p=q/(2*x**2); w1=x*Om1/f            # h_{ta}=-x Om1 V_a , Ab_a = 2 b1 V_a , d Ab_t/dx , varpi_1 = w1 V
# ---- pure left (or right) second-order part: Section 2 ----
h2=-64/q**2*((x-s/2)*l+xm)+32/x+16*s/x**2-16*q**2/x**3
P2=(16*(2*lp*(xp-xm)**2*x**2-2*q**4+q**2*(3*xp+7*xm)*x-(3*q**2+5*xm**2)*x**2)/x-32*(s*x**2-4*q**2*x+q**2*s)*l)/(3*q**2*De)
F2=(16*(2*lp*(xp-xm)**2*x**4+3*q**6-6*q**4*s*x+3*q**2*(s**2-q**2)*x**2+2*q**2*(xp+5*xm)*x**3-(5*q**2+7*xm**2)*x**4)/x**3-32*(2*x-s)*(s*x-2*q**2)*l)/(3*q**2*De)
phi2p=q/(2*x**2)*(F2-P2)-2*Om1*dx(b1)
# ---- mixed second-order part (coefficient of j_L j_R), static l=2 mode ----
ka=64/(3*q**2)
K=ka*(x+s+q**2/x)*l+64/(3*xp)+32*(2*xp+3*xm)/(3*xp*x)-32*s/x**2-16*(2*s**2+q**2)/x**3+80*q**2*s/x**4-48*q**4/x**5
H0=-ka*(2*x-s+2*q**2/x)*l+(-128*x**2/(3*xp)+64*(3*xp+2*xm)*x/(3*xp)+32*(4*xp**2+3*q**2+3*xm**2)/(3*xp)-32*xm*(7*xp+6*xm)/(3*x)-16*s*(2*s**2+3*q**2)/x**2+48*q**2*(3*s**2+2*q**2)/x**3-208*q**4*s/x**4+96*q**6/x**5)/De
Ph=ka*q*De/(2*x**2)*l+32*q/(3*xp*x)+16*q*(4*xp+3*xm)/(3*xp*x**2)-8*q*(2*s**2+3*q**2)/x**4+40*q**3*s/x**5-24*q**5/x**6
H2=-H0-K+32*(12*q**6-27*q**4*s*x+19*q**4*x**2+19*q**2*s**2*x**2-23*q**2*s*x**3+6*q**2*x**4-4*s**3*x**3+5*s**2*x**4)/(x**5*De)
# ---- Kaluza-Klein fields of second order ( -N^2(dt+varpi)^2+g_ij , N^2=f(1+n), g_xx=(1+gx)/(4xf), g_zz=x(1+gz)/(4z(1-z)), g_ab=x(gamma_ab+k_ab) ) ----
def LL(V): return dict(n=F2-x*Om1**2/f,gx=h2+F2-2*P2,gz=sp.S(0),k=[[(h2+x*Om1**2/f)*V[a]*V[b] for b in range(2)] for a in range(2)],phx=phi2p,phz=sp.S(0))
def LR(): return dict(n=H0*S,gx=H2*S,gz=K*S,k=[[(K*S*(z if a==0 else 1-z) if a==b else 0)+x*Om1**2/f*(VL[a]*VR[b]+VR[a]*VL[b]) for b in range(2)] for a in range(2)],phx=dx(Ph)*S,phz=Ph*sp.diff(S,z))
def currents(fl,V):
    """third-order part of  J_M^{mu a}=sqrt g N g^{mu nu} gamma^{ab}(d_nu A_b - varpi_b d_nu A_t),  J_E^{mu a}=sqrt g N^3 g^{mu nu}gamma^{ab} d_nu varpi_b  and of 12 J_M^{mu a} d_mu A_t ,
       second-order fields fl times first-order fields with harmonic V;  exact equations: d_mu J_M^{mu a}=0 , d_mu J_E^{mu a}=12 J_M^{mu a} d_mu Ab_t."""
    rt=(fl['gx']+fl['gz']+sum(gi[a]*fl['k'][a][a] for a in range(2)))/2; gxx,gzz=4*x*f,4*z*(1-z)/x; r2=range(2)
    Hx=[2*dx(b1)*V[a]-phi0p*w1*V[a] for a in r2]; Hz=[2*b1*sp.diff(V[a],z) for a in r2]; dHx=[-fl['phx']*w1*V[a] for a in r2]; dHz=[-fl['phz']*w1*V[a] for a in r2]
    cur=lambda pref,W,dW,g,dg,m: [pref*g/x*gi[a]*((rt+m*fl['n']/2-dg)*W[a]-sum(fl['k'][a][b]*gi[b]*W[b] for b in r2)+dW[a]) for a in r2]
    JMx,JMz=cur(x/4,Hx,dHx,gxx,fl['gx'],1),cur(x/4,Hz,dHz,gzz,fl['gz'],1)
    wx=[dx(w1)*V[a] for a in r2]; wz=[w1*sp.diff(V[a],z) for a in r2]; o=[0,0]
    JEx,JEz=cur(x*f/4,wx,o,gxx,fl['gx'],3),cur(x*f/4,wz,o,gzz,fl['gz'],3)
    rhs=[12*(JMx[a]*phi0p+x/4*gxx/x*gi[a]*Hx[a]*fl['phx']+x/4*gzz/x*gi[a]*Hz[a]*fl['phz']) for a in r2]
    return JMx,JMz,JEx,JEz,rhs
def project(cur,V):
    """projection of the two equations on the harmonic V (divided by its norm): returns (s_M,s_E)"""
    JMx,JMz,JEx,JEz,rhs=cur; r2=range(2)
    def I(e):
        n,d=sp.fraction(sp.together(e)); qz,rz=sp.div(sp.Poly(n,z),sp.Poly(d,z)) if d.has(z) else (sp.Poly(sp.expand(n),z)*sp.Poly(1,z),0)
        dd=1 if d.has(z) else d; assert rz==0 or rz.is_zero
        return sum(c/(k+1) for (k,),c in qz.terms())/dd
    nrm=I(sum(gi[a]*V[a]**2 for a in r2))
    A1,A2=I(sum(JMx[a]*V[a] for a in r2)),I(sum(JMz[a]*sp.diff(V[a],z) for a in r2)); B1,B2=I(sum(JEx[a]*V[a] for a in r2)),I(sum(JEz[a]*sp.diff(V[a],z)+rhs[a]*V[a] for a in r2))
    return (dx(A1)-A2)/nrm,(dx(B1)-B2)/nrm
def harmonic(l_,sgn=1):
    """U(1)^2-invariant co-exact harmonic on S^3, l odd"""
    c=l_+1; n=c//2; co=sp.symbols('k2:%d'%(n+1)); v1=z+sum(k*z**(j+2) for j,k in enumerate(co)); v2=sp.expand(2*(1-z)*sp.diff(v1,z)/c)
    if co: so=sp.solve(sp.Poly(sp.expand(c*v1+2*z*sp.diff(v2,z)),z).coeffs(),co,dict=True)[0]; v1,v2=sp.expand(v1.subs(so)),sp.expand(v2.subs(so))
    return (v1,sgn*v2)
# linear parts for varpi_3 = (x Om/f) V , Ab_3 = 2 b V :   M = 2[(Delta b'/x)' - (l+1)^2 b/(4x)] - (q/2) Om' ,  E = (Delta/x^3)[ (x^3 Om')' - 12 q b' ] - m Om/(4... )  (checked in 17)
# ---- mixed third-order part, l=1: b = y1C l + y0C + c/x + ObC g_* ----
ObA=-1024*q**3/(3*s); ObC=1024*q**3/(9*s)
y1A=-64/q+32*(s**2+8*q**2)/(3*q*s*x); y0A=32*q/(3*x**2)
y1C=-R(32,9)/q*(8+(s**2+8*q**2)/(s*x)+2*q**2/x**2)
y0C=-16*q/9*(2*(1+3*xm/xp)/x**2-6*s/x**3-3*(2*s**2+q**2)/x**4+15*q**2*s/x**5-9*q**4/x**6)
