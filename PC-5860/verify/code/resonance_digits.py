"""Thousands of digits of a resonant parameter z_{l,n}: y=(1-x)*sum_k a_k (1-x)^k is the solution of (H_z-E n(n+1))y=0 regular at x=1
(Frobenius recurrence, high-precision midpoint arithmetic, NOT interval-certified; validated by recomputation at higher precision
and against the independent collocation solver of kds.py); resonance <=> y(0)=0 (l odd) or y'(0)=0 (l even).   usage: resonance_digits.py l,n digits"""
import sys, time
from flint import arb, arb_series, ctx
def params(z): lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); return lam,d,z-lam
def frob(z,n,par,terms,x=0):
    """returns y or y' (d/dx) at x for parity par (0 even: y', 1 odd: y) ; u=1-x"""
    lam,d,E=params(z); nu=E*n*(n+1)
    # p0(1-u)=u(2-u)(1+d(1-u)^2)=u*g(u), g=(2-u)(1+d-2du+du^2); multiply ODE by e*o=(1+dx^2)(1-x^2)/... : V has 4(1+d)^2x^2/p0
    # -(p0 y')' + (4-4d-2lam+2d x^2-nu) y + 4(1+d)^2 x^2/p0 y=0  -> multiply by p0: polynomial coefficients in u
    e0=1+d
    g=[2*e0,-4*d-e0,2*d+2*d,-d]            # (2-u)(e0-2du+du^2) = 2e0 + u(-4d-e0) + u^2(2d+2d) - d u^3
    p=[arb(0)]+g                            # p0 = u g
    dp=[g[0],2*g[1],3*g[2],4*g[3]]          # p0_u
    q=[4-4*d-2*lam+2*d-nu,-4*d,2*d]         # const part with x^2=(1-u)^2
    K=4*e0**2; 
    def mul(a,b):
        r=[arb(0)]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): r[i+j]+=u*v
        return r
    # -p0^2 y'' - p0 p0' y' + (p0 q + K(1-u)^2) y = 0 ;  y=sum a_k u^{k+1}
    c2=mul(p,p); c1=mul(p,dp); c0=mul(p,q); c0[0]+=K; c0[1]-=2*K; c0[2]+=K
    c2=c2[2:]; c1=c1[1:]                    # p^2=u^2*..., p p'=u*...
    L=max(len(c2),len(c1),len(c0)); pad=lambda a:a+[arb(0)]*(L-len(a)); c2,c1,c0=map(pad,(c2,c1,c0))
    a=[arb(1)]; u=arb(1)-x; S=arb(1)*u; dS=arb(1); up=u
    for k in range(1,terms):
        s=arb(0)
        for i in range(1,min(L,k+1)):
            m=k-i+1; s+=a[k-i]*(c0[i]-m*(m-1)*c2[i]-m*c1[i])
        m=k+1; den=c0[0]-m*(m-1)*c2[0]-m*c1[0]; ak=arb((-s/den).mid()); a.append(ak)
        if len(a)>L+2: a[k-L-2]=None
        dS+=ak*(k+1)*up; up=up*u; S+=ak*up
    last=abs(ak*up)*terms
    return (S if par else -dS), last
def solve(l,n,z0,digits):
    ctx.prec=80; z=arb(z0); target=int(digits*3.33)+60; par=l%2
    rate=lambda z: min(2.0,abs(1-1/complex(float(params(z)[1]))**0.5*(1j)) if float(params(z)[1])>0 else (1/abs(float(params(z)[1])))**0.5-1)
    import math; R=rate(z); prec=120; h=arb(10)**(-12)
    f=lambda z,prec: frob(z,n,par,int(prec*math.log(2)/math.log(R))+40)[0]
    ctx.prec=prec; a=arb(z0); b=a+h; fa=arb(f(a,prec).mid()); fb=arb(f(b,prec).mid()); 
    while True:
        ctx.prec=prec; c=arb((b-fb*(b-a)/(fb-fa)).mid()); err=abs(float((c-b).log().mid()/math.log(2))) if False else None
        dz=abs(c-b); a,fa=b,fb; b=c
        bits=-float((dz.log()/arb(2).log()).mid()) if float(dz)!=0 or True else prec
        if bits>target*0.62 and prec>=target: 
            fb=arb(f(b,prec).mid()); c=arb((b-fb*(b-a)/(fb-fa)).mid()); return c, prec
        prec=min(target,max(prec,int(bits*1.7)+80)); ctx.prec=prec; fb=arb(f(b,prec).mid())
if __name__=='__main__':
    l,n=map(int,sys.argv[1].split(',')); digits=int(sys.argv[2]); z0={(2,3):'0.69682756988831176',(3,2):'1.6421035661491643'}[(l,n)]
    t=time.time(); z,prec=solve(l,n,z0,digits); ctx.prec=prec; s=z.str(digits,radius=False); open(sys.argv[3],'w').write(s+'\n'); print(l,n,s[:70],'... digits',digits,'%.1fs'%(time.time()-t))
