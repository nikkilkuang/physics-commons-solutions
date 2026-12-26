#!/usr/bin/env python3
"""Tests against EXACT metrics (independent of the axis solver).

A. Myers-Perry (two spins, nonextremal and extremal): from the exact metric compute, on every rod, f_j, omega_j, e^{2nu}; build the product formula
   F_0=-X_0(z_1)^{-1} R_1...X_n(z_n) C (with R_h, resp. the gluing factor K=1-chihat xi^T/(2x) for the extremal horizon) and compare it with the matrix
   -g+f_0 beta beta^T read off from the metric on the left axis.   Also R_-R_+ = 8M/(3 pi), kappa, corner relation.
B. Chen-Teo rotating black lens, arXiv:0808.0587 eq.(metric1) (contains the Emparan-Reall ring for a=0): check that the transcribed metric solves the
   vacuum equation; compute from the metric the cone factor c_+ of the finite rod, kappa, Omega, the pole radii R_-,R_+ ; test the two inequalities
      p R_-R_+ <= 8M/(3pi)   and   c_-c_+ 8M/(3pi) <= R_-R_+ ;  compare c_+ with 1/m (their m) and with the axis solver.
C. The regular ALE black holes contained in the same metric (arXiv:2508.19415): the asymptotically locally Euclidean form of the bound must allow them.
"""
import mpmath as mp, numpy as np, sys
mp.mp.dps=60
C=mp.diag([-1,1,-1]); I3=mp.eye(3)
outer=lambda a,b: mp.matrix([[a[i]*b[j] for j in range(3)] for i in range(3)])
def mv(M,v): return [mp.fsum(M[i,j]*v[j] for j in range(3)) for i in range(3)]
def dot(a,b): return mp.fsum(x*y for x,y in zip(a,b))
eps=mp.mpf(10)**(-22)                     # distance from the axis (all functions depend on rho^2)
class Metric:
    """g(rho,z) (3x3), e2nu(rho,z)"""
class MP(Metric):
    def __init__(s,a1,a2,m0,ext=False):    # m0 = rho_0^2 = 8M/(3 pi);  a1: rotation of phi1 (vanishes at theta=0), a2: phi2
        s.a1,s.a2,s.m0=mp.mpf(a1),mp.mpf(a2),mp.mpf(m0); s.ext=ext
        if ext: s.m0=(abs(s.a1)+abs(s.a2))**2
        B=s.a1**2+s.a2**2-s.m0; disc=B*B-4*s.a1**2*s.a2**2; s.ell=mp.mpf(0) if ext else mp.sqrt(disc)/2      # horizon rod length = (r_+^2-r_-^2)/2
        s.rp2=(-B+mp.sqrt(disc if not ext else 0))/2; s.half=B/2
        s.M=3*mp.pi*s.m0/8; s.J=[2*s.M*s.a1/3,2*s.M*s.a2/3]; s.kap=None
    def rth(s,rho,z):
        """r^2, cos^2 th, sin^2 th.  With R=r^2+B/2, R^2-ell^2=r^4+B r^2+a1^2a2^2:  rho=1/2 sqrt(R^2-ell^2) sin2th, z=1/2 R cos2th (foci at +-ell/2)"""
        L=s.ell; u,w=z+L/2,z-L/2; rp=mp.sqrt(rho**2+u**2); rm=mp.sqrt(rho**2+w**2); R=rp+rm
        pl=lambda q,t: q+t if t>0 else rho**2/(q-t)            # q+t without cancellation, q=sqrt(rho^2+t^2)
        return R-s.half,(pl(rp,u)+pl(rm,w))/(2*R),(pl(rp,-u)+pl(rm,-w))/(2*R)
    def g(s,rho,z):
        r2,c,si=s.rth(rho,z); a,b,m=s.a1,s.a2,s.m0; Sg=r2+a*a*c+b*b*si      # m_1=d_phi1 vanishes for sin=0 (z>0), m_2 for cos=0 (z<0)
        G=mp.matrix(3,3); G[0,0]=-1+m/Sg; G[0,1]=G[1,0]=-m*a*si/Sg; G[0,2]=G[2,0]=-m*b*c/Sg
        G[1,1]=(r2+a*a)*si+m*a*a*si*si/Sg; G[2,2]=(r2+b*b)*c+m*b*b*c*c/Sg; G[1,2]=G[2,1]=m*a*b*si*c/Sg; return G
    def e2nu(s,rho,z):                     # ds^2_2 = Sigma(r^2dr^2/(R^2-ell^2)+dth^2) = Sigma/(R^2-ell^2cos^2 2th) (drho^2+dz^2)
        r2,c,si=s.rth(rho,z); Sg=r2+s.a1**2*c+s.a2**2*si; return Sg/((r2+s.half)**2-s.ell**2*(c-si)**2)
