# End-to-end test of Sections 6-8 for n=1: hole displaced by R in de Sitter. Solve L u' = -E' + lambda' Theta, <u',Theta>=0 (l=1 mode),
# compare c_* lambda' with 16 pi (formula of Prop 8.2: c_* lambda = -16 pi gamma/A, gamma=-R/(1-R^4/16))
import numpy as np, sympy as sp, pickle, sys
from math import factorial
from numpy.polynomial import chebyshev as Ch
LD=np.longdouble
class TS: # truncated Taylor series in rho, coefficients c[k]=f^(k)/k!
    K=6
    def __init__(s,c): s.c=c
    @staticmethod
    def const(v,like): 
        c=np.zeros_like(like.c); c[0]=v; return TS(c)
    def _w(s,o): return o if isinstance(o,TS) else TS.const(o,s)
    def __add__(s,o): return TS(s.c+s._w(o).c)
    __radd__=__add__
    def __neg__(s): return TS(-s.c)
    def __sub__(s,o): return s+(-s._w(o))
    def __rsub__(s,o): return s._w(o)-s
    def __mul__(s,o):
        o=s._w(o); r=np.zeros_like(s.c)
        for i in range(TS.K+1):
            for j in range(i+1): r[i]+=s.c[j]*o.c[i-j]
        return TS(r)
    __rmul__=__mul__
    def inv(s):
        r=np.zeros_like(s.c); r[0]=1/s.c[0]
        for i in range(1,TS.K+1): r[i]=-sum(s.c[j]*r[i-j] for j in range(1,i+1))/s.c[0]
        return TS(r)
    def __truediv__(s,o): return s*s._w(o).inv()
    def __rtruediv__(s,o): return s._w(o)*s.inv()
    def __pow__(s,n):
        r=s
        for _ in range(n-1): r=r*s
        return r
    def exp(s):
        r=np.zeros_like(s.c); r[0]=np.exp(s.c[0])
        for i in range(1,TS.K+1): r[i]=sum(j*s.c[j]*r[i-j] for j in range(1,i+1))/i
        return TS(r)
    def d(s,o=1):
        c=s.c
        for _ in range(o):
            r=np.zeros_like(c); 
            for i in range(TS.K): r[i]=(i+1)*c[i+1]
            c=r
        return TS(c)
    def v(s,o=0): return s.c[o]*factorial(o)
def chi(u):
    # smooth cut-off as TS
    t=u.c[0]
    lo=t<=1+LD(1e-3); hi=t>=2-LD(1e-3); mid=~(lo|hi)
    out=np.zeros_like(u.c); out[0,lo]=1
    if mid.any():
        w=TS(u.c[:,mid]); a=(-1/(2-w)).exp(); b=(-1/(w-1)).exp(); q=a/(a+b); out[:,mid]=q.c
    return TS(out)
