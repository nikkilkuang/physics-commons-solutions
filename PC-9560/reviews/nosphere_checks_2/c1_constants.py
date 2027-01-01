"""c1: independent recomputation of every numerical constant in (4d)-(4g) (and of the two facts of (4.11) that are used).
Exact rational arithmetic (fractions) with rational enclosures of pi, and for exp/log/power rational enclosures obtained from
truncated series with explicit remainder.  Nothing is imported from the existing script.
"""
from fractions import Fraction as Q
import sys
PI_L, PI_U = Q(314159265358979323846,10**20), Q(314159265358979323847,10**20)
bad=0
def chk(name, ok, val=None):
    global bad
    if not ok: bad+=1
    print(('ok   ' if ok else 'FAIL ')+name+('' if val is None else '   value %.8g'%float(val)))
def sqrt_u(x):          # rational upper bound of sqrt(x)
    x=Q(x); n=10**24; import math
    r=Q(math.isqrt(x.numerator*n*n//x.denominator)+1,n); assert r*r>=x; return r
def sqrt_l(x):
    x=Q(x); n=10**24; import math
    r=Q(math.isqrt(x.numerator*n*n//x.denominator),n); assert r*r<=x; return r
def exp_u(x,N=40):      # upper bound of exp(x), 0<=x<=1
    s=Q(0);t=Q(1)
    for k in range(N): s+=t; t=t*x/(k+1)
    return s+2*t
def exp_l(x,N=40):
    s=Q(0);t=Q(1)
    for k in range(N): s+=t; t=t*x/(k+1)
    return s
def ln_bounds(x,N=200):   # log(x) = 2 artanh((x-1)/(x+1)), x>1
    y=(Q(x)-1)/(Q(x)+1); s=Q(0); p=y
    for k in range(N): s+=p/(2*k+1); p*=y*y
    return 2*s, 2*s+2*p/(1-y*y)
def limit(x,d=30): return Q(int(x*10**d),10**d)

A0=Q(1,10**9); eta1=Q(1,800)
print('eta_1: 24 sqrt(A0) =',float(24*sqrt_u(A0)));  chk('24 sqrt(A0) <= 1/800', 24*sqrt_u(A0)<=eta1)
# (4.8): s <= |T'|/(1-2eta_1); |T'| <= A0+sigma
smax=Q(1003,1000)*A0
chk('(4.8) 1/(1-2 eta1) < 1.003 (room for sigma)', 1/(1-2*eta1) < Q(1003,1000), 1/(1-2*eta1))
# (4.11)
chk('1/(12 pi) < 1/37', 1/(12*PI_L) < Q(1,37), 1/(12*PI_L))
g07=2*eta1+Q(38,37)*Q(7,10); g1=2*eta1+Q(38,37); p11=1-4*eta1-Q(1,37)
chk('g(0.7,mu)/s: 2 eta1+0.7*38/37 < 0.7215', g07<Q(7215,10000), g07)
chk('g/s: 2 eta1+38/37 < 1.0296', g1<Q(10296,10000), g1)
chk('P11/s: 1-4 eta1-1/37 > 0.967', p11>Q(967,1000), p11)
print('  room for delta_sigma/s: ',float(Q(7215,10000)-g07),float(Q(10296,10000)-g1),float((p11-Q(967,1000))/2))
# (4d)
chk('(4d) 3 pi 1.5 A0 < 1/4', 3*PI_U*Q(3,2)*A0<Q(1,4), 3*PI_U*Q(3,2)*A0)
chk('(4d) sum|Delta_j| < 1/(3 pi) < 1; |S_sigma|-1 >= 10.9 > 10', 1/(3*PI_L)<1 and Q(119,10)-1>10)
# (4f)
chk('(4f) s^- <= 1.0296/0.98 <= 1.051', Q(10296,10000)/Q(98,100)<=Q(1051,1000), Q(10296,10000)/Q(98,100))
M=Q(305000)
mean=Q(29,100)*Q(1051,1000)/Q(1,100)
chk('(4f) Chebyshev: mean/M <= 1e-4', mean/M<=Q(1,10**4), mean/M)
y2=9*M*smax
chk('(4f) 9*3.05e5*s <= 0.00276', y2<=Q(276,100000), y2)
c=Q(526,10000); chk('(4f) sqrt(0.00276) <= 0.0526', c*c>=Q(276,100000), sqrt_u(Q(276,100000)))
# sqrt(q) <= q/5+5/4  <=> (sqrt q - 5/2)^2 >= 0
last=Q(10296,10000)*Q(1003,1000)/160
chk('(4f) last term <= 0.0066 (with o(1))', last<Q(66,10000), last)
chk('(4f) 0.0526/5 <= 0.0106, 0.0526*5/4 <= 0.0658', c/5<=Q(106,10000) and c*Q(5,4)<=Q(658,10000))
q0=(2*PI_U+Q(66,10000)+Q(658,10000))/(1-Q(106,10000)); q1=3/(1-Q(106,10000))
chk('(4f) q_i <= 6.424+3.04 u_i', q0<=Q(6424,1000) and q1<=Q(304,100), q0); print('  slope',float(q1))
sg=sqrt_l(1-Q(99,100)**2)
q2=Q(6424,1000)+Q(304,100)*5*sqrt_u(A0)/sg
chk('(4f) first case q_i <= 6.428', q2<=Q(6428,1000), q2)
chk('(4f) s^+ <= 1.0296*1.003/0.7 A0 <= 1.5 A0', Q(10296,10000)*Q(1003,1000)/Q(7,10)<=Q(3,2), Q(10296,10000)*Q(1003,1000)/Q(7,10))
chk('(*) 3 pi/6.428 >= 1.46', 3*PI_L/Q(6428,1000)>=Q(146,100), 3*PI_L/Q(6428,1000))
chk('(*) 2nd case 25 >= 4.5 pi', 25>=Q(9,2)*PI_U)
# (4g)
chk('(4g) 0.7215/0.7 <= 1.031', Q(7215,10000)/Q(7,10)<=Q(1031,1000), Q(7215,10000)/Q(7,10))
chk('(4g) 1/(1-0.99^2) <= 51', 1/(1-Q(99,100)**2)<=51, 1/(1-Q(99,100)**2))
ex=Q(146,100)*51/10**4; chk('(4g) 1.46*51e-4 <= 0.0075', ex<=Q(75,10000), ex)
E=limit(exp_u(Q(75,10000)))+Q(1,10**30)
l30=ln_bounds(30); z=Q(73,100)*limit(l30[0])                 # (1/30)^0.73 = exp(-z)
u30=1/ (exp_l(limit(z)/4)**4)
chk('(4g) value on [0.99,1) <= 0.09', Q(1031,1000)*E*u30<=Q(9,100), Q(1031,1000)*E*u30)
up=Q(1031,1000)*E*Q(30,173)+Q(1,100)*Q(9,100)
chk('(4g) int s^+ <= 0.182', up<=Q(182,1000), up)
chk('(4g) 0.02*1.051 <= 0.0211', Q(2,100)*Q(1051,1000)<=Q(211,10000))
low=Q(967,1000)-Q(211,10000)-Q(7215,10000)
chk('(4g) lower bound = 0.2244', low==Q(2244,10000), low)
chk('(4g) contradiction 0.182 < 0.2244', Q(182,1000)<low)
# how much room is there?  replace 1.46 by 1.46/k: (4g) still works while 1.031*exp(..)*0.3/(1+0.73/k) + 0.01*1.031*exp(..)*(1/30)^(0.73/k) < 0.2244
import math
def room(k):
    p=0.73/k; e=math.exp(1.46/k*51e-4); return 1.031*e*(0.3/(1+p)+0.01*(1/30)**p)
lo,hi=1,4
for _ in range(80):
    mid=(lo+hi)/2
    if room(mid)<0.2244: lo=mid
    else: hi=mid
print('  (*) may be weakened by the factor',lo,' i.e. constant',1.46/lo,'instead of 1.46')
print('ALL OK' if bad==0 else f'{bad} FAILED'); sys.exit(bad)
