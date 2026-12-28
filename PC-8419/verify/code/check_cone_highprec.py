#!/usr/bin/env python3
"""Independent high-precision check of Lemma 7.1 together with (6.6), (6.7) (with U_0, sigma_0 != 0).

Written by an independent reader (a second AI agent which had only the text, not the code of this directory);
I changed only the header, the precision parameters and the final verdict.

u_b = (Y_b, N_b, m_b) of the past light cones of p in Schwarzschild-AdS is computed from the geodesics of the
optical metric (contour integrals in z_s, Gauss-Legendre quadrature, 30 digits) and inserted into the stationary
forms of (6.6) and (6.7) with the formulas of section 6.5.     usage: check_cone_highprec.py M r_p vartheta_0
"""
import mpmath as mp, sys
mp.mp.dps=30
args=sys.argv[1:] or ['1','2','0.7']
M,rp,vt0=(mp.mpf(a) for a in args)
print(f'M={args[0]}, r_p={args[1]}, direction vartheta_0={args[2]}')
zp=1/rp; F=lambda z:1+z*z-2*M*z**3; Fp=F(zp); fp=Fp/zp**2
xg,wg=[],[]
# Gauss-Legendre nodes on [0,1]
import mpmath
def gl(n):
    xs=[];ws=[]
    for i in range(1,n+1):
        x=mp.cos(mp.pi*(i-mp.mpf(1)/4)/(n+mp.mpf(1)/2))
        for _ in range(100):
            p0,p1=mp.mpf(1),x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<mp.mpf(10)**(-28): break
        xs.append((x+1)/2); ws.append(1/((1-x*x)*dp*dp))
    return xs,ws
GX,GW=gl(30)
def ints(zs,J):
    L=zp-zs; th=thJ=s=sJ=mp.mpf(0)
    for a,w in zip(GX,GW):
        u=zs+a*L; Fu=F(u); R=1-J*J*Fu; r=mp.sqrt(R)
        th+=w*L/r; thJ+=w*L/(R*r); s+=w*L/(Fu*r); sJ+=w*L*J/(R*r)
    return J*th,thJ,s,sJ      # theta, dtheta/dJ, s, ds/dJ at fixed z_s
def xJ(J): return (1-J*J)*ints(mp.mpf(0),J)[1]
def cJ(J): return mp.sqrt(1-J*J)*mp.sin(ints(mp.mpf(0),J)[0])
def data(zs,J):   # Bondi z and metric functions at complex z_s; J real
    th,thJ,s,sJ=ints(zs,J); R=mp.sqrt(1-J*J*F(zs)); xj=xJ(J); c=cJ(J)
    # J1 dvt = thJ dJ *R/sqrtF ; J2=sin th/sqrt F ; z^2=c x_J/( (F/zs^2) (thJ R/sqrtF)(sin th/sqrtF)) = zs^2 c xJ/(thJ R sin th)
    ratio=mp.sqrt(c*xj/(thJ*R*mp.sin(th))); z=zs*ratio
    e2B=c*thJ*R/(xj*mp.sin(th))
    return z,e2B,R,thJ,xj,sJ
def coeffs(J,nmax=4,K=36,rad=None):
    rad=rad or mp.mpf('0.25')*zp
    h=mp.mpf(10)**(-9)
    out={k:[mp.mpf(0)]*(nmax+1) for k in 'BUF'}
    for j in range(K):
        zs=rad*mp.expjpi(mp.mpf(2)*j/K)
        z,e2B,R,thJ,xj,sJ=data(zs,J)
        # dz/dz_s via 6th-order central differences (analytic function, step h): use complex Richardson
        def zz(a,b): return data(a,b)[0]
        d=mp.mpf('1e-6')
        z_zs=(45*(zz(zs+d,J)-zz(zs-d,J))-9*(zz(zs+2*d,J)-zz(zs-2*d,J))+(zz(zs+3*d,J)-zz(zs-3*d,J)))/(60*d)
        z_J=(45*(zz(zs,J+d)-zz(zs,J-d))-9*(zz(zs,J+2*d)-zz(zs,J-2*d))+(zz(zs,J+3*d)-zz(zs,J-3*d)))/(60*d)
        s_zs=-1/(F(zs)*R); s_z=s_zs/z_zs; s_x=(sJ-s_zs*z_J/z_zs)/xj
        f=F(zs)/zs**2; echi=-z*z*f*s_z; J1x=thJ*R/mp.sqrt(F(zs))/xj    # J1/x_vt
        U=-s_x/J1x**2; Fb=(z*z*f+e2B*U*U)/echi; B=mp.log(e2B)/2
        jac=z_zs*zs/K
        for n in range(nmax+1):
            for k,val in (('B',B),('U',U),('F',Fb)): out[k][n]+=val*jac/z**(n+1)
    return {k:[mp.re(a) for a in v] for k,v in out.items()}