class CT(Metric):
    def __init__(s,a,b,c,k=1):
        s.a,s.b,s.c,s.k=map(mp.mpf,(a,b,c,k)); a,b,c,k=s.a,s.b,s.c,s.k; s.n=2*a*((1-b)*c+a*a*(b-c))/((1-b-a*a*(1+b))*(1-c))
        s.m=mp.sqrt((1-a*a)**2*(1-b)**3*(1+c)**2/((1-b-a*a*(1+b))**2*(1+b)*(1-c)**2))
        s.M=3*mp.pi*k*k*b*(1-c)/(2*(1-b)); s.J=[mp.pi*k**3*mp.sqrt(2*(1-a*a)*b*(1+b)*(b-c))*(1-c)/(1-b)**mp.mpf(1.5),mp.mpf(0)]
        w=mp.sqrt((1-b)*(b-c)/(2*(1-a*a)*b*(1+b)))/k; s.Om=[w/(1-c), w*a*(1-b-a*a*(1+b))/(2*((1-b)*c+a*a*(b-c)))]
        s.kap=2*mp.pi*mp.sqrt(2*c*(1-a*a)/(b*(1+b)))*(1-b)**2*(1+c)/((1-c)*((1-b)*c+a*a*(b-c)))/(8*mp.pi*k)
    def G(s,x): return (1-x*x)*(1+s.c*x)
    def H(s,x,y):
        a,b,c=s.a,s.b,s.c
        return 4*(1-b)*(1-c)*(1+b*x)*((1-b)*(1-c)-a*a*((1+b*x)*(1+c*y)+(b-c)*(1+y)))+a*a*(b-c)*(1+x)*(1+y)*((1+b)*(1+y)*((1-a*a)*(1-b)*c*(1+x)+2*a*a*b*(1-c))-2*b*(1-b)*(1-c)*(1-x))
    def F(s,x,y):
        a,b,c,k=s.a,s.b,s.c,s.k; G=s.G
        return 2*k*k/((1-a*a)*(x-y)**2)*(4*(1-c)**2*(1+b*x)*(1-b-a*a*(1+b*x))**2*G(y)-a*a*G(x)*(1+y)**2*((1-b-a*a*(1+b))**2*(1-c)**2*(1+b*y)
               -(1-a*a)*(1-b*b)*(1+c*y)*((1-a*a)*(b-c)*(1+y)+(1-3*b-a*a*(1+b))*(1-c))))
    def Jf(s,x,y):
        a,b,c,k=s.a,s.b,s.c,s.k
        return 4*k*k*a*(1-c)*(1+x)*(1+y)/((1-a*a)*(x-y))*(1-b-a*a*(1+b))*((1-b)*c+a*a*(b-c))*((1+b*x)*(1+c*y)+(1+c*x)*(1+b*y)+(b-c)*(1-x*y))
    def gxy(s,x,y):
        a,b,c,k=s.a,s.b,s.c,s.k; Hyx=s.H(y,x); Hxy=s.H(x,y); pre=2*k/Hyx*mp.sqrt(2*b*(1+b)*(b-c)/((1-a*a)*(1-b)))
        op=pre*(1-c)*(1+y)*(2*(1-b-a*a*(1+b*x))**2*(1-c)-a*a*(1-a*a)*b*(1-b)*(1-x)*(1+c*x)*(1+y))
        of=pre*a*(1-c)*(1+x)**2*(1+y)*(a**4*(1+b)*(b-c)+a*a*(1-b)*(-b+c*b+2*c)-(1-b)**2*c)
        w=[mp.mpf(1),-op,-of]; g=outer(w,w)*(-Hyx/Hxy); g[1,1]-=s.F(x,y)/Hyx; g[2,2]+=s.F(y,x)/Hyx; g[1,2]+=s.Jf(x,y)/Hyx; g[2,1]+=s.Jf(x,y)/Hyx; return g
    def rz(s,x,y): k2=s.k**2; return 2*k2*mp.sqrt(-s.G(x)*s.G(y))/(x-y)**2, k2*(1-x*y)*(2+s.c*(x+y))/(x-y)**2
    def e2nuxy(s,x,y):
        a,b,k=s.a,s.b,s.k; L=k*k*s.H(x,y)/(2*(1-a*a)*(1-b)**3*(x-y)**2)
        # drho^2+dz^2 = Xi (dx^2/G(x)-dy^2/G(y)),  Xi=G(x)(rho_x^2+z_x^2)
        rx=mp.diff(lambda t:s.rz(t,y)[0]**2,x)/(2*s.rz(x,y)[0]); zx=mp.diff(lambda t:s.rz(t,y)[1],x); return L/(s.G(x)*(rx**2+zx**2))
