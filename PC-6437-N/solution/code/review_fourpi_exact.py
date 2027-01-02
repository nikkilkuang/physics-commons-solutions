# independent check of the constant 4 pi in (7.1),(7.2),(a), and of (b) (Jensen step), with the exact radial model
#   Lap u = 1/2 u |S|^2 on the unit disc, u=1 on the boundary, |S|=s0 on r<delta, 0 outside.
# u = A I0(k r/delta) for r<delta (k = s0 delta/sqrt2), u = 1 + (Lam/4pi) log r outside,  Lam = int u|S|^2.
from mpmath import mp, mpf, besseli, log, pi, sqrt, exp, quad
mp.dps=40
print(' log10(1/delta)   k       min u      Lam1      E/(4pi)   1-E/4pi   potential check   E->4pi?  log||S||_4*Lam1/(4pi*kappa)')
for L in [3,10,30,100,300,1000,10000]:
    for k in [mpf('0.05'),mpf('0.3'),mpf(1),mpf(5)]:
        d=mpf(10)**(-L)
        I0,I1=besseli(0,k),besseli(1,k)
        A=1/(I0+k*I1*log(1/d)); Lam=4*pi*A*k*I1
        s0=sqrt(2)*k/d
        E=Lam*log(1+s0)
        # representation (7.1) with r_1=1: u(0)=1-(1/4pi) int f log(1/|y|)
        pot=(1/(4*pi))*( Lam*log(1/d) + 2*pi*quad(lambda t: A*besseli(0,k*t)*2*k*k*log(1/t)*t,[0,1]) )
        q=4; kap=mpf(1)-mpf(2)/q
        lS=log(s0)+log(pi*d*d)/q
        print('%8d %9.2f %11.6f %9.5f %9.5f %9.5f   %.1e   %8.5f  %8.5f'%(L,k,A,Lam,E/(4*pi),1-E/(4*pi),abs(1-pot-A),E/(4*pi*(1-A)),lS*Lam/(4*pi*kap)))