tabD,tabG,tabL=pickle.load(open('general_l1.pkl','rb'))
S_=[sp.Symbol(a) for a in ('n0','n1','n2','h0','h1','h2','p0','p1','p2')]
lam=lambda e: sp.lambdify(S_,e,'numpy')
fD=[[[lam(c) for c in u] for u in e] for e in tabD]; fG=[[[lam(c) for c in u] for u in e] for e in tabG]; fL=[[[lam(c) for c in u] for u in e] for e in tabL]
def solve(m,deg=22,nu=-0.1,b=0.5,wcont=1e4,sub=5,verbose=False,r1=None):
    m=LD(m); r1=np.sqrt(m) if r1 is None else LD(r1)
    t0,t1=np.log(m/2),np.log(LD(2))
    zones=[(np.log(4*m),np.log(8*m)),(np.log(r1),np.log(2*r1)),(np.log(LD(.5)),np.log(LD(1)))]
    br=[t0]
    for (a,c) in zones+[(t1,t1)]:
        L=a-br[-1]; k=max(1,int(np.ceil(float(L)/0.8)))
        br+= [br[-1]+L*(i+1)/k for i in range(k)]
        if c>a: br+=[a+(c-a)*(i+1)/sub for i in range(sub)]
    br=np.array(br,LD); ne=len(br)-1
    nq=2*deg+6; y=np.cos(np.pi*(np.arange(nq)+.5)/nq)
    n1=deg+1
    TT=[np.stack([Ch.chebval(y,Ch.chebder(np.eye(n1)[j],o)) if j>=o else np.zeros(nq) for j in range(n1)],1) for o in range(3)]
    TT=[Ch.chebvander(y,deg)]+[np.stack([Ch.chebval(y,np.atleast_1d(Ch.chebder(np.eye(n1)[j],o))) for j in range(n1)],1) for o in (1,2)]
    ncol=ne*4*n1+1; rows=[];rhs=[]; orth=np.zeros(ncol)
    cst=0
    vals={}
    for e in range(ne):
        hl=(br[e+1]-br[e])/2; t=br[e]+(LD(1)*y+1)*hl; rho=np.exp(t)
        c=np.zeros((TS.K+1,nq),LD); c[0]=rho; c[1]=1; x=TS(c)
        H=0.5/x; Phi=1+x*x*LD(.25); N0=(1-x*x*LD(.25))/Phi; c0=chi(2*x)
        psi=1+m*c0*H; phi=1-m*c0*H; q=phi/psi
        no=N0*N0*q*q; So=psi**4/(Phi*Phi)
        ni=((1-m*H)/(1+m*H))**2; Si=(1+m*H)**4
        ca=chi(x/r1); n=ca*ni+(1-ca)*no; S=ca*Si+(1-ca)*So; p=S*x*x
        # d/dR at fixed z acting on background functions only
        dps=m*c0.d()*H; dph=-m*c0.d()*H; dq=dph/psi-phi*dps/(psi*psi)
        dn=2*N0*N0.d()*q*q+2*N0*N0*q*dq; dS=4*psi**3*dps/(Phi*Phi)-2*psi**4*Phi.d()/(Phi**3)
        ze=chi(x/LD(b)); fa=S*(1-ze); fb=S*(1-ze)*x
        bg=[n.v(),n.v(1),n.v(2),S.v(),S.v(1),S.v(2),p.v(),p.v(1),p.v(2)]
        # k' = K_z - Lie_V g ; need TS of k': build Lie components directly: tautau: n' a/h ; rhorho: 2a'-h'/h a ; mixed: a+b'-p'/p b ; Omega: -2b + p' a/h
        k0=(1-ca)*dn-n.d()*fa/S; k1=(1-ca)*dS-(2*fa.d()-S.d()/S*fa); k2=-(fa+fb.d()-p.d()/p*fb); k3=(1-ca)*dS*x*x-(-2*fb+p.d()*fa/S)
        kk=[k0,k1,k2,k3]
        if verbose and e==ne//2:
            # check Lie table vs. direct
            pass
        Ep=[sum(np.asarray(fD[i][j][0](*bg))*kk[j].v()+np.asarray(fD[i][j][1](*bg))*kk[j].v(1)+np.asarray(fD[i][j][2](*bg))*kk[j].v(2) for j in range(4)) for i in range(4)]
        # Theta: T in units M=1: A=1/rh^2,B=2/rh^2,I=2/rh (k_{r.}), J=-2/rh^2 ; physical T_a=m*T(y); g=m^2 g_S
        yy=rho/m; rh=yy*(1+1/(2*yy))**2; fs=1-2/rh; cT=chi(x/(4*m)).v()
        drdy=1-1/(4*yy**2)
        # components in (tau,rho): T_tautau dtau^2 = m*(2A fs)*(dtau_S)^2 = m*2A fs/m^2 ; T_rhorho = m*(B/fs)*(drdy/m)^2 ; T_rho. = m*I*drdy/m ; T_Omega= m*rh^2*J
        Th=[2*fs/rh**2/m, 2/rh**2/fs*drdy**2/m, 2/rh*drdy, -2*m*np.ones_like(rh)]
        Nn=np.sqrt(n.v()); hh=S.v(); pp=p.v()
        w=np.minimum(1,m+rho)
        # normalised unknowns -> k
        sc=[2*n, S, None, p]
        # sqrt(n): use TS sqrt through log-exp free Newton: build by series
        def tsqrt(a):
            r_=np.zeros_like(a.c); r_[0]=np.sqrt(a.c[0])
            for i in range(1,TS.K+1): r_[i]=(a.c[i]-sum(r_[j]*r_[i-j] for j in range(1,i)))/(2*r_[0])
            return TS(r_)
        sc[2]=tsqrt(n)*S*x
        # weight w^nu included: unknown u = w^nu * v ; w=m+rho (smooth) 
        wn=(m+x); lw=None
        # (m+rho)^nu as TS
        pwc=np.zeros_like(x.c); pwc[0]=(m+rho)**LD(nu)
        for i in range(1,TS.K+1): pwc[i]=pwc[i-1]*(LD(nu)-i+1)/i/(m+rho)
        W=TS(pwc); sc=[W*q_ for q_ in sc]
        enorm=[n.v(),hh,np.sqrt(hh*pp),pp]
        wt=(m+rho)**(LD(2)-LD(nu))
        qw=np.sqrt(np.pi/nq*np.sqrt(1-y**2)*float(hl))*np.sqrt(np.asarray(Nn,float))
        blk=np.zeros((4*nq,ncol))
        J1=1/(hl*rho); # dy/drho
        for i in range(4):
            for j in range(4):
                a0,a1,a2=[np.asarray(fG[i][j][o](*bg),LD)*np.ones(nq,LD) for o in range(3)]
                s0,s1,s2=sc[j].v(),sc[j].v(1),sc[j].v(2)
                # k=s*v ; v(rho)=poly(y(t)) ; v'=J1 v_y ; v''=J1^2 v_yy - v_y*J1/rho
                C0=a0*s0+a1*s1+a2*s2; C1=a1*s0+2*a2*s1; C2=a2*s0
                f_=wt/enorm[i]
                B0=(f_*C0); B1=f_*(C1*J1-C2*J1/rho); B2=f_*C2*J1**2
                blk[i*nq:(i+1)*nq,(e*4+j)*n1:(e*4+j+1)*n1]=(np.asarray(B0*qw,float)[:,None]*TT[0]+np.asarray(B1*qw,float)[:,None]*TT[1]+np.asarray(B2*qw,float)[:,None]*TT[2])
            blk[i*nq:(i+1)*nq,-1]=np.asarray(-wt/enorm[i]*qw*cT*Th[i],float)*float(1/m**LD(1-nu))   # lambda' scaled: lam = m^{-(1-nu)}*lt
            rhs.append(np.asarray(-wt/enorm[i]*qw*Ep[i],float))
        rows.append(blk)
        # orthogonality <u,Theta> dv ; dv=N*sqrt(h)*p drho ; int Y^2=4pi/3 ; int |dY|^2=8pi/3
        dv=Nn*np.sqrt(hh)*pp*(np.pi/nq*np.sqrt(1-y**2)*hl*rho)
        gi=[1/n.v()**2,1/hh**2,2/(hh*pp),2/pp**2]; ang=[4*np.pi/3,4*np.pi/3,8*np.pi/3,4*np.pi/3]
        for j in range(4):
            orth[(e*4+j)*n1:(e*4+j+1)*n1]+=np.asarray((dv*gi[j]*ang[j]*cT*Th[j]*sc[j].v()/m**LD(1+nu))[:,None]*TT[0],float).sum(0)
        cst+=float(sum((dv*gi[j]*ang[j]*cT*Th[j]*Th[j]).sum() for j in range(4))/m)  # = B M_* c_* /m = c_*
    A=np.concatenate(rows,0); R=np.concatenate(rhs)
    # continuity
    con=[]
    one=np.ones(n1); sg=(-1.)**np.arange(n1); jj=np.arange(n1)**2.
    for e in range(ne-1):
        hl0=float(br[e+1]-br[e])/2; hl1=float(br[e+2]-br[e+1])/2
        for j in range(4):
            r_=np.zeros(ncol); r_[(e*4+j)*n1:(e*4+j+1)*n1]=one; r_[((e+1)*4+j)*n1:((e+1)*4+j+1)*n1]=-sg; con.append(r_*wcont)
            r_=np.zeros(ncol); r_[(e*4+j)*n1:(e*4+j+1)*n1]=jj/hl0; r_[((e+1)*4+j)*n1:((e+1)*4+j+1)*n1]=jj*sg/hl1; con.append(r_*wcont)
    con.append(orth*wcont)
    AA=np.concatenate([A,np.array(con)],0); RR=np.concatenate([R,np.zeros(len(con))])
    cs=np.sqrt((AA**2).sum(0)); sol,res,rk,sv=np.linalg.lstsq(AA/cs,RR,rcond=1e-15); sol=sol/cs
    lamp=sol[-1]*float(1/m**LD(1-nu))
    resid=np.linalg.norm(AA@sol-RR)/np.linalg.norm(RR)
    # sup of |u| w^-nu
    U=sol[:-1].reshape(ne,4,n1); umax=max(np.abs(TT[0]@U[e,j]).max() for e in range(ne) for j in range(4))
    return lamp,cst,resid,umax,ne,AA.shape
if __name__=='__main__':
    # direct c_*
    from scipy.integrate import quad
    def ig(yv):
        rh=yv*(1+1/(2*yv))**2; f=1-2/rh; c=np.zeros((TS.K+1,1),LD); c[0]=yv/4; ch=float(chi(TS(c)).c[0,0]); J=1-1/(4*yv**2)
        A,B,I,Jc=1/rh**2,2/rh**2,2/rh,-2/rh**2
        return ch*((4*A*A+B*B+2*Jc*Jc)*4*np.pi/3+2*f*I*I/rh**2*8*np.pi/3)*rh**2*J
    cs=quad(ig,.5,4)[0]+quad(ig,4,8,limit=200)[0]
    print('c_* =',cs)
    for m in [float(a) for a in sys.argv[1:]]:
        for deg in (14,20):
            l,c,re,um,ne,sh=solve(m,deg=deg)
            print('m=%.0e deg=%d elements=%d c_*(quad on glued metric)=%.8f  c_* lambda_R/(16pi)=%.8f   rel.resid=%.1e  sup w^-nu|u_R|=%.3e  /eps(=r1^(1-nu))=%.3f'%(m,deg,ne,c,l*cs/(16*np.pi),re,um,um/m**0.55),flush=True)