def relerr(A,B): return mp.mnorm(A-B,'f')/(1+mp.mnorm(B,'f'))
def axis_data(met,z,v):
    """f, omega, c^2 from the metric at distance eps from the axis"""
    g=met.g(eps,z); gv=mv(g,v); n=dot(v,gv); return n/eps**2,[t/n for t in gv],met.e2nu(eps,z)*eps**2/abs(n)
worst=mp.mpf(0); fails=0
def report(tag,val,tol=mp.mpf(10)**(-15)):
    global worst,fails
    val=abs(val); worst=max(worst,val); ok=val<tol; fails+=not ok
    if not ok: print('   !! ',tag,mp.nstr(val,5))
    return ok
def quad_omega(met,za,zb,v,shift=None):
    f=lambda z: mp.matrix(axis_data(met,z,v)[1]); return [mp.quad(lambda z:axis_data(met,z,v)[1][i],[za,zb]) for i in range(3)]
def test_MP(a1,a2,m0,ext):
    m=MP(a1,a2,m0,ext); L=m.ell; h=L/2; mu2=4*m.M/(3*mp.pi); v0=[0,0,1]; vn=[0,1,0]
    # sanity: det g=-rho^2, and vacuum equation d_rho U+d_z V=0
    r0,z0=mp.mpf('0.63'),mp.mpf('0.41'); report('det',mp.det(m.g(r0,z0))+r0**2)
    D=mp.mpf(10)**(-12); inv=lambda r,z:m.g(r,z)**-1
    U=lambda r,z:(m.g(r+D,z)-m.g(r-D,z))*inv(r,z)*(r/(2*D)); V=lambda r,z:(m.g(r,z+D)-m.g(r,z-D))*inv(r,z)*(r/(2*D)); D2=mp.mpf(10)**(-9)
    report('vacuum eq',mp.mnorm((U(r0+D2,z0)-U(r0-D2,z0)+V(r0,z0+D2)-V(r0,z0-D2))/(2*D2),'f'),mp.mpf(10)**(-10))
    chi=[4*J/mp.pi for J in m.J]
    if ext: rp=mp.sqrt(m.rp2); Om=[m.a1/(m.rp2+m.a1**2),m.a2/(m.rp2+m.a2**2)]
    else: Om=[m.a1/(m.rp2+m.a1**2),m.a2/(m.rp2+m.a2**2)]
    xi=[mp.mpf(1)]+Om; chh=[-(Om[0]*chi[0]+Om[1]*chi[1]),chi[0],chi[1]]
    report('mu2=ell+Om.chi/2',mu2-L-(Om[0]*chi[0]+Om[1]*chi[1])/2)
    # c=1 on both semi-infinite axes, kappa on the horizon
    for z in (-h-mp.mpf('0.7'),-h-5): report('c_L',axis_data(m,z,v0)[2]-1)
    for z in (h+mp.mpf('0.7'),h+5): report('c_R',axis_data(m,z,vn)[2]-1)
    z1,z2=-h,h
    if not ext:
        rp=mp.sqrt(m.rp2); kap=(m.rp2**2-m.a1**2*m.a2**2)/(rp*(m.rp2+m.a1**2)*(m.rp2+m.a2**2)); fh,omh,ch=axis_data(m,mp.mpf('0.23')*h,xi); report('kappa',ch*kap**2-1)
        # eta_h = 2 int omega_h dz = 2 ell dt - chihat
        q=quad_omega(m,z1,z2,xi); et=[2*L-chh[0],-chh[1],-chh[2]]; report('eta_h=2 ell dt-chihat',max(abs(2*a-b) for a,b in zip(q,et)),mp.mpf(10)**(-12))
    # b_0(z_1)=2 int_{-inf}^{z1}(eps-omega), b_n(z_n) from the asymptotic symmetry conditions = -2S_{0 1}.. ; compare with quadrature
    S=outer([2*L-chh[0],-chh[1],-chh[2]],xi)/2; bL=[2*S[0,2],2*S[1,2]]; bR=[-2*S[0,1],-2*S[2,1]]
    qL=[-2*mp.quad(lambda t:axis_data(m,z1-(1/t-1),v0)[1][i]/t**2,[0,0.05,1]) for i in (0,1)]; report('b_0(z_1)',max(abs(a-b) for a,b in zip(qL,bL)),mp.mpf(10)**(-10))
    qR=[2*mp.quad(lambda t:axis_data(m,z2+(1/t-1),vn)[1][i]/t**2,[0,0.05,1]) for i in (0,2)]; report('b_n(z_n)',max(abs(a-b) for a,b in zip(qR,bR)),mp.mpf(10)**(-10))
    XLi=lambda k:mp.matrix([[-1,0,bL[0]/(2*(k-z1))],[0,-1,bL[1]/(2*(k-z1))],[0,0,1/(2*(k-z1))]]); XR=lambda k:mp.matrix([[-1,bR[0],0],[0,2*(k-z2),0],[0,bR[1],-1]])
    F0=lambda k:-XLi(k)*(I3+outer([2*L-chh[0],-chh[1],-chh[2]],xi)/(2*(k-z2)))*XR(k)*C
    for z in (z1-mp.mpf('0.3'),z1-mp.mpf('2.7')):     # exact metric on the left axis: F_0=-g+f beta beta^T, beta(m_2)=1, f=g_22/rho^2, beta = b_0+eps_N
        g=m.g(eps,z); f=g[2,2]/eps**2; bz=[bL[i]+2*mp.quad(lambda t:axis_data(m,t,v0)[1][i],[z,z1]) for i in (0,1)]; be=[bz[0],bz[1],mp.mpf(1)]; gg=g.copy()
        for i in range(3): gg[i,2]=gg[2,i]=0
        report('product formula = exact metric (left axis)',relerr(F0(z),-gg+outer(be,be)*f),mp.mpf(10)**(-10))
    # pole radii, inequalities
    e=mp.mpf(10)**(-25)
    if ext: gm=m.g(e*mp.mpf(10)**(-12),-e); gp=m.g(e*mp.mpf(10)**(-12),e)
    else: gm=m.g(eps*e,z1+e); gp=m.g(eps*e,z2-e)
    RR=mp.sqrt(gm[1,1]*gp[2,2]); report('R_-R_+=8M/3pi',RR/(2*mu2)-1,mp.mpf(10)**(-10))
    return RR/(2*mu2)
