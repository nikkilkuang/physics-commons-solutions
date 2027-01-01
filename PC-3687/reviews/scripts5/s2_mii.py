"""(S2) on M_II (R_j(i) != R_i(j)); own code with mpmath. N_II = M_II/(Gamma(1-s)Gamma(1-t)); slope at (j,i) by differentiating near the lattice point."""
import mpmath as mp
mp.mp.dps=40
h=mp.mpf(1)/2
def beta(s): return (mp.digamma(1-s/2)-mp.digamma(h-s/2))/2
def f(s): return mp.gamma(1-s)*mp.hyperu(1-s,mp.mpf(7)/2,1)
f0=f(-h)
def V(s,t): return mp.gamma(1-s)*mp.gamma(1-t)*mp.rgamma(1-s-t)
def M(s,t): return (s+h)*(t+h)*(V(s,t)+beta(s)/4+beta(t)/4)+(f(s)+f(t)-f0)/100
def N(s,t): return M(s,t)*mp.rgamma(1-s)*mp.rgamma(1-t)
def kappa(n): return mp.laguerre(n-1,mp.mpf(5)/2,1)
def R(n,t): return (n+h)*(t+h)*(mp.rf(t,n)/mp.factorial(n-1)+mp.mpf(-1)**n/4)-kappa(n)/100
mx=0
for i in (1,2,3,4):
    for j in (2,3,4,5,7,10):
        # zero near (j,i): solve N(s,i+d)=0 near s=j for small d, slope = (s-j)/d
        sl=[]
        for d in (mp.mpf(10)**-8,-mp.mpf(10)**-8):
            g=-R(j,i)/R(i,j)
            s=mp.findroot(lambda s:N(s,i+d),(j+g*d*mp.mpf('0.9'),j+g*d*mp.mpf('1.1'))); sl.append((s-j)/d)
        num=(sl[0]+sl[1])/2; th=-R(j,i)/R(i,j); mx=max(mx,abs(num-th)/abs(th))
        if i<3 and j<6: print(i,j,mp.nstr(num,12),mp.nstr(th,12))
print("(S2) on M_II: max relative deviation",mp.nstr(mx,3))
