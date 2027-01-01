# scalar exchange with accumulating poles (A): branch points near t=m_2^2=1/2, and formula (4) of 6.1 near the pole of f_1
import mpmath as mp
mp.mp.dps=40
g=mp.euler
psi=mp.digamma
# zeros: psi(x)=v, v=-2g-psi(y), x=s/(s-1), y=t/(t-1). critical points psi'(x_c)=0 near x=-n
print('A: branch points t_c near m_2^2=1/2 (y=-1): zero function value f=x_c/(x_c-1) -> 1')
for n in (1,3,10,30,100,300,1000,3000,10000):
    f=lambda x: mp.polygamma(1,x)
    # psi'(x)=psi'(1-x)*(-1)... reflection: psi'(1-x)+psi'(x)=pi^2/sin^2(pi x); small psi'(1-x)~1/n => sin^2(pi x)=pi^2/psi'(1-x) large => |Im x| ~ log(n)/2pi
    x0=mp.mpc(-n+0.5, mp.log(4*mp.pi**2*(n+1))/(2*mp.pi))
    try: xc=mp.findroot(f,x0)
    except Exception: xc=mp.findroot(f,x0+0.1j)
    vc=psi(xc)
    # y near -1: psi(y)=-2g-v
    y=mp.findroot(lambda y: psi(y)+2*g+vc,-1+1/(2*g+vc))
    t=y/(y-1); print('  n=%6d: |psi1|=%s  t_c-1/2=%s |.|=%s  f-1=%s'%(n,mp.nstr(abs(f(xc)),2),mp.nstr(t-0.5,6),mp.nstr(abs(t-0.5),5),mp.nstr(xc/(xc-1)-1,5)))
# formula (4): N/(A Q_k) = (s-1)^{p_k} e^{h_k} on S_nu x K_nu.  O = disc about t_a (f_1 has a simple pole at t_a), A=t-t_a
ta=mp.findroot(lambda t: psi(t/(t-1))+g,mp.mpf('0.361982')); print('t_a=',mp.nstr(ta,20))
d=lambda s: mp.rgamma(s/(s-1))
N=lambda s,t: (psi(s/(s-1))+psi(t/(t-1))+2*g)*d(s)*d(t)
def xzeros(t,k):
    v=-2*g-psi(t/(t-1)); out=[]
    # x_{-1} near 1 (f_1), x_n in (-n-1,-n) for real v, continued to complex v by Newton in small steps
    v0=mp.re(v)
    def real_root(a,b):
        lo,hi=a,b
        for _ in range(140):
            m=(lo+hi)/2
            if psi(m)>v0: hi=m
            else: lo=m
        return (lo+hi)/2
    st=[real_root(mp.mpf('1e-30'),mp.mpf(50))]+[real_root(-n-1+mp.mpf('1e-30'),-n-mp.mpf('1e-30')) for n in range(k-1)]
    for x in st:
        for m in range(1,9):
            w=v0+(v-v0)*m/8
            for _ in range(12): x-= (psi(x)-w)/mp.polygamma(1,x)
        out.append(x)
    return out
def winding(fun,c,r,n=600):
    tot=mp.mpf(0); z=fun(c+r)
    for k in range(1,n+1):
        z2=fun(c+r*mp.expjpi(mp.mpf(2*k)/n)); tot+=mp.arg(z2/z); z=z2
    return tot/(2*mp.pi)
for tt in (ta+mp.mpf('0.02'),ta-mp.mpf('0.03'),ta+mp.mpc(0,'0.03'),ta+mp.mpf('1e-9')):
    row=[]
    for k in (6,9,14):
        xs=xzeros(tt,k)
        def R(s):
            r=N(s,tt)/(tt-ta)
            for x in xs: r/= (s-x/(x-1))
            return r
        # inner circle radius 0.2 (contains the zeros x_n with n>=5: 1/(n+1)<0.2), outer radius 3
        row.append((k,mp.nstr(winding(R,mp.mpf(1),mp.mpf('0.23')),6),mp.nstr(winding(R,mp.mpf(1),mp.mpf(3)),6)))
    print('t-t_a=%s: (k, winding of N/(A Q_k) on |s-1|=0.23, on |s-1|=3):'%mp.nstr(tt-ta,4),row)