def test_CT(a,b,c,solver=True):
    m=CT(a,b,c); x0,y0=mp.mpf('0.13'),-1-(1/m.c-1)*mp.mpf('0.37'); mu2=4*m.M/(3*mp.pi)
    r,z=m.rz(x0,y0); report('CT det',mp.det(m.gxy(x0,y0))/r**2+1)
    D=mp.mpf(10)**(-14); D2=mp.mpf(10)**(-10)
    A=lambda x,y:(m.gxy(x+D,y)-m.gxy(x-D,y))*(m.gxy(x,y)**-1)*(m.rz(x,y)[0]*mp.sqrt(-m.G(x)/m.G(y))/(2*D)); B=lambda x,y:(m.gxy(x,y+D)-m.gxy(x,y-D))*(m.gxy(x,y)**-1)*(m.rz(x,y)[0]*mp.sqrt(-m.G(y)/m.G(x))/(2*D))
    ex=(A(x0+D2,y0)-A(x0-D2,y0))/(2*D2); ey=(B(x0,y0+D2)-B(x0,y0-D2))/(2*D2); report('CT vacuum eq',mp.mnorm(ex+ey,'f')/mp.mnorm(ex,'f'),mp.mpf(10)**(-8))
    # cone factors from the metric: finite rod x=1, left axis x=-1, right axis y=-1, horizon y=-1/c
    e=mp.mpf(10)**(-20); vp=[mp.mpf(0),m.n,mp.mpf(1)]
    def cf(x,y,v): g=m.gxy(x,y); r=m.rz(x,y)[0]; return m.e2nuxy(x,y)*r**2/abs(dot(v,mv(g,v)))
    cp=cf(1-e,y0,vp); cl=cf(-1+e,y0,[0,0,1]); cr=cf(x0,-1-e,[0,1,0]); xi=[mp.mpf(1)]+m.Om; kk=cf(x0,-1/m.c+e,xi)
    report('CT c_L=1',cl-1); report('CT c_R=1',cr-1); report('CT c_+=1/m',cp*m.m**2-1); report('CT kappa',kk*m.kap**2-1)
    # pole radii: left pole (x=-1,y=-1/c): m_2 collapses, u=m_1.  right pole (x=1): v_+=(n,1) collapses, u with det(v_+,u)=+-1: u=(1,0)
    gm=m.gxy(-1+e,-1/m.c+e*e); gp=m.gxy(1-e,-1/m.c+e*e); Rm=mp.sqrt(gm[1,1]); Rp=mp.sqrt(gp[1,1]); up=m.n*Rm*Rp/(2*mu2); lo=Rm*Rp/(2*mu2*mp.sqrt(cp))
    out=[float(m.n),float(mp.sqrt(cp)),float(m.n*mp.sqrt(cp)),float(up),float(lo)]
    if up>1+mp.mpf(10)**(-15) or lo<1-mp.mpf(10)**(-15): report('INEQUALITY VIOLATED',mp.mpf(1))
    if solver:
        from axis_solver import solve
        chi=[float(4*J/mp.pi) for J in m.J]; r=solve([],[float(m.n)],[float(2*m.c),float(1-m.c)],chi)
        report('solver: c_+',mp.exp(mp.mpf(r['lc'][2])/2)/mp.sqrt(cp)-1,1e-7); report('solver: Omega',max(abs(r['x'][0]-m.Om[0]),abs(r['x'][1]-m.Om[1])),1e-7); report('solver: kappa',mp.exp(-mp.mpf(r['lc'][1])/2)/m.kap-1,1e-7)
    return out
