"""Referee check of 6.6: Delta_n(tau)=(x1-x2)^2 from contour integrals (power sums), winding number of Delta_n on |tau|=eps,
zeros of Delta_n by a secant iteration, monodromy around t*_n by continuation, sign argument on the real axis, asymptotic constant."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, sys
mp.mp.dps=30
h=mp.mpf(1)/2; pi=mp.pi
lg=mp.loggamma; dg=mp.digamma
def Z_dZ(n,x,t):
    """Z(n+x,t) and d/dx, n odd integer: uses sin(pi(n+x+a))=-sin(pi(x+a))"""
    s=n+x; L=mp.log(s)
    S1,C1=-mp.sinpi(x+t),-mp.cospi(x+t)
    S2,C2=-mp.sinpi(x+t/2),-mp.cospi(x+t/2)
    st=mp.sinpi(t)
    A=(t-3*h)**2*(s-3*h)**2*mp.exp(lg(s+t)-lg(s)-(t+2)*L); dA=A*(2/(s-3*h)+dg(s+t)-dg(s)-(t+2)/s)
    B=(t+h)**2*(s+h)**2*mp.exp(lg(s/2+t)-lg(s/2)-(t+2)*L); dB=B*(2/(s+h)+dg(s/2+t)/2-dg(s/2)/2-(t+2)/s)
    C=(t+h)**2*mp.sqrt(pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*(s+h)**2*mp.exp(lg(s+t/2)-lg(s)-(t+2)*L); dC=C*(2/(s+h)+dg(s+t/2)-dg(s)-(t+2)/s)
    return A*S1+B*(S1+st)+C*S2, dA*S1+A*pi*C1+dB*(S1+st)+B*pi*C1+dC*S2+C*pi*C2
def sums(n,t,rad,K=48):
    p0=p1=p2=mp.mpc(0)
    for k in range(K):
        x=rad*mp.expjpi(2*mp.mpf(k)/K); z,dz=Z_dZ(n,x,t); g=dz/z*x/K
        p0+=g; p1+=g*x; p2+=g*x*x
    return p0,p1,p2
def Delta(n,t,rad,K=48):
    p0,p1,p2=sums(n,t,rad,K); return p0,2*p2-p1**2,p1
b=mp.sqrt(2)/pi**2
# leading perturbation of Z at t=3/2: 4 sqrt(pi) 2^{3/2}/Gamma(-1/4) * (-sin(3pi/4)) n^{-3/4}
d0=4*mp.sqrt(pi)*mp.mpf(2)**(3*h)/mp.gamma(-mp.mpf(1)/4)*(-mp.sinpi(mp.mpf(3)/4))
cst=mp.sqrt(b*d0/(1+b))
print("predicted: Z=Phi+%s n^(-3/4)+..., t*_n = 3/2 +- i*%s*n^(-3/8)(1+o(1))"%(mp.nstr(d0,8),mp.nstr(cst,8)))
for n in (5,17,65,257,1025,4097,16385,65537,262145):
    est=cst*mp.mpf(n)**(-mp.mpf(3)/8)
    rad=mp.mpf('0.25') if n>33 else mp.mpf('0.45')
    K=64
    # winding number of Delta_n on |tau|=eps, eps=1.6*estimate
    eps=min(1.6*est,mp.mpf('0.6')); M=40; W=0; prev=None; ok=True
    vals=[]
    for k in range(M+1):
        t=3*h+eps*mp.expjpi(2*mp.mpf(k)/M)
        rr=min(rad,mp.mpf('0.45')); p0,D,p1=Delta(n,t,max(rr,min(3*eps,mp.mpf('0.6'))),K)
        if abs(p0-2)>1e-6: ok=False
        vals.append(D)
    for k in range(M): W+=mp.arg(vals[k+1]/vals[k])
    W/=2*pi
    # secant for the zero in the upper half plane
    R=max(rad,min(3*est,mp.mpf('0.6')))
    t0,t1=3*h+1j*est,3*h+1j*est*mp.mpf('1.05')
    f0,f1=Delta(n,t0,R,K)[1],Delta(n,t1,R,K)[1]
    for _ in range(40):
        t2=t1-f1*(t1-t0)/(f1-f0); t0,f0=t1,f1; t1=t2; f1=Delta(n,t1,R,K)[1]
        if abs(t1-t0)<mp.mpf(10)**-20: break
    ts=t1; p1=sums(n,ts,R,K)[1]; xs=p1/2
    z,dz=Z_dZ(n,xs,ts)
    # derivative of Delta at the zero (simple?)
    e=mp.mpf(10)**-8; dD=(Delta(n,ts+e,R,K)[1]-Delta(n,ts-e,R,K)[1])/(2*e)
    print("n=%7d: two zeros in |x|<R on the whole circle |tau|=%s: %s, winding number of Delta_n: %s; t*=%s, x*=%s; |Z|=%s,|Z_x|=%s; Delta_n'(t*)=%s; |t*-3/2|n^(3/8)=%s"%(n,mp.nstr(eps,3),ok,mp.nstr(W,8),mp.nstr(ts,10),mp.nstr(xs,5),mp.nstr(abs(z),2),mp.nstr(abs(dz),2),mp.nstr(dD,4),mp.nstr(abs(ts-3*h)*mp.mpf(n)**(mp.mpf(3)/8),7)))
    sys.stdout.flush()
# sign argument
print("sign argument, real tau: min over tau of Z(n,t), max of Z(n+-1/4,t), min of Delta_n")
for n in (65,257,1025,16385):
    T=[mp.mpf(k)/200 for k in range(-10,11)]
    print("  n=%d, |tau|<=0.05: min Z(n,t)=%s, max Z(n+1/4)=%s, max Z(n-1/4)=%s, min Delta_n=%s"%(n,mp.nstr(min(mp.re(Z_dZ(n,mp.mpf(0),3*h+a)[0]) for a in T),4),mp.nstr(max(mp.re(Z_dZ(n,h/2,3*h+a)[0]) for a in T),4),mp.nstr(max(mp.re(Z_dZ(n,-h/2,3*h+a)[0]) for a in T),4),mp.nstr(min(mp.re(Delta(n,3*h+a,mp.mpf('0.25'))[1]) for a in T),4)))
# monodromy around t*_n : continue both zeros once around a small circle
def newton(n,x,t):
    for _ in range(50):
        z,dz=Z_dZ(n,x,t); d=z/dz; x-=d
        if abs(d)<mp.mpf(10)**-22: return x
    return x
for n,ts in ((65,None),(1025,None)):
    est=cst*mp.mpf(n)**(-mp.mpf(3)/8); R=mp.mpf('0.45'); K=64
    t0,t1=3*h+1j*est,3*h+1j*est*mp.mpf('1.05'); f0,f1=Delta(n,t0,R,K)[1],Delta(n,t1,R,K)[1]
    for _ in range(40):
        t2=t1-f1*(t1-t0)/(f1-f0); t0,f0=t1,f1; t1=t2; f1=Delta(n,t1,R,K)[1]
        if abs(t1-t0)<mp.mpf(10)**-20: break
    ts=t1; r=est/4; N=120; t=ts+r; p0,D,p1=Delta(n,t,R,K); a=(p1+mp.sqrt(D))/2; c=(p1-mp.sqrt(D))/2; a=newton(n,a,t); c=newton(n,c,t); A,C=a,c
    for k in range(1,N+1):
        t=ts+r*mp.expjpi(2*mp.mpf(k)/N); a=newton(n,a,t); c=newton(n,c,t)
    print("  n=%d: one turn around t* (radius %s): |x1'-x2|=%s, |x2'-x1|=%s, |x1-x2|=%s -> the two zeros are exchanged: %s"%(n,mp.nstr(r,3),mp.nstr(abs(a-C),2),mp.nstr(abs(c-A),2),mp.nstr(abs(A-C),4),abs(a-C)<1e-15 and abs(c-A)<1e-15))