J0=mp.sin(vt0)/mp.sqrt(Fp)
# sample in J, differentiate along x by finite differences in J (8th order) with chain rule
def samp(fn,J,d,n=4): return [fn(J+k*d) for k in range(-n,n+1)]
w1=[mp.mpf(1)/280,-mp.mpf(4)/105,mp.mpf(1)/5,-mp.mpf(4)/5,0,mp.mpf(4)/5,-mp.mpf(1)/5,mp.mpf(4)/105,-mp.mpf(1)/280]
cache={}
def cf(J):
    if J not in cache: cache[J]=coeffs(J)
    return cache[J]
d=mp.mpf('2e-3')
class Fun:  # function of J with derivative d/dx = (1/x_J) d/dJ via nested 8th-order differences
    def __init__(s,f): s.f=f
    def __call__(s,J): return s.f(J)
    def dx(s): return Fun(lambda J: sum(w*s.f(J+k*d) for w,k in zip(w1,range(-4,5)) if w)/d/xJ(J))
c=Fun(cJ); U0=Fun(lambda J:-J)
def memo(f):
    m={}
    def g(J):
        k=mp.nstr(J,30)
        if k not in m: m[k]=f(J)
        return m[k]
    return g
c.f=memo(c.f); 
tau=Fun(memo(lambda J:c.dx()(J)/c(J))); K=Fun(memo(lambda J:-(tau.dx()(J)+tau(J)**2)))
sig=Fun(memo(lambda J:(U0.dx()(J)-tau(J)*U0(J))/2))
co=memo(lambda J: coeffs(J))
P=Fun(memo(lambda J:2*(sig.dx()(J)+2*tau(J)*sig(J))))
N=Fun(memo(lambda J:3*co(J)['U'][3]+2*sig(J)*P(J))); m=Fun(memo(lambda J:-co(J)['F'][3]/2)); q=Fun(memo(lambda J:co(J)['B'][3]))
J=J0
print('expansion check: B0,B1-sig,B2,U0err,U1,U2-P/2,F1+U0p+tauU0:',[mp.nstr(a,3) for a in (co(J)['B'][0],co(J)['B'][1]-sig(J),co(J)['B'][2],co(J)['U'][0]-U0(J),co(J)['U'][1],co(J)['U'][2]-P(J)/2,co(J)['F'][1]+U0.dx()(J)+tau(J)*U0(J))])
p=sig(J); p1=sig.dx()(J); p2=sig.dx().dx()(J); p3=sig.dx().dx().dx()(J); T=tau(J); KK=K(J); U=U0(J); U1=U0.dx()(J); U2=U0.dx().dx()(J); K1=K.dx()(J); K2=K.dx().dx()(J)
LN=p*p*(U2+T*U1-(T*T+KK)*U)+U*(p*p2-T*p*p1-3*p1*p1)+6*T*p**3+9*p*p*p1-2*K1*p
terms=[-2*m.dx()(J),-U*N.dx()(J),-(2*U1+T*U)*N(J),-6*(q.dx()(J)+2*T*q(J)),LN]
print('N_b,m_b,q_b:',mp.nstr(N(J),8),mp.nstr(m(J),8),mp.nstr(q(J),8))
print('(6.6) stationary: terms',[mp.nstr(t,8) for t in terms],' sum',mp.nstr(sum(terms),5)); r1=abs(sum(terms))/max(abs(t) for t in terms)
l2=U*(p3/2+mp.mpf(7)/4*T*p2+(T*T/4-mp.mpf(3)/2*KK)*p1+(-T**3-mp.mpf(3)/2*T*KK)*p)+U1*(mp.mpf(5)/4*p2+mp.mpf(11)/4*T*p1+(T*T-KK/2)*p)+U2*(p1+T*p)-2*p*p*(T*T+KK)+p*(T*p1/4+p2/4)-p1*p1/4
l4=-T*K1/4-K2/4
Lm=mp.mpf(3)/2*p**4+l2+l4
terms=[-U*m.dx()(J),-mp.mpf(3)/2*(U1+T*U)*m(J),-3*p*q(J),-(N.dx()(J)+T*N(J))/4,(U*p1+(U1+T*U)*p/2)**2,Lm]
print('(6.7) stationary: terms',[mp.nstr(t,8) for t in terms],' sum',mp.nstr(sum(terms),5)); r2=abs(sum(terms))/max(abs(t) for t in terms)
ok = r1 < 1e-10 and r2 < 1e-10
print('relative residuals', mp.nstr(r1,3), mp.nstr(r2,3), ' -> ', 'PASS' if ok else 'FAIL')
raise SystemExit(0 if ok else 1)