if __name__=='__main__':
    print('A. Myers-Perry: R_-R_+/(8M/3pi)')
    for a1,a2,m0,ext in [('0.3','-0.5','1.7',False),('0.8','0.1','1.3',False),('0','0.4','1',False),('0','0','1',False),('0.3','-0.5',0,True),('0.7','0.2',0,True)]:
        print('  a1=%s a2=%s'%(a1,a2),'extremal' if ext else 'rho0^2=%s'%m0,mp.nstr(test_MP(a1,a2,m0,ext),15))
    print('B. Chen-Teo black lens / Emparan-Reall ring:   n=p, c_+, p c_-c_+, p R_-R_+/(8M/3pi) (<=1), R_-R_+/(c_-c_+ 8M/3pi) (>=1)')
    rng=np.random.default_rng(1); pars=[('0.3','0.4','0.2'),('0.2','0.6','0.6'),('0.55','0.3','0.05'),('0','0.5','0.2'),('0','0.3','0.3'),('0.1','0.9','0.7')]
    for _ in range(12): b=rng.uniform(.05,.95); c=rng.uniform(.03,b); a=rng.uniform(0,1)*np.sqrt((1-b)/(1+b)); pars.append((repr(float(a)),repr(float(b)),repr(float(c))))
    for a,b,c in pars: o=test_CT(a,b,c); print('  a=%-8.6s b=%-8.6s c=%-8.6s'%(a,b,c),' '.join('%.10f'%t for t in o))
    print('C. regular ALE black holes (horizon S^3, infinity L(2,1)), arXiv:2508.19415 eq.(2.16): a=3(1-c)/(3+5c), b=4c(3-c)/(5c^2-6c+9); finite rod l2=(1/2,1/2)')
    for c in ('0.1','0.35','0.6','0.9'):
        cc=mp.mpf(c); a=3*(1-cc)/(3+5*cc); b=4*cc*(3-cc)/(5*cc**2-6*cc+9); o=test_CT(a,b,cc); cl2=2*mp.mpf(o[1])       # cone factor of l2=v_+/2 is twice that of v_+=(1,1)
        report('ALE family: n=1',o[0]-1); report('ALE family regular: c(l2)=1',cl2-1); print('  c=%-5s n=%.10f  c_+(l2)=%.10f  -> regular;  ALE bound p c_-c_+ <= N reads %.6f <= 2;  p_norm R_-R_+/(8M/3pi)=%.6f'%(c,o[0],cl2,2*o[2],o[3]))
    # closed form scan of p c_+ = n/m for the Chen-Teo family, range I
    b=rng.uniform(0,1,2000000); c=b*rng.uniform(0,1,b.size); a=rng.uniform(0,1,b.size)*np.sqrt((1-b)/(1+b))
    r=2*a*((1-b)*c+a*a*(b-c))*np.sqrt(1+b)/((1-a*a)*(1-b)**1.5*(1+c)); print('closed-form scan of n/m over 2e6 points of range I: max = %.6f'%r.max())
    print('worst residual',mp.nstr(worst,3),' failures',fails)
